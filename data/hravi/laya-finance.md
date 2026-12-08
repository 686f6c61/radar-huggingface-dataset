# hravi/laya-finance

## Resumen

Laya-Finance es un modelo de clasificación de texto en inglés especializado en dominios financieros, desarrollado por el usuario hravi como un fine-tuning del modelo Laya (un encoder de decisiones basado en ModernBERT-large). Resuelve tareas de clasificación financiera mediante un formato de elección múltiple: sentimiento hacia el precio de una acción, tema, postura de bancos centrales, dirección de titulares, terminología financiera y estilo de trading. Con 421 millones de parámetros, se posiciona como una alternativa rápida y ligera a los LLM zero-shot para tareas de clasificación acotadas.

El modelo es relevante porque demuestra que un encoder especializado de tamaño medio puede superar a clasificadores clásicos como FinBERT y acercarse o superar a LLM de 20.000 millones de parámetros en varias tareas, con latencias de milisegundos por elemento en GPU y decenas a cientos de milisegundos en CPU. Esto lo hace útil como primera pasada o filtro en pipelines de procesamiento masivo de texto financiero.

La licencia es de uso exclusivamente educativo (educational-use-only), derivada de las condiciones de parte de los datos de entrenamiento. El código y los pesos originales de Laya permanecen bajo Apache-2.0, pero este checkpoint concreto no admite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large, decision encoder) |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (textos cortos, de unos cientos de palabras como maximo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | educational-use-only (otros terminos; el Laya original es Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Laya-Finance se construye sobre Laya, descrito en su model card como un encoder de decisiones basado en ModernBERT-large. A diferencia de un clasificador de cabecera fija, el modelo responde preguntas de elección múltiple: se le proporciona un texto, unas instrucciones y un conjunto de criterios etiquetados, y devuelve probabilidades por etiqueta. El orden de los criterios define el índice de etiqueta, por lo que debe mantenerse fijo.

El fine-tuning se realizó sobre conjuntos de datos financieros públicos y un corpus privado, según indica el autor. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo fue ajustado específicamente para las tareas de sentimiento, tema, postura de bancos centrales, dirección de titulares, terminología financiera y estilo de trading, y funciona mejor con los conjuntos de etiquetas empleados en ese ajuste. Se trata del tercer checkpoint público, que reemplaza al segundo.

## Capacidades

- Clasificación de sentimiento financiero (bearish, neutral, bullish) sobre textos cortos.
- Clasificación de tema financiero.
- Determinación de la postura de bancos centrales.
- Predicción de dirección de titulares financieros.
- Clasificación de terminología del dominio financiero.
- Clasificación de estilo o enfoque de trading.
- Respuesta a preguntas de elección múltiple arbitrarias sobre un texto financiero, siempre que se definan criterios y su orden.
- Predicción por lotes mediante `predict_batch`, con salida de probabilidades por etiqueta.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo de clasificación.

## Casos de uso

- Filtro de primera pasada en análisis de sentimiento masivo: procesar titulares y notas de prensa con latencias de 3 a 33 ms por elemento en GPU permite cribar grandes volúmenes y enviar solo los casos de baja confianza a un LLM mayor.
- Monitorización de noticias financieras en tiempo real: la clasificación de dirección de titulares alcanza 0.948 de accuracy, lo que permite etiquetar flujos de noticias de forma automática y con alta precisión.
- Clasificación temática de documentos regulatorios o informes: con 0.861 de accuracy en tema, puede organizar corpus financieros por área de negocio antes de un análisis más profundo.
- Análisis de actas y comunicados de bancos centrales: aunque su rendimiento en postura de bancos centrales es más modesto (0.661), sirve como cribado previo para detectar documentos que requieran revisión por un modelo mayor.
- Enriquecimiento de datasets para investigación: etiquetar terminología financiera (0.877) y estilo de trading (0.786) para construir corpus anotados o validar anotaciones automáticas.
- Puerta de confianza en pipelines híbridos: aceptar las respuestas confiables (hasta el 100% de los elementos en dirección de titulares a 95% de precisión) y derivar el resto a un LLM o a un humano, reduciendo coste computacional.
- Investigación académica en procesamiento de lenguaje financiero: al ser de uso educativo, encaja en estudios comparativos de clasificadores especializados frente a LLM zero-shot.

## Benchmarks y rendimiento

Exactitud en test held-out, fp32, una pasada forward por elemento, según la model card:

| Tarea | ProsusAI/finbert | Laya (original, zero-shot) | Laya-Finance | gpt-oss-20b (zero-shot) |
|---|---|---|---|---|
| Sentimiento, PhraseBank | 0.893 | 0.879 | **0.920** | 0.819 |
| Sentimiento, Twitter | 0.725 | 0.767 | **0.895** | 0.745 |
| Sentimiento, FiQA | 0.472 | 0.528 | 0.731 | **0.834** |
| Tema | n/a | 0.477 | **0.861** | 0.677 |
| Direccion de titulares | n/a | 0.758 | **0.948** | 0.792 |
| Postura de bancos centrales | n/a | 0.458 | 0.661 | **0.683** |
| Terminologia financiera (dominio) | n/a | 0.604 | **0.877** | 0.834 |
| Enfoque de trading (estilo) | n/a | 0.442 | **0.786** | 0.728 |

Rendimiento por confianza (elementos ordenados de mayor a menor confianza):

| Tarea | Todos los elementos | Precision del 80% mas confiable | Porcentaje respondible a 95% de precision |
|---|---|---|---|
| Direccion de titulares | 0.948 | 0.991 | 100% |
| Sentimiento, PhraseBank | 0.920 | 0.972 | 90% |
| Sentimiento, Twitter | 0.895 | 0.957 | 83% |
| Tema | 0.861 | 0.936 | 74% |
| Terminologia financiera | 0.877 | 0.946 | 79% |
| Enfoque de trading (estilo) | 0.786 | 0.849 | 48% |
| Sentimiento, FiQA | 0.731 | 0.799 | 27% |
| Postura de bancos centrales | 0.661 | 0.717 | 18% |

Latencia: aproximadamente 3 a 33 ms por elemento en GPU AMD (Radeon 8060S, ROCm) y 40 a 400 ms por elemento en CPU. El LLM zero-shot tarda unos 2 s por elemento (1,7 a 2,4 s medidos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 421 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,7 GB, y el repo completo pesa 2,5 GB.
- GPU recomendadas: cabe en GPUs de consumo; el autor reporta mediciones en una Radeon 8060S (ROCm). Cualquier GPU con al menos 4 GB de VRAM debería poder alojarlo en fp32.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: la model card muestra uso mediante la librería `laya` (`laya.load` y `predict_batch`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3 a 33 ms por elemento en GPU y 40 a 400 ms por elemento en CPU, con una pasada forward por elemento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-Finance | 421 M | no disponible | Clasificacion financiera multiple | educational-use-only | Hugging Face |
| ProsusAI/finbert | no disponible | no disponible | Sentimiento financiero | no disponible | Hugging Face |
| Laya (original) | no disponible | no disponible | Decision encoder zero-shot | Apache-2.0 | GitHub / Hugging Face |
| gpt-oss-20b | 20.000 M (aprox.) | no disponible | LLM generativo zero-shot | no disponible | no disponible |

Laya-Finance supera a FinBERT en los tres conjuntos de sentimiento y a Laya original en todas las tareas evaluadas. Frente a gpt-oss-20b, es mejor en PhraseBank, Twitter, tema, dirección de titulares, terminología y estilo de trading, pero peor en FiQA y ligeramente peor en postura de bancos centrales. Su ventaja principal es la latencia, dos o tres órdenes de magnitud inferior a la del LLM.

## Limitaciones y advertencias

- Solo admite inglés y textos cortos (como máximo unos cientos de palabras).
- Licencia educational-use-only: no permite uso comercial, restricción derivada de los términos de parte de los datos de entrenamiento.
- Es un clasificador: no genera texto ni razona, y no ofrece garantías de mejora en retornos de trading; nada de lo aquí expuesto constituye asesoramiento financiero.
- El LLM zero-shot es claramente superior en FiQA (0.834 frente a 0.731) y ligeramente superior en postura de bancos centrales (0.683 frente a 0.661, dentro del ruido con 496 elementos).
- Las clases más raras de estilo de trading tienen solo entre 4 y 10 elementos de test, por lo que sus puntuaciones son ruidosas.
- Las etiquetas de test de terminología y estilo de trading fueron generadas y verificadas por modelos de lenguaje, no por anotadores humanos, por lo que deben tratarse como indicativas.
- Los resultados provienen de una sola ejecución de entrenamiento; diferencias de alrededor de un punto están dentro del ruido.
- El umbral de confianza que produce cada cifra de la tabla de rendimiento por confianza se eligió sobre el propio conjunto de test; en producción debe calibrarse sobre datos held-out.
- El pipeline combinado con un modelo mayor no ha sido evaluado.
- Entradas matizadas o largas (noticias tipo FiQA, documentos extensos, resúmenes, razonamiento) se manejan mejor con un modelo mayor.
- El orden de los criterios define el índice de etiqueta y debe mantenerse fijo para evitar clasificaciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hravi/laya-finance
- Repositorio de Laya (modelo base): https://github.com/NandhaKishorM/laya
- Modelo base en Hugging Face: https://huggingface.co/convaiinnovations/laya
