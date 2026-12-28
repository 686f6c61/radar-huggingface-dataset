# akmaier/medgemma-27b-figures250k-lora

## Resumen

`akmaier/medgemma-27b-figures250k-lora` es un adaptador LoRA publicado por el usuario akmaier sobre el modelo base `google/medgemma-27b-it`, un vision-language model de Google orientado al ambito biomedico con 27.000 millones de parametros. El adaptador esta especializado en generacion de descripciones de figuras (figure captioning) de imagenes medicas, segun indican las etiquetas `medical-imaging` y `figure-captioning` del repositorio, y se ha entrenado sobre un conjunto denominado figures250k segun el nombre del modelo.

El artefacto se distribuye en formato PEFT sobre safetensors, ocupa 9,4 GB en el repositorio y se carga como pipeline `image-text-to-text`. No es un modelo autonomo: requiere descargar y cargar el modelo base `google/medgemma-27b-it` y aplicar el adaptador encima, lo que encarece el despliegue en terminos de VRAM respecto a un adaptador pequeno convencional.

Su relevancia radica en que ejemplifica el flujo habitual de especializacion de modelos medicos de gran escala mediante LoRA: reutilizar un VLM de 27B ya preentrenado en datos clinicos y ajustar solo un subconjunto de parametros para una tarea concreta como la descripcion de figuras. El acceso esta restringido (gated) en Hugging Face y la licencia es `health-ai-developer-foundations`, con implicaciones importantes para el uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el VLM google/medgemma-27b-it; la arquitectura interna del modelo base no se detalla en la informacion disponible |
| Parametros totales | 27B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | PEFT + safetensors (tamano del repo: 9,4 GB) |
| Modelo base | google/medgemma-27b-it |
| Tipo de tarea | image-text-to-text (figure captioning de imagenes medicas) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino mediante LoRA sobre `google/medgemma-27b-it`, un modelo multimodal de Google Health disenado para tareas biomedicas que combina comprension de imagenes con generacion de texto. El repositorio utiliza la libreria `peft`, lo que implica que los pesos publicados son pesos diferenciales de bajo rango y no el modelo completo.

El nombre del adaptador (`figures250k`) sugiere un entrenamiento orientado a descripcion de figuras medicas a partir de un corpus de aproximadamente 250.000 elementos, aunque no se detalla en la informacion disponible la composicion del dataset, el numero de tokens, si hubo RLHF o DPO, ni la estrategia exacta de congelado de capas. La etiqueta `image-text-to-text` confirma que la tarea objetivo es generar texto condicionado por una imagen. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion linear.

## Capacidades

- Generacion de texto condicionada por imagen medica (image-text-to-text), orientada especificamente a la descripcion de figuras.
- Descripcion de figuras de imagenes medicas (figure captioning) segun las etiquetas `medical-imaging` y `figure-captioning`.
- Comprension de vision medico-b iomedica heredada del modelo base google/medgemma-27b-it.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales (vision, audio, modo de reflexion): vision confirmada a traves del pipeline image-text-to-text; audio y modo de reflexion no disponibles.

## Casos de uso

- Generacion automatica de pies de figura para articulos y publicaciones medicas: el adaptador permite describir figuras de imagenes medicas de forma consistente, reduciendo el trabajo manual en la redaccion de captions.
- Indexado y recuperacion de imagenes en repositorios clinicos: al generar descripciones textuales normalizadas se pueden construir indices de busqueda sobre corpus de imagenes medicas.
- Enriquecimiento de datasets de investigacion: traducir imagenes medicas no etiquetadas a descripciones estructuradas para incrementar la cobertura de anotaciones.
- Asistencia a la documentacion de informes clinicos: generar una primera version de la descripcion de una figura para que el profesional la revise antes de la firma.
- Accesibilidad: producir texto alternativo descriptivo para imagenes medicas en visores, historiales o plataformas formativas.
- Control de calidad y revision de publicaciones: comprobar de forma automatizada que la descripcion de una figura es coherente con su contenido visual.
- Educacion medica: generar explicaciones de imagenes de figuras para material docente, siempre sujeto a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 27B parametros y requiere cargar ademas el adaptador LoRA; con cuantizacion en 4 bits se puede razonar en el orden de decenas de GB de VRAM, si bien no se han publicado medidas oficiales en la informacion disponible.
- GPU recomendadas: no disponibles. Por tamano del modelo base, se orienta a GPU de clase datacenter tipo A100/H100, sin datos especificos del repo.
- Cabe en GPU de consumo: no disponible en la informacion (depende de cuantizacion y del soporte del modelo base).
- Opciones de despliegue: carga mediante PEFT sobre `google/medgemma-27b-it`; el soporte concreto con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akmaier/medgemma-27b-figures250k-lora | 27B (base) + LoRA | no disponible | figure captioning medico | health-ai-developer-foundations | gated |
| google/medgemma-27b-it | 27B | no disponible | VLM medico generico | health-ai-developer-foundations | disponible en Hugging Face |
| Modelos de captioning medico generalistas | no disponible | no disponible | captioning | no disponible | no disponible |

El modelo base `google/medgemma-27b-it` es la referencia natural: comparte arquitectura y parametros (27B) y la misma licencia, pero no incluye el ajuste especifico para figure captioning. No se dispone de datos suficientes en la informacion para comparar rendimiento con otros adaptadores de mismo ambito.

## Limitaciones y advertencias

- Acceso restringido: el repo es gated y requiere aceptar condiciones en Hugging Face.
- Licencia `health-ai-developer-foundations`: impone condiciones especificas para uso comercial y clinico que deben revisarse antes de produccion.
- No es un modelo autonomo: necesita el modelo base google/medgemma-27b-it, con los requisitos de hardware y de acceso asociados.
- Sesgos y alucinaciones: un VLM de captioning puede generar descripciones plausibles pero incorrectas sobre hallazgos clinicos; requiere validacion humana, especialmente en entornos medicos.
- Rendimiento: al no existir benchmarks publicados en la informacion, no se puede acreditar la calidad del adaptador frente al modelo base.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto.
- Uso en produccion: no hay datos de latencia, VRAM ni cuantizacion recomendada.
- El nombre figures250k sugiere un corpus de aproximadamente 250.000 figuras, pero no se documenta su composicion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akmaier/medgemma-27b-figures250k-lora
- Modelo base: https://huggingface.co/google/medgemma-27b-it
