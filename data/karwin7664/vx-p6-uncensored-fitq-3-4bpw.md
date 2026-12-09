# karwin7664/VX-P6-Uncensored-FITQ-3.4bpw

## Resumen

VX-P6-Uncensored-FITQ-3.4bpw es una cuantización GGUF nativa del modelo Qwen3.8-Flash-Next-Uncensored, desarrollada por el usuario karwin7664 para su propio motor de inferencia VoltaXceed. Se trata de una variante MoE (mezcla de expertos) de aproximadamente 176.900 millones de parámetros totales que ha sido comprimida mediante una técnica propietaria denominada FITQ-128 (Hadamard-trellis, sin calibración con imatrix) hasta un peso de 3,50 bits por peso, con un núcleo en GPU de 55,04 GB y una parte de embeddings (PLE) de 28,80 GB residente en RAM.

El modelo parte de la familia Qwen3.8-Flash-Next y ha pasado por un proceso de "uncensoring" (eliminación de rechazos) en la variante de orcarouter, sobre la que se aplica esta cuantización. Su interés principal radica en que consigue una fidelidad frente al modelo de referencia Q8_0 muy alta (KL_mean de 0,01124 y coincidencia de argmax del 98,7% en 307 posiciones) ocupando solo 64 GB de VRAM, lo que permite ejecutarlo en configuraciones multi-GPU de gama alta pero no empresarial, como cuatro V100 de 16 GB.

La relevancia actual del modelo es doble: por un lado, demuestra que es posible cuantizar MoE de gran tamaño a ~3,5 bpw sin datos de calibración manteniendo la calidad; por otro, incluye decodificación especulativa nativa (MTP) y un drafter universal (`mtp.vxd`), lo que eleva el throughput en decodificación hasta casi 157 tok/s en modo estricto. Su principal limitación es que requiere el motor VoltaXceed y no es compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (~176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K, verificado con KV f16 en 4× V100-16GB) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T3 en gate/up, FITQ_T3P5 en down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL para PLE en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | Qwen Community License 1.0 (motor VoltaXceed: MIT) |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) perteneciente a la familia Qwen3.8-Flash-Next, con 176,9 mil millones de parámetros totales. Sobre esa base, orcarouter aplicó un proceso de "uncensoring" que da lugar a Qwen3.8-Flash-Next-Uncensored, del cual esta ficha es una cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La innovación técnica principal es el esquema de cuantización FITQ-128, una combinación de transformada de Hadamard y trellis aplicada sin datos de calibración (zero-imatrix). Las capas gate y up usan FITQ_T3, las capas down usan FITQ_T3P5, las proyecciones densas se conservan en Q8_0 sin pérdida y el router se mantiene en BF16 (SQNR de 15,87 y 19,18 dB). El resultado son 55,04 GB de shards de núcleo en GPU a 3,50 bpw más 28,80 GB de PLE en IQ4_NL residente en RAM. Además, el paquete incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa multi-token (MTP), y es compatible con drafters auxiliares de tipo 4+1.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como text-generation.
- Razonamiento y respuesta en tres idiomas: inglés, coreano y chino.
- Decodificación especulativa nativa mediante MTP, con modos estricto (`--no-relax`) y relajado (`--relax 0.30`).
- Compatibilidad con drafters auxiliares 4+1 (`vx-p6-ko-dmtp`, `vx-p6-ko-dflash2-gen3`).
- Variante "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que implica menor alineación de seguridad.
- Soporte de servidor HTTP compatible con API OpenAI y Ollama a través del motor VoltaXceed.
- Contexto largo de hasta 128K tokens con KV en f16.
- No se declara soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de un MoE de ~177B en hardware de 64 GB de VRAM: el modelo está pensado para cuatro V100 de 16 GB o dos V100 de 32 GB, lo que permite servir un modelo de gran tamaño en infraestructura de segunda mano sin necesidad de A100/H100.
- Conversación multi-turno con contexto largo: con 128K tokens de ventana y KV f16 verificado en 4× V100-16GB, es adecuado para asistentes que necesitan mantener historiales extensos o procesar documentos largos en una sola pasada.
- Generación de texto en coreano, inglés y chino: útil para aplicaciones multilingües centradas en esos tres idiomas, con especial relevancia del coreano por los drafters auxiliares específicos incluidos.
- Servicio compatible con OpenAI/Ollama: mediante `vx serve` se puede exponer el modelo como endpoint HTTP y conectarlo a clientes existentes que hablen la API de OpenAI, facilitando la integración en aplicaciones ya desarrolladas.
- Investigación en cuantización: el modelo sirve como referencia práctica para estudiar el impacto de FITQ-128 sin imatrix frente a alternativas como NL3-CNY256 o IQ4XS, con métricas KL y argmax publicadas.
- Evaluación de decodificación especulativa: al incluir MTP nativo y soporte de drafters 4+1, es un banco de pruebas para medir aceleraciones en decode (de 103,5 tok/s sin MTP a 180,11 tok/s con drafter auxiliar relajado).
- Fine-tuning o experimentación con modelos "uncensored": para investigadores que necesiten un modelo base sin las capas de rechazo habituales, siempre dentro de los límites de la licencia Qwen Community 1.0.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando la cuantización con Q8_0 como referencia (307 posiciones, teacher-forced):

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 | 0,01124 |
| KL_med vs Q8_0 | 0,00029 |
| Coincidencia argmax | 303/307 (98,7%) |
| KL_mean de NL3-CNY256 (300K imatrix) | 0,02789 |
| KL_mean de T4-IQ4XS (GGUF estándar) | 0,00743 |

Rendimiento en 4× V100-16GB NVLink (GPU 2 a 877 MHz, GPUs 1/3/4/5 a 1.053 MHz):

| Escenario | Resultado |
|---|---|
| Decode 512t, sin MTP | 103,5 tok/s |
| Decode 512t, MTP estricto (`--no-relax`) | 156,97 tok/s |
| Decode 512t, MTP relajado (`--relax 0.30`) | 168,99 tok/s |
| Decode con drafter auxiliar `vx-p6-ko-dmtp`, estricto | 156,51 tok/s |
| Decode con drafter auxiliar, relajado | 180,11 tok/s |
| Prefill 4K, lossless hilo | 2.440 tok/s |
| Prefill 32K, lossless hilo | 2.180 tok/s |
| Prefill 4K, `pf_hi` | 3.342 tok/s |
| Prefill 32K, `pf_hi` | 3.557 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 64 GB para el tier flagship con KV f16 a 128K (configuraciones 4× V100-16GB, 16+16+32 GB o 2× V100-32GB).
- Núcleo en GPU: 55,04 GB en shards FITQ-128 a 3,50 bpw.
- PLE en RAM: 28,80 GB adicionales en IQ4_NL, no residentes en VRAM.
- Drafter universal `mtp.vxd`: 1,89 GB adicionales.
- GPU compatibles: el modelo está optimizado para V100 (arquitectura Volta) y el motor VoltaXceed; no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- No cabe en una GPU de consumo individual; requiere configuración multi-GPU.
- Motor de despliegue: VoltaXceed (rama `feat/qfn-fitq-2p5-4p5`, versión >= v0.1.8). No es compatible con llama.cpp estándar por los tipos de tensor FITQ-128.
- Servidor HTTP compatible con OpenAI/Ollama mediante `vx serve`.
- Throughput estimado: 103,5 tok/s sin MTP y hasta 180,11 tok/s con drafter auxiliar relajado en 4× V100-16GB; prefill entre 2.180 y 3.557 tok/s según configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad (KL_mean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.4bpw | ~176,9B | 128K | 55,04 GB GPU + 28,80 GB RAM | 0,01124 | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-2.8bpw | ~176,9B | 128K (no confirmado) | 47,50 GB GPU | 0,03070 | Qwen Community 1.0 | VoltaXceed |
| VX-P6-Uncensored-FITQ-4.2bpw | ~176,9B | 128K (no confirmado) | 67,63 GB GPU | 0,00731 | Qwen Community 1.0 | VoltaXceed |
| T4-IQ4XS (GGUF estándar) | ~176,9B | no disponible | 70,6 GB | 0,00743 | Qwen Community 1.0 | llama.cpp |
| NL3-CNY256 (300K imatrix) | ~176,9B | no disponible | 55,5 GB | 0,02789 | Qwen Community 1.0 | llama.cpp |

## Limitaciones y advertencias

- Requiere el motor VoltaXceed: no funciona con llama.cpp estándar ni con la mayoría de runtimes GGUF habituales (Ollama nativo, TGI, vLLM), lo que limita su portabilidad.
- La variante "uncensored" implica menor alineación de seguridad y mayor probabilidad de generar contenido dañino o inapropiado; no es adecuada para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas limitados a inglés, coreano y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Licencia Qwen Community 1.0: conviene revisar los términos para uso comercial, ya que no es una licencia permisiva tipo Apache o MIT (el motor VoltaXceed sí es MIT, pero el modelo no).
- El modelo está entrenado y validado específicamente para arquitectura Volta (V100); el rendimiento en otras GPU no está garantizado.
- Los benchmarks publicados son del autor del modelo y se centran en métricas de cuantización (KL, argmax) y throughput, no en capacidades cognitivas estándar.
- El tamaño de 176,9B con contexto de 128K exige infraestructura multi-GPU considerable; no es desplegable en entornos de una sola GPU de consumo.
- El PLE de 28,80 GB debe residir en RAM, lo que añade requisitos de memoria del sistema además de la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de la variante uncensored: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar `vx-p6-ko-dmtp`: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar `vx-p6-ko-dflash2-gen3`: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier FITQ-3.7bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Tier FITQ-4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier FITQ-5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
