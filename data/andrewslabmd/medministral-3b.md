# andrewslabmd/MedMinistral-3B

## Resumen

MedMinistral 3B es un adaptador LoRA para el modelo multimodal Ministral 3 3B Instruct (BF16) de Mistral AI, desarrollado por MedHue Labs LLC en el contexto de la competicion White Circle Halo (Mistral post-training track). Su proposito es responder preguntas sobre imagenes biomedicas: identificar celulas en frotis de sangre, nombrar instrumentos en un campo quirurgico o localizar hallazgos en radiografias de torax. El modelo base combina un codificador visual con el modelo de lenguaje Ministral 3 3B, y el adaptador entrena solo las proyecciones de atencion y feed-forward del componente linguistico, manteniendo congelados el codificador visual y el proyector.

La relevancia del modelo reside en su enfoque de ajuste eficiente: con 24,7 millones de parametros de adaptador en BF16 (rango 16, alpha 32, dropout 0,05) y un entrenamiento sobre 100.000 imagenes de 274 conjuntos de datos, consigue mejoras sustanciales frente al modelo base en tareas de imagen-texto medico. En el conjunto Eval-1500, la precision de tarea pasa del 14,93% al 47,47% y la de contexto del 28,64% al 86,41%, con una puntuacion global de 66,94 frente a 21,79 del modelo sin ajustar.

El modelo se distribuye como adaptador PEFT (safetensors) y requiere descargar por separado los pesos del modelo base. La licencia es Apache 2.0, el idioma declarado es ingles y el tamano del repositorio es de 0,1 GB. No cuenta con validacion clinica y esta orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Ministral 3 3B Instruct (transformer multimodal imagen-texto) |
| Parametros totales | 24.707.072 parametros de adaptador en BF16 (el modelo base no se incluye en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para el adaptador; el demo opcional usa un modelo ONNX cuantizado (aproximadamente 3,7 GB de descarga) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); ONNX para el demo en navegador |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 3B Instruct, un modelo multimodal de tipo image-text-to-text que combina un codificador visual con un transformer de lenguaje. El entrenamiento emplea LoRA de rango 16 (alpha 32, dropout 0,05) dirigido a las proyecciones de atencion y feed-forward del modelo de lenguaje; el codificador visual y el proyector permanecen congelados. El checkpoint final (paso 6.250) contiene 24.707.072 parametros de adaptador en BF16.

Los datos de entrenamiento consisten en 100.000 imagenes procedentes de 274 conjuntos de datos, cada una emparejada con una descripcion y una pregunta separada. Antes del entrenamiento se generaron vistas marcadas (con cajas de region) y se entrenaron las 200.000 conversaciones resultantes en una sola epoca mediante la herramienta Halo. El entrenamiento uso FSDP2 sobre ocho GPU H100, con un batch global de 32 y decaimiento coseno desde una tasa de aprendizaje maxima de 0,0001. No se menciona en la informacion disponible el uso de RLHF ni DPO. La evaluacion original se realizo en una unica H100 con decodificacion greedy.

## Capacidades

- Respuesta a preguntas sobre imagenes biomedicas: identificacion de celulas en frotis de sangre, instrumentos en marcos quirurgicos y hallazgos en radiografias de torax.
- Descripcion de hallazgos en imagenes de dermatoscopia (por ejemplo, globulos y red pigmentaria en ISIC 2018).
- Identificacion de tejido tumoral metastasico en histologia de ganglio linfatico (CAMELYON16).
- Reconocimiento de tipos celulares y nucleares en histologia de cancer de mama teñida con H&E (NuCLS).
- Localizacion de hallazgos dentro de una region delimitada por una caja (el prompt debe incluir la caja magenta ya dibujada en la imagen).
- Salida estructurada en JSON: etiquetas simples, arrays de etiquetas o coordenadas `[x, y, width, height]` en pixeles desde la esquina superior izquierda.
- Preguntas de contexto sobre la imagen con respuestas parcialmente puntuadas por campo anotado.
- Capacidad de conteo de objetos y nombrado de caracteristicas de interes cuando se especifican en el prompt.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni vision general fuera del dominio biomedico.

## Casos de uso

- Anotacion asistida de histologia: el modelo puede etiquetar hallazgos en teselas H&E (por ejemplo, tejido tumoral metastasico o celulas tumorales) y devolver JSON estructurado, lo que permite integrarlo en pipelines de preanotacion que reducen el trabajo manual de patologos en tareas de cribado.
- Triaje de dermatoscopia: dada una imagen de lesión cutanea, el modelo identifica caracteristicas dermatoscopicas (globulos, red pigmentaria) y las devuelve como array, util para sistemas de segunda lectura o para priorizar casos en revisiones masivas.
- Analisis de radiografias de torax: localizacion de hallazgos con coordenadas de caja delimitadora en pixeles, adecuado para prototipos de asistencia a radiologos que necesiten senalar regiones sospechosas sobre la imagen.
- Educacion y formacion medica: generacion de preguntas y respuestas sobre imagenes de atlas biomedicos, con salida JSON que facilita la correccion automatica en plataformas de aprendizaje.
- Investigacion en vision-lenguaje medico: el adaptador, con solo 24,7 millones de parametros entrenables, sirve como punto de partida reproducible para experimentos de ajuste eficiente sobre modelos multimodales de 3B, con scripts y registros de evaluacion publicados.
- Procesamiento por lotes de imagenes de microscopia: al requerir solo un adaptador pequeno sobre el modelo base, se puede desplegar en un servidor con GPU H100 o similar para clasificar y describir grandes volumenes de teselas histologicas.
- Demo interactiva en navegador: la version ONNX cuantizada (aproximadamente 3,7 GB) permite ejecutar el modelo con WebGPU en el dispositivo del usuario, manteniendo la imagen en local, util para demostraciones y validacion sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados sobre Eval-1500 (750 imagenes, 1.500 preguntas, cada pregunta cuenta por igual; media de tres pasadas emparejadas sobre un unico checkpoint entrenado). La comparacion de respuestas de texto y campos de contexto la realizo Gemma 4 31B IT sin ver nombres de modelo ni imagenes. Para localizacion se midio la mejor interseccion sobre union (IoU) contra la caja de referencia, con umbral de 0,50.

| Modelo | Precision de tarea | Contexto | Puntuacion sobre 100 |
|---|---:|---:|---:|
| MedMinistral 3B | 47,47% | 86,41% | 66,94 |
| Ministral 3 3B Instruct | 14,93% | 28,64% | 21,79 |

En el conjunto Eval-1500, las respuestas correctas a preguntas de imagen pasaron de 112 a 356 sobre 750, y las respuestas correctas a preguntas sobre region delimitada pasaron de 11 a 55 sobre 83.

## Requisitos de hardware

- VRAM estimada para inferencia: no establecida por el autor; el modelo base es de 3B parametros en BF16 y el adaptador anade 24,7 millones de parametros, por lo que se necesita memoria suficiente para los pesos base completos mas el adaptador.
- GPU recomendadas: el autor indica una NVIDIA GPU con soporte BF16; la evaluacion original se realizo en una H100.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el modelo base de 3B en BF16 podria caber en GPU de consumo con memoria suficiente, pero no se ha establecido un minimo.
- Opciones de despliegue: script de ejemplo con transformers 5.24.1, peft 0.22.0, accelerate 1.11.0 y PyTorch 2.11.0 (build CUDA 13.0); demo en navegador con ONNX cuantizado y WebGPU.
- Latencia y throughput: no disponibles.
- Entorno de referencia: Linux, Python 3.12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Eval-1500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMinistral 3B | 24,7 M de adaptador sobre base de 3B | No disponible | 66,94 / 100 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Ministral 3 3B Instruct | 3B | No disponible | 21,79 / 100 | No disponible en la informacion | Hugging Face (modelo base) |
| Otros adaptadores medicos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no tiene validacion clinica y esta destinado exclusivamente a investigacion.
- Una caja delimitadora proporcionada en la imagen puede aun asi producir una respuesta incorrecta.
- El idioma declarado es unicamente ingles; no se documenta soporte multilingue.
- La longitud de contexto no esta especificada, lo que limita la planificacion de despliegues con conversaciones largas.
- El repositorio contiene solo el adaptador; es necesario descargar los pesos del modelo base por separado y fijar la revision concreta indicada por el autor.
- Las salidas pueden variar segun el entorno de ejecucion; la demo ONNX cuantizada puede diferir de los resultados BF16.
- La puntuacion de contexto se calcula como la fraccion de campos anotados respondidos correctamente, lo que puede enmascarar errores parciales.
- Riesgo de alucinacion en la descripcion de hallazgos no presentes en la imagen, especialmente fuera de las modalidades y conjuntos de datos de entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse sobre 274 conjuntos de datos biomedicos puede heredar sesgos de poblacion y de adquisicion de imagen de esas fuentes.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no es adecuado para flujos agenticos complejos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/andrewslabmd/MedMinistral-3B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16/tree/ef287ce8b4b5f858eaf679e9d6402265beb8624f
- Estudio: https://medministral.lovable.app
- Reproduccion del entrenamiento: https://github.com/andrewslabmd/halo/blob/work/competition/mmbu/TRAINING.md
- Metodos y resultados de evaluacion: https://github.com/andrewslabmd/halo/tree/work/competition/evidence
- Demo en navegador: https://huggingface.co/spaces/andrewslabmd/MedMinistral
- Datos ISIC 2018: https://challenge.isic-archive.com/data/
- Dataset CAMELYON: https://registry.opendata.aws/camelyon/
- Dataset NuCLS: https://sites.google.com/view/nucls/home
