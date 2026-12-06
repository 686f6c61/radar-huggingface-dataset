# avinash2468/SmolVLM2-500M-GUI-Grounding

## Resumen

SmolVLM2-500M-GUI-Grounding es un modelo de visión-lenguaje de 498,6 millones de parámetros afinado para *GUI grounding*: recibe una captura de pantalla y una instrucción en lenguaje natural ("pulsa el botón de exportar") y devuelve el punto exacto que hay que clicar, expresado como coordenadas `(x, y)` enteras en porcentaje del ancho y alto de la imagen. Lo publica el usuario avinash2468 en Hugging Face como fine-tune de SmolVLM2-500M-Video-Instruct, el modelo pequeño de la familia SmolVLM2 de Hugging Face.

El modelo resuelve un problema muy concreto dentro del ecosistema de agentes de ordenador (*computer use*): la localización visual de elementos de interfaz, que es el cuello de botella de cualquier agente que opere ratón y teclado sobre aplicaciones reales. Su tamaño reducido (aproximadamente 1 GB de pesos en bf16) lo hace atractivo para despliegues locales y para pipelines donde se encadenan muchas llamadas por tarea.

Es relevante ahora porque los agentes de escritorio y navegador están pasando de prototipo a producto, y el componente de *grounding* suele resolverse con modelos de 7B a 72B parámetros. Un modelo de 500M que alcanza un 80,0 % de acierto en ScreenSpot-v2 en una sola pasada demuestra que esta subtarea puede separarse del razonamiento de alto nivel y ejecutarse en hardware modesto. La contrapartida es una licencia CC BY-NC 4.0 que excluye el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer: encoder visual SigLIP-B/16 + modelo de lenguaje SmolLM2-360M (familia Idefics3) |
| Parametros totales | 498.634.944 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se distribuyen en bf16 safetensors (cuantizacion a GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | ingles (instrucciones en ingles) |
| Licencia | cc-by-nc-4.0 (Creative Commons Attribution-NonCommercial 4.0) |
| Formato de pesos | safetensors (bf16), tamano del repo 1,0 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (requiere `transformers >= 5.0`) |
| Salida | coordenadas `(x, y)` enteras en rango 0-100, porcentaje del ancho y alto de la imagen |
| Descargas / likes | 103 descargas, 0 likes (a fecha de actualizacion del repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolVLM2-500M-Video-Instruct: un encoder visual SigLIP-B/16 que procesa la captura de pantalla, un proyector que mapea los tokens visuales al espacio del modelo de lenguaje y un decoder SmolLM2-360M que genera la respuesta. La tarea se formula como generacion de texto: el modelo emite las coordenadas como tokens numericos, lo que evita cabezas de regresion adicionales y permite reutilizar el stack estandar de `transformers`.

El entrenamiento consistio en *supervised fine-tuning* de todos los parametros, en varias etapas, sobre datos publicos de GUI y de *pointing*. No se menciona RLHF, DPO ni ninguna fase de alineacion por preferencias. El coste declarado es de aproximadamente 35 horas de GPU en una unica NVIDIA H100 de 80 GB. La model card indica que el codigo de entrenamiento y evaluacion, los detalles del dataset y un informe tecnico se publicaran mas adelante; en el momento de redactar esta ficha no estan disponibles. El autor senala que la receta de entrenamiento es la misma que la del modelo hermano de 256M, del que solo difiere el modelo base.

## Capacidades

- *GUI grounding* de un solo paso: dada una captura y una instruccion, devuelve el punto de clic como porcentaje de las dimensiones de la imagen.
- Lectura de texto en pantalla para resolver instrucciones que requieren interpretar la interfaz: la model card muestra ejemplos de localizacion de una celda de hoja de calculo ("B21") cuyo contenido no es el literal "B21", y de correspondencia entre una instruccion mal escrita ("opnvkarte") y la etiqueta real ("ÖPNVKarte").
- Discriminacion entre elementos identicos: selecciona un icono concreto entre una docena de iconos iguales guiandose por la fila o el contexto al que pertenece.
- Manejo de interfaces apiladas y dialogos superpuestos (ejemplo de LibreOffice con un dialogo sobre dos ventanas).
- Comprension de capturas de movil, web y escritorio, segun los benchmarks reportados (ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G).
- Instrucciones en ingles unicamente.
- No se documenta soporte de *tool calling*, *function calling*, razonamiento multi-paso autonomo, modo *thinking*, audio ni video en esta variante afinada, aunque el modelo base si admite video.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo actua como modulo de localizacion dentro de un agente mayor; el planificador (por ejemplo, un LLM de texto) decide la accion y este modelo traduce "abre el menu de preferencias" a un par de coordenadas sobre la captura actual. Su tamano permite ejecutarlo en la misma maquina que el agente.
- Testing de interfaces automatizado: en pipelines de CI/CD de aplicaciones web o de escritorio, el modelo localiza botones y campos por su descripcion en lugar de por selectores CSS o identificadores de accesibilidad, lo que reduce la fragilidad de las pruebas ante cambios de maquetacion.
- RPA (automatizacion robotica de procesos) sobre aplicaciones heredadas: en sistemas de escritorio sin API ni DOM accesible, el *grounding* visual es la unica via para automatizar tareas repetitivas como rellenar formularios o pulsar botones de guardado.
- Asistencia a personas con movilidad reducida: conversion de ordenes verbales o de texto en clics concretos sobre la pantalla, con la ventaja de que el modelo es lo bastante pequeno para ejecutarse localmente sin enviar capturas a la nube.
- Generacion de datasets de interaccion: dado un conjunto de capturas, el modelo etiqueta elementos de interfaz a partir de descripciones generadas, lo que permite construir corpus de entrenamiento para agentes mayores a bajo coste.
- Navegacion web guiada por voz o chat: localizar enlaces, campos de busqueda y controles en paginas no estructuradas donde el scraping semantico falla, como paso previo a la accion de un navegador headless.
- Preprocesado en pipelines de agentes con presupuesto de latencia ajustado: al ser un modelo de 500M, puede invocarse varias veces por tarea sin dominar el coste computacional total, siempre que el uso sea no comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Una prediccion se considera correcta si el punto predicho cae dentro de la caja del elemento objetivo.

| Inferencia | ScreenSpot-v2 (n = 1.272) | ScreenSpot-Pro (n = 1.581) | OSWorld-G (n = 510) |
|---|---:|---:|---:|
| Este modelo, 1 pasada | 80,0 | 21,7 | 39,4 |
| Este modelo, 4 pasadas | 74,8 | 40,5 | 46,5 |
| Este modelo, 12 pasadas | 76,6 | 43,9 | 49,2 |
| Hermano 256M, 1 pasada | 74,8 | 14,3 | 33,3 |
| Hermano 256M, 12 pasadas | 77,8 | 40,0 | 44,9 |

Notas sobre la tabla: la "1 pasada" es una unica pasada forward sobre la captura completa, que es exactamente lo que hace el codigo de inicio rapido. Las configuraciones de 4 y 12 pasadas emplean un procedimiento de refinamiento en tiempo de test que reexamina la pantalla antes de responder; ese procedimiento no esta incluido en esta release y las filas se reportan solo como referencia. El autor advierte que el numero de pasadas debe elegirse segun el tipo de pantalla: en pantallas profesionales de alta resolucion las pasadas extra ayudan mucho (ScreenSpot-Pro pasa de 21,7 a 43,9), mientras que en ScreenSpot-v2 lo empeoran (80,0 a 76,6). Frente al hermano de 256M, el modelo de 500M mejora en una sola pasada en los tres benchmarks (+5,2, +7,4 y +6,1 puntos respectivamente).

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 1 GB de pesos mas activaciones y cache del encoder visual; en la practica cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090, L4, A10, A100, H100). El entrenamiento declarado uso una H100 de 80 GB, pero la inferencia no requiere nada parecido.
- Cabe en GPU de consumo: si, en practicamente todas las GPU discretas modernas e incluso en iGPU con suficiente memoria compartida, dado el tamano del modelo.
- Opciones de despliegue: `transformers >= 5.0` con `AutoModelForImageTextToText` y `AutoProcessor` es la via documentada. El autor no publica pesos en GGUF, por lo que llama.cpp y Ollama no estan soportados de forma nativa sin conversion propia. vLLM y TGI no estan documentados para esta variante concreta; el tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Dependencias declaradas: `torch`, `pillow` y `num2words` (necesaria para el procesador de SmolVLM2).
- Latencia y throughput: no disponibles. No se publican mediciones de latencia por captura ni de capturas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 (1 pasada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2-500M-GUI-Grounding | 498,6M | no disponible | 80,0 | CC BY-NC 4.0 | Hugging Face |
| SmolVLM-256M-GUI-Grounding (mismo autor) | no disponible en la informacion | no disponible | 74,8 | no disponible en la informacion | Hugging Face |
| SmolVLM2-500M-Video-Instruct (base) | 498,6M | no disponible | no disponible (no afinado para grounding) | no disponible en la informacion | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de *grounding* de 2B a 7B parametros, como las variantes especializadas de Qwen-VL o UI-TARS) no se puede establecer con rigor a partir de la informacion proporcionada, ya que no se aportan sus resultados en los mismos benchmarks ni en las mismas condiciones de evaluacion. El unico punto de referencia solido es el modelo hermano de 256M del mismo autor, entrenado con la misma receta.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial. Esto descarta integrarlo en productos o servicios de pago sin una licencia adicional del autor.
- Solo acepta instrucciones en ingles; el rendimiento con instrucciones en castellano no esta evaluado y previsiblemente sera inferior.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El procedimiento de refinamiento en multiples pasadas que mejora notablemente ScreenSpot-Pro (21,7 a 43,9) no esta incluido en la release; quien quiera reproducir esas cifras debe implementarlo por su cuenta.
- En pantallas de alta resolucion y densidad (ScreenSpot-Pro), el rendimiento en una sola pasada es bajo (21,7 %), lo que limita su uso directo en entornos profesionales con interfaces complejas.
- Riesgo de alucinacion de coordenadas: el modelo siempre devuelve un punto, incluso si el elemento descrito no existe en la captura. En produccion conviene validar la salida contra el estado de la interfaz o con un umbral de confianza.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos publicos de GUI puede heredar desequilibrios en la representacion de plataformas, idiomas de interfaz y tipos de aplicacion.
- El modelo base es un modelo de video-instruct de 500M; su capacidad de razonamiento general es limitada, y esta variante esta afinada exclusivamente para localizacion de elementos, no para planificacion de tareas.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que obliga a convertir si se quiere desplegar con llama.cpp u Ollama.
- La documentacion de entrenamiento, datos y evaluacion esta pendiente de publicacion, lo que dificulta auditar la procedencia del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avinash2468/SmolVLM2-500M-GUI-Grounding
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Modelo hermano de 256M: https://huggingface.co/avinash2468/SmolVLM-256M-GUI-Grounding
- Perfil del autor: https://huggingface.co/avinash2468
