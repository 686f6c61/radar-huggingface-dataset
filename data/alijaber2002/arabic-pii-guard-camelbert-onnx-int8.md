# AliJaber2002/arabic-pii-guard-camelbert-onnx-int8

## Resumen

Arabic PII Guard es un modelo de clasificación de tokens (NER) basado en CAMeLBERT Mix, desarrollado por AliJaber2002, diseñado para detectar datos personales (PII) en texto en árabe, inglés y texto mixto árabe/inglés. El modelo se ha exportado a ONNX y cuantizado a INT8, lo que permite ejecutarlo en CPU mediante ONNX Runtime sin necesidad de GPU.

El modelo forma parte de un sistema híbrido: por un lado, esta pieza de NER basada en transformers se encarga de entidades que requieren contexto (nombres, direcciones, organizaciones); por otro, un conjunto de reglas cubre números estructurados (teléfonos, IBAN, identificadores nacionales). El código completo, las reglas y un servicio FastAPI están disponibles en un repositorio de GitHub independiente.

Su relevancia radica en cubrir una necesidad poco atendida: la detección de PII en árabe con un modelo ligero (repo de 0,1 GB, cuantizado a INT8) que puede desplegarse en entornos con recursos limitados. No obstante, el propio autor advierte que los datos de entrenamiento son exclusivamente sintéticos y que las métricas de evaluación provienen de un conjunto generado por IA, por lo que la precisión en datos reales probablemente sea inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (CAMeLBERT Mix), token classification |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length en label_map.json; stride 64) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de MatMul, embedding lookup y Gemm) |
| Idiomas soportados | arabe (ar), ingles (en), texto mixto arabe/ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en CAMeL-Lab/bert-base-arabic-camelbert-mix, exportado a ONNX y cuantizado dinámicamente a INT8. Predice etiquetas BIO (24 etiquetas en total: `B-` e `I-` por cada tipo, más `O`) sobre 12 tipos de entidad: `PERSON`, `SA_NATIONAL_ID`, `IQAMA`, `PHONE`, `EMAIL`, `IBAN`, `VAT_NUMBER`, `CR_NUMBER`, `NATIONAL_ADDRESS`, `DATE_OF_BIRTH`, `CARD_NUMBER` y `ORG` (opcional y excluido de las métricas principales).

El entrenamiento se realizó exclusivamente con datos sintéticos generados mediante un script (`python -m data.generator --n 30000 --seed 42`) con nombres, números y direcciones inventados. No se utilizaron datos personales reales ni datos gold durante el entrenamiento. El entrenamiento se ejecutó en Kaggle con una GPU T4. El autor advierte explícitamente de que las métricas sintéticas no son evidencia de precisión en el mundo real. Los ajustes de inferencia (normalización activada, `max_length` 256, `stride` 64) están definidos en `label_map.json`.

## Capacidades

- Detección de 12 tipos de entidades PII en texto árabe, inglés y mixto: personas, identificadores nacionales saudíes, iqama, teléfono, email, IBAN, número de IVA, número de registro mercantil, dirección nacional, fecha de nacimiento, número de tarjeta y organización.
- Clasificación de tokens con etiquetado BIO (24 etiquetas).
- Normalización de texto configurable en la inferencia.
- Ejecución en CPU mediante ONNX Runtime, sin requisito de GPU.
- Integración con un sistema híbrido de reglas para números estructurados (el modelo por sí solo no cubre esos patrones).
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni visión; es exclusivamente un clasificador de tokens.

## Casos de uso

- Redacción y anonimización previa a compartir documentos: el modelo señala posibles PII en texto árabe/inglés antes de enviar contenido a terceros, aunque el autor advierte de que no elimina nada y que las omisiones permanecen en la salida, por lo que requiere revisión humana.
- Cumplimiento normativo en atención al cliente: detección de identificadores nacionales, IBAN, teléfonos y emails en transcripciones o tickets para marcar datos sensibles antes de almacenarlos o auditarlos.
- Procesamiento de formularios y correos en árabe: extracción de entidades como nombre, dirección nacional y fecha de nacimiento en texto no estructurado, combinando el NER con las reglas del sistema híbrido.
- Enmascarado en pipelines de datos para entrenamiento: filtrado de PII en corpus árabes antes de usarlos en el entrenamiento de otros modelos, ejecutándose en CPU sin infraestructura GPU.
- Servicio de API en contenedor con recursos limitados: el sistema híbrido completo se ha probado en Docker con un límite de 512 MiB (pico de RSS de 328 MB), adecuado para despliegues pequeños o entornos on-premise.
- Moderación de contenido en plataformas con usuarios arabófonos: marcado de mensajes que contienen datos personales para su revisión o tratamiento conforme a políticas internas.
- Análisis de registros y logs en árabe/inglés mixto: detección de PII en logs de aplicaciones antes de exportarlos a sistemas de monitorización o analítica.

## Benchmarks y rendimiento

Evaluación sobre gold v1 (300 frases y 200 negativos, en cuatro slices: MSA, dialecto saudí, inglés y mixto). El autor advierte de que gold v1 fue escrito por una IA (Claude), no anotado por humanos, y que el modelo se seleccionó e inspeccionó sobre este mismo conjunto, por lo que las cifras no son prueba independiente de precisión real.

| Sistema (INT8, 11 tipos requeridos) | Match | Precision | Recall | F1 |
|---|---|---|---|---|
| Híbrido (reglas + NER) | strict, micro | 0.888 [0.850, 0.921] | 0.890 [0.851, 0.924] | 0.889 [0.856, 0.920] |
| Híbrido (reglas + NER) | partial, micro | 0.926 [0.899, 0.952] | 0.929 [0.899, 0.955] | 0.927 [0.902, 0.948] |
| Solo NER | strict, micro | 0.808 [0.754, 0.857] | 0.837 [0.794, 0.873] | 0.822 [0.775, 0.859] |
| Solo NER | partial, micro | 0.880 [0.836, 0.920] | 0.911 [0.881, 0.939] | 0.895 [0.864, 0.921] |

Falsas alarmas en frases limpias:

| Sistema | Spans marcados por 1.000 | Proporción de frases marcadas |
|---|---|---|
| Híbrido | 75.0 [40.0, 110.0] | 0.075 [0.040, 0.110] |
| Solo NER | 110.0 [55.0, 165.1] | 0.085 [0.050, 0.125] |

Recall estricto por tipo del sistema híbrido (spans gold entre paréntesis; `*` indica menos de 30 spans):

| Tipo | Recall estricto | Tipo | Recall estricto |
|---|---|---|---|
| PERSON (118) | 0.771 [0.681, 0.855] | IQAMA * (17) | 0.941 [0.810, 1.000] |
| NATIONAL_ADDRESS * (22) | 0.727 [0.522, 0.900] | SA_NATIONAL_ID * (21) | 1.000 |
| ORG (35) | 0.457 [0.282, 0.618] | PHONE (55) | 1.000 |
| DATE_OF_BIRTH * (18) | 0.944 [0.818, 1.000] | EMAIL (30) | 1.000 |
| CR_NUMBER * (10) | 0.800 [0.500, 1.000] | IBAN * (18) | 1.000 |
| CARD_NUMBER * (17) | 1.000 | VAT_NUMBER * (11) | 1.000 |

Comparación INT8 frente a FP32 (solo NER, gold v1):

| Backend | Recall estricto micro | Recall estricto macro | Falsos positivos por 1k |
|---|---|---|---|
| FP32 | 0.858 [0.817, 0.895] | 0.859 [0.810, 0.905] | 120 [65, 180] |
| INT8 | 0.837 [0.794, 0.873] (-0.021) | 0.825 [0.774, 0.874] (-0.034) | 110 [55, 165] |

Rendimiento medido en un portátil Windows 11 (Intel i7-10510U, 4 hilos) y en Docker sobre el mismo portátil:

| Medición | Resultado |
|---|---|
| Portátil, latencia p50 INT8, entrada corta / media / larga (44 / 146 / 730 tokens) | 77 / 291 / 1703 ms |
| Portátil, pico de RSS INT8 (proceso aislado) | 216 MB |
| Docker, híbrido INT8, límite de 512 MiB, pico de RSS | 328 MB (ejecutó) |
| Docker, híbrido INT8, mediana ms corto / medio / largo | 81 / 151 / 1024 (aproximado: pocas ejecuciones, sin warm-up) |

No se han medido tiempos en Render ni en otros proveedores cloud. El objetivo de 512 MB para el servicio completo (servidor web, cliente de base de datos, vault) no está demostrado.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- Memoria RAM: pico de RSS de 216 MB para el proceso aislado INT8 en portátil; 328 MB para el sistema híbrido completo en Docker con límite de 512 MiB.
- GPU recomendadas: no aplica (inferencia en CPU). El entrenamiento se realizó en una GPU T4 de Kaggle.
- Cabe en cualquier equipo consumer: probado en un Intel i7-10510U de portátil con 4 hilos.
- Opciones de despliegue: ONNX Runtime (directo), servicio FastAPI del repositorio GitHub, contenedor Docker.
- Latencia estimada: 77 / 291 / 1703 ms (p50, entrada corta / media / larga) en portátil Windows 11; 81 / 151 / 1024 ms (mediana) en Docker sobre el mismo equipo. Los tiempos absolutos tienen una incertidumbre de decenas de por ciento.
- La salida INT8 depende de la CPU, por lo que conviene verificar el comportamiento en el hardware objetivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix es un BERT base para árabe con licencia y disponibilidad públicas en Hugging Face, pero no se han facilitado métricas comparativas de tareas de PII/NER entre ambos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| AliJaber2002/arabic-pii-guard-camelbert-onnx-int8 | no disponible | 256 tokens | Apache 2.0 | ONNX INT8 |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo probabilístico: puede omitir PII y marcar como PII texto que no lo es.
- Las omisiones permanecen en la salida: el modelo no elimina nada; es necesario revisar la salida antes de compartirla.
- Cobertura limitada: evaluado solo en MSA, dialecto saudí, inglés y texto mixto; otros dialectos y ruido de OCR no están cubiertos.
- Entrenamiento exclusivamente sintético: no se usaron datos reales ni gold; las métricas sintéticas no son evidencia de precisión en el mundo real.
- Evaluación no independiente: gold v1 fue escrito por una IA que había visto las plantillas sintéticas y los reconocedores de reglas; el modelo se seleccionó sobre ese mismo conjunto, por lo que las cifras reales probablemente sean inferiores.
- El modelo por sí solo no cubre números estructurados; debe combinarse con las reglas del sistema híbrido.
- La cuantización INT8 introduce una caída de recall estricto micro de 0.021 y macro de 0.034 frente a FP32, y la salida depende de la CPU.
- El objetivo de memoria de 512 MB para el servicio completo no está demostrado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El repositorio no incluye el modelo FP32, solo la variante INT8.

## Enlaces

- Hugging Face: https://huggingface.co/AliJaber2002/arabic-pii-guard-camelbert-onnx-int8
- Repositorio GitHub (código, reglas y servicio FastAPI): https://github.com/Ali-Jaber1/arabic-pii-guard
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
