# manuelgscom/esanon-mmbert-small

## Resumen

`esanon-mmbert-small` es un modelo de clasificación de tokens (token-classification) especializado en la detección de datos personales (PII) en textos en castellano. Lo desarrolla el usuario de Hugging Face `manuelgscom` como parte de la colección `esanon`, un conjunto de siete modelos con licencia Apache 2.0 entrenados sobre los mismos datos y evaluados con el mismo banco de pruebas, `esanon-bench`. El modelo es un ajuste completo (*full fine-tuning*) del backbone encoder `jhu-clsp/mmBERT-small`, con 140.655.781 parámetros y un tamaño de repositorio de 0,6 GB.

El problema que resuelve es la anonimización previa de texto: localizar y delimitar fragmentos sensibles (nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones, correos electrónicos, etc., hasta 18 tipos) antes de almacenar, compartir o enviar ese texto a un LLM en la nube. Su relevancia práctica radica en la relación precisión/latencia: declara un F1 estricto de 0,985 en la parte A de `esanon-bench` (sintética), 0,974 en la parte B (textos escritos por otro LLM) y 0,899 en la parte C (MEDDOCAN), con 28 ms por texto en GPU y 88 ms en CPU, y sin falsas alarmas en 307 textos sin datos personales.

La arquitectura es de tipo encoder (ModernBERT, según las etiquetas del repositorio) con ventana de contexto propia de la familia mmBERT, aunque el autor no publica la longitud exacta en la información disponible. Está orientado a un uso muy concreto: inferencia rápida y desplegable en CPU o GPU modesta dentro de un pipeline de anonimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (etiqueta `modernbert`; base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.655.781 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | `es`, `en` (entrenado y evaluado principalmente en castellano de España y América) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (tamaño de repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT orientado a multilingüismo, y se somete a un ajuste completo (*full fine-tuning*, según `base_model_relation: finetune`) para la tarea de clasificación de tokens con etiquetas de tipo de entidad. El pipeline declarado es `token-classification` y la librería de referencia es `transformers`. El repositorio incluye un script auxiliar `esanon.py` de unas cuarenta líneas que envuelve el pipeline estándar y expone dos funciones: `detect(text)`, que devuelve una lista de intervalos con `start`, `end`, `type` y `text`, y `redact(text, spans)`, que reemplaza cada fragmento por una etiqueta entre corchetes del estilo `[PERSONA]`, `[DNI]` o `[IBAN]`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación de tokens). El autor sí documenta que los siete modelos de la colección `esanon` se entrenaron con los mismos datos y se evaluaron una sola vez sobre `esanon-bench`, lo que permite comparar directamente los resultados entre ellos. Una innovación práctica destacable es el tratamiento de los espacios en los spans: el pipeline devuelve el espacio previo a la palabra como parte del intervalo, y el script de referencia recorta los espacios iniciales y finales para que los spans coincidan exactamente con lo medido en la evaluación.

## Capacidades

- Detección de datos personales en textos en castellano, con hasta 18 tipos de entidad: personas, DNI, NIE, CIF, IBAN, teléfonos, direcciones, correos electrónicos y otros.
- Salida a nivel de span (inicio, fin, tipo y texto exacto), apta para construir pipelines de anonimización o redacción automática.
- Clasificación de tokens de alta velocidad: 28 ms por texto en GPU y 88 ms en CPU según el autor.
- Soporte de dos idiomas declarados (`es`, `en`), con entrenamiento y evaluación centrados en castellano de España y América.
- No es un modelo generativo: no realiza razonamiento, generación de texto, código, matemáticas ni visión.
- No dispone de soporte documentado de *tool calling*, *function calling* ni comportamiento de agente multi-paso.
- No dispone de modo de razonamiento (*thinking mode*) ni etiquetas think.
- Integración directa con el pipeline `token-classification` de `transformers` (`aggregation_strategy="simple"`), además del script `esanon.py` con `detect` y `redact`.

## Casos de uso

- Anonimización previa al envío a un LLM en la nube: el modelo detecta y delimita los datos personales en el texto del usuario antes de reenviarlo a un servicio externo, y el script `redact` sustituye cada fragmento por `[PERSONA]`, `[DNI]`, `[IBAN]`, etc. Es adecuado porque su latencia (28 ms en GPU, 88 ms en CPU) permite ejecutarlo como paso síncrono en la propia petición.
- Cumplimiento del RGPD en registros y bases de datos: antes de persistir mensajes de atención al cliente, formularios o correos, se ejecuta la detección y se redacta o cifra el fragmento detectado. El modelo cubre explícitamente identificadores españoles (DNI, NIE, CIF) e IBAN, que son los que exige el tratamiento de datos en el contexto español.
- Enmascarado de documentos clínicos: en la parte C de `esanon-bench`, basada en MEDDOCAN, el modelo obtiene un F1 estricto de 0,899 sobre 18 tipos, lo que lo hace utilizable como primera capa de anonimización en historiales o informes médicos antes de compartirlos con terceros.
- Filtrado de conversaciones en soporte técnico: con 307 textos sin datos personales y ninguna falsa alarma declarada, el modelo puede ejecutarse sobre todo el tráfico entrante para marcar solo los mensajes que contienen PII, sin generar ruido en el resto.
- Redacción de correos y documentos antes de compartirlos entre departamentos: el script `esanon.py` permite procesar un fichero de texto y devolver la versión redactada con etiquetas por tipo, de forma que el revisor humano vea qué se ha eliminado y de qué categoría era.
- Preprocesado en pipelines de evaluación de modelos: al no requerir GPU (88 ms por texto en CPU), puede integrarse en un paso de saneado de datasets de evaluación o de *logging* para evitar que los datos personales de los usuarios acaben en los registros de entrenamiento o de auditoría.
- Detección de PII en textos bilingües español-inglés: el modelo declara soporte de `es` y `en`, por lo que puede aplicarse a comunicaciones mixtas con identificadores españoles insertados en texto en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Personal data detection | esanon-bench, parte A (sintética), split test | Strict F1, textos en español, 18 tipos | 0,9846 |
| Personal data detection | esanon-bench, parte B (escrita por otro LLM), split test | Strict F1, textos en español, 18 tipos | 0,9743 |
| Personal data detection | esanon-bench, parte C (MEDDOCAN) | Strict F1, textos en español, 18 tipos | 0,8994 |

Comparaciones declaradas por el autor en la model card:

| Modelo | F1 estricto en parte B | Notas |
|---|---|---|
| esanon-mmbert-small | 0,974 | 140M parámetros, 563 MB |
| Qwen3.5-9B con prompt largo y sin ajuste | 0,898 | Modelo generativo, sin fine-tuning |
| GLiNER2-PII | 0,746 | Mejor detector dedicado medido según el autor |

Además, el autor declara ninguna falsa alarma en 307 textos sin datos personales, y tiempos de 28 ms por texto en GPU y 88 ms en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica un tamaño de 563 MB para los pesos en precisión por defecto (140M parámetros). En FP16 serían aproximadamente 0,3 GB de pesos; en FP32, unos 0,6 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente por tamaño de pesos. El autor reporta 28 ms por texto en GPU, sin especificar el modelo de GPU empleado.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en iGPU con memoria compartida suficiente; el cuello de botella es la latencia, no la memoria.
- CPU: el autor reporta 88 ms por texto en CPU, lo que permite despliegue sin GPU para volúmenes moderados.
- Opciones de despliegue: pipeline `token-classification` de `transformers` (documentado por el autor), script `esanon.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos y no aparecen en la información disponible).
- Latencia y throughput: 28 ms/texto en GPU y 88 ms/texto en CPU según el autor; no se publica throughput agregado en *batch*.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 estricto (parte B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-mmbert-small | 140.655.781 | No disponible | 0,974 | Apache 2.0 | Hugging Face (`manuelgscom/esanon-mmbert-small`) |
| GLiNER2-PII | No disponible | No disponible | 0,746 | No disponible | Detector dedicado medido por el autor |
| Qwen3.5-9B (prompt largo, sin ajuste) | ~9B (según nombre) | No disponible | 0,898 | No disponible | Modelo generativo de propósito general |

La comparación se limita a los tres sistemas medidos por el autor en la misma prueba. Frente a GLiNER2-PII, el modelo declara una ventaja de 0,228 puntos de F1 en la parte B; frente a Qwen3.5-9B sin ajuste, una ventaja de 0,076 puntos con un modelo dos órdenes de magnitud menor en parámetros. No se dispone de comparativas con otros detectores de PII en español (por ejemplo, modelos basados en BETO o RoBERTa) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el `model-index`. Deben tomarse como cifras del propio desarrollador, no como evaluaciones independientes.
- El modelo está entrenado y evaluado principalmente en castellano de España y América; el soporte de inglés está declarado pero no se aportan métricas específicas para ese idioma.
- El rendimiento cae de forma apreciable en la parte C (MEDDOCAN, textos clínicos reales): F1 estricto de 0,899 frente a 0,974 en la parte B. En dominios reales distintos del sintético o del generado por LLM cabe esperar una degradación adicional.
- No se documenta la longitud máxima de contexto; para textos muy largos habrá que trocear y gestionar los spans que crucen los límites de los fragmentos.
- No se documenta el conjunto de datos de entrenamiento ni su composición, por lo que no es posible evaluar sesgos de dominio (por ejemplo, cobertura de nombres no españoles, direcciones rurales o formatos de documento poco frecuentes).
- Como todo detector de PII, existe riesgo de falsos negativos (datos personales no detectados) y de falsos positivos en usos legítimos de números o nombres; el autor declara cero falsas alarmas en 307 textos sin PII, pero esa muestra es pequeña.
- La licencia Apache 2.0 permite uso comercial y modificación sin restricciones relevantes, siempre que se conserve el aviso de licencia y atribución.
- El modelo no genera texto ni razona: no debe usarse como sustituto de un LLM, sino como etapa previa de anonimización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de un modelo muy reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Dataset de evaluación: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Script de inferencia incluido en el repo: https://huggingface.co/manuelgscom/esanon-mmbert-small/blob/main/esanon.py
- Demo en vídeo: https://huggingface.co/manuelgscom/esanon-mmbert-small/resolve/main/assets/demo.mp4
