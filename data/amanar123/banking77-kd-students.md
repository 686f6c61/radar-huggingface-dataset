# Amanar123/banking77-kd-students

## Resumen

Banking77 KD Students es un repositorio de Hugging Face publicado por el usuario Amanar123 que agrupa seis modelos estudiantes destilados para clasificación de intenciones sobre el conjunto de datos Banking77 (77 intenciones de banca en inglés). El proyecto es un estudio académico (asignatura CS 351 NLP, ENSA-Te, tutorizado por el Dr. Anass Belcaid) cuyo objetivo es medir cuánto conocimiento puede transferirse de modelos grandes a modelos muy pequenos mediante destilacion de conocimiento (knowledge distillation).

Los estudiantes son dos arquitecturas encoder/GPT de escala diminuta: BERT-Mini (11,2 millones de parametros, derivado de `google/bert_uncased_L-4_H-256_A-4`) y Mint (7,3 millones de parametros, un GPT minusculo preentrenado desde cero por los autores). Los profesores empleados en el entrenamiento fueron Qwen3-8B (7,57B, ajustado con QLoRA) y DeBERTa-v3-large (435M, ajuste completo). El repositorio contiene únicamente las seis variantes entrenadas con solo 10 ejemplos por intencion, que es el escenario donde la destilacion produce las mejoras mas grandes.

Es relevante porque demuestra, con metricas concretas, que la destilacion de un modelo de 7,5B hacia un modelo de 7,3M (unas 1.000 veces menor) eleva la precision de clasificacion en 5,3 puntos porcentuales en regimen de pocos datos, lo que resulta de interes para sistemas de enrutamiento de consultas y clasificadores de intenciones de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (BERT-Mini) y GPT diminuto (Mint); estudiantes derivados de `google/bert_uncased_L-4_H-256_A-4` y `Amanar123/mint-7m` |
| Parametros totales | 11,2 M (BERT-Mini) / 7,3 M (Mint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio aloja seis checkpoints organizados en dos carpetas (`baselines/` y `kd/`) para cada uno de los dos estudiantes. BERT-Mini es un encoder transformer de 4 capas, 256 dimensiones de oculto y 4 cabezas de atencion heredado de `google/bert_uncased_L-4_H-256_A-4`. Mint es un GPT de 7,3 millones de parametros preentrenado desde cero por los autores del estudio, publicado como `Amanar123/mint-7m`.

El proceso de entrenamiento fue: primero se ajustaron los profesores (Qwen3-8B con QLoRA y DeBERTa-v3-large con ajuste completo) sobre Banking77, alcanzando ambos en torno al 94 % de precision en test; despues se guardaron sus distribuciones sobre las 77 intenciones para cada mensaje de entrenamiento; finalmente se entrenaron los estudiantes dos veces, una solo con las etiquetas duras (baseline) y otra con etiquetas y las probabilidades del profesor (destilacion). Los resultados publicados corresponden a la media de 3 ejecuciones de entrenamiento, y los checkpoints almacenados son de una ejecucion concreta (semilla 42) con solo 10 ejemplos por intencion.

## Capacidades

- Clasificacion de texto en una de las 77 intenciones del dataset Banking77 (por ejemplo, `cash_withdrawal_charge`, `card_arrival`, `balance_not_updated_after_bank_transfer`, etc.).
- Salida de puntuaciones/probabilidades sobre las 77 clases mediante la cabeza de `text-classification`.
- Inferencia en ingles sobre mensajes cortos de atencion bancaria.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio segun la informacion disponible.
- No dispone de modo thinking ni capacidades generativas abiertas: son clasificadores discriminativos.

## Casos de uso

- Enrutamiento de consultas en un chatbot bancario: dado un mensaje del cliente en ingles, devolver directamente la etiqueta de intencion entre 77 clases para dirigirlo al flujo correcto de atencion, con coste de inferencia minimo gracias a 7-11 M de parametros.
- Filtrado previo en pipelines de clasificacion mas costosos: usar el estudiante como primera etapa para decidir que mensajes requieren un LLM mayor, reduciendo el consumo de GPU.
- Clasificacion en dispositivos perifericos o edge: los 7,3 M de Mint permiten ejecutar el modelo en CPU, movil o entornos embebidos donde un transformer grande no cabe.
- Anotacion semiautomatica de tickets historicos: aplicar el clasificador a grandes volumenes de conversaciones para poblar etiquetas de intencion y reducir el trabajo manual.
- Prototipado academico de tecnicas de destilacion: servir como baseline reproducible de KD con el codigo del repositorio de GitHub para experimentar con nuevos profesores o esquemas de datos limitados.
- Monitorizacion de calidad y clasificacion de reclamaciones en tiempo real: procesar lotes masivos de mensajes para generar cuadros de mando por tipo de intencion a coste casi nulo.

## Benchmarks y rendimiento

Precision en test sobre Banking77 para los checkpoints publicados (10 ejemplos por intencion, ejecucion con semilla 42):

| Carpeta | Estudiante | Profesor | Precision en test |
|---|---|---|---|
| `baselines/bert_mini` | BERT-Mini | ninguno | 73,1 % |
| `kd/bert_mini_qwen` | BERT-Mini | Qwen3-8B | 77,7 % |
| `kd/bert_mini_deberta` | BERT-Mini | DeBERTa-v3-large | 75,9 % |
| `baselines/mint` | Mint | ninguno | 74,2 % |
| `kd/mint_qwen` | Mint | Qwen3-8B | 79,7 % |
| `kd/mint_deberta` | Mint | DeBERTa-v3-large | 77,2 % |

Segun la model card, con todos los datos el mejor estudiante (Mint destilado de Qwen3-8B) llega al 92,1 %, 1,6 puntos por debajo de su profesor (en torno al 94 %); la ganancia media de destilacion es de 5,3 puntos con 10 ejemplos por intencion y de 0,8 puntos con todos los datos. No se publican otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de los 100-200 MB en fp32 para los dos estudiantes (7-11 M de parametros), y aun menor en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer actual; tambien cabe en CPU, Apple Silicon y dispositivos embebidos.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (RTX 3050 o superior, incluso integradas) y en CPU sin problema.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), servidores de inferencia como TGI o vLLM para batching (aunque el modelo es tan pequeno que el beneficio es marginal), y exportacion a ONNX o TorchScript para despliegues ligeros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se esperan latencias de milisegundos en CPU y microsegundos en GPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Banking77, 10 ej/intencion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mint + KD (Qwen3-8B) | 7,3 M | no disponible | 79,7 % | MIT | Hugging Face (`Amanar123/banking77-kd-students`) |
| BERT-Mini + KD (Qwen3-8B) | 11,2 M | no disponible | 77,7 % | MIT | Hugging Face (`Amanar123/banking77-kd-students`) |
| Qwen3-8B (profesor) | 7,57 B | no disponible | ~94 % | consultar model card de Qwen3 | Hugging Face |
| DeBERTa-v3-large (profesor) | 435 M | no disponible | ~94 % | MIT (segun DeBERTa-v3) | Hugging Face (`microsoft/deberta-v3-large`) |

La ventaja de los estudiantes es la eficiencia: aproximadamente 1.000 veces menos parametros que Qwen3-8B con una perdida de ~14 puntos en regimen de 10 ejemplos por intencion y ~1,6 puntos con todos los datos.

## Limitaciones y advertencias

- Solo comprenden mensajes bancarios en ingles; cualquier entrada en otro idioma o fuera del dominio recibira igualmente una de las 77 etiquetas (comportamiento no calibrado).
- La model card declara explicitamente que los modelos se construyeron para un estudio y no para produccion.
- Riesgo de alucinacion de etiqueta: al ser un clasificador cerrado, siempre asigna una intencion aunque la consulta no corresponda a ninguna, por lo que se recomienda umbral de confianza y clase de rechazo en produccion.
- Sesgos potenciales: desconocidos (no disponibles); los datos son mensajes sinteticos de `PolyAI/banking77` y pueden no reflejar la distribucion real de consultas.
- El repositorio almacena los checkpoints de una unica ejecucion (semilla 42); el rendimiento reportado puede variar ligeramente en otros entrenamientos.
- Los profesores no estan incluidos en el repositorio, solo los estudiantes; para reproducir el pipeline completo debe acudirse al repo de GitHub.
- No se han documentado requisitos especificos de version de `transformers` ni tests de robustez frente a entradas adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amanar123/banking77-kd-students
- Modelo base Mint: https://huggingface.co/Amanar123/mint-7m
- Modelo base BERT-Mini: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Repositorio de codigo y resultados: https://github.com/chaibs00/knowledge-distillation-for-efficient-intent-classification
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Autores en GitHub: https://github.com/Karima2003 , https://github.com/nabilachaou , https://github.com/chaibs00
- Tutor: https://github.com/anassBelcaid
