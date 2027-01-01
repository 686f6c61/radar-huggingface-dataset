# aaryan090606/hinglish-sentiment

## Resumen

`hinglish-sentiment` es un modelo de clasificacion de texto derivado de `l3cube-pune/hing-roberta` (XLM-RoBERTa adaptado a hindi romanizado) y ajustado por el usuario `aaryan090606` para analisis de sentimiento en Hinglish, es decir, hindi escrito con alfabeto latino mezclado con ingles. Clasifica cada texto en tres etiquetas: negative, neutral y positive. Resuelve un problema habitual en el procesamiento del lenguaje natural para redes sociales en India: los modelos entrenados solo en hindi (devanagari) o solo en ingles rinden mal ante texto code-mixed, y el Hinglish es la lengua franca de una parte enorme del trafico en Twitter/X.

El modelo tiene 278.045.955 parametros (arquitectura XLM-RoBERTa base) y se ha ajustado con unos 13.000 tweets del dataset `sameerchoudhary67/SentiMixHinglishClassification`, procedente de SemEval-2020 Task 9. En 2.970 tweets de test alcanza un macro F1 de 0,739, frente a 0,686 de un baseline TF-IDF con regresion logistica y 0,735 de Gemini 3.5 Flash-Lite con 24 ejemplos; la diferencia con Gemini es demasiado pequena para declarar un ganador. Se distribuye en safetensors y en ONNX cuantizado a 8 bits (280 MB) para CPU y navegador, bajo licencia CC BY 4.0.

Su relevancia es practica: ofrece una alternativa ligera, desplegable en local y con licencia permisiva para monitorizacion de sentimiento en Hinglish, sin depender de APIs de terceros. La ventana de contexto no esta documentada en la model card, pero al derivar de XLM-RoBERTa base el limite habitual es de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base_model `l3cube-pune/hing-roberta`) |
| Parametros totales | 278.045.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (XLM-RoBERTa base: 512 tokens) |
| Tipos de cuantizacion | ONNX cuantizado a 8 bits (`onnx/model_quantized.onnx`, 280 MB) |
| Idiomas soportados | hi, en (Hinglish: hindi romanizado mezclado con ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Es un encoder transformer tipo XLM-RoBERTa con cabeza de clasificacion de secuencia de tres clases. El punto de partida es `l3cube-pune/hing-roberta`, un modelo de L3Cube Pune entrenado sobre hindi romanizado y datos code-mixed. El ajuste fino se hizo sobre aproximadamente 13.000 tweets Hinglish durante 4 epocas, con tasa de aprendizaje 2e-5, tamano de lote 32 y semilla 42, en una unica GPU gratuita de Kaggle. La tasa de aprendizaje y el numero de epocas se seleccionaron sobre el conjunto de validacion.

El dataset de origen es `sameerchoudhary67/SentiMixHinglishClassification` (CC BY 4.0), derivado de SemEval-2020 Task 9 (Patwa et al., 2020). Segun la model card, el corpus solo conserva tweets en los que ambos anotadores coincidieron en la etiqueta, lo que homogeneiza las etiquetas pero probablemente facilita el aprendizaje respecto a comentarios reales. En preprocesado, los nombres se sustituyen por `@USER` y los enlaces por `HTTPURL`; el usuario debe aplicar la misma normalizacion en inferencia. No se documenta uso de RLHF ni DPO, en linea con una tarea supervisada de clasificacion.

## Capacidades

- Clasificacion de sentimiento en tres clases (negative, neutral, positive) sobre texto Hinglish.
- Procesamiento de texto code-mixed hindi romanizado e ingles en el mismo enunciado.
- Inferencia ligera en CPU mediante el modelo ONNX cuantizado a 8 bits (280 MB), pensado para navegador.
- Compatible con el pipeline `text-classification` de Transformers y con text-embeddings-inference / endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Monitorizacion de marca en redes sociales: clasificacion por lotes de menciones en Hinglish para agregar sentimiento diario; el modelo esta ajustado precisamente al registro de Twitter/X.
- Analisis de opinion en encuestas y formularios abiertos: procesar respuestas cortas de usuarios indios que escriben en Hinglish, con coste marginal cero al ejecutarse en local.
- Investigacion en NLP code-mixed: replicar o ampliar SemEval-2020 Task 9 usando el modelo como linea base reproducible en una GPU de consumo.
- Filtrado previo de contenido en plataformas comunitarias: separar mensajes negativos para revision humana en canales de soporte o foros, siempre con validacion humana posterior.
- Clasificacion en el navegador: el ONNX de 8 bits (280 MB) permite inferencia local en aplicaciones web sin enviar texto del usuario a servicios externos.
- Prototipado academico: evaluar el efecto de tecnicas de cuantizacion sobre macro F1 comparando el modelo completo y la version ONNX sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Evaluacion sobre 2.970 tweets de test no usados ni en entrenamiento ni en ajuste de hiperparametros:

| Modelo | Macro F1 |
|---|---|
| `aaryan090606/hinglish-sentiment` | 0,739 |
| `aaryan090606/hinglish-sentiment`, version pequena ONNX (280 MB) | 0,732 |
| Gemini 3.5 Flash-Lite con 24 ejemplos | 0,735 |
| Baseline TF-IDF + regresion logistica | 0,686 |

La model card indica que la diferencia con Gemini 3.5 Flash-Lite es demasiado pequena para determinar cual es superior; los resultados completos, con intervalos de confianza al 95 % y el resto de comparaciones, estan en el repositorio de GitHub referenciado. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar porque el modelo no tiene capacidades generativas generales.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: alrededor de 0,6 GB de pesos (278 M de parametros) mas overhead de activaciones, en torno a 1-1,5 GB para secuencias de 512 tokens.
- Version ONNX cuantizada a 8 bits: 280 MB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). En la practica, el modelo es sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo, incluso en Android/iOS mediante ONNX Runtime y en navegador con ONNX Runtime Web.
- Despliegue: pipeline de Transformers, ONNX Runtime, text-embeddings-inference y endpoints compatibles de Hugging Face. No se menciona compatibilidad con vLLM ni llama.cpp (no aplica a un encoder de clasificacion de este tamano).
- Latencia y throughput: no disponibles de forma sistematica; la model card solo indica que la version cuantizada se probo en un Apple M3 y que las puntuaciones pueden variar ligeramente segun el procesador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (mismo test) | Licencia |
|---|---|---|---|---|
| `aaryan090606/hinglish-sentiment` | 278 M | no disponible (512 en XLM-R base) | 0,739 | CC BY 4.0 |
| `aaryan090606/hinglish-sentiment` ONNX 8 bits | 278 M (cuantizado, 280 MB) | no disponible | 0,732 | CC BY 4.0 |
| Gemini 3.5 Flash-Lite (few-shot, 24 ejemplos) | no disponible (API cerrada) | no disponible | 0,735 | propietaria |
| Baseline TF-IDF + regresion logistica | no aplica | no aplica | 0,686 | segun implementacion |
| `l3cube-pune/hing-roberta` (modelo base sin ajuste) | 278 M | 512 | no disponible en el mismo test | CC BY 4.0 |

Los dos modelos L3Cube comparten tamano y licencia: el ajuste fino de `aaryan090606` aporta la cabeza de tres clases y una mejora no documentada frente al base (la model card no reporta el F1 del base en el mismo test). Frente a Gemini 3.5 Flash-Lite, el modelo abierto iguala aproximadamente el rendimiento con un coste por inferencia esencialmente nulo y sin enviar datos a un tercero.

## Limitaciones y advertencias

- Entrenado exclusivamente con tweets, muchos sobre politica: el rendimiento puede degradarse en otros generos (criticas de productos, correos, chats de soporte).
- El dataset solo incluia tweets con acuerdo entre anotadores, por lo que los comentarios reales son probablemente mas dificiles de clasificar.
- En una revision de 100 errores, el sarcasmo y los sentimientos mezclados aparecieron entre las causas principales de fallo.
- Aproximadamente una cuarta parte de una muestra de tweets no era Hinglish en absoluto, lo que introduce ruido en el entrenamiento.
- La confianza de salida no equivale a la probabilidad de acierto; no usarla como umbral de decision sin calibracion.
- La version ONNX cuantizada se probo en un Apple M3; las puntuaciones pueden variar ligeramente en otros procesadores.
- La model card advierte explicitamente contra su uso para juzgar, clasificar o monitorizar a personas individuales.
- Licencia CC BY 4.0: uso comercial permitido con atribucion (autor, dataset SentiMixHinglishClassification y modelo base hing-roberta de L3Cube Pune).
- No indicado para tareas generativas ni para idiomas distintos del hindi romanizado/ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaryan090606/hinglish-sentiment
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/aaryan090606/hinglish-sentiment
- Codigo, tests y resultados: https://github.com/aaryan-codes56/hinglish-sentiment-model
- Resultados detallados: https://github.com/aaryan-codes56/hinglish-sentiment-model/blob/main/results/test.md
- Modelo base: https://huggingface.co/l3cube-pune/hing-roberta
- Dataset: https://huggingface.co/datasets/sameerchoudhary67/SentiMixHinglishClassification
- Paper SemEval-2020 Task 9: https://aclanthology.org/2020.semeval-1.100/
