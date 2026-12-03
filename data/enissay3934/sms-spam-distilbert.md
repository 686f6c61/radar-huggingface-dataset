# ENISSAY3934/sms-spam-distilbert

## Resumen

`sms-spam-distilbert` es un modelo de clasificación de texto obtenido mediante ajuste fino completo de `distilbert-base-uncased` para la detección binaria de spam en mensajes SMS en inglés. Lo publica el usuario ENISSAY3934 como proyecto de estudiante de un curso de procesado de lenguaje natural, y clasifica cada mensaje como `ham` (0) o `spam` (1). Con 66.955.010 parámetros, un repositorio de 0,3 GB y truncado a 128 tokens, es un modelo pequeño y ligero pensado para experimentación, no para producción.

El problema que aborda es concreto: filtrar mensajes no deseados en inglés. Se entrena sobre el SMS Spam Collection de la UCI (5.574 mensajes originales, 5.137 tras deduplicar), con una partición estratificada de 3.287 mensajes de entrenamiento, 822 de validación y 1.028 de test. La arquitectura es un transformer encoder destilado, con la mitad de capas que BERT-base y sin embeddings de tipo de token, lo que reduce el coste de inferencia.

Su relevancia es doble: por un lado, sirve como referencia didáctica de un pipeline completo de clasificación (limpieza de texto, deduplicación, partición estratificada y evaluación con precisión, exhaustividad y F1); por otro, documenta con honestidad sus límites, incluido el hecho de que un `LinearSVC` del mismo proyecto obtuvo mejor F1 en la selección final. La licencia Apache 2.0 permite reutilizarlo, pero el propio autor advierte que no está destinado a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT, 6 capas, sin embeddings de tipo de token) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en tokenización) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se añade una cabeza de clasificación de secuencia con dos etiquetas (`ham`/`spam`) y se ajustan todos los parámetros, no solo la cabeza. La tokenización trunca a 128 tokens, coherente con la longitud típica de un SMS.

El entrenamiento usa el SMS Spam Collection original de la UCI (Almeida e Hidalgo, 2011), con 5.574 mensajes bajo licencia CC BY 4.0. El autor aplica una limpieza con `clean_text` (decodificación de entidades HTML con BeautifulSoup, eliminación de etiquetas, sustitución de marcas como `<#>` por un espacio y colapso de espacios) y elimina duplicados comparando el texto limpio en minúsculas con todos los dígitos sustituidos por `0`, quedándose en 5.137 mensajes. La partición es estratificada: 3.287 de entrenamiento, 822 de validación y 1.028 de test. No se documenta el uso de RLHF, DPO ni aumentación de datos; la selección de época y tasa de aprendizaje se hizo sobre validación, con una única semilla de entrenamiento.

## Capacidades

- Clasificación binaria de texto: asigna a cada mensaje SMS la etiqueta `ham` (0) o `spam` (1), con probabilidad asociada vía softmax.
- Detección de spam en inglés sobre mensajes cortos, con truncado a 128 tokens.
- Inferencia ligera: 66,9 millones de parámetros permiten ejecución en CPU y en GPU de consumo con latencia baja.
- Integración con la librería `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`) y compatibilidad con Text Embeddings Inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión, audio ni generación de texto libre.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Filtrado de SMS en inglés en un prototipo o trabajo de curso: el modelo clasifica mensajes entrantes y devuelve la probabilidad de spam, útil para demostrar un pipeline de clasificación de extremo a extremo con métricas de precisión, exhaustividad y F1.
- Evaluación comparativa de enfoques clásicos frente a transformers: el propio autor contrasta el modelo con un `LinearSVC` sobre el mismo conjunto, lo que lo hace adecuado como baseline en experimentos docentes o de investigación metodológica.
- Etiquetado asistido de pequeños corpus de SMS: con precisión de 0,951 y exhaustividad de 0,944 en test, puede preetiquetar mensajes para revisión humana en un flujo de anotación activa.
- Pruebas de infraestructura de inferencia: al ser un modelo de 0,3 GB, sirve para validar despliegues con `transformers`, Text Embeddings Inference o endpoints compatibles antes de pasar a modelos mayores.
- Demostraciones educativas de limpieza de texto: el par `clean_text` más tokenización ilustra cómo la normalización afecta a la clasificación y por qué hay que replicar el preprocesado en inferencia.
- Análisis de sesgos de fuente en datasets: permite estudiar cómo un modelo puede aprender la procedencia geográfica (hams de Singapur, spams del Reino Unido) en lugar de la naturaleza del spam, como caso práctico de fuga de información en datos.

## Benchmarks y rendimiento

Resultados en el conjunto de test (1.028 mensajes, 124 spam; spam es la clase positiva):

| Modelo | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| Este modelo | 0,951 | 0,944 | 0,947 | 0,987 |
| `LinearSVC` con marcadores, mismo proyecto (no en este repositorio) | 1,000 | 0,871 | 0,931 | 0,984 |

El modelo comete 6 falsos positivos y 7 falsos negativos. En validación obtuvo un F1 de 0,969, cifra optimista porque se usó para elegir época y tasa de aprendizaje. Bajo la regla del proyecto (diferencias de F1 de hasta 2 puntos son empate, decidido por precisión), se seleccionó el `LinearSVC`. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos; menos de 0,2 GB en int8 si se cuantiza, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU de consumo y también en CPU: es viable la inferencia en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (según los tags del repositorio) y endpoints compatibles; no se documentan artefactos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ENISSAY3934/sms-spam-distilbert` | 66,9 M | 128 tokens | Clasificación spam SMS (en) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` (base) | 66,9 M | 512 tokens | Modelo base sin ajuste | Apache 2.0 | Hugging Face |
| `LinearSVC` del mismo proyecto | no aplica (modelo lineal) | no aplica | Clasificación spam SMS (en) | no disponible | No publicado en el repositorio |
| `bert-base-uncased` | 110 M | 512 tokens | Modelo base sin ajuste | Apache 2.0 | Hugging Face |

Frente a `distilbert-base-uncased`, este modelo añade la cabeza de clasificación y el ajuste específico, a costa de reducir el contexto útil a 128 tokens por el truncado de entrenamiento. Frente al `LinearSVC` del mismo proyecto, pierde en precisión (0,951 frente a 1,000) pero gana en exhaustividad (0,944 frente a 0,871), con F1 ligeramente superior pero considerado empate por la regla del proyecto. No se dispone de comparación con otros modelos de detección de spam publicados en la información proporcionada.

## Limitaciones y advertencias

- Ámbito temporal y lingüístico: solo inglés y mensajes de la década de 2000; puede pasar por alto tipos recientes de spam y bloquear mensajes legítimos.
- Números anonimizados: parte de los números en los `ham` fueron sustituidos por `<#>` y la limpieza los elimina, por lo que los números pueden parecer más típicos de spam que en SMS reales.
- Fuentes distintas por clase: los `ham` provienen mayoritariamente de Singapur y los `spam` del Reino Unido, de modo que el modelo puede aprender la procedencia en lugar de la naturaleza del spam.
- Incertidumbre estadística: con solo 124 spam en test, el recall tiene una incertidumbre de al menos unos 2 puntos; se entrenó con una única semilla.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de falsos positivos (6 en test) que bloqueen mensajes legítimos.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que es un proyecto de curso y no está pensado para producción.
- Preprocesado obligatorio: hay que aplicar `clean_text` antes de predecir; omitirlo degrada los resultados.
- Selección de modelo: el propio autor eligió un `LinearSVC` sobre este modelo bajo la regla del proyecto, lo que indica que no es la mejor opción ni siquiera dentro de su conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ENISSAY3934/sms-spam-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SMS Spam Collection (UCI): https://doi.org/10.24432/C5CC84
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
