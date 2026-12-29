# BBuSang/koelectra-small-ko-spam-sms-coreml

## Resumen

KoELECTRA-small-ko-spam-sms-coreml es un clasificador binario de mensajes SMS/MMS en coreano que distingue entre mensaje legítimo y spam o smishing (phishing por SMS). Lo desarrolla el usuario de Hugging Face BBuSang a partir del modelo base monologg/koelectra-small-v3-discriminator y lo empaqueta en formato Core ML (`mlprogram`, iOS 16 o superior) para ejecutarse dentro de una extensión de filtrado de mensajes de iPhone (ILMessageFilterExtension).

El modelo recibe un único mensaje normalizado y tokenizado y devuelve dos logits, donde el índice 1 de la softmax corresponde a la probabilidad de spam. Se ha ajustado con 24.465 mensajes durante 3 épocas con longitud máxima de 128 tokens y semilla 1, y pesa unos 28 MB con pesos en fp16 y cálculo en fp32.

Su relevancia es práctica: permite clasificación de spam en local, sin enviar el contenido del mensaje a un servidor, lo que encaja con requisitos de privacidad en dispositivos iOS. La versión del 28 de diciembre de 2026 retiró datos de entrenamiento con licencia no comercial o no especificada y reentrenó el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (discriminador KoELECTRA-small), empaquetado en Core ML (`mlprogram`) |
| Parametros totales | no disponible (tamaño del artefacto: 28 MB, pesos fp16, cálculo fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (entrada de 1 a 128 tokens) |
| Tipos de cuantizacion | pesos en fp16, cálculo en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | coreano (ko) |
| Licencia | "other" / "unspecified" (el repositorio base KoELECTRA es Apache-2.0; el modelo derivado indica licencia no especificada) |
| Formato de pesos | Core ML `SpamClassifier.mlpackage` (mlprogram); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de monologg/koelectra-small-v3-discriminator, un transformer compacto de la familia ELECTRA orientado a coreano. Sobre él se realizó un ajuste fino de clasificación binaria con 24.465 mensajes, 3 épocas, `max_len` 128 y semilla 1. Posteriormente se convirtió a Core ML `mlprogram` para iOS 16+, con pesos almacenados en fp16 y cómputo en fp32 (28 MB).

El preprocesado es parte esencial del pipeline: las entradas deben pasar por `norm_for_model` (script `normalize.py`) antes de la tokenización con el WordPiece de `tokenizer/`. Durante el entrenamiento se eliminó la etiqueta `[Web발신]`, se sustituyeron URL por `<URL>` y se retiraron números de teléfono, correos electrónicos, códigos de verificación y secuencias de dígitos largas. Las entradas no se empaquetan: se usa una sola secuencia `[CLS] … [SEP]` sin padding, con `attention_mask`=1 y `token_type_ids`=0.

Los datos de entrenamiento no se publican. Incluyen mensajes reales recibidos por el equipo (con anonimización), mensajes sintéticos y aumentados, y 4.700 frases de `songys/Chatbot_data` (MIT). En la versión del 28 de diciembre de 2026 se eliminaron `meal-bbang/Korean_message` (sin licencia declarada) y el conjunto de aumento del equipo con frases casi idénticas a `jmjmjm3/kor-smishing-message` (CC BY-NC-SA 4.0).

## Capacidades

- Clasificación binaria de texto (spam/smishing frente a legítimo) en mensajes SMS/MMS coreanos.
- Salida de dos logits; la probabilidad de spam es el índice 1 de la softmax.
- Umbral por defecto de 0,8605, elegido para mantener falsos positivos ≤1 % sobre un conjunto de validación con 605 mensajes legítimos.
- Ejecución en dispositivo mediante Core ML `mlprogram` sobre iOS 16 o superior, pensada para extensiones ILMessageFilterExtension.
- Pipeline de normalización reproducible en Python (`normalize.py`) y tokenizador WordPiece incluido.
- Verificación de implementación con `reference.json`, que contiene los token ids y las probabilidades de referencia en PyTorch de 34 frases inventadas.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Filtrado de smishing en la app de Mensajes de iPhone: el modelo se ejecuta dentro de ILMessageFilterExtension y clasifica cada SMS entrante sin salir del dispositivo, por lo que no se envían contenidos a servidores y el coste de inferencia es local.
- Clasificación previa de mensajes por lotes en un backend serverless o MLOps en Python: usando `normalize.py`, el tokenizador y una exportación equivalente a Core ML, se puede triage de SMS para equipos de fraude antes del análisis humano.
- Alimentación de flujos de revisión y bloqueo con confirmación del usuario: el umbral 0,8605 permite filtrar con falsos positivos contenidos, y el resultado se combina con notificación y reportado del usuario, tal como recomienda la propia model card.
- Detección de enlaces sospechosos en mensajería: al sustituir URL por `<URL>` en la normalización, el modelo puede centrarse en el contexto textual de mensajes con enlaces enriquecidos sin necesidad de seguir los enlaces.
- Evaluación y monitorización de deriva de spam: al ser un modelo pequeño (~28 MB), es viable ejecutar inferencias periódicas sobre muestras etiquetadas de tráfico real para detectar caídas de rendimiento cuando los remitentes cambian los textos.
- Base para clasificadores derivados en coreano: como modelo ajustado con datos propios y licencia declarada, sirve como punto de partida para añadir categorías (promociones legítimas, alertas de envío, etc.) en proyectos con restricciones de licencia no comercial.
- Filtrado en entornos sin conectividad o con requisitos de privacidad estrictos: la ejecución local en el dispositivo evita almacenar o transmitir mensajes personales, algo relevante cuando el texto del SMS incluye datos sensibles.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles son los publicados por el autor, sobre conjuntos de mensajes reales y en un modelo sin reglas heurísticas añadidas:

| Conjunto de evaluación | Recuperación de spam | Falsos positivos |
|---|---|---|
| Test del conjunto común del equipo v0 | 157/165 (95,2 %) | 5/603 (0,83 %) |
| Mensajes nuevos de 2025-12 a 2026-12 | 16/18 | 3/377 (0,80 %) |
| Mensajes legítimos anonimizados | no aplica | 0/134 |
| Evaluación externa de smishing (otra distribución, pública) | 307/647 | 158/3.543 (4,5 %) |

Comparación con la versión anterior del modelo: en la evaluación externa de smishing la versión anterior obtenía 463/647 con 1,4 % de falsos positivos, mientras que la actual obtiene 307/647 con 4,5 % de falsos positivos. No hay por tanto una tabla de benchmarks académicos (MMLU, HumanEval, GSM8K) publicada para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el uso previsto es en dispositivo con Core ML (iOS 16 o superior), donde el artefacto ocupa unos 28 MB con pesos fp16 y cómputo fp32.
- GPU recomendadas: no aplica. El destino es Neural Engine/CPU/GPU del iPhone vía Core ML; el autor no publica especificaciones de GPU ni de Mac concretos más allá de la generación de `reference.json`.
- Cabida en GPU de consumo: el modelo, por tamaño, cabría en cualquier GPU de consumo en formato PyTorch o similar, pero no se publican instrucciones ni pesos en dicho formato (solo Core ML).
- Opciones de despliegue: Core ML en iOS (formato `SpamClassifier.mlpackage`). No se publican pesos GGUF, safetensors de ajuste ni scripts para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El autor indica literalmente que no hay medición en teléfono.
- Verificación numérica: en Mac, comparado con PyTorch fp32, la diferencia máxima de probabilidad sobre 34 frases de ejemplo es de 0,0007 y no hay cambios de clasificación entre esas 34 frases.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBuSang/koelectra-small-ko-spam-sms-coreml | no disponible (28 MB fp16) | 128 tokens | 95,2 % recuperación, 0,83 % falsos positivos en test del equipo | "other" / "unspecified" | Core ML en Hugging Face, 32 descargas |
| monologg/koelectra-small-v3-discriminator | no disponible | no disponible | no disponible (discriminador ELECTRA general, no spam) | Apache-2.0 | Hugging Face |
| jmjmjm3/kor-smishing-message | no disponible | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face (excluido del entrenamiento actual) |
| meal-bbang/Korean_message | no disponible | no disponible | no disponible | sin licencia declarada | Hugging Face (excluido del entrenamiento actual) |

Los dos últimos son conjuntos de datos, no modelos, y se incluyen porque aparecen citados explícitamente en la model card. No se han publicado comparativas con otros clasificadores de spam en coreano.

## Limitaciones y advertencias

- Falsos positivos no garantizados por debajo del 1 %: el conjunto de evaluación de mensajes legítimos es pequeño y la estimación es inestable.
- La selección de la semilla con menos falsos positivos entre 3 semillas introduce optimismo en las cifras publicadas.
- Los mensajes de evaluación se recogieron de los teléfonos de pocos usuarios, por lo que el rendimiento puede variar en otros usuarios, operadoras o períodos.
- En una evaluación externa con otra distribución, los falsos positivos suben al 4,5 % y la recuperación de smishing cae frente a la versión anterior.
- Los cambios de redacción de los remitentes degradan el rendimiento; la model card recomienda no usar el modelo como única señal de bloqueo y combinarlo con confirmación del usuario y reportados.
- La licencia del modelo derivado figura como "other"/"unspecified"; antes de uso comercial hay que revisar la del modelo base KoELECTRA (Apache-2.0) y aclarar la del artefacto.
- El idioma soportado es únicamente coreano; no hay evidencias de comportamiento en otros idiomas.
- El modelo requiere el paso obligatorio de normalización (`normalize.py`) y la tokenización WordPiece específicos; no incluye implementación en Swift del pipeline de normalización (está en un repositorio privado del equipo).
- La aplicación de destino es iOS 16 o superior con ILMessageFilterExtension; no hay artefactos para servidor ni formato estándar portable.
- No se publican datos de latencia en dispositivo ni pruebas en terminal móvil real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BBuSang/koelectra-small-ko-spam-sms-coreml
- Modelo base: https://huggingface.co/monologg/koelectra-small-v3-discriminator
- Dataset incluido en entrenamiento: https://github.com/songys/Chatbot_data
- Dataset excluido en la última versión: jmjmjm3/kor-smishing-message (Hugging Face), meal-bbang/Korean_message (Hugging Face)
- Archivos del repositorio: `SpamClassifier.mlpackage`, `tokenizer/`, `normalize.py`, `reference.json`
