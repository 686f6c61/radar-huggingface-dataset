# askulkarni/muril-scam-sms

## Resumen

askulkarni/muril-scam-sms es un modelo de clasificacion de texto obtenido mediante fine-tuning de google/muril-base-cased, un encoder BERT multilingue preentrenado especificamente para 17 lenguas indias. El modelo se ha ajustado para una tarea muy concreta: clasificar un SMS recibido en India en 11 categorias, una clase normal, una clase promocional y nueve tipologias de fraude (KYC, premio, empleo, prestamo, entrega, factura, inversion, bloqueo de cuenta y otros). Forma parte de la fase 2 del proyecto FraudShield y esta publicado con licencia MIT.

El interes del modelo es acotado pero claro: cubre un nicho (deteccion de estafas por SMS en contextos indios, con mezcla de ingles, hindi e hinglish) que los clasificadores genericos no tratan bien, y lo hace sobre una base ligera de 237 millones de parametros que puede ejecutarse en CPU o en una GPU de consumo sin problemas. La model card es transparente sobre el alcance: el autor indica explicitamente que no es apto para produccion.

La relevancia practica es la de un prototipo de investigacion reproducible. El conjunto de evaluacion son 61 mensajes de prueba escritos a mano, no datos reales, y el propio autor advierte de ello. Cualquier uso serio requeriria reentrenamiento con datos reales, validacion externa y calibracion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: google/muril-base-cased) |
| Parametros totales | 237.564.683 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base MuRIL usa 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | en, hi (y, por el entrenamiento, hinglish) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion sobre google/muril-base-cased, un encoder Transformer derivado de BERT con vocabulario y preentrenamiento adaptados a lenguas indias. La cabeza de clasificacion produce 11 etiquetas: `normal`, `promo`, `scam_kyc`, `scam_prize`, `scam_job`, `scam_loan`, `scam_delivery`, `scam_bill`, `scam_investment`, `scam_account_block` y `scam_other`.

El entrenamiento se realizo durante 10 epocas con learning rate 5e-5 y funcion de perdida ponderada por clase, sobre una GPU Kaggle T4. El conjunto de datos consta de 2.918 mensajes: mensajes normales del corpus UCI SMS Spam, mas estafas, promociones y negativos duros generados con un LLM. Los datos se limpiaron de formatos de enlace y de atajos del tipo `[OTP]`. El autor incluye un fichero `calibration.json` con un parametro de temperatura T = 0,68 obtenido por temperature scaling sobre el split de validacion, lo que permite recalibrar las probabilidades de salida. No se documenta uso de RLHF ni de DPO, algo esperable en un clasificador de este tamano.

## Capacidades

- Clasificacion de texto en 11 clases orientadas a fraude por SMS, con etiquetas especificas por tipologia de estafa.
- Deteccion de mensajes normales y promocionales, no solo de fraude, lo que reduce falsos positivos frente a un clasificador binario.
- Cobertura de ingles, hindi e hinglish, util para el contexto de telefonia movil en India.
- Salida de probabilidades calibrables mediante el fichero de temperature scaling incluido en el repositorio.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision ni de audio.
- No es un modelo conversacional: no mantiene dialogos multi-turno.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajeria: el modelo puede clasificar cada mensaje entrante en una de las 11 categorias antes de entregarlo al usuario, con la ventaja de distinguir promociones legitimas de estafas de premio o empleo.
- Prototipado de sistemas antifraude en fintech india: sirve como linea base rapida para comparar contra reglas heuristicas o modelos mas grandes, dado su tamano reducido y su licencia MIT.
- Investigacion academica sobre deteccion de fraude en hinglish: el modelo y su dataset documentado permiten reproducir el experimento y medir el efecto del desbalance de clases con perdida ponderada.
- Etiquetado asistido de corpus: las probabilidades calibradas permiten priorizar mensajes para revision humana en un flujo de anotacion activa.
- Clasificacion en dispositivos con recursos limitados: con 237 millones de parametros y pesos safetensors, cabe en CPU y en GPUs de consumo, lo que facilita despliegues edge en entornos con poca infraestructura.
- Modulo de alertas en aplicaciones de banca movil: integrado como clasificador previo, puede marcar mensajes de tipo `scam_kyc` o `scam_account_block` para mostrar un aviso al usuario antes de que interactue con un enlace.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Macro-F1 | 0,941 | 61 mensajes de prueba escritos a mano (placeholders, no reales) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato es el macro-F1 sobre un conjunto de test muy pequeno y sintetico, por lo que no debe interpretarse como una estimacion fiable de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB (237 millones de parametros a 4 bytes por parametro, mas overhead de activaciones y tokenizador).
- VRAM estimada en fp16: aproximadamente 0,5 GB, holgadamente dentro de cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una T4, una RTX 3060 o incluso una GTX 1650 son suficientes. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer de los ultimos diez anos.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque para un encoder de este tamano un simple endpoint FastAPI con transformers suele ser suficiente). llama.cpp y Ollama no aplican porque no es un modelo generativo con pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por mensaje en GPU y de decenas de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| askulkarni/muril-scam-sms | 237,6 M | no disponible | Clasificacion de SMS de fraude (11 clases) | MIT | Hugging Face |
| google/muril-base-cased | 237,6 M | 512 tokens (segun documentacion del modelo base) | Representaciones multilingues para lenguas indias | Apache 2.0 | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 tokens | Representaciones multilingues genericas | Apache 2.0 | Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens | Representaciones multilingues | MIT | Hugging Face |

La comparativa es limitada porque no se han identificado en la informacion disponible otros clasificadores publicos de fraude por SMS en hinglish con los que contrastar directamente. Los modelos listados son alternativas de base, no clasificadores equivalentes.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es apto para produccion.
- El conjunto de evaluacion son 61 mensajes placeholder escritos a mano, no mensajes reales; el macro-F1 de 0,941 no es una medida fiable de generalizacion.
- El conjunto de entrenamiento (2.918 mensajes) es pequeno y contiene estafas generadas por un LLM, lo que puede introducir un sesgo de estilo que no refleje el fraude real.
- Riesgo de alucinacion de etiquetas: al ser un clasificador, no genera texto, pero puede asignar con alta confianza una categoria incorrecta en mensajes fuera de distribucion (por ejemplo, SMS en otras lenguas o con jerga regional no representada).
- Cobertura linguistica limitada a ingles, hindi e hinglish; no se ha validado en otras lenguas indias ni en variantes regionales.
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio del dataset entre clases.
- La licencia MIT permite uso comercial, pero el autor advierte contra el despliegue en produccion; conviene respetar esa advertencia y validar con datos propios antes de cualquier uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/askulkarni/muril-scam-sms
- Modelo base: https://huggingface.co/google/muril-base-cased
- Repositorio del proyecto FraudShield: https://github.com/Anjalik112/fraudshield
- Demo en vivo: https://anjalik112.github.io/#lab-fraud
- Dataset UCI SMS Spam (fuente de mensajes normales): https://archive.ics.uci.edu/dataset/228/sms+spam+collection
