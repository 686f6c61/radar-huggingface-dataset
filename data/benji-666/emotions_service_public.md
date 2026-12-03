# benji-666/emotions_service_public

## Resumen

emotions_service_public es un modelo de clasificación de texto en francés desarrollado por benji-666 (Benjamin Levy, Universidad Paris Dauphine-PSL, en colaboración con la DITP). Su función es analizar opiniones de usuarios sobre servicios públicos franceses (plataforma «Je Donne Mon Avis») y devolver 39 columnas de salida en una sola pasada de texto: 28 probabilidades de emociones, cinco puntuaciones de dimensiones latentes y cinco etiquetas binarias de dimensión más una etiqueta de neutralidad.

El modelo no es un LLM generativo, sino un codificador de arquitectura DeBERTa-v3-large (437,5 millones de parámetros) adaptado mediante destilación para reproducir la anotación zero-shot de la tesis doctoral de su autor. Sustituye 28 pasadas independientes de un modelo zero-shot por una única pasada de un alumno destilado, con mean pooling y una cabeza lineal, a la que se añade una capa factorial fija (rangos estandarizados y pesos Bartlett de un análisis factorial exploratorio) y reglas de etiquetado con umbrales de 0,25 y 0,15.

Es relevante en el ámbito de la administración pública francesa porque permite procesar grandes volúmenes de verbatims de forma trazable y reproducible, con versiones PyTorch y ONNX, licencia MIT y métricas de fidelidad publicadas frente a la anotación de referencia de la tesis.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con mean pooling y cabeza lineal, más capa factorial fija y reglas de etiquetado |
| Parámetros totales | 437.531.905 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenización con truncation y max_length=512 en los ejemplos de la model card) |
| Tipos de cuantización | no disponible (se publican pesos PyTorch safetensors y grafo ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (modele_complet.onnx y .onnx.data) |

## Arquitectura y entrenamiento

El modelo es un alumno destilado construido sobre el codificador `MoritzLaurer/deberta-v3-large-zeroshot-v2.0`. En lugar de ejecutar 28 clasificaciones zero-shot independientes, una por emoción, el alumno produce las 28 probabilidades de emoción en un único paso hacia delante mediante mean pooling y una cabeza lineal. Sobre esas probabilidades se aplica una capa factorial congelada: primero se estandarizan los rangos respecto al corpus de referencia de la tesis (aproximadamente 161.000 opiniones de JDMA) y después se aplican los pesos de Bartlett obtenidos de un análisis factorial exploratorio (EFA). Finalmente, las reglas de etiquetado convierten los cinco scores de dimensión en etiquetas binarias: una dimensión se activa si su score está a menos de 0,25 del score máximo, y la etiqueta `neutre` se activa si el score máximo no supera 0,15.

El entrenamiento se realizó por destilación a partir de la anotación zero-shot de la tesis de Benjamin Levy sobre opiniones de la plataforma «Je Donne Mon Avis». No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La model card indica que el conjunto de test de fidelidad son 16.096 verbatims (el 10% más reciente, de marzo a julio de 2026) no usados en entrenamiento, y que el formato de entrada durante el entrenamiento era título, una línea vacía y descripción.

## Capacidades

- Clasificación multi-etiqueta de emociones en textos cortos y medios en francés, con 28 emociones evaluadas de forma independiente.
- Cálculo de cinco dimensiones latentes (satisfaction, perplexité, désillusion, contestation, détresse) mediante scores de Bartlett.
- Etiquetado binario por dimensión con umbral de proximidad de 0,25 y detección de neutralidad con umbral de 0,15.
- Procesamiento por lotes: el pipeline acepta una lista de textos y devuelve una lista de diccionarios de 39 claves.
- Salida directa del tensor de 39 columnas mediante `AutoModel` y `AutoTokenizer` con `trust_remote_code=True`.
- Versión ONNX ejecutable sin PyTorch ni `trust_remote_code`, orientada a producción en CPU.
- Interfaz de línea de comandos (`predire.py`) para procesar CSV con columnas de título, descripción e identificador.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es un modelo discriminativo de extracción de características y clasificación.

## Casos de uso

- Análisis de opiniones ciudadanas a escala: procesar los verbatims de plataformas como «Je Donne Mon Avis» para obtener las cinco dimensiones emocionales de la tesis en una sola pasada, con throughput alto en CPU mediante ONNX.
- Monitorización de la satisfacción en servicios públicos: agregar los scores de `satisfaction` y `detresse` por organismo o trámite para detectar caídas de calidad y priorizar revisiones.
- Detección temprana de contestación y desilusión: usar las etiquetas binarias de `contestation` y `désillusion` para enrutar los casos más críticos a equipos de atención especializada.
- Investigación académica reproducible: replicar la anotación zero-shot de la tesis sobre nuevos corpus sin ejecutar 28 modelos zero-shot, fijando la revisión `v1.1` para garantizar trazabilidad.
- Enriquecimiento de datasets para entrenamiento: generar las 39 columnas como etiquetas auxiliares en corpus de opiniones administrativas y usarlas en modelos posteriores de clasificación o resumen.
- Integración en pipelines de datos con pandas: el script `predire.py` permite procesar ficheros CSV delimitados por punto y coma y volcar los resultados a otro CSV, adecuado para flujos ETL de administraciones públicas.
- Análisis de neutralidad: identificar el porcentaje de verbatims neutros (1,1% en el test de la tesis) para separar opiniones sin carga emocional clara del resto del corpus.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la anotación de la tesis sobre un test de 16.096 verbatims (marzo a julio de 2026), no benchmarks estándar como MMLU o HumanEval:

| Dimensión | Correlación | Error absoluto medio |
|---|---|---|
| satisfaction | 0,976 | 0,19 |
| perplexité | 0,968 | 0,19 |
| désillusion | 0,972 | 0,19 |
| contestation | 0,976 | 0,18 |
| détresse | 0,962 | 0,21 |

La dimensión dominante coincide con la de la tesis en el 87,4% de los casos (kappa de Cohen = 0,84). En ese test, el 1,1% de los verbatims se clasifican como neutros. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: aproximadamente 1,8 GB en fp32 para los 437,5 millones de parámetros, más overhead de activaciones; alrededor de 0,9 GB en fp16. Cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aumentan el throughput.
- La versión ONNX está pensada para producción en CPU y no requiere PyTorch ni `trust_remote_code`.
- Opciones de despliegue: `transformers` con `pipeline` y `trust_remote_code=True` (PyTorch), ONNX Runtime con el script `predire.py`, y ejecución por línea de comandos sobre CSV. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benji-666/emotions_service_public | 437,5 M | no disponible | Clasificación de emociones en francés (39 columnas) | MIT | Hugging Face, PyTorch y ONNX |
| MoritzLaurer/deberta-v3-large-zeroshot-v2.0 | no disponible | no disponible | Clasificación zero-shot NLI | no disponible | Hugging Face |
| Modelos DeBERTa-v3-large genéricos | ~435 M | 512 tokens típicamente | Clasificación y NLI | MIT (DeBERTa) | Hugging Face |

La comparación directa con alternativas de la misma tarea no está disponible en la información proporcionada, ya que no se documentan otros modelos de clasificación de emociones específicos para opiniones de servicios públicos franceses.

## Limitaciones y advertencias

- Los scores son relativos: sitúan cada verbatim respecto al corpus de referencia fijo de la tesis (aproximadamente 161.000 opiniones de JDMA), por lo que no son comparables con otros corpus sin recalibración.
- El modelo está entrenado y validado únicamente en francés y sobre el dominio de opiniones de servicios públicos; su uso en otros dominios o idiomas no está garantizado.
- Las 28 probabilidades de emoción son indicativas y sirven para calcular las dimensiones; la model card advierte que no están destinadas al análisis directo.
- La arquitectura es personalizada y requiere `trust_remote_code=True` en la versión PyTorch, lo que implica ejecutar código del repositorio; se recomienda fijar siempre la revisión (`v1.1`) para tener un código congelado y auditable.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o muy cortos; la fidelidad medida es alta pero no perfecta (kappa = 0,84 en la dimensión dominante).
- Licencia MIT, que permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- El formato de entrada debe respetar la construcción de entrenamiento (título, línea vacía, descripción) para obtener resultados comparables; usar las opciones `--titre` y `--description` del script.
- No se documentan sesgos específicos en la información disponible, pero al derivar de un corpus de opiniones administrativas francesas puede heredar sesgos de ese dominio y de la anotación zero-shot original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benji-666/emotions_service_public
- Modelo base: https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0
- Plataforma «Je Donne Mon Avis»: https://www.plus.transformation.gouv.fr
