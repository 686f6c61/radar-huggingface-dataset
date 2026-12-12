# hohadiwinata/4286349U-trial-durian-jackfruit

## Resumen

Este repositorio contiene un modelo de deteccion de objetos entrenado para distinguir entre durian y jackfruit, desarrollado por el usuario hohadiwinata en el contexto de la asignatura ITI121 (Assignment 2, numero de estudiante 4286349U). Se trata de un fine-tuning de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, especializada en una tarea de clasificacion y localizacion binaria de frutas.

El modelo se presenta explicitamente como un "TRIAL model", es decir, un export de prueba para validar el flujo de subida a Hugging Face, no la entrega final de la asignatura. La model card indica que la version definitiva se publicara por separado en la organizacion ITI121-26S2 una vez confirmada la membresia. Por tanto, este repositorio debe considerarse un artefacto de trabajo academico y no un modelo listo para produccion.

La relevancia es limitada fuera del ambito docente: se trata de un detector de dos clases con un dataset muy pequeno (147 imagenes) y metricas modestas (mAP@0.5 de 0,648 en validacion y 0,712 en test). Su interes practico radica en servir como ejemplo de pipeline de entrenamiento YOLO con seguimiento en Weights & Biases y publicacion en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, `best.pt`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de YOLO11n, un detector de objetos de una sola etapa basado en una red neuronal convolucional con cabecera de prediccion ancla-libre. La variante "n" (nano) es la mas pequena de la familia YOLO11, disenada para inferencia de baja latencia. La tarea es deteccion de dos clases: `durian` y `jackfruit`.

El entrenamiento consistio en 50 epocas sobre el dataset Roboflow `durian-jackfruit-iti121` v1, compuesto por 147 imagenes declaradas como fotogramas extraidos de YouTube. No se especifica en la informacion disponible el numero de tokens (no aplica), la composicion detallada del split, ni si se aplicaron tecnicas de aumento de datos mas alla de las predeterminadas de Ultralytics. El run de entrenamiento esta registrado en Weights & Biases con el identificador `baseline-yolo11n-50ep_20261212_032202`, y el artefacto de origen es `run_baseline-yolo11n-50ep_20261212_032202_model` v0. No se menciona uso de RLHF ni DPO (no aplica a este tipo de modelo).

## Capacidades

- Deteccion de objetos en imagenes para dos clases: `durian` y `jackfruit`.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuacion de confianza por deteccion.
- Inferencia sobre imagenes individuales o lotes mediante el pipeline de Ultralytics YOLO.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion y conteo de frutas en lineas de envasado: el modelo puede detectar y contar durianes y jackfruits en imagenes de camara industrial, aunque su mAP@0.5 de 0,712 en test limita su uso a entornos controlados.
- Prototipado academico de pipelines de vision: sirve como ejemplo reproducible de entrenamiento YOLO con seguimiento en W&B y publicacion en Hugging Face para asignaturas de IA.
- Etiquetado asistido (pre-anotacion): las detecciones del modelo pueden usarse como borrador inicial para acelerar el etiquetado manual de nuevos datasets de frutas.
- Demostraciones de deteccion en tiempo real: al ser la variante nano, puede ejecutarse en dispositivos de borde para pruebas de concepto en ferias o clases.
- Verificacion de calidad en inventario de frutas: en un entorno de almacen controlado, podria apoyar la comprobacion de presencia de cada tipo de fruta en una imagen.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato `.pt`, puede reutilizarse como punto de partida para ampliar clases o mejorar el dataset con mas imagenes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@0.5 (validacion) | 0,648 |
| mAP@0.5 (test) | 0,712 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un detector de objetos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de YOLO11n (variante nano), la huella es reducida y cabe en GPUs de consumo, aunque no se proporciona una cifra concreta.
- GPU recomendadas: no disponible en la informacion; por el tamano del modelo, una RTX 4090 o incluso GPUs de gama media serian suficientes, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente si, al ser la variante nano, aunque no se aporta medicion.
- Opciones de despliegue: Ultralytics YOLO (PyTorch), exportacion a ONNX/TensorRT segun el soporte estandar de Ultralytics (no confirmado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores ni con otras variantes de YOLO11.

## Limitaciones y advertencias

- Modelo de prueba ("TRIAL"): el autor indica explicitamente que no es la entrega final y que la version definitiva se publicara por separado.
- Dataset muy pequeno (147 imagenes), lo que aumenta el riesgo de sobreajuste y de baja generalizacion a condiciones de iluminacion, angulo o fondo distintas.
- Metricas modestas (mAP@0.5 de 0,648 en validacion y 0,712 en test), insuficientes para la mayoria de aplicaciones de produccion.
- Solo dos clases (`durian`, `jackfruit`); no detecta otras frutas ni objetos.
- Origen de datos declarado como fotogramas de YouTube, sin informacion sobre licencias de las imagenes originales.
- No se documentan sesgos especificos, pero el dataset reducido y de una unica fuente implica un sesgo de dominio claro.
- Licencia Apache 2.0 permite uso comercial, pero el estado de prueba y el rendimiento limitado desaconsejan su uso en produccion sin reentrenamiento.
- No se especifican requisitos de hardware ni formato de exportacion alternativo, lo que complica el despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hohadiwinata/4286349U-trial-durian-jackfruit
- Run de Weights & Biases: https://wandb.ai/hohadiwinata-nanyang-polytechnic/iti121-assignment2/runs/baseline-yolo11n-50ep_20261212_032202
- Dataset Roboflow: `durian-jackfruit-iti121` v1 (referencia en la model card, sin URL directa disponible)
