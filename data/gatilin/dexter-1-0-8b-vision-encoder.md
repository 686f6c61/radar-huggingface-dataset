# gatilin/dexter-1-0.8b-vision-encoder

## Resumen

Dexter-1-0.8B vision encoder es un componente visual extraido de forma no oficial del modelo SteelmanLabs/Dexter-1-0.8B, un modelo orientado a vision-language-action (VLA) para uso de ordenador. El autor de la extraccion es el usuario gatilin, y el artefacto resultante se publica bajo licencia Apache-2.0. No se trata de un modelo completo, sino de un subconjunto de pesos: concretamente los 153 tensores del codificador visual (patch embedding, bloques transformer y merger) del submodulo `model.vlm_with_expert.vlm.model.visual`.

El interes de esta publicacion es acotado pero relevante para quien quiera reutilizar o auditar el front-end visual de un modelo VLA sin arrastrar el backbone de lenguaje ni las cabezas de accion. El componente pesa aproximadamente 100,6 millones de parametros (0,4 GB en el repositorio) y se corresponde con la arquitectura `Qwen3_5VisionModel` de Transformers, segun la validacion del autor. La configuracion visual declarada proviene de Hcompany/Holo-3.1-0.8B, modelo padre identificado en la model card de Dexter.

Es importante subrayar que este repositorio no ejecuta acciones por si mismo: carece de backbone de lenguaje, de cabezas de pointer/action/status y del pipeline completo de computer-use. Su utilidad es como pieza aislada para extraccion de caracteristicas de imagen, experimentacion o ingenieria inversa, no como modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (componente `Qwen3_5VisionModel` de Transformers) |
| Parametros totales | 100.592.896 (pesos completos del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Modelo base | SteelmanLabs/Dexter-1-0.8B (revision 145b45ae6225c1623f0da38c93705b7cb0a6a4c6) |
| Configuracion visual de referencia | Hcompany/Holo-3.1-0.8B (revision 72da4c53b351eb60e10a7022279019633c479292) |
| Numero de tensores | 153 |
| Pipeline declarado | image-feature-extraction |

## Arquitectura y entrenamiento

El componente es un codificador visual de tipo transformer, correspondiente a la clase `Qwen3_5VisionModel`. Incluye patch embedding, bloques transformer y merger, es decir, la ruta completa que convierte una imagen en un conjunto de caracteristicas embebidas listas para ser consumidas por un backbone de lenguaje. Los pesos se conservan en FP32 con los nombres originales del modelo de origen, lo que facilita la trazabilidad respecto al checkpoint de Dexter.

No se ha realizado entrenamiento adicional: es una extraccion de pesos existentes. El autor documento un proceso de validacion consistente en cargar los 153 tensores de forma estricta en Transformers, procesar una imagen de COCO128 redimensionada a 64 × 64 en CPU y FP32, y comprobar que las caracteristicas resultantes son finitas. Se trata, por tanto, de un smoke test a resolucion reducida, no de una prueba nativa de politica, video o accion. Adicionalmente, el autor compara los tensores con la referencia actual de Qwen3.5-0.8B (tras expandir BF16 a FP32) y concluye que los valores difieren numericamente, sin establecer cuando ni por que se modificaron ni cual seria su efecto funcional.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings visuales a partir de imagenes de entrada mediante patch embedding, bloques transformer y merger.
- Integracion con Transformers: cargable estrictamente en `Qwen3_5VisionModel`.
- Uso como front-end visual: pensado para acoplarse a un backbone de lenguaje en pipelines VLA, aunque ese backbone no se incluye.
- Vision-language-action (declarado por los tags): el componente forma parte de un modelo orientado a computer-use, pero por si solo no ejecuta acciones.
- Generacion de texto: no soportada (sin backbone de lenguaje).
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o agentes: no soportado de forma autonoma.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Extraccion de embeddings visuales para busqueda o clustering: el componente puede procesar imagenes y devolver caracteristicas que alimenten un indice vectorial, sin necesidad de cargar el modelo VLA completo.
- Auditoria e ingenieria inversa de modelos VLA: al conservar nombres y valores FP32 de los tensores originales, permite comparar el front-end visual de Dexter con otras implementaciones de Qwen3.5 y detectar divergencias.
- Prototipado de pipelines VLA: util como pieza visual sustituible mientras se desarrolla el resto del sistema (backbone de lenguaje y cabezas de accion), facilitando pruebas de integracion aisladas.
- Investigacion en representaciones visuales: permite estudiar que informacion codifica el merger y los bloques transformer de un modelo entrenado para computer-use, comparandolo con codificadores visuales genericos.
- Fine-tuning selectivo del front-end visual: al ser un componente acotado de 100 M de parametros, es viable ajustarlo en hardware modesto para dominios visuales especificos (interfaces de usuario, capturas de pantalla) antes de reintegrarlo.
- Docencia y experimentacion: sirve para ilustrar como se estructura un codificador visual dentro de un modelo multimodal moderno, con un coste computacional reducido y un formato de pesos estandar.
- Validacion de licencias y procedencia: util para equipos que necesiten verificar la trazabilidad de pesos derivados de un modelo Apache-2.0 antes de integrarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo (smoke test) con una imagen de COCO128 a 64 × 64 en CPU FP32, con caracteristicas finitas como unico criterio de validacion, y una comparacion numerica de tensores frente a Qwen3.5-0.8B sin metricas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente tiene unos 100,6 M de parametros en FP32, lo que supone aproximadamente 0,4 GB de pesos; en FP16 o BF16 rondaria los 0,2 GB, mas activaciones y memoria del framework.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100 para el componente aislado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien es viable en CPU para pruebas.
- Opciones de despliegue: Transformers (via `Qwen3_5VisionModel`), con el script `component.load_visual` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que es un componente visual y no un modelo generativo completo.
- Latencia y throughput: no disponibles; el autor solo reporta ejecucion en CPU FP32 sobre una imagen de 64 × 64 sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gatilin/dexter-1-0.8b-vision-encoder | 100,6 M (solo vision) | no aplica | Apache-2.0 | Hugging Face | Componente extraido, sin backbone ni cabezas |
| SteelmanLabs/Dexter-1-0.8B | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo VLA completo del que se extrae |
| Hcompany/Holo-3.1-0.8B | no disponible | no disponible | no disponible en la informacion | Hugging Face | Modelo padre de la configuracion visual |
| Qwen3.5-0.8B (referencia) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Referencia usada para comparar tensores |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no incluye backbone de lenguaje, cabezas de pointer/action/status ni pipeline de computer-use; no puede ejecutar acciones.
- Extraccion no oficial: el autor declara explicitamente que el export no esta respaldado por Steelman Labs.
- Validacion limitada: el unico test realizado es un smoke test a 64 × 64 en CPU FP32; no se ha probado a resolucion nativa, con video ni en tareas de accion.
- Divergencia numerica frente a Qwen3.5-0.8B: los tensores difieren de la referencia actual, sin que se haya determinado el efecto funcional de esa diferencia.
- Procedencia parcialmente verificada: solo se comprobaron metadatos y rangos seleccionados del espejo en ModelScope; el shard completo no se descargo ni se hasheo de forma independiente.
- Riesgo de alucinacion: no aplica directamente al componente visual, pero cualquier sistema que lo integre heredara los sesgos y errores del backbone de lenguaje que se le acople.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los avisos de terceros del modelo de origen y verificar la licencia de SteelmanLabs/Dexter-1-0.8B, no confirmada en la informacion disponible.
- Idiomas: no aplica al ser un componente visual; no hay informacion sobre el idioma del backbone asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/dexter-1-0.8b-vision-encoder
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo de la configuracion visual: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Referencia Qwen3.5-0.8B: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
