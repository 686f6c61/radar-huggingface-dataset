# DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment

## Resumen

Llama-3.2-3B-FinSight-Sentiment es un adaptador QLoRA (PEFT) publicado por DhruvChotalia sobre el modelo base meta-llama/Llama-3.2-3B-Instruct, disenado para clasificar publicaciones breves de noticias financieras en ingles en tres etiquetas: Bearish, Bullish o Neutral. Forma parte del proyecto de portafolio FinSight y se distribuye como pesos de adaptador en formato safetensors (0,1 GB de repositorio), no como modelo completo.

El problema que aborda es el analisis de sentimiento financiero de baja latencia sobre textos cortos tipo Twitter, un caso donde los modelos de lenguaje en zero-shot y few-shot rinden por debajo de baselines clasicos de machine learning. Segun la model card, el ajuste fino eleva la precision de 52,0 % (sin ejemplos) y 66,9 % (con 6 ejemplos en el prompt) hasta 91,6 %, superando claramente a un baseline TF-IDF + regresion logistica (80,2 %) sobre 2.333 publicaciones reservadas.

Es relevante porque demuestra que un ajuste QLoRA de coste muy bajo (38,8 minutos en una unica GPU Kaggle T4, 2 epocas sobre 8.913 publicaciones) basta para convertir un modelo de 3B en un clasificador de sentimiento competitivo para un nicho concreto, con un macro-F1 de 0,894.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA/QLoRA (PEFT) |
| Parametros totales | Modelo base de 3B; el adaptador LoRA tiene rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre meta-llama/Llama-3.2-3B-Instruct mediante QLoRA con cuantizacion 4-bit NF4. El entrenamiento se realizo durante 2 epocas sobre 8.913 publicaciones financieras cortas del dataset zeroshot/twitter-financial-news-sentiment, con una tasa de aprendizaje de 0,0002, en una unica GPU Kaggle T4 y un tiempo total de 38,8 minutos. El repositorio declara la libreria peft y un tamano de 0,1 GB, coherente con un adaptador y no con los pesos completos.

La inferencia se plantea con un mensaje de sistema fijo en ingles ("You label the sentiment of financial news posts for investors. Answer with one word: Bearish, Bullish or Neutral.") y la publicacion como mensaje de usuario; la fecha de la plantilla de chat de Llama se fijo en el 1 de enero de 2026. La model card no detalla si hubo RLHF, DPO, decodificacion especulativa u otras innovaciones tecnicas mas alla del propio ajuste QLoRA.

## Capacidades

- Clasificacion de sentimiento financiero en tres clases (Bearish, Bullish, Neutral) sobre publicaciones breves en ingles.
- Respuesta restringida a una sola palabra, lo que facilita el parseo y el uso en pipelines automaticos.
- Ajuste de bajo coste sobre Llama 3.2 3B Instruct: hereda las capacidades base del modelo Instruct, aunque el adaptador esta especializado en la tarea de clasificacion.
- Inferencia en ingles unicamente; no se declara soporte multilingue.
- No se documenta tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion proporcionada.
- No se documenta capacidad de vision ni audio.

## Casos de uso

- Clasificacion masiva de tuits y titulares financieros: el adaptador etiqueta cada publicacion en una palabra, lo que permite procesar volumenes elevados con un modelo de 3B en lugar de uno mucho mayor.
- Monitorizacion de sentimiento de mercado en tiempo casi real: con 91,6 % de precision sobre publicaciones cortas, se puede alimentar un panel que agregue senal Bullish/Bearish por ticker o sector.
- Filtrado previo en pipelines de noticias: usar el adaptador como primera etapa para descartar o priorizar publicaciones antes de un analisis mas profundo con un modelo mayor.
- Senal auxiliar para estrategias cuantitativas: integrar el macro-F1 de 0,894 como feature en modelos de prediccion, siempre con validacion fuera de muestra.
- Investigacion academica sobre ajuste eficiente: reproducir el experimento (QLoRA rango 16, 4-bit NF4, 38,8 minutos en una T4) como referencia de coste-rendimiento frente a baselines TF-IDF.
- Deteccion de cambios de tono en cuentas de noticias financieras: ejecutar el adaptador periodicamente sobre los ultimos posts de una lista de cuentas para detectar giros hacia sentimiento negativo.
- Clasificacion por lotes en entornos con presupuesto limitado: el adaptador de 0,1 GB cabe en GPUs de gama media y puede ejecutarse sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.333 publicaciones reservadas, con eliminacion de las que aparecian en el conjunto de entrenamiento:

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| Siempre Neutral | 65,5 % | 0,264 |
| Llama 3.2 3B, sin ejemplos | 52,0 % | 0,544 |
| Llama 3.2 3B, 6 ejemplos en el prompt | 66,9 % | 0,657 |
| TF-IDF + regresion logistica | 80,2 % | 0,744 |
| Llama 3.2 3B, fine-tuned (este adaptador) | 91,6 % | 0,894 |

La model card reporta un intervalo del 95 % para la ganancia de macro-F1 sobre el mejor baseline (TF-IDF + regresion logistica) de +0,131 a +0,171. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- Entrenamiento: segun la model card, una unica GPU Kaggle T4 con cuantizacion 4-bit NF4 durante 38,8 minutos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo de 3B, el requisito depende de la cuantizacion del modelo base (no especificada).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la model card, aunque el modelo base es de 3B y el adaptador ocupa 0,1 GB; la huella real depende de la cuantizacion elegida para el modelo base.
- Opciones de despliegue: no se indican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; la libreria declarada es peft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-FinSight-Sentiment (adaptador QLoRA) | 3B base + LoRA rango 16 | No disponible | 91,6 % accuracy / 0,894 macro-F1 | llama3.2 | Hugging Face, 0 descargas, 0 likes |
| Llama 3.2 3B Instruct con 6 ejemplos en el prompt | 3B | No disponible | 66,9 % accuracy / 0,657 macro-F1 | llama3.2 | Hugging Face (meta-llama/Llama-3.2-3B-Instruct) |
| TF-IDF + regresion logistica | No aplica (modelo clasico) | No aplica | 80,2 % accuracy / 0,744 macro-F1 | No disponible | Baseline local |
| Otros modelos de sentimiento financiero | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado unicamente con publicaciones cortas de noticias financieras en ingles procedentes de Twitter; no se recomienda para documentos largos ni para otros idiomas.
- La model card del dataset no especifica quien asigno las etiquetas ni con que metodologia, lo que impide evaluar la fiabilidad del ground truth.
- Las etiquetas de sentimiento no constituyen asesoramiento financiero.
- Riesgo de alucinacion: el modelo puede emitir etiquetas fuera del conjunto {Bearish, Bullish, Neutral} si no se controla la decodificacion; la model card no documenta tecnicas de mitigacion.
- La fecha de la plantilla de chat de Llama se fijo en el 1 de enero de 2026; conviene revisar si esa fijacion afecta a la reproducibilidad en produccion.
- Licencia llama3.2: el uso esta sujeto a la Llama 3.2 Community License, con requisitos de atribucion y condiciones para uso comercial que deben revisarse.
- El repositorio no tiene descargas ni likes registrados (datos de la fecha de consulta), por lo que no hay evidencia de validacion por parte de terceros.
- No se documenta longitud de contexto, cuantizaciones de inferencia ni benchmarks generales, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DhruvChotalia/Llama-3.2-3B-FinSight-Sentiment
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
