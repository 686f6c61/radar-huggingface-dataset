# inferencerlabs/NemoChonk-Flash-422B-A24B-Preview-MLX

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX es una cuantizacion y repackaging en formato MLX del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario inferencerlabs en Hugging Face. El sufijo 422B-A24B indica un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 422.000 millones de parametros totales y unos 24.000 millones activos por token, orientado a tareas multimodales de imagen-a-texto (pipeline image-text-to-text). La etiqueta mistral5 sugiere que el modelo base pertenece a la familia Mistral.

El repositorio ocupa 258,3 GB y contiene pesos en safetensors cuantizados con una version modificada de MLX, una libreria de inferencia optimizada para Apple Silicon. Segun la model card, el repackaging es "lossless" respecto a los pesos cuantizados existentes y esta disenado para ejecutarse en hardware Apple, concretamente probado en un M3 Ultra con un rendimiento de aproximadamente 15,5 tokens/s para 500 tokens usando unos 231 GiB de memoria, y 16,5 tokens/s con MTP (multi-token prediction) en tareas de codigo.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran escala en equipos Apple Silicon de gama alta mediante MLX, algo que no es posible con los formatos habituales de CUDA. La informacion disponible es escasa: no se publican datos de entrenamiento, benchmarks ni licencia explicita, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura 422B-A24B y la etiqueta mistral5; detalles internos no disponibles |
| Parametros totales | ~422B (segun nomenclatura del nombre del modelo) |
| Parametros activos | ~24B (segun nomenclatura del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion MLX (version modificada de MLX); nivel de bits no especificado |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 258,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Relacion con el modelo base | quantized |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts, inferida de la nomenclatura 422B-A24B (422B parametros totales, 24B activos) y de la etiqueta mistral5 asociada al modelo base. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, numero de expertos, mecanismo de enrutamiento ni tipo de atencion (estandar, lineal o hibrida).

Tampoco se publican datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. La model card menciona que el build repackea pesos ya cuantizados para calidad sin perdida ("lossless quality") usando una version modificada de MLX, y que se ha probado con Inferencer v2.5.10 en un M3 Ultra. Se menciona soporte de MTP (multi-token prediction), una tecnica de decodificacion especulativa que acelera la generacion, activable desde los controles de inferencia del motor. No hay mas innovaciones tecnicas documentadas.

## Capacidades

- Generacion de texto en ingles, segun el campo language: en.
- Procesamiento multimodal de imagen a texto (pipeline image-text-to-text): el modelo acepta imagenes como entrada y genera texto.
- Razonamiento y generacion de codigo: la model card reporta una prueba especifica de "Coding" con MTP a ~16,5 tokens/s.
- Soporte de MTP (multi-token prediction) para acelerar la decodificacion.
- Capacidad de ejecucion en Apple Silicon mediante MLX.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo esta empaquetado en MLX y probado en M3 Ultra con ~231 GiB de memoria, por lo que es adecuado para equipos Mac Studio con memoria unificada muy grande que necesiten ejecutar un MoE de 422B sin GPU CUDA.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de capturas y documentos escaneados.
- Generacion de codigo asistida: la model card incluye una prueba de codigo con MTP a ~16,5 tokens/s, lo que lo hace util para autocompletado y generacion de codigo en entornos locales con privacidad de datos.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran integrar un modelo de gran escala en pipelines de imagen-a-texto pueden usar este repo como referencia de cuantizacion MLX.
- Investigacion sobre cuantizacion y repackaging: el repositorio documenta un proceso de repackaging "lossless" de pesos cuantizados con MLX modificado, util para estudiar tecnicas de compresion de modelos MoE.
- Evaluacion comparativa de motores de inferencia: las cifras de tokens/s con y sin MTP permiten comparar el rendimiento de Inferencer v2.5.10 frente a otras implementaciones MLX.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse localmente en hardware Apple, evita el envio de datos a la nube, aunque la licencia no esta disponible y debe verificarse antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada en la model card es de velocidad de inferencia:

| Escenario | Hardware | Tokens/s | Memoria |
|---|---|---|---|
| 500 tokens (general) | M3 Ultra | ~15,5 | ~231 GiB |
| 500 tokens (codigo, con MTP) | M3 Ultra | ~16,5 | ~237 GiB |

No hay datos de MMLU, HumanEval, GSM8K ni de otras evaluaciones de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: ~231 GiB para 500 tokens en M3 Ultra; ~237 GiB con MTP activado. El repositorio pesa 258,3 GB, por lo que se requiere memoria unificada en torno a esa cifra o superior.
- GPU recomendadas: Apple Silicon de gama alta, concretamente M3 Ultra segun la model card. No se documentan GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no. El requisito de ~231 GiB excede con mucho la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: MLX (libreria nativa) e Inferencer v2.5.10, el motor con el que se ha probado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors MLX no es directamente compatible con ellos.
- Latencia y throughput: ~15,5 tokens/s en generacion general y ~16,5 tokens/s en codigo con MTP en M3 Ultra.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se situa en la categoria de MoE de gran escala (~422B totales, ~24B activos) con capacidad multimodal, pero no se conocen alternativas concretas con las que contrastar parametros, contexto, rendimiento o licencia dentro de la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base (mistralai/NemoChonk-Flash-422B-A24B-Preview) antes de cualquier despliegue en produccion.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: la longitud de contexto no esta especificada, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas que permitan estimar la tasa de alucinacion.
- Requisitos de hardware extremos: ~231 GiB de memoria unificada limita su uso a equipos Apple Silicon de gama muy alta (M3 Ultra con configuracion maxima), lo que excluye la mayoria de entornos.
- La model card incluye un descargo del publicador (inferencerlabs) indicando que no es el creador ni propietario del modelo, que los modelos de terceros pueden no ser precisos y que el usuario es responsable de verificar la informacion.
- El repositorio es un repackaging de pesos cuantizados, no un entrenamiento nuevo; cualquier limitacion del modelo base se hereda.
- No se documentan sesgos conocidos ni restricciones especificas de seguridad.
- La cuantizacion, aunque se describe como "lossless" respecto a los pesos cuantizados existentes, implica una perdida respecto al modelo base en precision completa; el nivel de cuantizacion no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inferencerlabs/NemoChonk-Flash-422B-A24B-Preview-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Videos de demostracion: https://youtube.com/xcreate
- Motor de inferencia Inferencer: https://inferencer.com
- Libreria MLX: https://github.com/ml-explore/mlx
