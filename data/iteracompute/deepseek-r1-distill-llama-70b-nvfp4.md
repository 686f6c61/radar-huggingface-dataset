# IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4

## Resumen

IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo DeepSeek-R1-Distill-Llama-70B, un modelo denso de 70.000 millones de parametros derivado de Llama y destilado por DeepSeek para tareas de razonamiento, matematicas y programacion. El checkpoint lo publica IteraCompute, un tercero especializado en cuantizacion de pesos abiertos, y su objetivo es reducir el espacio en disco y la memoria necesaria para servir el modelo en una sola GPU.

La cuantizacion comprime el checkpoint BF16 original de 131,42 GiB hasta 39,78 GiB (una reduccion del 69,7 %), lo que permite ejecutar el modelo en una unica GPU de 48 GB (L40S o RTX 6000 Ada), 80 GB (A100 o H100) o 96 GB (RTX PRO 6000 Blackwell), en lugar de necesitar dos GPUs de 80 GB. Se cuantizan las 560 proyecciones lineales densas de las 80 capas con NVFP4 E2M1 (group_size=16) y escalas FP8-E4M3 por bloque, mientras que los embeddings, la cabeza de salida y las 161 RMSNorms se conservan en BF16 nativo.

El modelo esta orientado a inferencia con vLLM y se distribuye bajo licencia MIT, con pesos en formato safetensors y `compressed-tensors`. Es relevante porque demuestra que un modelo de razonamiento de 70B puede desplegarse en hardware de gama profesional de una sola tarjeta con una perdida de fidelidad de pesos medida (SQNR medio de 20,633 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Llama (`LlamaForCausalLM`), 80 capas, `hidden_size=8192`, `intermediate_size=28672` |
| Parametros totales | 70B (modelo base DeepSeek-R1-Distill-Llama-70B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, `group_size=16`, escalas FP8-E4M3 por bloque); capas sensibles en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors con `compressed-tensors`, 9 shards, 1.843 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo Llama con 80 capas, dimension oculta de 8192 y dimension intermedia de 28672, destilado por DeepSeek a partir de su modelo de razonamiento R1. El entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detalla en la informacion proporcionada; si se conoce que esta orientado a razonamiento con etiquetas think.

La innovacion de esta ficha concreta es la cuantizacion: IteraCompute aplica NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3 por bloque a las 560 proyecciones lineales densas, con escalas globales co-fusionadas e identicas en bits para los pares `gate_proj`/`up_proj` y `q_proj`/`k_proj`/`v_proj`. El resultado medido es un SQNR medio de 20,633 dB (minimo 20,42 dB, RMSE aproximado del 9,30 %). Los `embed_tokens` y `lm_head` (128K, sin atar) y las 161 RMSNorms permanecen en BF16 sin tocar. El artefacto se construyo desde el commit fijado `b1c0b44b4369b597ad119a196caf79a9c40e141e` e incluye `SHA256SUMS`, `quantization-run.json` y un script de validacion estructural.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think.
- Razonamiento matematico y resolucion de problemas.
- Generacion y analisis de codigo.
- Conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Soporte multilingue, con enfasis en ingles y chino.
- Compatibilidad con vLLM para despliegue en produccion.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso usando su modo de razonamiento; la cuantizacion permite servirlo en una sola GPU de 48-80 GB, reduciendo coste frente al BF16.
- Generacion de codigo en pipelines internos: con vLLM como servidor, se puede exponer una API compatible con OpenAI para autocompletado y revision de codigo en un unico nodo.
- Analisis y resumen de documentos tecnicos largos: el modelo base admite contexto extenso (no cuantificado en la ficha), adecuado para ingesta de documentacion y generacion de informes.
- Tutoria o asistencia conversacional en ingles y chino: su soporte multilingue y su capacidad de conversacion multi-turno lo hacen util para atencion en esos idiomas.
- Evaluacion de modelos de razonamiento en investigacion: al caber en una L40S o A100 de 80 GB, facilita experimentos reproducibles sin cluster multi-GPU.
- Despliegue en estaciones de trabajo con RTX PRO 6000 Blackwell de 96 GB: permite ejecutar un 70B de razonamiento en local para prototipado y demos.
- Comparacion de fidelidad de cuantizacion: el checkpoint incluye metricas SQNR y scripts de validacion, util para estudiar el impacto de NVFP4 frente a MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad de cuantizacion: SQNR medio de 20,633 dB (minimo 20,42 dB) y RMSE aproximado del 9,30 % sobre las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 39,78 GiB en pesos; con overhead de KV cache y activaciones, se recomienda una GPU de 48 GB o superior.
- GPU recomendadas: 1x L40S o RTX 6000 Ada (48 GB), 1x A100 o H100 (80 GB), 1x RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU consumer: no consta soporte para GPUs consumer en la informacion disponible; el modelo esta etiquetado para Blackwell, RTX PRO 6000 y H100.
- Opciones de despliegue: vLLM (libreria declarada), con `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4 | 70B denso | No disponible | NVFP4 W4A16, 39,78 GiB | MIT | SQNR medio 20,633 dB; 1 GPU 48-96 GB |
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4 | 70B denso | No disponible | MXFP4 (group_size=32, E8M0), ~37,5 GiB | MIT | Compatible con Blackwell, Marlin y ROCm |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (BF16) | 70B denso | No disponible | BF16, 131,42 GiB | MIT | Requiere 2x 80 GB o 4x 48 GB |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad de pesos medible (RMSE aproximado del 9,30 %); puede afectar a tareas de razonamiento sensibles a precision.
- El soporte de NVFP4 depende de hardware y software compatibles (vLLM con `compressed-tensors` y GPUs Blackwell, Hopper o Ampere segun el backend); no se garantiza en cualquier GPU.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; no se documentan evaluaciones de seguridad ni sesgos en la informacion disponible.
- La longitud de contexto no se especifica en la ficha; conviene verificar la del modelo base antes de usarlo en produccion con entradas largas.
- El soporte multilingue se limita a ingles, chino y multilingue generico; no hay evaluacion de calidad por idioma.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias de cuantizacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Version MXFP4: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
