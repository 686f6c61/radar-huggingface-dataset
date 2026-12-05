# baa-ai/Gemma-4-26B-A4B-it-RAM-14GB-MLX

## Resumen

Gemma-4-26B-A4B-it-RAM-14GB-MLX es una cuantizacion de precision mixta del modelo google/gemma-4-26B-A4B-it, publicada por baa-ai (Black Sheep AI) bajo su metodo propietario "RAM". El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con aproximadamente 25.800 millones de parametros totales, del que solo una fraccion se activa por token (de ahi la denominacion A4B, con unos 4.000 millones de parametros activos). Esta version comprime los pesos BF16 originales (51,6 GB) hasta unos 13,1 GB manteniendo el 96,9 % del rendimiento MMLU del modelo sin cuantizar.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de gama alta en hardware Apple Silicon con memoria unificada modesta, mediante la libreria MLX de Apple. Frente a una cuantizacion uniforme de 4 bits, esta variante de precision mixta mejora ligeramente el MMLU (+0,39 puntos porcentuales) con un tamano practicamente identico, lo que la convierte en una opcion interesante para despliegues locales en Mac.

El autor comercializa esta tecnica dentro de una arquitectura denominada Bounded AI Architecture (BAA), orientada a despliegues privados en infraestructura controlada por el cliente. La licencia es la Gemma License de Google, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | A4B (aproximadamente 4.000 millones, segun la denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta de 4 bits (metodo propietario RAM de baa.ai); variantes RAM de 14, 18, 20 y 22 GB |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License de Google) |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts, identificado por la nomenclatura A4B como un modelo con unos 4.000 millones de parametros activos por token sobre un total de 25.800 millones. Esta ficha no documenta el detalle del entrenamiento original (numero de tokens, composicion del dataset ni fases de RLHF o DPO), ya que esa informacion corresponde a la model card oficial de google/gemma-4-26B-A4B-it y no se incluye en la informacion disponible.

La contribucion tecnica de esta publicacion es la cuantizacion de precision mixta: en lugar de aplicar 4 bits de forma uniforme a todas las capas, el metodo RAM de baa.ai asigna precisiones distintas segun la sensibilidad de cada modulo, preservando mas informacion en las capas criticas. Los resultados reportados por el autor muestran que la variante de 14 GB alcanza un 96,9 % del MMLU del modelo BF16, frente al 96,4 % de una cuantizacion uniforme de 4 bits, con un tamano de archivo practicamente identico. La variante de 20 GB llega al 99,9 % del rendimiento BF16.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Gemma 4.
- Capacidades de codigo y matematicas propias del modelo base (no cuantificadas de forma independiente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no se detallan en la model card.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.
- Inferencia optimizada para Apple Silicon mediante MLX, con carga directa desde el hub.

## Casos de uso

- Despliegue local en Mac con memoria unificada de 16 GB: el modelo ocupa unos 13,1 GB, por lo que puede cargarse en equipos Apple Silicon de gama media y ejecutarse con MLX sin GPU dedicada, algo inviable con el BF16 original de 51,6 GB.
- Prototipado de asistentes privados: al ejecutarse en local, los datos no salen del dispositivo, lo que encaja con escenarios de confidencialidad en los que no se permite enviar informacion a APIs externas.
- Evaluacion de modelos MoE en investigacion: permite estudiar el comportamiento de un MoE de 26B en hardware de consumo y comparar variantes de cuantizacion (14, 18, 20, 22 GB) con el mismo modelo base.
- Generacion de texto y razonamiento en aplicaciones de escritorio: integrable en apps macOS mediante mlx_lm, con generacion por streaming para respuestas interactivas.
- Filtrado y clasificacion de documentos con contexto moderado: util para tareas de extraccion y resumen en pipelines locales, siempre que la longitud de contexto del modelo base sea suficiente (dato no disponible en esta ficha).
- Base para experimentos de cuantizacion: sirve como referencia para comparar el metodo RAM frente a cuantizaciones uniformes de 4 bits en terminos de calidad (MMLU) y tamano.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo | Tamano | MMLU | MMLU % de BF16 |
|---|---|---|---|
| BF16 (original) | 51,6 GB | 80,80 % | 100 % |
| Uniform 4-bit | ~14 GB | 77,88 % | 96,4 % |
| RAM 14GB (esta ficha) | ~14 GB | 78,27 % | 96,9 % |
| RAM 18GB | ~18 GB | 80,02 % | 99,0 % |
| RAM 20GB | ~20 GB | 80,70 % | 99,9 % |
| RAM 22GB | ~22 GB | 80,41 % | 99,5 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (HumanEval, GSM8K, MMLU-Pro, etc.) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 13,1 GB de pesos; con overhead de ejecucion conviene disponer de al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con 16 GB o mas de memoria unificada. No es compatible con CUDA de forma nativa al estar empaquetado para MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB en adelante; en GPUs NVIDIA consumer requeriria conversion a otro formato (por ejemplo GGUF), no incluida en este repositorio.
- Opciones de despliegue: mlx_lm (libreria oficial de MLX); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas por este repositorio en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it BF16 | 25,8B (A4B) | no disponible | 80,80 % | gemma | Hugging Face |
| Gemma-4-26B-A4B-it Uniform 4-bit | 25,8B (A4B) | no disponible | 77,88 % | gemma | Hugging Face |
| Gemma-4-26B-A4B-it RAM 14GB (esta ficha) | 25,8B (A4B) | no disponible | 78,27 % | gemma | Hugging Face |
| Gemma-4-26B-A4B-it RAM 20GB | 25,8B (A4B) | no disponible | 80,70 % | gemma | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible: el MMLU cae del 80,80 % (BF16) al 78,27 % en esta variante de 14 GB.
- El modelo solo esta empaquetado para MLX; no es directamente utilizable en CUDA, ROCm ni en despliegues con vLLM o llama.cpp sin conversion adicional.
- El metodo de cuantizacion es propietario y no se documenta en detalle, lo que dificulta su reproducibilidad y auditoria.
- La licencia Gemma de Google impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos completos antes de un despliegue en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion disponible; se heredan los del modelo base.
- La longitud de contexto no se especifica en esta ficha; conviene consultar la model card oficial de google/gemma-4-26B-A4B-it.
- El numero de descargas (165) y likes (7) es bajo, por lo que la validacion comunitaria de esta cuantizacion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Gemma-4-26B-A4B-it-RAM-14GB-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sitio del autor (baa.ai): https://baa.ai
- Metodo RAM: https://baa.ai/compression.html
- Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Watchman (capa GRC): https://baa.ai/watchman.html
- Shepherd (despliegue): https://baa.ai/shepherd.html
