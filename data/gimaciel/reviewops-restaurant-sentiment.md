# gimaciel/reviewops-restaurant-sentiment

## Resumen

ReviewOps restaurant sentiment es un clasificador binario de sentimiento para resenas de restaurantes en ingles, obtenido mediante fine-tuning de `distilbert-base-uncased`. Lo desarrolla el usuario gimaciel como componente de aprendizaje supervisado de un proyecto de portafolio llamado ReviewOps AI, que lo combina con un pipeline separado de recuperacion de informacion orientado a operaciones de restaurante. El modelo resuelve una tarea acotada: asignar a una frase la etiqueta negativa (0) o positiva (1).

Arquitecturalmente es un transformer encoder de tipo DistilBERT, con 66.955.010 parametros totales y un limite de 192 tokens por muestra durante el entrenamiento. El ajuste se hizo sobre el subconjunto Yelp del dataset UCI Sentiment Labelled Sentences, con solo 996 registros utiles tras la limpieza y un split estratificado de 697/149/150. Es, por tanto, un modelo de laboratorio y no un sistema listo para produccion.

Su relevancia es limitada y de caracter educativo: sirve como referencia de como estructurar un experimento de clasificacion con validacion retenida, metricas de calibracion (Brier, ECE) y comparacion contra una linea base clasica de TF-IDF con regresion logistica. No hay licencia declarada, lo que impide recomendar su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens del modelo base; 192 tokens usados en el fine-tuning |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-classification |
| Etiquetas | 0 = negative, 1 = positive |
| Descargas | 54 |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base, con tokenizador WordPiece en minusculas. Sobre esa base se anade una cabeza de clasificacion binaria y se ajusta con objetivo de entropia cruzada. La configuracion registrada es de 3 epocas, batch size 8, learning rate 2e-5, longitud maxima de 192 tokens y semilla 42, seleccionando el checkpoint por macro-F1 de validacion (checkpoint-176, perdida de entrenamiento registrada 0,268429).

Los datos proceden del subconjunto Yelp de UCI Sentiment Labelled Sentences (dataset 331, licencia CC BY 4.0), con 1.000 frases etiquetadas originalmente (500 por clase), 996 utiles tras eliminar textos invalidos, duplicados exactos normalizados y grupos con etiquetas contradictorias. El split estratificado es de 697 entrenamiento, 149 validacion y 150 test retenido, con semilla 42. No se aplico RLHF, DPO ni ninguna fase de alineacion; es un fine-tuning supervisado puro sobre un dataset muy pequeno. No se menciona innovacion tecnica adicional (ni decodificacion especulativa, ni atencion lineal, ni tecnicas de eficiencia mas alla de la propia destilacion del modelo base).

## Capacidades

- Clasificacion binaria de sentimiento (positiva/negativa) en frases cortas de resenas de restaurantes en ingles.
- Salida de probabilidad por clase, lo que permite umbralizar y usar la confianza como senal auxiliar.
- Calibracion razonable en el split evaluado (ECE de 10 bins de 0,04994 en test, Brier de 0,07132).
- Procesamiento por lotes mediante el pipeline de Transformers, apto para clasificar volumenes moderados de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking ni capacidades de vision o audio.
- Multilingue: no; solo ingles. El autor advierte explicitamente que no esta pensado para portugues (el contexto de iFood que motiva el proyecto).

## Casos de uso

- Etiquetado exploratorio de resenas en ingles: clasificar rapidamente un corpus de opiniones de restaurantes en Yelp o similares para obtener una distribucion positiva/negativa antes de un analisis manual.
- Filtro de primera pasada en un pipeline de soporte: descartar o priorizar mensajes claramente negativos para que un agente humano los revise, siempre con supervision y sin decisiones automaticas de reembolso.
- Docencia y demostracion de fine-tuning: ejemplo completo y reproducible de ajuste de DistilBERT con split estratificado, metricas de calibracion y comparacion contra una linea base TF-IDF.
- Baseline interno para nuevos experimentos: punto de partida de 0,9133 de macro-F1 en test contra el que medir mejoras al cambiar de dataset o de arquitectura.
- Analisis de tendencias agregadas: agrupar resenas por sentimiento a lo largo del tiempo para detectar caidas de satisfaccion en un establecimiento concreto.
- Pruebas de calibracion y umbrales: usar las probabilidades para estudiar como varia la precision al mover el umbral de decision en un dominio acotado.
- Validacion de pipelines de MLOps: integrar el modelo en un flujo de CI/CD como smoke test de inferencia y de carga de safetensors.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split retenido de 150 ejemplos:

| Metrica | Validacion (149) | Test (150) |
|---|---|---|
| Accuracy | 0,92617 | 0,91333 |
| Macro-F1 | 0,92612 | 0,91330 |
| Brier score (menor es mejor) | 0,07027 | 0,07132 |
| ECE de 10 bins (menor es mejor) | 0,05765 | 0,04994 |

Metricas por clase en test:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Negative | 0,8974 | 0,9333 | 0,9150 | 75 |
| Positive | 0,9306 | 0,8933 | 0,9116 | 75 |

Matriz de confusion en test (filas = real, columnas = predicho; orden negative, positive): `[[70, 5], [8, 67]]`.

Comparacion con linea base clasica en el mismo test:

| Metrica | TF-IDF + regresion logistica | Este modelo |
|---|---|---|
| Accuracy | 0,8200 | 0,9133 |
| Macro-F1 | 0,8196 | 0,9133 |
| Errores de clasificacion | 27 | 13 |

La mejora es de 9,37 puntos porcentuales de macro-F1 y 14 errores menos, pero corresponde a una unica ejecucion con semilla fija y no a una validacion cruzada con intervalos de confianza. No hay resultados en MMLU, HumanEval ni GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los pesos (66,9 M de parametros, ~268 MB) mas activaciones; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4060, T4, L4 o incluso CPU para lotes pequenos.
- Cabe en GPU consumer: si, sin restricciones practicas; tambien en CPU con latencias de decenas de milisegundos por frase.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (TEI) para clasificacion, ONNX Runtime, o exportacion a GGUF mediante `llama.cpp` (soporte de BERT limitado y no verificado para este checkpoint). No procede vLLM ni TGI en su configuracion habitual de generacion.
- Throughput y latencia: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera un throughput alto en GPU, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReviewOps restaurant sentiment | 66,9 M | 512 (192 en entrenamiento) | Clasificacion binaria de sentimiento en resenas | no disponible | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 67 M | 512 | Clasificacion binaria de sentimiento general | Apache 2.0 | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | 512 | Clasificacion de sentimiento en tres clases (Twitter) | no disponible (verificar) | Hugging Face |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | Clasificacion binaria | no aplica | Implementacion propia |

El modelo de referencia mas directo es el DistilBERT ajustado en SST-2, con el mismo tamano y una licencia clara, lo que lo hace preferible para uso general. La comparacion cuantitativa entre ambos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset minimo: 996 registros utiles y 150 ejemplos de test; los intervalos de confianza son amplios y no se reportan.
- Una sola ejecucion con semilla fija: no hay intervalos entre semillas ni validacion temporal independiente.
- Cambio de dominio severo: entrenado en Yelp en ingles, no en portugues ni en feedback de pedidos de iFood, pese a ser el contexto que motiva el proyecto.
- Cobertura de etiquetas limitada a positivo y negativo; el neutro, el sarcasmo y las opiniones mixtas pueden clasificarse mal.
- Calibracion fragil: el ECE con 150 observaciones es ruidoso y no debe interpretarse como certeza operativa.
- Sin analisis de subgrupos demograficos ni monitorizacion en produccion.
- Uso previsto exclusivamente educativo y de investigacion; el autor prohibe explicitamente decisiones autonomas de reembolso, triaje de seguridad, asesoramiento medico o legal y clasificacion de clientes sensibles sin revision humana.
- Licencia no declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor o verificar el repositorio de codigo.
- Sesgos conocidos: no se documentan analisis de sesgo; al derivar de Yelp, hereda el sesgo de ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de falsos positivos y falsos negativos (13 errores en 150 ejemplos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gimaciel/reviewops-restaurant-sentiment
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset UCI Sentiment Labelled Sentences (331): https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences
- Referencia del dataset: Kotzias et al., "From Group to Individual Labels using Deep Features", KDD 2015
- Repositorio de codigo ReviewOps AI: no disponible (el autor indica que la URL publica se anadira cuando se publique)
