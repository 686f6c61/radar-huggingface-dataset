# benji-666/emotions_service_public

## Resumen

emotions_service_public es un modelo de clasificación de texto en francés desarrollado por Benjamin Levy (benji-666) en el marco de su tesis doctoral en la Université Paris Dauphine-PSL, en colaboración con la DITP (Direction interministérielle de la transformation publique). El modelo analiza opiniones de usuarios sobre servicios públicos franceses, extraídas de la plataforma "Je Donne Mon Avis" (JDMA), y devuelve 39 columnas en una sola pasada: 28 probabilidades de emoción, 5 puntuaciones dimensionales (satisfacción, perplejidad, desilusión, contestación y angustia) y 6 etiquetas binarias derivadas.

Técnicamente es un modelo de destilación construido sobre el encoder MoritzLaurer/deberta-v3-large-zeroshot-v2.0 (DeBERTa-v3-large, 437 millones de parámetros), con mean pooling y una cabeza lineal que sustituye la anotación zero-shot original de 28 pasadas por una única pasada. Sobre esa salida se aplica una capa factorial fija (rangos estandarizados y pesos de Bartlett de un análisis factorial exploratorio) y reglas de etiquetado con umbrales de 0,25 y 0,15.

Es relevante porque reduce drásticamente el coste computacional frente a la aproximación zero-shot original, ofrece una versión ONNX sin dependencia de PyTorch para producción en CPU, y publica métricas de fidelidad frente a la anotación de referencia sobre un conjunto de test de 16.096 verbatims. La licencia MIT y la disponibilidad de código de inferencia versionado facilitan su integración en pipelines administrativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con mean pooling y cabeza lineal, más capa factorial fija y reglas de etiquetado |
| Parametros totales | 437.531.905 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncation max_length en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (se distribuye PyTorch safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | fr (francés) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (modele_complet.onnx + .onnx.data) |
| Modelo base | MoritzLaurer/deberta-v3-large-zeroshot-v2.0 |
| Pipeline | text-classification |
| Tamano del repositorio | 3,5 GB |
| Salida | 39 columnas (28 emociones + 5 scores dimensionales + 5 etiquetas binarias + neutre) |

## Arquitectura y entrenamiento

El modelo es un destilado del etiquetado zero-shot realizado en la tesis de Benjamin Levy sobre aproximadamente 161.000 opiniones JDMA. La arquitectura consta de tres bloques encadenados: primero, un alumno basado en el encoder DeBERTa-v3-large con mean pooling y una cabeza lineal que produce las 28 emociones en un único forward pass (en lugar de 28 pasadas independientes del enfoque zero-shot original); segundo, una capa factorial congelada que estandariza rangos sobre el corpus de referencia y aplica los pesos de Bartlett del análisis factorial exploratorio para obtener las 5 dimensiones; tercero, reglas deterministas de etiquetado con umbral de proximidad de 0,25 y umbral de neutralidad de 0,15.

El conjunto de test de fidelidad comprende 16.096 verbatims correspondientes al 10% más reciente (marzo a julio de 2026), no utilizados en entrenamiento. Las correlaciones con la anotación de la tesis oscilan entre 0,962 y 0,976 según la dimensión, con un error absoluto medio de 0,18 a 0,21. La dimensión dominante coincide con la de la tesis en el 87,4% de los casos (kappa de Cohen = 0,84). El formato de entrada en entrenamiento concatenaba título, línea en blanco y descripción, lo que el script de inferencia reproduce mediante las opciones `--titre` y `--description`.

## Capacidades

- Clasificación multietiqueta de emociones en opiniones de usuarios sobre servicios públicos en francés.
- Producción de 28 probabilidades de emoción por verbatim en una sola pasada de encoder.
- Cálculo de 5 puntuaciones dimensionales (satisfacción, perplejidad, desilusión, contestación, angustia) mediante capa factorial fija.
- Etiquetado binario derivado de las dimensiones con umbrales configurables en la configuración del modelo.
- Detección de neutralidad: una única etiqueta `neutre` cuando ninguna dimensión supera 0,15.
- Procesamiento por lotes: el pipeline acepta listas de textos y devuelve listas de diccionarios.
- Ejecución en CPU mediante la versión ONNX, sin necesidad de PyTorch ni de `trust_remote_code`.
- Interfaz de línea de comandos (`predire.py`) para procesar CSV con columnas de título, descripción e identificador.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un clasificador.

## Casos de uso

- Análisis de satisfacción ciudadana a escala: procesar el corpus completo de opiniones JDMA o de cualquier formulario administrativo para obtener puntuaciones de satisfacción, perplejidad, desilusión, contestación y angustia por verbatim, sustituyendo 28 pasadas zero-shot por una sola.
- Monitorización de la experiencia de usuario en trámites públicos: ingerir los comentarios de un portal de servicios y agregar las 5 dimensiones por trámite, oficina o periodo para detectar caídas de satisfacción antes de que se reflejen en encuestas.
- Alertas de angustia y contestación: usar las etiquetas binarias `detresse` y `contestation` para enrutar automáticamente los verbatims más críticos a equipos de atención especializada o a unidades de mediación.
- Detección de neutralidad en encuestas: filtrar los comentarios clasificados como `neutre` para separar opiniones sin carga emocional antes de análisis cualitativos o de muestreo manual.
- Investigación académica en administración pública: replicar o extender el etiquetado de la tesis con una versión versionada y reproducible (revision="v1.1"), manteniendo la trazabilidad de los resultados.
- Despliegue en infraestructura pública sin GPU: la versión ONNX con onnxruntime permite ejecutar el modelo en servidores CPU estándar, sin dependencia de PyTorch ni de ejecución de código remoto, lo que simplifica la validación de seguridad en entornos administrativos.
- Enriquecimiento de datasets para entrenamiento posterior: generar etiquetas dimensionales sobre grandes volúmenes de texto para alimentar modelos más pequeños o análisis estadísticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un clasificador especializado y no de un modelo generativo. Sí se publican métricas de fidelidad frente a la anotación de la tesis sobre el conjunto de test de 16.096 verbatims:

| Dimension | Correlacion | Error absoluto medio |
|---|---|---|
| satisfaction | 0,976 | 0,19 |
| perplexite | 0,968 | 0,19 |
| desillusion | 0,972 | 0,19 |
| contestation | 0,976 | 0,18 |
| detresse | 0,962 | 0,21 |

Concordancia de la dimensión dominante: 87,4% (kappa de Cohen = 0,84). Porcentaje de verbatims clasificados como neutros en el test: 1,1%.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,8 GB solo para pesos (437 millones de parámetros), más activaciones; en FP16 se reduce a unos 0,9 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo cabe holgadamente en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB o más de VRAM.
- Despliegue en CPU: la versión ONNX con onnxruntime es la opción recomendada en producción sobre CPU, sin PyTorch ni `trust_remote_code`.
- Opciones de despliegue: transformers pipeline con `trust_remote_code=True`, AutoModel/AutoTokenizer, onnxruntime mediante `predire.py`, y ejecución por línea de comandos sobre CSV.
- Latencia y throughput: no disponibles en la información proporcionada. La reducción de 28 pasadas zero-shot a una sola pasada es la principal mejora de eficiencia declarada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotions_service_public | 437 M | 512 tokens | Clasificación de emociones en opiniones de servicios públicos (fr) | MIT | Hugging Face, PyTorch + ONNX |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | ~435 M | 512 tokens | Zero-shot classification genérica | MIT | Hugging Face |
| Modelos de análisis de sentimiento en francés (p. ej. variantes CamemBERT) | 110-300 M | 512 tokens | Sentimiento positivo/negativo o multietiqueta | variable | Hugging Face |

La comparación directa con modelos de sentimiento en francés no está disponible en la información proporcionada. La diferencia principal frente al modelo base es que emotions_service_public sustituye la inferencia zero-shot de 28 pasadas por un alumno destilado de una sola pasada, con una capa factorial y reglas de etiquetado específicas del dominio JDMA.

## Limitaciones y advertencias

- Los scores son relativos: sitúan cada verbatim respecto al corpus de referencia fijo de la tesis (aproximadamente 161.000 opiniones JDMA), por lo que no son comparables directamente con otros corpus sin recalibración.
- El modelo está entrenado exclusivamente en francés y sobre el dominio de servicios públicos franceses; su rendimiento fuera de ese dominio o idioma no está documentado.
- Las 28 probabilidades de emoción son indicativas y sirven para el cálculo de las dimensiones; la propia model card advierte de que no están destinadas al análisis directo.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en verbatims atípicos, irónicos o muy cortos.
- La versión PyTorch requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio (`modeling_emotions.py`, `pipeline_emotions.py`); la model card recomienda fijar siempre la revisión (revision="v1.1") para ejecutar código congelado y auditable.
- La versión ONNX evita esa dependencia y es la recomendada para producción en CPU.
- Sesgos conocidos: no se documentan en la información disponible; al derivarse de una anotación zero-shot sobre un corpus administrativo concreto, puede heredar sesgos de ese corpus y del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base MoritzLaurer/deberta-v3-large-zeroshot-v2.0, también MIT según los tags.
- El truncado a 512 tokens puede perder información en verbatims largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benji-666/emotions_service_public
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Plataforma "Je Donne Mon Avis": https://www.plus.transformation.gouv.fr
- Universidad Paris Dauphine-PSL: https://www.dauphine.psl.eu
- DITP (Direction interministérielle de la transformation publique): https://www.modernisation.gouv.fr
