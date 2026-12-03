# dealign/Hy4-UNCENSORED-JANGHT2.4

## Resumen

Hy4-UNCENSORED-JANGHT2.4 es una distribucion cuantizada y afinada del modelo Hy4 (familia Hunyuan de Tencent), publicada por el usuario dealign en Hugging Face. Se trata de un transformer de tipo mezcla de expertos (MoE) con 70.560.587.677 parametros totales, empaquetado en formato MLX con safetensors y orientado a ejecucion en Apple Silicon. La ficha tecnica del autor lo etiqueta como modelo de texto sin censura ("uncensored"), con soporte de razonamiento, tool calling y decodificacion especulativa, y con capacidades multilingues en ingles, chino, espanol, frances, japones, coreano y ruso.

El modelo deriva de lyber-ai/Hy4-UNCENSORED-MXFP4, una variante cuantizada en MXFP4 de la familia Hy4, y anade el pipeline JANGHT2.4, presumiblemente un esquema de cuantizacion y empaquetado propio del autor orientado a MLX. Su relevancia actual radica en que permite ejecutar un MoE de ~70B en hardware Apple Silicon mediante cuantizacion agresiva y decodificacion especulativa, algo poco habitual en modelos de este tamano.

La licencia es la dealignai-community-model-license-v0.3, una licencia propia del autor, no estandar, y el acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar. El repositorio ocupa 269,1 GB y registra un volumen de descargas muy bajo (4) en el momento de la consulta, lo que sugiere una publicacion reciente y poco adoptada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Hunyuan/Hy4), empaquetado MLX |
| Parametros totales | 70.560.587.677 (~70,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (modelo base); JANGHT2.4 (variante del autor); safetensors MLX |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | dealignai-community-model-license-v0.3 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repositorio | 269,1 GB |
| Acceso | restringido (gated) |
| Modelo base | lyber-ai/Hy4-UNCENSORED-MXFP4 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de mezcla de expertos (MoE) perteneciente a la familia Hy4 de Tencent Hunyuan, con 70,6 mil millones de parametros totales. El modelo base inmediato es lyber-ai/Hy4-UNCENSORED-MXFP4, una version cuantizada en MXFP4 (formato de coma flotante de 4 bits con escala de bloque) de una variante "uncensored" de Hy4. Sobre esa base, el autor aplica el pipeline JANGHT2.4, que segun las etiquetas incluye decodificacion especulativa y esta optimizado para MLX en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO o similar en el modelo original. Tampoco se detalla la innovacion concreta del pipeline JANGHT2.4 mas alla de las etiquetas (speculative-decoding, vmlx, apple-silicon). El hecho de que sea una variante "uncensored" implica que el autor ha eliminado o reducido los filtros de rechazo del modelo base, pero no se documenta el metodo exacto de ese proceso.

## Capacidades

- Generacion de texto conversacional en siete idiomas (ingles, chino, espanol, frances, japones, coreano y ruso).
- Razonamiento multi-paso, segun la etiqueta "reasoning" del autor.
- Tool calling / function calling, segun la etiqueta "tool-calling".
- Soporte de decodificacion especulativa para acelerar la inferencia en MLX.
- Ejecucion optimizada en Apple Silicon mediante la libreria MLX.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Capacidad MoE con ~70,6B parametros totales (parametros activos no documentados).
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en Apple Silicon mediante MLX, lo que permite desplegar un chatbot de ~70B sin GPU dedicada, aprovechando la cuantizacion MXFP4/JANGHT2.4 para reducir requisitos de memoria.
- Generacion de codigo y automatizacion de tareas: el soporte de tool calling permite integrarlo en flujos de agentes que invocan APIs o ejecutan funciones, con la ventaja de correr en local.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos con filtros reducidos, comparar tasas de rechazo o analizar sesgos residuales tras el proceso de "uncensoring".
- Procesamiento multilingue en siete idiomas: adecuado para tareas de traduccion, resumen o atencion al cliente en entornos donde se combinen ingles, chino, espanol, frances, japones, coreano y ruso.
- Prototipado rapido en entornos Apple: gracias a MLX y a la decodificacion especulativa, sirve para experimentar con un MoE grande en un portatil o Mac Studio sin infraestructura de servidor.
- Razonamiento multi-paso en local: para tareas de analisis o planificacion que requieran cadenas de inferencia, manteniendo los datos en el dispositivo.
- Evaluacion comparativa de cuantizaciones: como referencia para medir el impacto de MXFP4 y JANGHT2.4 frente a pesos completos en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 70,6B parametros en cuantizacion de 4 bits, el peso ronda los 35-40 GB, pero el repositorio ocupa 269,1 GB, lo que sugiere que incluye multiples variantes o pesos sin comprimir; conviene revisar los archivos antes de descargar.
- Hardware objetivo: Apple Silicon (etiqueta apple-silicon, libreria mlx). Se recomienda memoria unificada de al menos 64 GB para la variante cuantizada y 128 GB o mas para pesos de mayor precision.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo del empaquetado MLX; para CUDA habria que recurrir al modelo base o a una conversion a GGUF/vLLM, no disponible en esta publicacion.
- Cabe en consumer GPU: no documentado para CUDA; en Apple Silicon, si la variante cuantizada es la de ~35-40 GB, cabria en Mac con 64 GB unificados o superiores.
- Opciones de despliegue: MLX (libreria declarada); llama.cpp, Ollama, vLLM o TGI no estan soportados de forma nativa por este empaquetado.
- Latencia y throughput: no disponibles; la decodificacion especulativa deberia mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-UNCENSORED-JANGHT2.4 | ~70,6B (MoE) | no disponible | dealignai-community-v0.3 | safetensors MLX | Gated, optimizado Apple Silicon |
| Hy4-UNCENSORED-MXFP4 (base) | no disponible | no disponible | no disponible | MXFP4 | Modelo base del que deriva |
| Hy4 (Tencent Hunyuan) | familia Hy4 | no disponible | no disponible | no disponible | Modelo original de referencia |

No se dispone de datos suficientes para comparar rendimiento, contexto o benchmarks con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face; no es descarga libre.
- Licencia propia no estandar (dealignai-community-model-license-v0.3): revisar cuidadosamente las clausulas antes de cualquier uso comercial, ya que no es una licencia OSI reconocida.
- Modelo "uncensored": la reduccion de filtros implica mayor riesgo de generar contenido danino, ofensivo o ilegal; no apto para produccion sin moderacion externa.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de lenguaje; la cuantizacion a 4 bits puede agravar la perdida de calidad.
- Idiomas: aunque declara siete idiomas, no se especifica el nivel de calidad por idioma; el espanol podria tener un rendimiento inferior al ingles o al chino.
- Longitud de contexto no documentada: limita la planificacion de casos de uso con documentos largos.
- Parametros activos no documentados: impide estimar con precision el coste computacional real del MoE.
- Empaquetado especifico para MLX/Apple Silicon: no portable directamente a CUDA sin conversion.
- Adopcion muy baja (4 descargas, 1 like): poca validacion comunitaria y riesgo de errores no detectados.
- Repositorio de 269,1 GB: requiere espacio en disco considerable y descarga larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4
- Modelo base: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-MXFP4
- Perfil del autor: https://huggingface.co/dealign
