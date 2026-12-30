# jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF

## Resumen

JuskoDynamic es una publicacion de cuantizaciones GGUF dinamicas por tensor del modelo NVIDIA Nemotron-Labs Dory2.0-4B, generadas por el usuario jackjusko a partir de los pesos BF16 originales de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`). El modelo base es un language model de 4.116.202.816 parametros con arquitectura Dory2.0 de tipo looped hybrid gated delta product (GDP), orientado a generacion de texto conversacional en ingles.

La relevancia de esta publicacion no esta en el modelo base, sino en el metodo de cuantizacion: en lugar de aplicar presets uniformes de llama.cpp, cada archivo emplea una asignacion de precision distinta por tensor, seleccionada mediante busqueda sobre la frontera calidad-tamano medida con KL de next-token sobre conjuntos held-out. Se publican cinco variantes (desde 1,711 GB hasta 4,363 GB) calibradas con una importance matrix orientada a cargas de trabajo agenticas en ingles (matematicas, codigo y tool-use).

El repo tambien incluye los cinco conjuntos de evaluacion empleados en `eval/` para reproducir las mediciones, lo que permite auditar el proceso de cuantizacion. Es un artefacto practico para desplegar el modelo en entornos con recursos limitados mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2.0 looped hybrid gated delta product (GDP) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (mezclas dinamicas por tensor; etiquetas aproximadas segun BPW) |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Dory2.0 de tipo looped hybrid gated delta product (GDP), una familia hibrida con mecanismos recurrentes aplicados en bucle sobre capas especificas. Esta publicacion fija el parametro `dory2.num_loops=2` tanto para la calibracion de cuantizacion como para la evaluacion. Los metadatos del Hub indican un total de 4.116.202.816 parametros y una relacion directa de cuantizacion respecto al checkpoint BF16 de NVIDIA.

Los datos de entrenamiento del modelo base no se detallan en la model card de esta cuantizacion; unicamente se referencian los datasets `nvidia/nemotron-post-training-v3` y `nvidia/nemotron-pre-training-datasets` como fuentes declaradas en los metadatos. No hay informacion disponible sobre numero de tokens, composicion exacta del dataset, ni sobre el uso de RLHF o DPO.

La innovacion destacable del repo es el pipeline de cuantizacion: es privado y no uniforme, y combina estadisticas de tensores y activaciones, datos de respuesta de cuantizadores por tensor, retroalimentacion medida con KL full-model en held-out y busqueda de tipo por tensor entre los formatos GGUF compatibles con cada forma. La importance matrix se construyo con `combined_en_micro` (mezcla de tool, math, code y texto en ingles) para maximizar el comportamiento en cargas agenticas en ingles.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas matematicos (la calibracion incluye prompts de math).
- Generacion de codigo (la calibracion incluye prompts de code).
- Soporte de tool-use / function calling inferido del perfil de calibracion, aunque la model card no documenta explicitamente el soporte de tool calling.
- Escenarios agenticos de varios pasos en ingles, segun el foco de la importancia matrix.
- Multilingue: limitado a ingles segun el campo `language` del repo.
- Sin capacidades documentadas de vision, audio, thinking mode ni decodificacion especulativa.

## Casos de uso

- Asistente conversacional en ingles autoalojado: el modelo puede desplegarse con llama.cpp en hardware modesto gracias a los GGUF de 1,711 GB (Q2_K) a 2,682 GB (Q4_K_M), adecuado para chat de soporte en ingles.
- Agentes con tool calling en pipelines locales: la importance matrix se adecua a tool-use en ingles, lo que favorece la generacion de llamadas estructuradas a funciones en frameworks de agentes.
- Generacion de codigo asistida en entornos sin GPU dedicada: la calibracion con prompts de codigo y math busca preservar la calidad en esas tareas por debajo de los 4 GB.
- Analisis y resolucion de problemas matematicos en batch: el perfil de calibracion con math permite usar el modelo para tareas de razonamiento cuantitativo en ingles con latencia reducida sobre consumer GPU.
- Prototipado de aplicaciones RAG o chat de documentos en ingles: la cuantizacion Q4_K_M (2,682 GB) encaja en GPUs consumer y permite iteracion rapida con llama.cpp.
- Servicios de inferencia edge o en portatiles: la variante Q2_K (1,711 GB) hace viable el despliegue en portatiles con 8 GB de RAM o GPUs de gama baja, con la degradacion de calidad esperada.
- Evaluacion comparativa de cuantizaciones: el repo incluye `eval/slices/*.txt` y `eval/manifest.json` para reproducir las mediciones KL y comparar recetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente comparativas de KL divergence (KLD) entre las cinco variantes de JuskoDynamic y cuantizaciones publicas de terceros (Xylolabs, netprojects, niruai), pero advierte explicitamente que se usan corpus y arneses distintos, por lo que no son comparables en el mismo harness. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: ~1,711 GB para Q2_K, ~2,144 GB para Q3_K_M, ~2,682 GB para Q4_K_M, ~3,223 GB para Q6_K, ~4,363 GB para Q8_0, mas overhead de contexto KV y eldestado del modelo.
- GPU recomendadas: no se especifican en la informacion; por tamano, caben en GPUs consumer tipo RTX 3060 12 GB, RTX 4070, RTX 4090 y superiores.
- Cabe en consumer GPU: si, todas las variantes hasta Q8_0 caben en GPUs de 8 GB o mas, con contexto moderado.
- Opciones de despliegue: llama.cpp (libreria declarada), y por compatibilidad GGUF, servidores compatibles con llama.cpp como Ollama o LM Studio; no se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card referencia cuantizaciones publicas del mismo modelo base (Xylolabs, netprojects, niruai) pero no proporciona tabla comparativa en el resumen; no se documentan modelos comparables de otras familias.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de multilingue.
- No se han publicado resultados de benchmarks estandar, por lo que la calidad absoluta del modelo base y de las cuantizaciones no es verificable.
- Las etiquetas Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0 son aproximaciones segun BPW, no presets uniformes; el comportamiento real por tensor puede diferir del estandar.
- El pipeline de cuantizacion es privado y la documentacion no permite reproducirlo, solo el proceso de evaluacion (los slices estan en `eval/`).
- La calibracion se hizo con un numero fijo de loops (`dory2.num_loops=2`); usos con otro numero de loops pueden ver degradaciones distintas.
- Riesgo de alucinacion no cuantificado; no hay datos de tasas de error ni de alineacion.
- Licencia OpenMDW 1.1: es necesario revisar los terminos antes de uso comercial; se hereda del modelo base de NVIDIA.
- Tamaño total del repo 14,1 GB; el repo contiene ademas recetas y evaluaciones, no solo pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Benchmarks de Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/main/BENCHMARKS.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Evaluacion del repo: https://huggingface.co/jackjusko/NVIDIA-Nemotron-Labs-Dory2.0-4B-JuskoDynamic-GGUF/tree/main/eval
