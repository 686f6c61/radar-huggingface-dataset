# karwin7664/VX-P6-Uncensored-FITQ-4.2bpw

## Resumen

VX-P6-Uncensored-FITQ-4.2bpw es una cuantización GGUF de tipo FITQ-128 (trellis de Hadamard sin calibración, sin imatrix) del modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 dentro de su ecosistema de motores de inferencia Xceed (CUDAXceed, VoltaXceed, AmpereXceed, entre otros) y está orientado a ejecutarse con el motor VoltaXceed en GPUs NVIDIA Volta (V100/Titan V), con un perfil de cuantización de 4,30 bits por peso.

El modelo conserva una arquitectura de mezcla de expertos (MoE) con 176.943.899.520 parámetros totales según los metadatos del Hub. El repositorio ocupa 98,3 GB y se distribuye como shards GGUF con tipos de tensor propietarios FITQ_T2..FITQ_T5 (IDs 58..63) que requieren VoltaXceed para su decodificación nativa; no es compatible con llama.cpp estándar.

Su relevancia radica en que combina una variante "uncensored" del modelo Qwen con una cuantización muy agresiva (4,30 bpw) que, según el autor, mantiene una divergencia KL media de 0,00731 frente a la referencia Q8_0 en 307 posiciones evaluadas, y permite desplegar un MoE de ~177.000 millones de parámetros en configuraciones de 80 GB de VRAM como 5× V100-16GB o 3× V100-32GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen3.8-Flash-Next ("qwen4exp") |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T4 en gate/up/down, 4,30 bpw), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE (28,80 GB en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (shards FITQ propietarios + mtp.vxd de 1,89 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) heredada de Qwen3.8-Flash-Next y de su variante sin censura orcarouter/Qwen3.8-Flash-Next-Uncensored. La cuantización aplicada es FITQ-128, un esquema de cuantización trellis con transformada de Hadamard descrito por el autor como "calibration-free" (sin imatrix): los tensores gate, up y down usan la receta FITQ_T4 a 4,30 bpw, las proyecciones densas mantienen Q8_0 sin pérdida, el router se conserva en BF16 (SQNR de 22,24 dB según el autor) y la matriz de embeddings PLE se mantiene como IQ4_NL de 28,80 GB residente en RAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original de Qwen3.8-Flash-Next ni sobre si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no aparecen en la ficha consultada. El paquete incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa, compatible con drafters auxiliares "4+1" (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3). Según el autor, la cuantización obtiene una divergencia KL media de 0,00731 (mediana 0,00011) frente a Q8_0 sobre 307 posiciones y una coincidencia de argmax del 97,7%, con un tamaño 3 GB menor que la cuantización T4-IQ4XS.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta en contextos de chat multi-turno.
- Modo "uncensored": el modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored está entrenado para reducir rechazos en consultas sensibles.
- Capacidad multilingüe limitada a inglés, coreano y chino (en, ko, zh).
- Decodificación especulativa mediante el drafter incluido mtp.vxd y drafters auxiliares 4+1 (MTP).
- Compatibilidad con endpoints de inferencia estándar (etiqueta endpoints_compatible del Hub).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente en inglés, coreano o chino: el modelo puede gestionar conversaciones multi-turno en esos tres idiomas; su naturaleza MoE permite desplegarlo en clústeres de V100 ya amortizados.
- Investigación sobre modelos sin censura: útil para estudiar comportamientos de modelos alineados frente a no alineados comparando esta cuantización con la versión estándar de Qwen3.8-Flash-Next.
- Evaluación de esquemas de cuantización de bajo bit ancho: el paquete permite reproducir métricas KL frente a Q8_0 y estudiar el impacto de FITQ-128 en comparación con IQ4XS/IQ4NL.
- Inferencia en hardware Volta heredado: organizaciones con parques de V100-16GB o V100-32GB pueden servir un MoE de ~177.000 millones de parámetros con 5 o 3 tarjetas respectivamente sin migrar a Ampere o Hopper.
- Experimentación con decodificación especulativa: el drafter mtp.vxd y los drafters 4+1 permiten medir mejoras de throughput con R=8 batching concurrente (95,31 tok/s reportados por el autor en 5× V100-16GB).
- Generación de texto por lotes en entornos aislados: al funcionar sin censura y en local, encaja en casos de generación masiva de texto conversacional en entornos offline.
- Prototipado de agentes conversacionales en tres idiomas: el formato GGUF y la etiqueta endpoints_compatible facilitan exponerlo detrás de una API compatible con clientes estándar.

## Benchmarks y rendimiento

| Metrica | VX-P6-FITQ-4.2bpw | T4-IQ4XS | Q8_0 (referencia) |
|---|---|---|---|
| Tamano GPU core shards | 67,63 GB (4,30 bpw) | 70,6 GB | no disponible |
| KL_mean vs Q8_0 (307 posiciones) | 0,00731 | 0,00743 | 0 |
| KL_med vs Q8_0 | 0,00011 | no disponible | 0 |
| Argmax match | 300/307 (97,7%) | no disponible | 100% |
| Router SQNR | 22,24 dB (BF16) | no disponible | no disponible |
| Throughput (5× V100-16GB, R=8) | 95,31 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Los datos anteriores son de fidelidad de cuantización e inferencia reportados por el autor, no de calidad de tarea.

## Requisitos de hardware

- VRAM estimada: alrededor de 80 GB de VRAM para ejecución completa (shards GPU de 67,63 GB más overhead), o bien 64 GB de RAM adicionales para offload ligero.
- Configuraciones objetivo del autor: 5× V100-16GB, 3× V100-32GB o una única máquina con 64 GB de RAM para offload parcial.
- GPU recomendadas: V100 (principal), también Titan V; mediante los forks del ecosistema se soportan A100, RTX 30 (Ampere), Quadro RTX/T4 (Turing), H100/H200 (Hopper), RTX 40 (Ada) y Blackwell.
- GPU de consumo: cabe en configuraciones multi-GPU de 24 GB (por ejemplo 4× RTX 3090 o 4090 sumando 96 GB), pero no en una sola GPU de consumo; el soporte nativo en Ada y Blackwell existe a través de AdaXceed y BlackwellXceed.
- Opciones de despliegue: exclusivamente el ecosistema Xceed (CUDAXceed y forks por arquitectura, VoltaXceed como build principal para este modelo). llama.cpp estándar no soporta los tipos FITQ_T2..FITQ_T5; para compatibilidad con llama.cpp el autor remite a karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: el autor reporta 95,31 tok/s con batch concurrente R=8 en 5× V100-16GB con pipeline paralelismo PP-5 y 100% residente en VRAM; no hay datos de latencia por petición ni de throughput en otras configuraciones.
- RAM: la matriz PLE IQ4_NL ocupa 28,80 GB residentes en RAM, además del drafter mtp.vxd de 1,89 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.2bpw | 176.943.899.520 | no disponible | FITQ-128 4,30 bpw | qwen-community-1.0 | VoltaXceed / CUDAXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | IQ4XS + IQ4NL (70,6 GB) | qwen-community-1.0 | llama.cpp estándar |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 (FP16) | qwen-community-1.0 | amplio ecosistema |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | BF16 (FP16) | qwen-community-1.0 | amplio ecosistema |

La comparativa relevante es que la variante FITQ-4.2bpw ocupa unos 3 GB menos que la cuantización T4-IQ4XS del mismo autor con un KL_mean ligeramente inferior (0,00731 frente a 0,00743), a cambio de requerir el motor VoltaXceed en lugar de llama.cpp. Los modelos base en BF16 tienen un ecosistema de ejecución más amplio, pero requieren mucha más VRAM.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor FITQ_T2..FITQ_T5 no los decodifica llama.cpp estándar; cualquier uso en producción pasa por CUDAXceed o sus forks (VoltaXceed es el build principal).
- Licencia: qwen-community-1.0 (etiquetada "other" en el Hub) añade restricciones sobre los términos Apache 2.0 habituales; revisar el archivo LICENSE antes de uso comercial.
- El carácter "uncensored" implica menores salvaguardas frente a contenido sensible, lo que puede ser inadecuado para sistemas expuestos a usuarios finales sin moderación añadida.
- Sesgos conocidos: no disponible información específica; los modelos derivados de Qwen heredan los sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de tarea (MMLU, HumanEval, GSM8K) en la información disponible; solo hay métricas de fidelidad de cuantización frente a Q8_0.
- Idiomas: cobertura limitada documentada a inglés, coreano y chino; el castellano no figura entre los idiomas soportados.
- Longitud de contexto: no disponible en los metadatos consultados.
- Calidad de cuantización: el KL aritmético no garantiza que no aparezcan anomalías generativas concretas en usos sensibles; el informe del autor no incluye evaluaciones por dominio.
- El repositorio incluye drafters auxiliares y un mtp.vxd propietario; el flujo recomendado depende de las versiones >= v0.1.8 de VoltaXceed (rama feat/qfn-fitq-2p5-4p5).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura del base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF del base sin censura: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar 4+1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (objetivo principal de este modelo): https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU y discusiones de benchmarks: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del proyecto: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
