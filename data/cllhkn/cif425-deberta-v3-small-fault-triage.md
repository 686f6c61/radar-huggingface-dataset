# cllhkn/cif425-deberta-v3-small-fault-triage

## Resumen

`cif425-deberta-v3-small-fault-triage` es un modelo de clasificacion de texto en ingles obtenido por ajuste fino de `microsoft/deberta-v3-small` sobre 198 incidencias de GitHub etiquetadas manualmente. Lo publica el usuario `cllhkn` como proyecto del curso CIF425 y su tarea es asignar un texto de fallo de controlador de motor o de controlador de vuelo a una de cinco categorias: `control_calibration`, `power_electrical`, `sensor_feedback`, `communication_bus` y `firmware_build`.

El modelo se plantea como una herramienta de triaje previo: dada la descripcion de un problema, devuelve la clase de fallo mas probable para enrutar la incidencia al equipo o al procedimiento adecuado. Es relevante como ejemplo de clasificador de dominio muy especifico y de bajo coste, aunque su utilidad en produccion esta limitada por el tamano del conjunto de entrenamiento (198 ejemplos) y por un rendimiento moderado en su propia particion de test.

Arquitectura DeBERTa-v2 (encoder transformer con atencion desacoplada), 141.898.757 parametros, contexto de 512 tokens segun la configuracion de entrenamiento, pesos en safetensors y repo de 0,6 GB. La licencia no esta declarada en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer, atencion desacoplada y enhance mask decoder) |
| Parametros totales | 141.898.757 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud maxima usada en el ajuste fino) |
| Tipos de cuantizacion | no disponible (pesos safetensors en punto flotante; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto (5 clases) |
| Modelo base | microsoft/deberta-v3-small |
| Tamano del repositorio | 0,6 GB |
| Tokenizer | requiere `use_fast=False` con transformers 4.57.6 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `microsoft/deberta-v3-small`, un encoder DeBERTa-v2 de 12 capas con atencion desacoplada (contenido y posicion se calculan por separado) y un decoder de mascara mejorada. Sobre la representacion del token de clasificacion se anade una cabeza lineal de 5 salidas, una por categoria de fallo. No hay componente generativo ni decodificacion especulativa: la salida es una distribucion de probabilidad sobre las cinco etiquetas.

El entrenamiento se realizo con longitud maxima de 512 tokens, batch size 8, tasa de aprendizaje 3e-5, entropia cruzada ponderada por clase y parada temprana sobre macro F1 de validacion. Se probaron tres semillas (42, 43 y 44) y se selecciono la 44 por su macro F1 en validacion. Los datos son 198 incidencias publicas de GitHub de proyectos como SimpleFOC, ODrive, VESC, ArduPilot, PX4, Betaflight y Klipper, anonimizadas y no distribuidas con el modelo. No se documenta uso de RLHF, DPO ni datos sinteticos.

## Capacidades

- Clasificacion de texto en ingles en cinco categorias de fallo: `control_calibration`, `power_electrical`, `sensor_feedback`, `communication_bus` y `firmware_build`.
- Entrada de hasta 512 tokens, suficiente para descripciones de incidencia con traza o log breve.
- Salida de probabilidades por clase (no calibradas, segun el autor).
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No tiene modo de pensamiento, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.
- No es un modelo de agentes ni de dialogo multi-turno.

## Casos de uso

- Triaje automatico de issues en repositorios de firmware de control de motores: el modelo recibe el titulo y el cuerpo de la incidencia y propone una etiqueta entre las cinco categorias para asignar revisor o cola.
- Enrutado de tickets de soporte tecnico en foros de SimpleFOC, ODrive o VESC: se clasifica la consulta entrante y se redirige a la seccion de calibracion, alimentacion, sensores, bus de comunicacion o compilacion de firmware.
- Preetiquetado en pipelines de mantenimiento de repositorios: se ejecuta en un job que abre issues con la etiqueta sugerida y un humano la confirma, reduciendo el tiempo de triaje manual.
- Filtrado previo en sistemas de telemetria y postmortem: se clasifican descripciones de fallo recogidas en informes para agregar estadisticas por tipo de averia.
- Construccion de conjuntos de datos etiquetados: el modelo sirve como etiquetador debil para preanotar incidencias nuevas antes de revision humana, dado su bajo coste de inferencia.
- Clasificacion en el borde o en entornos con recursos limitados: con 141,9 millones de parametros cabe en CPU o en GPU consumer y puede ejecutarse en un contenedor pequeno dentro de una herramienta de desarrollo.
- Base para experimentos academicos de comparacion de clasificadores de dominio: el autor publica el resultado frente a una linea base TF-IDF + regresion logistica, lo que permite reproducir el setup en cursos o talleres.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre una particion interna de test de 43 incidencias:

| Metrica | DeBERTa-v3-small ajustado | TF-IDF + regresion logistica |
|---|---|---|
| Accuracy | 0,651 | no disponible |
| Macro F1 | 0,602 (IC bootstrap 95 %: 0,411-0,759) | 0,576 |

El autor senala que los intervalos de confianza de ambas aproximaciones se solapan, por lo que la mejora sobre la linea base no es concluyente con ese tamano de test. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,57 GB solo de pesos, mas activaciones; en la practica menos de 2 GB para secuencias de 512 tokens con batch pequeno.
- En fp16/bf16: alrededor de 0,3 GB de pesos, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier RTX 3060 o superior es suficiente. No necesita A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.) y en Apple Silicon.
- Opciones de despliegue: `transformers` con PyTorch (cargando el tokenizer con `use_fast=False`), `text-classification` pipeline de Hugging Face, y servidores de inferencia como TorchServe o FastAPI. No se documentan conversiones a GGUF, ONNX ni TensorRT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano, la inferencia en CPU es del orden de decenas de milisegundos por texto corto, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cllhkn/cif425-deberta-v3-small-fault-triage | 141,9 M | 512 | Clasificacion de fallos (5 clases) | no disponible | Hugging Face |
| microsoft/deberta-v3-small | 141,9 M | 512 | Modelo base (encoder) | MIT | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base (encoder) | MIT | Hugging Face |
| distilbert-base-uncased | 66 M | 512 | Modelo base (encoder) | Apache 2.0 | Hugging Face |

La comparativa relevante es con el modelo base del que deriva: `microsoft/deberta-v3-small` es un encoder generico sin cabeza de clasificacion, mientras que este ajuste anade una cabeza de 5 clases especifica del dominio. Frente a `deberta-v3-base` o `distilbert-base-uncased`, el ajuste ofrece etiquetas de dominio ya entrenadas pero con un conjunto de entrenamiento muy pequeno. No se dispone de comparativas publicadas con otros clasificadores de fallos de motores o controladores de vuelo.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (198 ejemplos); la clase `power_electrical` tiene solo 17 ejemplos, lo que provoca un rendimiento desigual entre categorias.
- Las probabilidades de salida no estan calibradas, por lo que no deben usarse umbrales de confianza sin recalibracion previa.
- El intervalo de confianza del macro F1 (0,411 a 0,759) se solapa con el de la linea base TF-IDF, de modo que la superioridad del modelo no esta demostrada.
- Solo soporta ingles; textos en otros idiomas degradaran la calidad de la prediccion.
- La licencia no esta declarada en el Hub, por lo que el uso comercial queda en un limbo legal hasta que el autor la concrete. El modelo base es MIT, pero la licencia del ajuste no se especifica.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de falsos positivos y confusiones entre categorias cercanas (por ejemplo, `sensor_feedback` frente a `communication_bus`).
- La tokenizacion requiere `use_fast=False` con transformers 4.57.6; otras versiones o el tokenizer rapido pueden dar resultados distintos.
- El modelo no se ha validado en dominios distintos de los repositorios de origen ni con incidencias en produccion; su uso debe acompanarse de revision humana.
- Al ser un proyecto de curso, no hay garantia de mantenimiento, versionado ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cllhkn/cif425-deberta-v3-small-fault-triage
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Repositorio de DeBERTa: https://github.com/microsoft/DeBERTa
- Proyectos de origen de los datos: https://github.com/simplefoc/Arduino-FOC, https://github.com/odriverobotics/ODrive, https://github.com/vedderb/bldc, https://github.com/ArduPilot/ardupilot, https://github.com/PX4/PX4-Autopilot, https://github.com/betaflight/betaflight, https://github.com/Klipper3d/klipper
