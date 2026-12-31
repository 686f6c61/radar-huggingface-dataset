# abdu11ahmahm00d/bangla-mcq-qlora-qwen2.5-vl-3b

## Resumen

`abdu11ahmahm00d/bangla-mcq-qlora-qwen2.5-vl-3b` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo vision-language `Qwen/Qwen2.5-VL-3B-Instruct`, publicado por el usuario `abdu11ahmahm00d`. Su proposito concreto es responder preguntas de opcion multiple (cuatro opciones, A-D) en bengali que acompanan a una figura de examen: diagramas, graficos, formulas, tablas, esquemas de circuitos y fotografias. Recibe un recorte de la figura, el enunciado en bengali y las cuatro opciones, y devuelve una unica letra entre llaves, por ejemplo `{A}`.

El adaptador forma parte de un piloto de benchmark de razonamiento multimodal en bengali que reproduce el diseno VMMU con cuatro formatos de entrada (A/B/C/D) sobre un conjunto fijo de 200 elementos. El autor solo distribuye el adaptador (114,3 MB en `adapter_model.safetensors`); los pesos del modelo base no se realojan en el repositorio. Se entrena con 1.216 muestras de entrenamiento y 135 de validacion, y alcanza un 73,5 % de precision sobre 200 elementos reservados.

Su relevancia radica en dos puntos: cuantifica el coste minimo (una unica GPU T4 de Kaggle, 5,18 GB de VRAM pico, 4.680 s de entrenamiento) para especializar un VLM de 3B en opcion multiple sobre figuras en un idioma de recursos medios como el bengali, y a la vez reporta honestamente que el adaptador no supera a un modelo generalista mas grande (Qwen3.5-4B vision-language, 73,5 %), lo que convierte el resultado en una referencia negativa util para la literatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA sobre Qwen2.5-VL-3B-Instruct (transformer vision-language; torre de vision congelada) |
| Parametros totales | 2.063.958.016 en el modelo base; adaptador con 29.933.568 parametros entrenables (1,45 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; heredada del modelo base) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion y computo en fp16; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), formato PEFT/LoRA |
| Rango LoRA | r = 16, alpha = 32, dropout 0,05 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Tamano del repo | 0,1 GB (114,3 MB el adaptador) |
| Entrada | un recorte de figura + pregunta en bengali + cuatro opciones |
| Salida | una letra entre llaves, `{A}`-`{D}` (o su equivalente en escritura bengali) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language de 2.063.958.016 parametros. Segun la model card, la torre de vision permanece congelada durante el ajuste y solo se actualizan las proyecciones lineales de atencion y de la MLP del transformer de lenguaje mediante LoRA de rango 16 y alpha 32. En total se entrenan 29.933.568 parametros, el 1,45 % del total. El ajuste se hizo con QLoRA: cuantizacion 4-bit NF4 con doble cuantizacion y computo en fp16.

Los datos consisten en 1.351 elementos fuera del piloto de evaluacion, divididos en 1.216 de entrenamiento y 135 de validacion; el conjunto de test es un piloto congelado de 200 elementos declarado disjunto. Se solicitaron 3 epocas con paciencia de early stopping de 1, pero el entrenamiento se detuvo tras la segunda: la perdida de entrenamiento bajo de 0,114 a 0,046 con pasos individuales cerca de 0,000 y la validacion empeoro (80,74 % en la primera epoca frente a 78,52 % en la segunda), por lo que se publica el adaptador de la epoca 0. El optimizador fue AdamW con learning rate 1e-4, semilla 20261005. La ejecucion completa requirio 4.680 segundos en una T4 de Kaggle con un pico de 5,18 GB de VRAM. El presupuesto de imagen se fijo en `max_pixels` 448 x 448 y `min_pixels` 28 x 28 x 4.

No se reportan tecnicas de alineamiento adicionales como RLHF o DPO, ni un dataset externo; el adaptador se apoya en los datos del piloto del autor.

## Capacidades

- Clasificacion visual de opcion multiple en bengali: recibe un recorte de figura y devuelve la letra de la opcion correcta.
- Comprension de figuras de examen: diagramas, graficos, formulas, tablas, esquemas de circuitos y fotografias.
- Formato de salida estricto: letra unica entre llaves (`{A}`-`{D}`), con tasa de extraccion del 100 % (200/200 respuestas parseables) en el piloto.
- Inferencia greedy: todos los numeros reportados se obtuvieron con `do_sample=False` y `max_new_tokens=8`.
- Soporte de chat template heredado de Qwen2.5-VL-Instruct, con mensajes que combinan imagen y texto.
- Capacidades generales de tool calling, agentes, vision abierta o razonamiento multi-paso: no disponibles en la informacion proporcionada (el adaptador esta especializado exclusivamente en la tarea de opcion multiple).

## Casos de uso

- Evaluacion automatica de examenes con figuras en bengali: el adaptador procesa un recorte de la figura del examen junto al enunciado y las cuatro opciones, y emite la letra correcta, lo que permite servir como linea base en pipelines de correccion automatica con 448 x 448 px de presupuesto de imagen.
- Benchmarking de razonamiento multimodal en idiomas de recursos medios: el piloto de 200 elementos con cuatro formatos de entrada (A/B/C/D) proporciona una configuracion reproducible para comparar adaptadores frente a modelos generalistas en bengali.
- Clasificacion de material didactico de libros de texto: diagramas, tablas y formulas escaneados pueden etiquetarse automaticamente con la respuesta asociada para indexar bancos de preguntas.
- Extraccion de conocimiento desde examenes anteriores: el adaptador normaliza la salida a una letra, lo que facilita construir bancos estructurados a partir de PDF escaneados con figuras.
- Estudio de eficiencia de ajuste: sirve como caso de referencia para entrenar adaptadores sobre VLM de 3B en una sola T4 con 5,18 GB de VRAM pico, replicable con el script y la receta publicados.
- Analisis de errores y calibracion de clases: la matriz de confusion documentada (sobreprediccion de la clase B) permite usar el adaptador para generar datos de diagnostico en tareas de supervision de calidad de modelos.
- Investigacion sobre el techo de datos en fine-tuning de bajo rango: con 1.216 muestras, la perdida de entrenamiento baja a 0,046 mientras la validacion se degrada, lo que convierte al adaptador en un ejemplo reproducible de sobreajuste y de necesidad de mas anotaciones.

## Benchmarks y rendimiento

Piloto reservado de 200 elementos, disjunto de entrenamiento y validacion. Intervalos al 95 % obtenidos por bootstrap percentil con 10.000 remuestreos.

| Metrica | Valor | IC 95 % |
|---|---|---|
| Accuracy | 73,5 % (147/200) | [67,0; 79,5] |
| Macro F1 | 73,9 % | [67,4; 79,7] |
| Macro recall (accuracy balanceada) | 74,3 % | [68,0; 80,1] |
| Macro precision | 75,9 % | no disponible |
| Weighted F1 | 73,6 % | no disponible |
| Tasa de extraccion de respuesta | 100 % (200/200) | no disponible |
| Suelo de clase mayoritaria | 31,0 % | no disponible |

Resultados por clase de respuesta:

| Clase | n | Precision | Recall | F1 |
|---|---|---|---|---|
| A | 62 | 88,4 % | 61,3 % | 72,4 % |
| B | 51 | 60,6 % | 84,3 % | 70,5 % |
| C | 48 | 74,0 % | 77,1 % | 75,5 % |
| D | 39 | 80,6 % | 74,4 % | 77,3 % |

Matriz de confusion (filas = verdadero, columnas = predicho A/B/C/D): A 38/14/7/3, B 2/43/5/1, C 2/6/37/3, D 1/8/1/29.

Comparacion con la linea base sin ajustar (Qwen3.5-4B vision-language, mismos 200 elementos y mismo recorte de figura):

| Modelo | Accuracy | Macro F1 | Extraccion | Diferencia emparejada |
|---|---|---|---|---|
| Adaptador LoRA | 73,5 % | 73,9 % | 100 % | — |
| Qwen3.5-4B VLM (sin ajuste) | 73,5 % | 73,5 % | 98 % | 0,0 puntos, IC 95 % [-8,0; +8,0] |

Contando cuatro respuestas de la linea base correctas pero escritas en escritura bengali y descartadas por el extractor, la linea base sube a 75,5 % (2,0 puntos por delante). En la condicion de pagina completa, la linea base alcanza 76,5 %. El acuerdo por item entre ambos modelos es del 59,5 % (112 ambos correctos, 35 solo adaptador, 35 solo linea base, 18 ambos incorrectos). El adaptador tiene mayor recall (74,3 % frente a 71,3 %) pero menor precision, y no supera al modelo generalista.

Validacion durante el entrenamiento: 80,74 % en la epoca 0 y 78,52 % en la epoca 1.

## Requisitos de hardware

- Entrenamiento: una unica NVIDIA T4 (Kaggle) con 5,18 GB de VRAM pico y 4.680 s de tiempo de pared para 1.216 elementos con QLoRA de 4 bits.
- Inferencia: el adaptador pesa 114,3 MB y puede fusionarse con el modelo base (`merge_and_unload()`); no se publica una medicion de VRAM de inferencia, pero el modelo base de 3B en bfloat16 ocupa del orden de 6-7 GB de pesos, lo que apunta a una GPU consumer de 8-12 GB como minimo practico (estimacion no confirmada en la informacion disponible).
- GPU recomendadas: no disponibles de forma explicita; el autor solo documenta la T4 para entrenamiento. Para inferencia de un VLM de 3B en precision reducida son razonables tarjetas de 8-16 GB (no verificado por el autor).
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `Qwen2_5_VLForConditionalGeneration`, `AutoProcessor` y `PeftModel`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el piloto (200 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bangla MCQ QLoRA Qwen2.5-VL-3B (este adaptador) | 2,06B base + 29,9M adaptador | no disponible | 73,5 % accuracy, macro F1 73,9 %, extraccion 100 % | Apache-2.0 | Hugging Face (solo adaptador; base Qwen2.5-VL-3B-Instruct publico) |
| Qwen3.5-4B vision-language (sin ajuste) | no disponible | no disponible | 73,5 % accuracy, macro F1 73,5 %, extraccion 98 % (75,5 % corregido por escritura bengali) | no disponible | no disponible |
| Qwen/Qwen2.5-VL-3B-Instruct (base) | 2,06B | no disponible | no disponible en el piloto | Apache-2.0 (segun repositorio del base; no verificado en la informacion disponible) | Hugging Face |

No se dispone de otros adaptadores o modelos comparables de la misma categoria y misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de clase: el modelo sobrepredice la clase B, cuyo recall es 84,3 % y cuya precision cae al 60,6 %; la clase A tiene el comportamiento inverso (precision 88,4 %, recall 61,3 %).
- Sobrecarga de confianza: con solo 1.216 muestras el adaptador memoriza el conjunto de entrenamiento (perdida de entrenamiento 0,114 a 0,046) y la validacion se degrada en la segunda epoca.
- No supera al modelo generalista: la diferencia emparejada frente a Qwen3.5-4B es de 0,0 puntos (IC 95 % [-8,0; +8,0]); el piloto es demasiado pequeno para declarar superioridad.
- Tamano de evaluacion limitado: 200 elementos producen intervalos de confianza amplios (accuracy entre 67,0 % y 79,5 %).
- Especializacion extrema: el adaptador solo emite una letra; no ofrece explicaciones ni respuestas libres, y puede fallar fuera del formato de prompt de entrenamiento.
- Dependencia del recorte de imagen: el entrenamiento y la evaluacion usan `max_pixels` 448 x 448; figuras grandes o con texto muy pequeno pueden quedar degradadas.
- Idioma unico: la model card declara solo bengali (`bn`); el comportamiento en castellano u otros idiomas no esta documentado.
- Formato de salida: aunque la tasa de extraccion es del 100 % en el piloto, las respuestas pueden venir en escritura bengali (por ejemplo `{ঘ}`), por lo que el parseo debe aceptar tanto A-D como ক/খ/গ/ঘ.
- Licencia: Apache-2.0 en el adaptador, pero el uso comercial del modelo fusionado queda sujeto tambien a la licencia del modelo base Qwen2.5-VL-3B-Instruct.
- Repositorio joven: 0 descargas y 1 like en el momento de la consulta, con actualizacion el 2026-12-30; no hay soporte de la comunidad ni integracion documentada con motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdu11ahmahm00d/bangla-mcq-qlora-qwen2.5-vl-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio del autor: no disponible
- Paper, blog o demo: no disponible
