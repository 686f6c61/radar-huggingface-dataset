# hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantizacion en 4 bits para MLX de una variante "abliterated" (sin censura) del modelo instructivo `google/gemma-4-E4B-it`, publicada por el usuario hletrd. Esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX y su extension `mlx-vlm`, y conserva la modalidad "any-to-any" del modelo base, es decir, entrada y salida multimodal.

El modelo hereda la arquitectura de la familia Gemma 4 (transformer con capacidad multimodal) del modelo base de Google. La modificacion "abliterated" elimina o atenua los mecanismos de rechazo aprendidos durante el ajuste de instrucciones, lo que reduce las negativas a responder peticiones sensibles. Es relevante para desarrolladores que necesitan un modelo local en Mac con multimodalidad y menos restricciones de contenido, aunque con las advertencias de seguridad que implica.

La ficha se centra en lo que se puede verificar en la informacion disponible: la cuantizacion 4 bits en formato MLX, el tamaño del repositorio (6,3 GB), la licencia Apache 2.0 y los idiomas declarados (ingles y coreano). El recuento de parametros del modelo base no esta verificado y no se infiere a partir del tamaño de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), segun el base_model `google/gemma-4-E4B-it`; detalles del base no disponibles |
| Parametros totales | No disponible (recuento del modelo base sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`, extension `mlx-vlm` |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion y modificacion derivada, no a un entrenamiento desde cero. El modelo base es `google/gemma-4-E4B-it`, de la familia Gemma 4, con pipeline declarado "any-to-any", lo que indica entrada y salida multimodal. No hay informacion disponible sobre la arquitectura interna exacta del base (tipo de atencion, numero de capas, dimensiones), el numero de tokens de entrenamiento ni la composicion del dataset.

La modificacion "abliterated/uncensored" procede del trabajo del autor hletrd, y la cuantizacion a 4 bits se realiza en el formato nativo de MLX con soporte de `mlx-vlm`. No se dispone de datos sobre si hubo RLHF, DPO ni sobre las tecnicas exactas de abliteracion aplicadas. La ficha referencia el paper arXiv:2607.02770 como etiqueta del modelo, pero no se aportan contenidos del mismo en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal "any-to-any": segun el pipeline declarado, el modelo acepta y genera combinaciones de texto e imagen.
- Razonamiento y conversacion instructiva: hereda el ajuste `-it` del modelo base de Google.
- Capacidad multilingue limitada a ingles y coreano, segun los idiomas declarados.
- Respuestas menos restrictivas que el modelo base gracias a la modificacion "abliterated", orientada a reducir rechazos por contenido sensible.
- Soporte de cuantizacion 4-bit para ejecucion local en Apple Silicon con MLX.
- Tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento extendido (thinking): no disponible en la informacion.
- Capacidades de audio o video: no disponibles en la informacion.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta en formato MLX 4-bit y puede cargarse con la libreria `mlx` y `mlx-vlm`, lo que permite ejecutar el modelo sin GPU dedicada en equipos con memoria unificada.
- Desarrollo de aplicaciones multimodal locales: el pipeline "any-to-any" permite prototipar asistentes que combinen texto e imagen en una app de escritorio (por ejemplo, analisis de capturas o descripcion de imagenes) sin depender de APIs externas.
- Investigacion sobre abliteracion y seguridad: util para comparar el comportamiento del modelo base frente a la variante sin censura en tareas de evaluacion de rechazos y sesgos.
- Evaluacion de cuantizacion: permite medir la degradacion de calidad de un modelo Gemma 4 instructivo al cuantizarlo a 4 bits en MLX frente al modelo en precision completa.
- Generacion creativa sin filtros: para escritura de ficcion o contenido editorial que requiera menos restricciones de rechazo, siempre en un entorno controlado y con revision humana.
- Traduccion y procesamiento bilingue ingles-coreano: los dos idiomas declarados permiten tareas de traduccion y resumen en esos pares de idiomas.
- Integracion en demos y apps de escritorio: al requisito de aceptar las condiciones de Hugging Face (gated), se puede desplegar en un flujo local de prototipado con soporte `mlx-vlm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 6,3 GB, por lo que la inferencia 4-bit requiere aproximadamente 6-7 GB de memoria unificada como minimo practico, mas margen para contexto y buffers. Cifra estimada a partir del tamano del repo; el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible (el modelo esta orientado a Apple Silicon con MLX; no se publican pruebas en GPUs NVIDIA).
- Cabe en consumer GPU? No hay datos; esta pensado para Mac con Apple Silicon. Los requisitos de memoria permitirian ejecutarlo en Macs con al menos 16 GB de memoria unificada, segun el tamaño del repo.
- Opciones de despliegue: libreria `mlx` y `mlx-vlm` (extension multimodal). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit | No disponible | No disponible | 4-bit MLX | Apache 2.0 | Gated en HF, 294 descargas |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Original | Licencia Gemma (segun base) | HF |
| Otras variantes "abliterated" de Gemma | No disponible | No disponible | Diversas | Diversas | No disponible |

La comparativa detallada con modelos alternativos de la misma categoria (mismo tamano o misma tarea) no esta disponible con los datos proporcionados.

## Limitaciones y advertencias

- El modelo esta "abliterated/uncensored": reduce los rechazos de contenido, lo que aumenta el riesgo de generar contenido inapropiado o danoso. Requiere filtros y revision humana en produccion.
- Riesgo de alucinacion: como cualquier modelo de la familia, puede generar respuestas incorrectas, y la modificacion sin censura no garantiza mayor factualidad.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior al de ingles.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo en precision completa; no hay medidas publicadas de esa degradacion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Licencia Apache 2.0 declarada para este repo, pero al derivar de `google/gemma-4-E4B-it` deben revisarse las condiciones del modelo base antes de uso comercial.
- No hay datos de contexto maximo, tool calling ni rendimiento en GPU, por lo que no se recomienda para cargas de produccion de alta concurrencia sin evaluacion previa.
- El recuento de parametros no esta verificado; no se deben planificar despliegues asumiendo un tamaño de modelo concreto.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper referenciado (etiqueta arxiv): arXiv:2607.02770
- Otros enlaces (blog, demo, repositorio): no disponibles en la informacion proporcionada.
