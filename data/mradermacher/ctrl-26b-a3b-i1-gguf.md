# mradermacher/CTRL-26B-A3B-i1-GGUF

## Resumen

CTRL-26B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura "looped" (por capas recurrentes) desarrollado por expedient-ai. Con 26.070.385.152 parámetros totales (aproximadamente 26 mil millones) y 3 mil millones de parámetros activos por token, está disenado para ofrecer un equilibrio entre capacidad y eficiencia computacional. El modelo soporta contexto largo y capacidades de vision, segun las etiquetas de la model card.

Esta ficha corresponde a la cuantizacion GGUF realizada por mradermacher, que publica versiones con cuantizacion de tipo imatrix (i1) en un amplio rango de precisiones, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB). El objetivo de esta publicacion es facilitar el despliegue local del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF.

La relevancia actual del modelo radica en su naturaleza MoE con solo 3 mil millones de parametros activos, lo que permite una inferencia relativamente rapida incluso en GPUs de gama consumer, manteniendo una capacidad de parametros totales considerable. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), "looped" (por capas recurrentes), transformer con soporte de vision |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | 3B (segun el nombre A3B) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con un diseno "looped", que segun las etiquetas de la model card implica capas recurrentes o compartidas entre bloques. Con 26B parametros totales y 3B activos por token, el modelo activa solo una fraccion de sus pesos en cada paso de inferencia, lo que reduce el coste computacional manteniendo una capacidad de representacion elevada. La model card tambien indica soporte de vision, lo que sugiere la presencia de un codificador visual y proyeccion multimodal, aunque no se detallan los componentes especificos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del autor original (expedient-ai/CTRL-26B-A3B) no esta incluida en la informacion proporcionada mas alla de las etiquetas. La etiqueta "nvfp4" sugiere que el modelo base puede haberse entrenado o publicado en formato NVFP4 (formato de cuantizacion de NVIDIA), aunque no se confirma.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think, segun la model card).
- Soporte de vision (el modelo es multimodal; los archivos mmproj estan en el repositorio estatico).
- Contexto largo (etiqueta "long-context", sin cifra concreta disponible).
- Arquitectura MoE con 3B parametros activos, lo que favorece la eficiencia en inferencia.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Capacidades de agente y multi-step reasoning: no confirmado explicitamente.
- Capacidades multilingues: solo ingles confirmado.

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a sus cuantizaciones GGUF desde 8,7 GB, el modelo puede ejecutarse en GPUs de consumo con 12-24 GB de VRAM, permitiendo inferencia privada sin conexion.
- Prototipado rapido de aplicaciones conversacionales: con 3B parametros activos, la latencia por token es baja, lo que facilita iteraciones rapidas en el desarrollo de chatbots y asistentes.
- Procesamiento de documentos largos: la etiqueta "long-context" sugiere capacidad para manejar entradas extensas, util para resumen y analisis de documentos.
- Analisis de imagenes en local: al ser un modelo con vision, puede emplearse para descripcion de imagenes o extraccion de informacion visual en entornos sin acceso a APIs en la nube.
- Educacion e investigacion: la licencia Apache 2.0 permite usar el modelo en proyectos academicos y docentes sin restricciones comerciales.
- Evaluacion de arquitecturas MoE: util para investigadores que quieran estudiar el comportamiento de un MoE con 26B totales y 3B activos en tareas de razonamiento y generacion.
- Integracion en pipelines de CI/CD para generacion de codigo: no confirmado (no hay evidencia de capacidades de codigo en la informacion disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - i1-IQ1_S: 8,7 GB
  - i1-IQ2_M: 10,8 GB
  - i1-IQ3_S: 12,7 GB
  - i1-IQ4_XS: 14,5 GB
  - i1-Q4_K_M: 17,6 GB (recomendada por el autor)
  - i1-Q5_K_M: 20,0 GB
  - i1-Q6_K: 23,6 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4-Q6; GPUs con 12-16 GB para cuantizaciones IQ2-IQ3; A100/H100 para despliegue en servidor con precision alta.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizaciones IQ2/IQ3; en RTX 4090 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: vLLM, TGI, transformers.
- Latencia y throughput estimados: no disponibles. Con 3B parametros activos se espera un throughput superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-26B-A3B (este) | 26B | 3B | long-context (sin cifra) | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-32B | 32B | denso | 128K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32K | MIT | safetensors, GGUF |

La comparativa se basa en caracteristicas estructurales conocidas de modelos publicos; no se dispone de datos de rendimiento comparativo para CTRL-26B-A3B.

## Limitaciones y advertencias

- Solo se confirma soporte de ingles; el rendimiento en castellano no esta verificado.
- No hay datos publicados de benchmarks, por lo que el rendimiento real en tareas estandar es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos, sin evaluacion publica disponible.
- La longitud de contexto concreta no se especifica; la etiqueta "long-context" no aporta una cifra verificable.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el autor las marca como "for the desperate" o "very low quality".
- El modelo base esta en formato NVFP4 (segun etiqueta); la conversion a GGUF puede introducir perdidas adicionales de precision.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base original (expedient-ai/CTRL-26B-A3B) antes de uso comercial.
- El repositorio ocupa 311,6 GB; la descarga de todas las cuantizaciones requiere espacio considerable.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/CTRL-26B-A3B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/CTRL-26B-A3B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Pagina de descargas del autor: https://hf.tst.eu/model#CTRL-26B-A3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
