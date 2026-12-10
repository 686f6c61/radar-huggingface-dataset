# kkrit-tinna/newsmood-distilbert-financial

## Resumen

newsmood-distilbert-financial es un modelo de clasificación de texto obtenido por ajuste fino de DistilBERT sobre el corpus Financial PhraseBank. Lo desarrolla el usuario kkrit-tinna como componente de scoring del proyecto newsmood, una herramienta de línea de comandos que genera un informe diario del estado de ánimo del mercado a partir de fuentes RSS públicas. El modelo resuelve una tarea acotada: asignar a una frase de contenido financiero una de tres etiquetas de sentimiento (negativa, neutra o positiva).

La arquitectura es DistilBERT, un transformer encoder destilado de BERT-base, con 66.955.779 parámetros totales y un tamaño de repositorio de 0,3 GB en formato safetensors. El entrenamiento se limita a la configuración `sentences_75agree` de Financial PhraseBank (3.453 frases), por lo que el dominio efectivo es estrecho y de estilo analista, no de titulares de prensa.

Su relevancia es doble: por un lado, ofrece una línea base ligera y rápida para sentimiento financiero en inglés que cabe en cualquier GPU de consumo; por otro, documenta de forma explícita su degradación fuera de dominio, con una caída de precisión del 92,08 % en test interno al 59 % sobre 100 titulares reales etiquetados manualmente. Esa transparencia es útil para quien evalúe desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base) |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto, 3 clases (negative, neutral, positive) |
| Modelo base | distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Etiquetas de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base con aproximadamente la mitad del cómputo original. Sobre esa base se añade una cabeza de clasificación de tres clases y se ajusta de extremo a extremo. No se trata de un modelo generativo: no produce texto, solo una distribución de probabilidad sobre las tres etiquetas de sentimiento.

Los datos de entrenamiento son exclusivamente la configuración `sentences_75agree` de Financial PhraseBank, con 3.453 frases, divididas de forma estratificada 70/15/15 con semilla 42. El conjunto de test retenido contiene 518 ejemplos. Los pesos publicados corresponden a la época 3 de 3, seleccionados por pérdida de validación. No se documentan en la información disponible fases de RLHF, DPO ni aumentación de datos, ni tampoco el número de tokens de entrenamiento más allá del recuento de frases. La innovación técnica es mínima: se trata de un ajuste fino estándar con `Trainer` de transformers sobre un corpus pequeño y de un único dominio.

## Capacidades

- Clasificación de sentimiento financiero en tres clases (negativa, neutra, positiva) sobre frases y oraciones en inglés.
- Puntuación rápida de lotes de texto con coste de inferencia muy bajo, adecuada para procesar cientos de titulares por minuto en CPU o GPU modesta.
- Integración directa con el pipeline `text-classification` de transformers y con Text Embeddings Inference.
- Salida de logits y probabilidades por clase, lo que permite umbrales de confianza personalizados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No es multilingüe: solo inglés.
- No tiene modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Análisis de sentimiento de titulares financieros en un agregador RSS: el modelo puntúa cada titular y alimenta un índice agregado de ánimo de mercado, que es precisamente el uso para el que se diseñó dentro de newsmood. Conviene validar antes la caída de precisión fuera de dominio.
- Filtrado y priorización de noticias para analistas: clasificar un flujo diario de comunicados y notas de analista en tres cubos permite a un equipo de research ordenar la revisión manual por polaridad, usando el score como señal de triaje y no como decisión final.
- Señal auxiliar en backtesting de estrategias: incorporar la polaridad agregada de noticias como feature adicional en un modelo cuantitativo, siempre con validación temporal y consciente del sesgo de estilo del corpus de entrenamiento.
- Monitorización de reputación de emisores: procesar comunicados y coberturas de una compañía cotizada para detectar cambios de tono a lo largo del tiempo, con umbrales de confianza calibrados sobre datos propios.
- Etiquetado asistido para construir datasets propios: usar el modelo como preetiquetador de grandes volúmenes de frases financieras y reservar la revisión humana para los casos de baja confianza, reduciendo el coste de anotación.
- Docencia y prototipado: servir como ejemplo mínimo y reproducible de ajuste fino de DistilBERT para clasificación con clases desbalanceadas, con métricas de referencia publicadas (exactitud, macro-F1 y recall de la clase negativa) que permiten comparar implementaciones.
- Componente de un pipeline de alertas: disparar avisos cuando la proporción de frases negativas en una ventana temporal supera un umbral, integrándolo mediante la API de transformers o TEI en un servicio de cola.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test retenido (n=518):

| Metodo | Exactitud | Macro-F1 | Recall clase negativa |
|---|---|---|---|
| Clase mayoritaria | 62,16 % | 25,56 % | 0,00 |
| TF-IDF + regresion logistica | 83,59 % | 79,97 % | 77,78 % |
| Este modelo | 92,08 % | 90,19 % | 96,83 % |

Evaluación fuera de dominio documentada por el autor: sobre 100 titulares de noticias reales etiquetados manualmente, la exactitud cae al 59 % frente al 92,08 % en dominio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo de pesos, más activaciones; en la práctica menos de 1 GB para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,14 GB de pesos; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. Para alto throughput, cualquier GPU moderna (RTX 3060 en adelante, T4, A10, L4) es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos 2 GB de VRAM, e incluso en CPU con latencias de milisegundos por frase.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (etiqueta `text-embeddings-inference`), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`), ONNX Runtime tras exportación. No se documenta soporte nativo de llama.cpp, Ollama ni vLLM, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma medida en la información proporcionada; por el tamaño del modelo se espera un throughput de miles de frases por segundo en GPU y de cientos en CPU, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| newsmood-distilbert-financial | 66,9 M | no disponible (base hasta 512 tokens) | Clasificacion 3 clases, ajuste fino sobre Financial PhraseBank | no disponible | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasico, sin deep learning | no disponible | Referencia interna del proyecto |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base sin ajuste, no clasifica sentimiento | Apache 2.0 (modelo base) | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M | 512 tokens | Clasificacion de sentimiento financiero, BERT-base | no verificada en esta ficha | Hugging Face |

La comparación con FinBERT es la más pertinente por categoría y tarea, pero no se dispone en la información proporcionada de métricas comparables entre ambos sobre el mismo test, por lo que no se ofrece una comparación de rendimiento. El modelo del autor supera claramente a la línea base TF-IDF en su propio split, con una mejora de 8,5 puntos de exactitud y 10,2 puntos de macro-F1.

## Limitaciones y advertencias

- Desajuste de dominio documentado: entrenado con frases de estilo analista, no con titulares; la exactitud cae del 92,08 % al 59 % sobre titulares reales. Es la limitación más importante para producción.
- Corpus de entrenamiento pequeño (3.453 frases) y de una única fuente, lo que limita la diversidad léxica y de estilo.
- Solo inglés; no cubre otros idiomas.
- Licencia del modelo no disponible en la información proporcionada. Además, el corpus Financial PhraseBank está bajo CC BY-NC-SA 3.0, lo que puede condicionar el uso comercial del modelo derivado; conviene verificar los términos antes de desplegarlo en un producto.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas con alta confianza, especialmente en frases ambiguas o irónicas.
- El modelo etiqueta sentimiento de texto; no predice precios ni rentabilidades. El propio autor lo advierte: no es asesoramiento financiero.
- No se documentan análisis de sesgos por sector, empresa o tipo de emisor; el desbalance de clases del corpus puede trasladarse a los umbrales por defecto.
- Sin datos publicados de calibración de probabilidades, latencia ni throughput medidos.
- El repositorio tiene un uso muy bajo (14 descargas, 1 like), por lo que no hay validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkrit-tinna/newsmood-distilbert-financial
- Repositorio del proyecto newsmood: https://github.com/kkrit-tinna/Newsmood
- Análisis de deriva (drift): https://github.com/kkrit-tinna/Newsmood/blob/main/docs/drift.md
- Model card completa: https://github.com/kkrit-tinna/Newsmood/blob/main/docs/model_card.md
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
