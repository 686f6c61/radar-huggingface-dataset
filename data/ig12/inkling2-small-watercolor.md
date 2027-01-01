# ig12/inkling2-small-watercolor

## Resumen

inkling2-small-watercolor es un adaptador LoRA (rango 32, alpha 32) desarrollado por el usuario ig12 sobre el modelo base thinkingmachines/Inkling-2-Small. Su proposito es ensenar al modelo a "pintar": el modelo genera un pequeno programa de pintura (una instruccion de pincel por linea) que un renderizador externo convierte en una acuarela. El adaptador se entreno exclusivamente mediante autoaprendizaje a partir de sus propios intentos, sin ejemplos de pinturas reales, combinando rondas de seleccion de mejores intentos y aprendizaje por refuerzo con GRPO.

La relevancia de este adaptador radica en que demuestra una metodologia de sintesis de programas aplicada a generacion de imagenes sin modelos de difusion: el modelo base (que por los nombres de modulos wq_du, wk_dv, wv_dv, wo_ud y expertos w1/w2/w3 parece ser un transformer con capas de atencion y mezcla de expertos) aprende a emitir programas validos que un renderizador interpreta como acuarelas. Segun la model card, el reconocimiento por un clasificador externo (SigLIP2-base) sube del 23,5% al 63,5% en el conjunto de test final de 34 objetos.

El repositorio ocupa 8,3 GB en cuatro archivos safetensors y la licencia es Apache 2.0. Es un proyecto experimental y de investigacion, con un unico like y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 32) sobre thinkingmachines/Inkling-2-Small; el base presenta modulos de atencion (wq_du, wk_dv, wv_dv, wo_ud) y modulos de expertos (w1, w2, w3), compatible con arquitectura transformer con mezcla de expertos |
| Parametros totales | No disponible (solo se indica el rango y alpha del LoRA; el tamano del base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuatro archivos: adapter_model-0000*-of-00004.safetensors, con indice adapter_model.safetensors.index.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Small, un modelo base con modulos de atencion con nombres especificos (wq_du, wk_dv, wv_dv, wo_ud) y modulos de expertos (w1, w2, w3). El LoRA tiene rango 32 y alpha 32. La tarea que aprende es de sintesis de programas: el modelo emite un programa de pintura con una instruccion de pincel por linea (por ejemplo, `wash lemon 30 12 40 300 ...` y `dry 3`), y un renderizador externo (descargado por replicate/setup.sh) convierte ese programa en una acuarela. El modelo no genera pixeles directamente.

El entrenamiento se realizo en tres fases. Primero, tres rondas de autoaprendizaje: el modelo pinta cada peticion varias veces y los mejores intentos se convierten en ejemplos de entrenamiento; en 40 objetos de desarrollo la tasa de reconocimiento subio del 35,6% al 53,9%, y una cuarta ronda no aporto mejoria. Segundo, refuerzo con GRPO durante 100 actualizaciones, con 16 peticiones x 8 intentos por actualizacion y tasa de aprendizaje 5e-5; la recompensa combinaba dos reconocedores de imagen y una puntuacion de belleza, alcanzando una puntuacion de desarrollo del 62,5%. Tercero, un test final evaluado con reglas fijadas antes de abrirlo y con un examinador (SigLIP2) que no participo en entrenamiento, seleccion ni recompensas. El adaptador se entreno y probo solo en Fireworks, y sus modulos de expertos usan nombres distintos a los pesos publicos del base.

## Capacidades

- Generacion de programas de pintura en un lenguaje de pincel simple (instrucciones `wash` y `dry` con parametros de color y coordenadas).
- Sintesis de programas mediante razonamiento de texto: el modelo escribe la secuencia de pasos que el renderizador ejecuta.
- Reconocimiento de objetos pintados por un clasificador externo (SigLIP2-base) en el 63,5% del test final de 34 objetos y en el 50,0% de un test adicional de 93 objetos, frente a 23,5% y 18,0% del modelo sin entrenar.
- Capacidad de mantenerse en el formato: el 96,7% y 96,2% de las respuestas en el test final producen realmente una pintura.
- Preservacion de capacidades generales: en 40 preguntas generales (no sobre pintura), tanto el modelo entrenado como el sin entrenar obtuvieron 40 respuestas correctas.
- Soporte de modo "thinking" del modelo base; la model card recomienda desactivarlo y abrir la respuesta con las etiquetas de mensaje/modelo (`<|message_model|><|content_text|>`) para evitar que el modelo planifique y agote los tokens.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles documentado.

## Casos de uso

- Generacion de ilustraciones acuarela programaticas: un artista o disenador puede pedir "Paint a green crocodile seen from the side..." y obtener un programa de pincel reproducible en vez de una imagen opaca, lo que permite versionar, editar y renderizar la pintura con un renderizador propio.
- Investigacion en sintesis de programas: el adaptador es un banco de pruebas para estudiar como un LLM aprende un lenguaje de dominio mediante autoaprendizaje y GRPO sin ejemplos supervisados de la tarea final.
- Evaluacion de metodos de recompensa con clasificadores externos: el pipeline (dos reconocedores de imagen mas una puntuacion de belleza) sirve como caso de estudio reproducible para disenar recompensas multimodales.
- Prototipado de interfaces creativas: dado que las respuestas son texto estructurado (programas), se pueden integrar en un editor visual que muestre los pasos de pincel y permita al usuario corregir lineas concretas.
- Docencia de aprendizaje por refuerzo: los logs de entrenamiento (runs/), los datos de cada ronda (replicate/data/) y los informes (results/REPORT.md, STRESS_TEST.md, ROUNDS.md) permiten reproducir o auditar el proceso de tres rondas mas GRPO.
- Generacion de variantes por muestreo: con temperatura 1.0 y hasta 640 tokens nuevos, se pueden generar varias propuestas para la misma descripcion y seleccionar la mejor segun un clasificador, util en flujos de brainstorming visual.

## Benchmarks y rendimiento

| Test | Sin entrenar | Este modelo |
|---|---|---|
| 34 objetos reservados, test final, 24 intentos cada uno (sin entrenar: 8) | 23,5% | 63,5% (intervalo 95%: 52,7 a 73,5) |
| 93 objetos reservados adicionales, test final, 24 intentos cada uno (sin entrenar: 8) | 18,0% | 50,0% (43,3 a 56,6) |
| 60 objetos nuevos, enunciado corto, 8 intentos cada uno | 3,8% (2,1 a 5,4) | 31,5% (23,5 a 39,8) |
| 40 preguntas generales (no sobre pintura) | 40 correctas | 40 correctas |

- Ganancia en el test final: +40,0 puntos (30,9 a 48,9) en los 34 objetos y +32,0 puntos (26,6 a 37,4) en los 93.
- Repeticion: nuevos intentos sobre los mismos objetos dieron 64,0% (52,6 a 74,6) y 51,1% (44,0 a 58,2).
- Segundo examinador (SigLIP2-large): 62,1% y 52,0% en los nuevos intentos, y 30,6% en los 60 objetos nuevos.
- Formato: el 96,7% y 96,2% de las respuestas en el test final producen una pintura.
- La puntuacion de desarrollo antes del refuerzo subio del 35,6% al 53,9% tras tres rondas de autoaprendizaje, y alcanzo el 62,5% tras GRPO.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador ocupa 8,3 GB en cuatro safetensors y requiere cargar ademas el modelo base thinkingmachines/Inkling-2-Small, cuyo tamano no se detalla.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se entreno y probo solo en Fireworks; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI. Ademas, la model card indica que el adaptador no carga con PEFT estandar tal cual: los modulos de expertos (w1, w2, w3) tienen nombres distintos a los pesos publicos del base, que ademas fusionan w1 y w3, y los pesos estan repartidos en cuatro archivos; harian falta un convertidor que no se ha escrito ni probado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ig12/inkling2-small-watercolor | LoRA rango 32 alpha 32 sobre Inkling-2-Small (tamano total no disponible) | No disponible | 63,5% y 50,0% de reconocimiento SigLIP2 en tests finales | Apache 2.0 | Hugging Face, 4 safetensors, 8,3 GB, 0 descargas |
| thinkingmachines/Inkling-2-Small (base) | No disponible | No disponible | 23,5% y 18,0% de reconocimiento en los mismos tests | No disponible en la informacion | Hugging Face, referenciado como base_model |
| Otros adaptadores de sintesis de programas o pintura | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la busqueda realizada.

## Limitaciones y advertencias

- Punto debil en muchos animales y en objetos definidos por detalles: de los 60 objetos nuevos, 21 nunca fueron reconocidos en 8 intentos, entre ellos microscope, telescope, pelican, toucan, iguana, kayak y doughnut. En el test final fue debil en dragon, sleeping bag, rhinoceros y violin.
- La metrica "reconocido" es la opinion de un modelo de imagen y es estricta: un pocket watch leido como "clock" cuenta como incorrecto. Nadie ha revisado sistematicamente estas pinturas a ojo.
- El modelo sin entrenar a menudo no escribia ningun programa para peticiones cortas (278 de 480 respuestas), por lo que parte de la diferencia con el adaptador se debe al formato y no al dibujo.
- Las 40 preguntas generales eran faciles y solo detectarian un dano grande en otras habilidades.
- Mas recompensa no siempre fue mejor: desde la actualizacion 66 la recompensa seguia subiendo mientras la puntuacion del examinador se mantenia en 61-62%.
- La descripcion de la escena es importante: un enunciado escueto "Paint a ..." cuesta 15,2 puntos (9,6 a 20,6).
- Es necesario usar el system prompt de entrenamiento (mensaje system de replicate/data/sft.jsonl) y abrir la respuesta con las etiquetas de mensaje/modelo; si no, el modelo sin entrenar empezaba a planificar y agotaba los tokens.
- El adaptador no carga con PEFT estandar sin conversion previa y no existe convertidor probado; cualquier uso en produccion exigiria escribirlo y validarlo.
- Solo se ha probado en Fireworks y solo para ingles; no hay datos de sesgos ni de comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no evaluado; la generacion se limita a programas de pincel.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial del adaptador, pero deben respetarse tambien las condiciones del modelo base y de los terceros listados en third_party_licenses/.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ig12/inkling2-small-watercolor
- Modelo base: thinkingmachines/Inkling-2-Small
- Informes del proyecto (rutas dentro del repositorio): results/REPORT.md (test final), results/STRESS_TEST.md (test ampliado), results/ROUNDS.md (rondas de entrenamiento)
- Datos y codigo dentro del repositorio: replicate/data/sft.jsonl, replicate/wcfw/opened.py, replicate/setup.sh, runs/, third_party_licenses/
- Descarga sin pesos: `hf download ig12/inkling2-small-watercolor --exclude "*.safetensors" --local-dir inkling2-small-watercolor`
