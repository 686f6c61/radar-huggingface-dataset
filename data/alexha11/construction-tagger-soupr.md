# alexha11/construction-tagger-soupR

## Resumen

Construction-tagger-soupR es un adaptador LoRA para el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por el usuario alexha11, cuyo objetivo es el etiquetado automatico de fotografias de obras de construccion de fibra y servicios publicos con un conjunto cerrado de 29 etiquetas propias de una empresa. El modelo no genera texto libre: actua como un clasificador multimodal que asigna etiquetas a cada imagen segun un prompt de definiciones predefinido.

La innovacion principal del adaptador es su estrategia de entrenamiento tipo "model soup": es la media exacta de tres ejecuciones independientes con las mismas recetas y semillas distintas (42, 1337 y 7). Los tres adaptadores se concatenan a lo largo del eje de rango, de modo que el resultado calcula la media real de las tres variaciones de pesos y evita los terminos cruzados que aparecen al promediar por separado los dos factores de bajo rango. Por ello el rango final es 96 en lugar de 32.

El modelo es relevante como ejemplo de adaptacion vertical eficiente de un VLM de 3B parametros a una tarea industrial muy especifica, con un coste de inferencia identico al de un unico adaptador tras aplicar `merge_and_unload()`. Su utilidad practica esta acotada al dominio de la construccion de fibra y al esquema de etiquetas de una unica empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-3B-Instruct (transformer vision-lenguaje) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, dtype bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-3B-Instruct, un modelo vision-lenguaje transformer de 3B parametros. La capa LoRA anadida tiene rango 96, resultado de concatenar en el eje de rango tres adaptadores de rango 32 entrenados con las semillas 42, 1337 y 7. Al concatenar los factores de bajo rango en lugar de promediarlos por separado, se obtiene la media exacta de los tres incrementos de pesos sin introducir terminos cruzados entre ejecuciones. Tras `merge_and_unload()`, el adaptador se fusiona con los pesos base, por lo que el coste de inferencia es el de un unico adaptador.

El entrenamiento se realizo con cuatro ajustes fijos que definen el formato de entrada: imagenes de 560 px, el formato de prompt `definitions`, decodificacion greedy (`do_sample=False`) y los limites de zanja corregidos de 0,3 y 0,6 m (en lugar de 0,5 y 1,0 m). Las etiquetas de entrenamiento y test fueron revisadas por una persona, que realizo 445 correcciones sobre las fotografias de entrenamiento y test. El conjunto de evaluacion consta de 283 fotografias no vistas en entrenamiento.

## Capacidades

- Etiquetado de imagenes de obras de construccion de fibra y servicios publicos con un esquema cerrado de 29 etiquetas.
- Clasificacion multimodal: procesa imagen y prompt textual de definiciones para producir las etiquetas.
- Inferencia determinista mediante decodificacion greedy, adecuada para tareas de clasificacion reproducible.
- Fusion de adaptadores tipo model soup: el adaptador resultante se comporta como un unico LoRA tras el merge.
- No se documentan capacidades de generacion libre, razonamiento general, tool calling, agentes, matematicas ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Etiquetado masivo de archivos fotograficos de obra: el modelo procesa lotes de imagenes a 560 px y asigna las 29 etiquetas empresariales, sustituyendo la revision manual de miles de fotografias de campo.
- Control de calidad documental: verificar que las fotografias de una obra cubren las categorias exigidas (tipo de zanja, elementos instalados, senalizacion) comparando las etiquetas predichas con una lista de comprobacion.
- Auditoria de cumplimiento de limites de zanja: con el prompt corregido de 0,3 y 0,6 m, el modelo etiqueta fotografias segun los umbrales normativos de la empresa, reduciendo el error respecto a prompts con limites antiguos.
- Alimentacion de un sistema de busqueda interna: indexar el archivo fotografico por etiquetas para que los tecnicos localicen imagenes de un tipo de instalacion concreto.
- Preetiquetado para anotacion humana: usar las predicciones como borrador que un revisor corrige, aprovechando el micro-F1 de 0,9018 para reducir el esfuerzo de anotacion.
- Monitorizacion de avance de obra: etiquetar fotografias periodicas y agregar las etiquetas por fecha para detectar fases completadas o elementos pendientes.
- Integracion en un pipeline de vision industrial: desplegar el adaptador fusionado con el modelo base en un servicio de inferencia y consumirlo desde una API interna de gestion documental.

## Benchmarks y rendimiento

Micro-F1 sobre 283 fotografias de test no vistas en entrenamiento:

| Modelo | Micro-F1 |
|---|---|
| soupR (este modelo) | 0,9018 |
| Semilla 7 | 0,8833 |
| Semilla 1337 | 0,8819 |
| Semilla 42 | 0,8738 |
| Modelo de produccion anterior | 0,8673 |

El autor indica que cambiar el prompt a los limites antiguos de zanja (0,5 y 1,0 m) reduce la puntuacion en aproximadamente 0,035 de micro-F1. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador fusionado sobre Qwen2.5-VL-3B-Instruct, requiere la memoria del modelo base de 3B parametros, aproximadamente 6-7 GB en bfloat16 para los pesos.
- GPU recomendadas: una GPU con al menos 8-12 GB de VRAM para el modelo base en bfloat16; el ejemplo de la model card usa `device_map="cuda"`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090), siempre que se gestione la memoria del procesador de vision.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` + `merge_and_unload()`), y potencialmente vLLM o TGI tras convertir el modelo fusionado; no se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Demo en vivo alojada en Hugging Face Spaces: https://alexha11-construction-tagger.static.hf.space

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| construction-tagger-soupR | LoRA sobre 3B | no disponible | Micro-F1 0,9018 (283 imagenes) | no disponible | Hugging Face (23 descargas) |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en la informacion | No evaluado en esta tarea especifica | no disponible en la informacion | Hugging Face |
| Modelo de produccion anterior de la empresa | no disponible | no disponible | Micro-F1 0,8673 | no disponible | Interno |

No se dispone de datos de otros adaptadores comparables para la misma tarea de etiquetado de obras de construccion.

## Limitaciones y advertencias

- Dominio muy restringido: solo etiqueta fotografias de obras de fibra y servicios publicos con las 29 etiquetas de una empresa concreta; no es un modelo de proposito general.
- Sensibilidad al formato de entrada: cambiar el tamano de imagen (560 px), el formato de prompt `definitions`, la decodificacion greedy o los limites de zanja degrada el rendimiento (hasta 0,035 de micro-F1 con limites antiguos).
- Riesgo de alucinacion en etiquetas: como clasificador generativo, puede asignar etiquetas no presentes en la imagen o omitir las correctas en fotografias atipicas.
- Sesgos conocidos: no documentados; el conjunto de entrenamiento y test proviene de una unica empresa y revision humana limitada (445 correcciones), lo que puede introducir sesgos de dominio y de anotacion.
- Idiomas soportados: no disponibles; el prompt de definiciones esta en un idioma no especificado.
- Licencia: no disponible, por lo que el uso comercial no esta garantizado y debe verificarse antes de produccion.
- El identificador del adaptador en el ejemplo de codigo de la model card (`alexha11/construction-tagger-thesis`) no coincide con el ID del repositorio (`alexha11/construction-tagger-soupR`), lo que puede provocar errores al cargarlo.
- El modelo base Qwen2.5-VL-3B-Instruct impone sus propias limitaciones de contexto e idioma, no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexha11/construction-tagger-soupR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Demo en vivo: https://alexha11-construction-tagger.static.hf.space
- Libreria PEFT: https://github.com/huggingface/peft
