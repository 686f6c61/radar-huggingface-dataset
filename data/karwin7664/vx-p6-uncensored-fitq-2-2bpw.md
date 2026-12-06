# karwin7664/VX-P6-Uncensored-FITQ-2.2bpw

## Resumen

VX-P6-Uncensored-FITQ-2.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo Qwen3.8-Flash-Next-Uncensored, un derivado sin censura del Qwen3.8-Flash-Next de Alibaba. La publica el usuario karwin7664 y está pensada exclusivamente para el motor de inferencia VoltaXceed, un fork de llama.cpp orientado a GPUs Volta (V100). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 176.943.899.520 parámetros totales según los safetensors del repositorio original.

La particularidad técnica de esta ficha es la cuantización: se ha aplicado sin dataset de calibración (zero-imatrix), usando tipos de tensor FITQ_T2 a FITQ_T5 (identificadores 58 a 63 en GGUF) que el llama.cpp estándar no sabe decodificar. El resultado son 37,43 GB de shards en GPU a 2,38 bits por peso, más 28,80 GB de PLE (embeddings posicionales) en IQ4_NL residentes en RAM, lo que da un total de repositorio de 68,1 GB.

Es relevante para quien quiera ejecutar un MoE de gran tamaño en hardware Volta antiguo (3× V100-16GB, 48 GB de VRAM) con decodificación especulativa nativa y una pérdida de calidad medida frente a Q8_0 (KL_mean de 0,03682). No es un modelo para usar con llama.cpp, Ollama o vLLM sin adaptación: requiere VoltaXceed >= v0.1.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV f16 a 128K para el tier 3.4bpw, pero no se explicita para este tier) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T2 en gate/up/down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL para PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards FITQ nativos, 3 partes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen (etiqueta qwen4exp en el repo), del que no se detalla en la información disponible la composición exacta del dataset de entrenamiento ni si hubo fases de RLHF o DPO. La variante Uncensored procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez parte de Qwen/Qwen3.8-Flash-Next; no se documenta el proceso de fine-tuning que elimina los rechazos del modelo original.

La innovación técnica está en la cuantización y el runtime. FITQ-128 aplica una transformada de Hadamard seguida de trellis quantization a 2,38 bits por peso, sin imatrix de calibración, y conserva las proyecciones densas en Q8_0 y el router en BF16 (SQNR de 10,48 dB). El paquete incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa MTP (multi-token prediction), y es compatible con drafters auxiliares 4+1 del mismo autor. La decodificación se hace en VoltaXceed con soporte nativo de los tipos FITQ y de los tensores de embedding/cabeza en Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-Flash-Next, aunque no se documentan capacidades específicas en la model card.
- Decodificación especulativa nativa mediante MTP (mtp.vxd incluido) y drafters auxiliares 4+1.
- Compatibilidad con servidor HTTP estilo OpenAI y Ollama a través de VoltaXceed (vx serve).
- Multilingüe limitado a inglés, coreano y chino según la model card.
- Variante sin censura: se eliminan los rechazos del modelo original, lo que permite contenido que el base rechazaría.
- No se documentan tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia de un MoE de ~177.000 millones de parámetros en 3× V100-16GB: el tier de 2,38 bpw está dimensionado para 48 GB de VRAM con más de 10 GB de margen para KV, lo que permite reutilizar hardware Volta antiguo en lugar de comprar A100/H100.
- Servicio conversacional self-hosted: con vx serve se expone un endpoint compatible con OpenAI/Ollama en 127.0.0.1:8080, útil para prototipos internos en inglés, coreano o chino.
- Generación de texto sin filtros para investigación: la variante Uncensored permite estudiar el comportamiento del modelo en dominios donde el base rechaza responder, siempre con las cautelas legales correspondientes.
- Evaluación de cuantizaciones: el ladder de 7 tiers del mismo autor permite comparar KL frente a Q8_0 (0,03682 en este tier) y elegir el punto de equilibrio calidad/VRAM para un despliegue concreto.
- Despliegue con decodificación especulativa: el MTP estricto alcanza 126,30 tok/s en 3× V100, adecuado para chat interactivo donde la latencia importa más que el throughput bruto.
- Benchmarking de motores: sirve como caso de prueba para comparar VoltaXceed frente a llama.cpp en hardware Volta, ya que el formato FITQ no es compatible con el segundo.
- Fine-tuning o destilación posterior: al estar bajo Apache-2.0 y en GGUF, se puede usar como profesor cuantizado para generar datos, aunque la decuantización a precisión completa no está soportada por el formato.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,03682 |
| KL_med vs Q8_0 | 0,00261 |
| Argmax coincidente | 293/307 (95,4%) |
| Throughput sin MTP (3× V100-16GB, PP-3, 1053 MHz) | 68,39 tok/s |
| Throughput MTP estricto (--no-relax) | 126,30 tok/s |
| Throughput MTP relax 0,30 | 139,71 tok/s |
| Tamano core | 37,43 GB (2,38 bpw) |
| PLE en RAM | 28,80 GB (IQ4_NL) |
| Drafter mtp.vxd | 1,89 GB |

Comparación con la referencia NL3-XXS con imatrix de 300K (46,5 GB, KL_mean 0,05716): este tier es 9 GB más pequeño y obtiene un KL 1,55 veces menor sin calibración. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 48 GB (3× V100-16GB con más de 10 GB de margen para KV, o combinación 16+32 GB).
- Alternativa con offload: 1× o 2× GPU con parte del modelo en RAM; el PLE de 28,80 GB ya reside en RAM por diseño.
- GPU objetivo: NVIDIA V100 (Volta), con soporte nativo en VoltaXceed; no se documenta soporte para Ampere, Ada o Hopper.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) sin offload masivo a RAM.
- Motor de despliegue: VoltaXceed >= v0.1.8 (rama feat/qfn-fitq-2p5-4p5). No compatible con llama.cpp estándar, Ollama ni vLLM.
- Throughput medido: 68,39 tok/s sin MTP y hasta 139,71 tok/s con MTP relax en 3× V100-16GB.
- Verificación de integridad: SHA256SUMS.txt incluido en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL_mean vs Q8_0 | VRAM | Licencia | Motor |
|---|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.2bpw | 176,9 B (MoE) | no disponible | FITQ-128 2,38 bpw | 0,03682 | 48 GB | Apache-2.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-3.4bpw | 176,9 B (MoE) | 128K f16 KV | FITQ-128 3,50 bpw | 0,01124 | 64 GB | Apache-2.0 | VoltaXceed |
| NL3-XXS (300K imatrix) | 176,9 B (MoE) | no disponible | ~2,97 bpw | 0,05716 | 48 GB | Apache-2.0 | VoltaXceed |
| T4-IQ4XS (GGUF estándar) | 176,9 B (MoE) | no disponible | IQ4_XS 4,36 bpw | 0,00743 | 80 GB | Apache-2.0 | llama.cpp |

La comparación es interna al ecosistema del mismo autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El formato FITQ-128 no es compatible con llama.cpp estándar, Ollama ni vLLM; requiere VoltaXceed >= v0.1.8. Para llama.cpp existe el tier T4-IQ4XS-IQ4NL del mismo autor.
- La variante Uncensored elimina los rechazos del modelo base: puede generar contenido dañino, ilegal o sexualmente explícito. La licencia Apache-2.0 no exime de las obligaciones legales del despliegue.
- No se documentan sesgos específicos, pero al derivar de Qwen y estar entrenado principalmente en en/ko/zh, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente al modelo base y potencialmente agravado por la cuantización a 2,38 bpw (KL_mean de 0,03682 frente a 0,01124 del tier 3.4bpw).
- La decodificación MTP con --relax 0,30 no es estrictamente sin pérdidas; para producción que requiera fidelidad usar --no-relax.
- El PLE de 28,80 GB en RAM implica requisitos de memoria del sistema considerables además de la VRAM.
- No se documentan parámetros activos del MoE ni longitud de contexto exacta para este tier.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
