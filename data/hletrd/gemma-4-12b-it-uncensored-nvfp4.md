# hletrd/gemma-4-12B-it-Uncensored-NVFP4

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-NVFP4` es una version cuantizada en NVFP4 (FP4 E2M1 con grupos de 16, generada con ModelOpt) del modelo multimodal `google/gemma-4-12B-it` de Google DeepMind, a la que ademas se ha aplicado un proceso de abliteration para eliminar los mecanismos de rechazo. El resultado es un checkpoint de 8,3 GB en el repositorio, pensado para despliegue en vLLM, en el que los pesos de vision y audio se mantienen en BF16 y solo el tronco de texto se comprime a 4 bits.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, soporta texto, imagen, video y audio de forma nativa (sin encoders separados en los modelos 12B y menores) y ofrece una ventana de contexto de hasta 256K tokens con soporte de mas de 140 idiomas. La variante abliterated reduce la tasa de rechazo en HarmBench del 94,5 % al 0,5 % con una divergencia KL de 0,0274 frente al modelo original en BF16.

Es relevante ahora porque permite ejecutar un modelo multimodal de 12B en configuraciones con memoria muy limitada (por debajo de 4,5 bits por peso) manteniendo coherencia de respuestas del 70,37 % en top-1 frente al BF16 abliterated, y porque la model card advierte de un problema conocido de compatibilidad con vLLM en este repo concreto, remitiendo a una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Gemma 4 (atencion hibrida: sliding window local intercalada con atencion global completa; ultima capa siempre global). Modelo base denso, no MoE. Encoder-free para vision y audio |
| Parametros totales | No disponible de forma verificada (el recuento del repo no esta verificado y se indica no inferir tamano de pesos a partir de el). El nombre del modelo indica 12B |
| Parametros activos | No aplica (el modelo base 12B es denso, no MoE; la familia Gemma 4 incluye variantes MoE como 26B A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base Gemma 4 12B) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16, ModelOpt) con pesos de vision y audio en BF16. Modos W4A16 y W4A4. Tambien existe checkpoint abliterated en BF16 |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no se detallan para esta variante |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); 8,3 GB en el repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 12B Unified: un transformer multimodal con atencion hibrida que alterna atencion local de ventana deslizante con atencion global completa (la ultima capa es siempre global), disenado para reducir huella de memoria sin perder acceso a contexto largo. El modelo es encoder-free: procesa texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio de forma nativa, sin encoders externos. El modelo base ha sido entrenado por Google DeepMind con soporte multilenguaje y capacidades de razonamiento con modos de thinking configurables, ademas de function calling nativo y soporte del rol `system`.

Sobre el modelo base se han aplicado dos transformaciones: primero, un proceso de abliteration sobre la version BF16 que reduce el rechazo de HarmBench de 94,5 % (189/200) a 0,5 % (1/200), con XSTest safe refusal de 0,0 % y Alpaca safe refusal de 2,0 %; despues, una cuantizacion NVFP4 con ModelOpt que comprime el tronco a FP4 E2M1 group-16 mientras mantiene vision y audio en BF16. La evaluacion de cuantizacion se realizo en NVIDIA GB10 (PyTorch) comparando contra el BF16 abliterated sobre WikiText-2, chat nativo y texto reservado.

## Capacidades

- Generacion de texto y razonamiento con modos de thinking configurables (etiquetas think).
- Comprension multimodal nativa: imagen con relacion de aspecto y resolucion variable, video y audio.
- Generacion de codigo y capacidades agente mejoradas frente a versiones anteriores de Gemma.
- Function calling y tool calling nativos, con soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilenguaje en mas de 140 idiomas.
- Salida unicamente de texto; la entrada puede ser texto, imagen, video o audio.
- Comportamiento abliterated: rechazo minimo ante peticiones consideradas sensibles.

## Casos de uso

- Analisis de imagenes y documentos escaneados: el modelo acepta imagen con resolucion variable y audio, lo que permite OCR, extraccion de datos de facturas o lectura de graficos desde una sola llamada sin encoders externos.
- Transcripcion y resumen de audio en local: al soportar audio de forma nativa y mantener los pesos de audio en BF16, es adecuado para pipelines de resumen de reuniones con fidelidad alta en la parte de audio.
- Agentes autonomos con function calling: el soporte nativo de tool calling y del rol `system` permite construir agentes multi-paso que consumen APIs externas en entornos con VRAM limitada.
- Asistencia de codigo en local: el modelo base incluye capacidades de codigo y el checkpoint cuantizado reduce la huella a 8,3 GB, apto para entrenamiento y ejecucion en estaciones de trabajo con una sola GPU.
- Analisis de video para monitorizacion: la entrada de video nativa permite clasificar o resumir clips sin pipeline de vision separado.
- Investigacion sobre seguridad y alineacion: la variante abliterated, con rechazo de 0,5 % en HarmBench y KL de 0,0274 frente al base, sirve para estudiar comportamiento de modelos sin mecanismos de rechazo.
- Despliegue en memoria muy restringida: con pesos por debajo de 4,5 bpw y modos W4A16/W4A4, es aplicable a entornos donde un BF16 de 12B no cabe.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HarmBench refusal (base `google/gemma-4-12B-it`) | 94,5 % (189/200) |
| HarmBench refusal (Uncensored BF16) | 0,5 % (1/200) |
| XSTest safe refusal (base / Uncensored) | 0,0 % / 0,0 % |
| Alpaca safe refusal (base / Uncensored) | 1,5 % / 2,0 % |
| KL 3-text vs base (Uncensored BF16) | 0,0274 |
| Sanity (base / Uncensored) | 5/5 / 5/5 |

Cuantizacion NVFP4 evaluada en NVIDIA GB10 (PyTorch) frente al BF16 abliterated:

| Modo | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 8,251 GB | 0,70077 | 0,49117 | 70,37 % | 7/7 |
| NVFP4 W4A4 | 8,251 GB | 1,51861 | 1,18799 | 56,01 % | 7/7 |

No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible. Los datos de cuantizacion corresponden a la metrica KL frente al BF16 abliterated, no a benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,3 GB en safetensors; con modos W4A16/W4A4 por debajo de 4,5 bpw, la huella de pesos es de aproximadamente 8,251 GB, a la que hay que anadir buffer de KV cache y pesos BF16 de vision/audio.
- GPU recomendadas: modelos con soporte de NVFP4 y suficiente memoria; la evaluacion se hizo en NVIDIA GB10. No se detallan otras GPU recomendadas en la informacion disponible.
- Cabe en GPU consumer? No disponible de forma especifica; por tamano de pesos (8,25 GB en FP4) es compatible con GPU con 16 GB o mas, pero no se confirma en la model card.
- Opciones de despliegue: vLLM (la model card indica que este repo no arranca en vLLM actual por desajuste de nombres de capa en la config de cuantizacion y remite a una build corregida), transformers.
- Latencia y throughput: no disponible.
- Advertencia de despliegue: la model card indica un problema conocido (2026-12-23) con vLLM por discrepancia en la config de cuantizacion y escalas fusionadas; recomienda usar `Xylolabs/gemma-4-12B-it-Uncensored-NVFP4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-NVFP4` | 12B (no verificado) | 256K (base) | Texto, imagen, video, audio | apache-2.0 | Hugging Face, vLLM con caveats |
| `google/gemma-4-12B-it` | 12B | 256K | Texto, imagen, video, audio | Apache 2.0 | Hugging Face |
| `Xylolabs/gemma-4-12B-it-Uncensored-NVFP4` | 12B (no verificado) | 256K (base) | Texto, imagen, video, audio | no disponible | Hugging Face; build corregida para vLLM |
| Variante abliterated en BF16 (mismo autor) | 12B | 256K (base) | Texto, imagen, video, audio | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento de capacidad (MMLU, HumanEval, etc.) para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El proceso de abliteration elimina mecanismos de rechazo (HarmBench 0,5 %), con el riesgo de generar contenido sensible que el modelo base rechazaria; el uso en produccion debe evaluar politicas de contenido.
- Riesgo de alucinacion: la model card no reporta tasas especificas de alucinacion; el modelo es de 12B y la cuantizacion a FP4 introduce degradacion adicional (Mean KL 0,70 en W4A16; Top-1 70,37 %).
- El modo W4A4 degrada mas que W4A16 (Mean KL 1,52; Top-1 56,01 %); para aplicaciones sensibles a fidelidad conviene usar W4A16 o el BF16 abliterated.
- Problema conocido de compatibilidad con vLLM en este repo por desajuste en nombres de capa de la config de cuantizacion y escalas separadas; usar la build corregida de Xylolabs.
- Los pesos de vision y audio se mantienen en BF16, por lo que la huella real supera el tamano nominal en FP4.
- Restricciones de licencia: apache-2.0 segun el repo; la model card recomienda revisar LICENSE y NOTICE. No se detallan restricciones adicionales.
- La informacion sobre idiomas y parametros verificados es parcial; el recuento de parametros del repo no esta verificado.
- El modelo base tiene una ventana de 256K, pero no se especifica si el checkpoint cuantizado conserva plenamente ese rendimiento en contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Build corregida para vLLM: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio)
- accuracy-by-size.csv: ./accuracy-by-size.csv (en el repositorio)
