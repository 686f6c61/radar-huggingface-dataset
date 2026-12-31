# BorobhaiRion/Manim-Qwen3.5-9B-GGUF

## Resumen

Manim-Qwen3.5-9B-GGUF es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-9B, especializado en generar programas de Manim Community Edition v0.22 (la libreria de animacion matematica en Python) a partir de descripciones en ingles. El modelo lo publica el usuario BorobhaiRion como archivos GGUF cuantizados, listos para ejecutarse en llama.cpp y Ollama, y esta pensado para dar un paso mas alla en la generacion automatica de animaciones educativas sin escribir codigo a mano.

El problema que resuelve es acotado pero concreto: producir scripts de Manim que efectivamente rendericen, duren al menos 4 segundos y no tengan solapamientos de texto ni elementos fuera del marco. Segun la model card, el ajuste se realizo entrenando sobre varios datasets de Manim filtrados y renderizados previamente, y cada tarjeta de entrenamiento se renderizo antes de usarse. El autor declara que fue entrenado en tarjetas gratuitas de Kaggle T4.

Es relevante ahora porque permite generar animaciones de matemáticas y algoritmos con un modelo de tamano medio (clase 9B) y, segun la propia evaluacion del autor, supera claramente al Qwen3.5-9B sin entrenar y a alternativas como Qwen2.5-Coder-7B-manim o Manimancer-4B en tareas de renderizado. La cuantizacion GGUF facilita el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, ajuste LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (el nombre indica clase 9B, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4-bit (variante Q4_K_M indicada en los ejemplos), ademas de otras variantes GGUF presentes en el repositorio (no detalladas en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta con LoRA, segun la model card, sobre un conjunto de datasets especificos de Manim Community Edition v0.22: DireDreadlord/super-cleaned-manim-instruct, DireDreadlord/cleaned-manim-instruct, nabin2004/manim-sft-10k, nabin2004/AOS-Manim-SFT, sebastianboehler/autoresearch-manim, Chimanwakis/manim_animation_dataset y nmsofficial/Manim-8600-Prompts. Los datos se filtraron y renderizaron antes del entrenamiento; el autor indica que every training card se renderizo primero. Parte de las reparaciones se generaron con otro modelo (Qwen3.8-27B, Apache 2.0) y algunas tarjetas provienen de la propia ronda 1 del proyecto.

El proceso incorpora una "ronda de reparacion": el modelo aprende a recibir mensajes de error de su propio codigo y corregirlos. Toda la evaluacion se hizo con archivos GGUF de 4 bits en llama.cpp y con el mismo prompt de sistema. El modelo se entreno y se probo sin modo thinking, por lo que la model card recomienda explicitamente desactivar el razonamiento (etiquetas think) en tiempo de inferencia. El repositorio indica tambien que se utiliza imatrix en la cuantizacion.

## Capacidades

- Generacion de programas Python completos para Manim Community Edition v0.22 a partir de una descripcion en ingles, devolviendo un unico bloque de codigo ejecutable.
- Generacion de codigo estructurado: respeta convenciones indicadas en el prompt de sistema (import de `from manim import *`, una unica clase Scene, uso de `manim` community).
- Capacidad de autorreparacion: puede recibir de vuelta el mensaje de error del render y corregir su propio codigo (según la evaluacion "with retries", hasta 3 intentos).
- Capacidad conversacional (tag `conversational`) y uso en formato chat con plantilla Jinja.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas explicitamente al ingles segun la model card.

## Casos de uso

- Generacion de animaciones educativas para matemáticas: dado un texto en ingles que describe, por ejemplo, la derivada de una funcion, el modelo produce un script de Manim que dibuja ejes, la curva y una animación que explica el cambio; el resultado se puede renderizar con Manim y publicar en videos docentes.
- Visualizacion de algoritmos: se le pide una animacion de bubble sort y devuelve un script de Manim con barras que se reordenan; es adecuado porque el entrenamiento cubre animaciones de datos y pasos de algoritmos, aunque la model card advierte que hay que verificar el contenido generado.
- Asistente de codigo para creadores de contenido en Manim: un autor que sabe describir en inglés pero no escribir Manim puede obtener un script base y luego refinarlo, aprovechando que el modelo devuelve un programa completo con estructura `Scene`.
- Automatizacion de pipelines de contenido educativo: integrar el modelo en un flujo que reciba descripciones de un almacen de contenidos, genere el script y lo pase por Manim dentro de un entorno aislado; el modelo devuelve un unico bloque Python que facilita el parseo.
- Generacion de pruebas y plantillas: usar el modelo para producir scripts de referencia de escenas recurrentes (ejes, etiquetas, transiciones entre escenas) que luego se adaptan, sirviendose de que el prompt de sistema fuerza a mantener el contenido dentro del marco y sin solapes de texto.
- Autocorreccion en bucle: si un script falla al renderizar, pasar el mensaje de error de vuelta al modelo para que genere una version corregida; la evaluacion "with retries" muestra mejoras sustanciales en la tasa de renderizado y limpieza.
- Prototipado rapido de animaciones de conceptos fisicos o matematicos para material interactivo, con la cautela de que el output debe revisarse.

## Benchmarks y rendimiento

Los resultados que el autor publica en la model card corresponden a 130 tareas no vistas en entrenamiento: 100 de ManimBench-v1 y 30 de autoresearch-manim. "Renders" significa que el programa renderiza; "Clean" significa que renderiza, dura 4 segundos o mas, algo se mueve y no hay texto solapado ni fuera del marco. Todos los modelos se ejecutan como GGUF de 4 bits en llama.cpp con el mismo prompt de sistema.

| Modelo | Renders, 1er intento | Renders con reintentos | Clean, 1er intento | Clean con reintentos |
|---|---|---|---|---|
| Este modelo (Ours 9B round 2) | 62,3% | 77,7% | 41,5% | 63,8% |
| Ours 4B round 1 | 54,6% | 69,2% | 32,3% | 49,2% |
| Qwen3.5-9B sin entrenar | 34,6% | 59,2% | 22,3% | 43,1% |
| Qwen2.5-Coder-7B-manim | 10,8% | 50,8% | 7,7% | 26,9% |
| Qwen3.5-4B sin entrenar | 19,2% | 30,0% | 9,2% | 21,5% |
| Manimancer-4B | 14,6% | 23,8% | 1,5% | 4,6% |

No se han publicado en la informacion disponible resultados de benchmarks genericos (MMLU, HumanEval, GSM8K, etc.) para este modelo. Los datos anteriores son de evaluacion propia sobre tareas de Manim.

## Requisitos de hardware

- El repositorio ocupa 5,7 GB en total, distribuido entre varias cuantizaciones GGUF; la variante Q4_K_M se cita en los ejemplos como formato de uso.
- No se proporciona una VRAM estimada oficial en la informacion disponible. A partir del tamano de archivo y la clase del modelo (9B, cuantizado en 4 bits), es esperable que una GPU de consumo con al menos 8 GB de VRAM pueda ejecutar la variante Q4_K_M, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles en la informacion.
- Opciones de despliegue: llama.cpp (ejemplo `llama-server -hf ... --jinja --reasoning off`) y Ollama (`ollama run hf.co/...:Q4_K_M --think=false`). Otras herramientas compatibles con GGUF (como vLLM con backend GGUF o TGI en funcion de la cuantizacion) no aparecen documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Especialidad | Contexto | Renders (1 intento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Manim-Qwen3.5-9B-GGUF | clase 9B (no verificado) | Manim v0.22 | no disponible | 62,3% | Apache 2.0 | HF, GGUF |
| Qwen3.5-9B sin entrenar | clase 9B | Generalista | no disponible | 34,6% | Apache 2.0 | HF |
| Qwen2.5-Coder-7B-manim | clase 7B | Manim | no disponible | 10,8% | no disponible | no disponible |
| Manimancer-4B | clase 4B | Manim | no disponible | 14,6% | no disponible | no disponible |
| Ours 4B round 1 | clase 4B | Manim | no disponible | 54,6% | no disponible | no disponible |

La comparativa se basa unicamente en los datos de la model card; el resto de modelos aparece como referencia en esa misma evaluacion propia del autor. No se dispone de comparacion con otros benchmarks genericos.

## Limitaciones y advertencias

- Los programas generados pueden fallar al renderizar o, peor, renderizar correctamente pero ser incorrectos conceptualmente; la model card pone el ejemplo de un bubble sort que dibuja todas las barras superpuestas. Es obligatorio verificar el contenido.
- El codigo generado debe ejecutarse en un entorno aislado (sandbox), ya que se ejecuta Python producido por un modelo.
- La metrica "Clean" la mide un programa automatico y no dice nada sobre la calidad pedagogica ni la claridad de la explicacion.
- El modelo se entreno y probo con el modo de razonamiento desactivado; la model card recomienda desactivar las etiquetas think en inferencia. No hay garantia de buen comportamiento con el razonamiento activado.
- Idioma: la model card declara unicamente ingles. El comportamiento con prompts en castellano no esta documentado.
- La longitud de contexto, el numero exacto de parametros y la cuantizacion completa no estan disponibles en la informacion proporcionada.
- Los datasets usados son en parte colecciones que no listan todas sus fuentes segun la propia model card; parte de las reparaciones se generaron con Qwen3.8-27B y algunas tarjetas son de la ronda 1 del proyecto.
- Licencia Apache 2.0, que permite uso comercial; hay que respetar las condiciones de atribucion si se redistribuye.
- El recuento de parametros del repositorio no esta verificado, por lo que no se deben inferir tamanos de pesos ni VRAM a partir de ese dato.
- No se han publicado resultados de benchmarks genericos, solo evaluacion especifica de Manim.

## Enlaces

- Hugging Face: https://huggingface.co/BorobhaiRion/Manim-Qwen3.5-9B-GGUF
- Manim Community: https://www.manim.community/
- Manim-8600-Prompts (dataset de referencia): https://huggingface.co/datasets/nmsofficial/Manim-8600-Prompts
- Dataset DireDreadlord/super-cleaned-manim-instruct: https://huggingface.co/datasets/DireDreadlord/super-cleaned-manim-instruct
- Dataset DireDreadlord/cleaned-manim-instruct: https://huggingface.co/datasets/DireDreadlord/cleaned-manim-instruct
- Dataset nabin2004/manim-sft-10k: https://huggingface.co/datasets/nabin2004/manim-sft-10k
- Dataset nabin2004/AOS-Manim-SFT: https://huggingface.co/datasets/nabin2004/AOS-Manim-SFT
- Dataset sebastianboehler/autoresearch-manim: https://huggingface.co/datasets/sebastianboehler/autoresearch-manim
- Dataset Chimanwakis/manim_animation_dataset: https://huggingface.co/datasets/Chimanwakis/manim_animation_dataset
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
