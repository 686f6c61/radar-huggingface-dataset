# lamao-ab/paligemma-blind-assist-qlora-merged-v1

## Resumen

PaliGemma-BlindAssist es un ajuste fino mediante QLoRA del modelo vision-lenguaje google/paligemma-3b-mix-224, publicado por el usuario lamao-ab en Hugging Face. El modelo está especializado en tareas de asistencia a personas ciegas y con baja visión: respuesta visual a preguntas (VQA) y descripción de escenas (captioning) sobre imágenes tomadas por esos usuarios. Se entrenó sobre los conjuntos VizWiz, que recogen precisamente fotografías y preguntas reales de esta población, y el resultado se ha fusionado en los pesos base y recuantizado a 4 bits para reducir su huella de memoria.

La relevancia práctica del checkpoint está en su perfil de despliegue: con 2,92 mil millones de parámetros y un footprint estático de 2,14 GB, cabe en hardware de borde con memoria limitada, como una NVIDIA Jetson Orin Nano de 8 GB, donde la variante en bfloat16 (5,45 GB) no entra. El autor documenta el coste de esa conversión: la recuantización baja las puntuaciones respecto al adaptador sin fusionar, de 75,86 a 75,45 en VizWiz-VQA y de 103,53 a 102,24 CIDEr-D en las imágenes de test de VizWiz-Captions.

Se trata, por tanto, de un modelo de nicho, orientado a accesibilidad y a inferencia en dispositivo, no de un modelo de propósito general. La arquitectura subyacente es un transformer multimodal con codificador visual SigLIP y decodificador de lenguaje Gemma, y la licencia es la Gemma, con las restricciones que esta implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje: codificador visual SigLIP + decodificador de lenguaje Gemma (base google/paligemma-3b-mix-224) |
| Parametros totales | 2.923.466.480 (2,92 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 512 tokens) |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion y computo en bfloat16 (bitsandbytes); el adaptador se entreno en QLoRA de 4 bits |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base PaliGemma esta orientado principalmente al ingles) |
| Licencia | Gemma |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano en disco | 2,29 GB (repo: 2,3 GB) |
| Footprint estatico tras carga | 2,14 GB (torch.cuda.memory_allocated()); model.get_memory_footprint() reporta 2,10 GB |
| Precision | 4 bits NF4, doble cuantizacion, computo bfloat16 |
| Pipeline | image-text-to-text |
| Pico de VRAM en entrenamiento | 64,4 GB |

## Arquitectura y entrenamiento

El modelo parte de PaliGemma-3B-mix-224, un transformer multimodal que combina un codificador visual SigLIP con un decodificador de lenguaje Gemma. Sobre esa base se aplico un adaptador LoRA de rango 8 y alpha 16 con dropout 0,05, que entrena 11.298.816 parametros (el 0,385 % del total). El adaptador se aplica tanto al modelo de lenguaje (q/k/v/o_proj y gate/up/down_proj, 126 modulos y 9.805.824 parametros) como al codificador visual (proyecciones q/k/v de SigLIP, 81 modulos y 1.492.992 parametros). El entrenamiento usa QLoRA: la base se cuantiza a 4 bits NF4 con doble cuantizacion y el computo se hace en bfloat16.

Los datos de entrenamiento son los conjuntos VizWiz, con 137.678 ejemplos de entrenamiento y 27.569 de validacion (semilla 123). El esquema es de 3 epocas (3.228 pasos), batch efectivo de 128 (16 x 8 de acumulacion de gradientes), secuencia maxima de 512 tokens y optimizador paged_adamw_8bit con LR 2e-4 y scheduler coseno con warmup de 0,03. Se selecciono el checkpoint-2152 (final de la epoca 2) por perdida de validacion. Tras el entrenamiento, el adaptador se fusiono en los pesos bfloat16 y el conjunto se recuantizo a 4 bits como checkpoint autonomo. El autor advierte de que QLoRA y la variante LoRA no constituyen una ablacion de una sola variable, pues difieren tambien en optimizador y ruta de carga.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes cotidianas, con especial enfasis en preguntas de usuarios ciegos o con baja vision.
- Descripcion de escenas (captioning) con longitud media de unas 10 palabras por descripcion en el checkpoint desplegado.
- Manejo de preguntas sin respuesta posible en la imagen: la tasa de acierto en la categoria "unanswerable" de VizWiz-VQA es del 97,81 % en este checkpoint.
- Preguntas de tipo si/no y de conteo, con rendimiento medido en VizWiz-VQA (85,62 y 65,45 respectivamente en este checkpoint).
- Inferencia en dispositivo con memoria limitada gracias a la cuantizacion de 4 bits.
- Capacidades generales heredadas del modelo base en VQAv2 y COCO-Captions, con una ligera perdida respecto a la base (ver benchmarks).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision adicional, audio: no disponibles.

## Casos de uso

- Asistente de camara para personas ciegas: el usuario fotografia una escena y formula una pregunta en lenguaje natural; el modelo responde en el dispositivo. Es adecuado porque se entreno especificamente sobre VizWiz, que recoge este tipo de consultas reales, y porque su footprint de 2,14 GB permite ejecutarlo en hardware de borde como la Jetson Orin Nano.
- Descripcion automatica de escenas en aplicaciones de accesibilidad: genera descripciones de unas 10 palabras utiles para dar contexto rapido sobre el entorno (por ejemplo, identificar un producto, un cartel o un obstaculo). Su CIDEr-D de 102,24 en test de VizWiz-Captions respalda esta funcion.
- Deteccion de informacion ilegible o no respondible: cuando la imagen no contiene la respuesta, el modelo tiende a indicarlo (97,81 % de acierto en la categoria unanswerable), lo que reduce respuestas inventadas en un contexto de asistencia.
- Lectura asistida de etiquetas y documentos: preguntas de tipo "que pone aqui" o "cuanto cuesta" sobre fotografias de envases, tickets o carteles, apoyandose en las categorias de VQA medidas.
- Despliegue en dispositivos empotrados de bajo consumo: integracion en gafas o moviles con acelerador modesto mediante transformers y cuantizacion 4 bits, priorizando el footprint reducido sobre la maxima precision.
- Prototipado de investigacion en accesibilidad: punto de partida para experimentar con adaptadores QLoRA sobre PaliGemma en tareas de asistencia visual, con recetas y metricas documentadas por el autor.
- Filtrado o triaje de imagenes en pipelines de accesibilidad: clasificar rapidamente si una imagen es respondible o no antes de derivarla a un modelo mayor o a un humano.

## Benchmarks y rendimiento

VizWiz-VQA (test):

| Modelo | Overall | Yes/No | Number | Other | Unans. |
|---|---|---|---|---|---|
| Base (prompt generico) | 73,95 | 88,71 | 66,10 | 66,10 | 91,67 |
| Base (prompt de accesibilidad) | 74,83 | 87,16 | 64,63 | 66,40 | 94,52 |
| QLoRA (media de 3 semillas) | 75,71 ± 0,14 | 86,54 | 63,88 | 66,51 | 97,68 |

VizWiz-Captions (test):

| Modelo | CIDEr-D | BLEU-4 | METEOR | ROUGE-L | Longitud |
|---|---|---|---|---|---|
| Base (prompt generico) | 60,17 | 12,53 | 14,22 | 29,40 | 5,00 |
| Base (prompt de accesibilidad) | 25,01 | 0,48 | 7,00 | 15,67 | 1,83 |
| QLoRA (media de 3 semillas) | 103,02 ± 1,18 | 31,39 ± 0,28 | 23,64 ± 0,25 | 50,40 ± 0,32 | 10,18 |

Este checkpoint concreto (semilla 123, fusionado y recuantizado a 4 bits):

| Metrica | Este checkpoint | Adaptador sin fusionar (semilla 123) |
|---|---|---|
| VizWiz-VQA test | 75,45 | 75,86 |
| Captions test CIDEr-D | 102,24 | 103,53 |
| Captions val CIDEr-D | 97,19 | 98,95 |

Control en dominio general (prompt generico):

| Modelo | VQAv2 overall | VQAv2 Yes/No | VQAv2 Number | VQAv2 Other |
|---|---|---|---|---|
| Base | 81,65 | 94,74 | 67,53 | 73,49 |
| QLoRA | 80,72 ± 0,04 | 94,38 | 65,20 | 72,39 |

La conversion a la representacion desplegada reduce las puntuaciones de la semilla 123 en 0,40 puntos en VizWiz-VQA (intervalo pareado del 95 %: -0,75 a -0,04) y en 1,28 CIDEr-D en las descripciones de test (intervalo: -2,19 a -0,37). En COCO-Captions el autor advierte de que val2014 no es una medida estrictamente fuera de muestra, ya que el 75,3 % de esas imagenes aparecen en los datos de entrenamiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,14 GB de footprint estatico en precision 4 bits NF4, segun la medicion del autor con torch.cuda.memory_allocated().
- GPU recomendadas: NVIDIA Jetson Orin Nano de 8 GB (objetivo declarado del autor); cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojarlo, aunque el autor no publica mediciones en otras GPU.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM; la variante bfloat16 (5,45 GB) no cabe en la Jetson Orin Nano de 8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints_compatible segun los tags; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Pico de VRAM en entrenamiento: 64,4 GB (referencia para quien quiera reproducir el ajuste).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VizWiz-VQA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaliGemma-BlindAssist QLoRA (este) | 2,92 B | No disponible | 75,45 | Gemma | Hugging Face, 39 descargas |
| google/paligemma-3b-mix-224 (base) | 2,92 B | No disponible | 73,95 (prompt generico) / 74,83 (prompt accesibilidad) | Gemma | Hugging Face, modelo oficial de Google |
| Variante LoRA fusionada en bfloat16 (lamao-ab) | 2,92 B | No disponible | 76,05 (fusionada) | Gemma | Hugging Face; no cabe en Jetson Orin Nano (5,45 GB) |

No se dispone de datos de otros modelos de accesibilidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se centra en VizWiz y puede degradar el rendimiento en dominios generales; en VQAv2 baja de 81,65 a 80,72 respecto al modelo base.
- Coste de la cuantizacion: la recuantizacion a 4 bits reduce las metricas respecto al adaptador sin fusionar (0,40 puntos en VQA y 1,28 CIDEr-D en test), aunque el autor acota el efecto con intervalos pareados.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar respuestas incorrectas; la tasa de acierto en preguntas no respondibles es alta, pero no perfecta (97,81 %), por lo que conviene tratar sus salidas con cautela en un contexto de asistencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datos VizWiz reflejan la poblacion que los genero y no se documenta un analisis de sesgos.
- Idiomas: no disponibles; el modelo base PaliGemma esta orientado principalmente al ingles, por lo que el uso en castellano no esta validado.
- Licencia Gemma: impone restricciones y obligaciones especificas para uso comercial; conviene revisar los terminos de Google antes de desplegarlo en produccion.
- Longitud de secuencia de entrenamiento limitada a 512 tokens; no se documenta la ventana de contexto efectiva en inferencia.
- Modelo de autor individual con 39 descargas y 0 likes; no hay validacion independiente de las metricas publicadas.
- No se documentan capacidades de tool calling, agentes ni multilingues, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lamao-ab/paligemma-blind-assist-qlora-merged-v1
- Modelo base: https://huggingface.co/google/paligemma-3b-mix-224
- Variante LoRA fusionada del mismo autor: https://huggingface.co/lamao-ab/paligemma-blind-assist-lora-merged-v1
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Dataset VizWiz: https://vizwiz.org/
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
