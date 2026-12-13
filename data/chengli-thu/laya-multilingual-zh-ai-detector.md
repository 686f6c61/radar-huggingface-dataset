# chengli-thu/laya-multilingual-zh-ai-detector

## Resumen

Laya Multilingual zh/ai detector es un modelo de clasificación de tokens (token-classification) especializado en la detección de texto generado por inteligencia artificial en chino e inglés. Lo desarrolla el usuario chengli-thu como un fine-tuning del modelo base convaiinnovations/laya-multilingual, y su propósito es triple: devolver una probabilidad global de que un texto sea artificial, una máscara binaria por token que identifica qué fragmentos concretos son de origen IA, y una estimación de la proporción de contenido artificial dentro del documento.

El modelo resulta relevante porque aborda un problema cada vez más acuciante en plataformas educativas, editoriales y de moderación de contenido: distinguir texto humano de texto generado por LLM, incluso en documentos mixtos donde conviven párrafos originales y párrafos sintéticos. A diferencia de los detectores puramente a nivel de documento, este modelo ofrece granularidad a nivel de token, lo que permite señalar exactamente qué tramos fueron generados artificialmente.

Con 309 millones de parámetros, licencia Apache 2.0 y soporte para ventanas de hasta 16 fragmentos de 2.048 tokens, el modelo se posiciona como una herramienta práctica para pipelines de moderación y auditoría de contenido, aunque con advertencias importantes sobre su rendimiento real fuera del dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de convaiinnovations/laya-multilingual) con tres cabezas de clasificación |
| Parametros totales | 309.154.948 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 ventanas de hasta 2.048 tokens cada una (cobertura limitada, con metadatos de cola no procesada) |
| Tipos de cuantizacion | FP32 (pesos publicados); se exploraron INT8 dinámico y INT4 bloque-128 a nivel local, pero no se publican checkpoints cuantizados |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); exportación ONNX FP32 disponible solo en el proyecto local, no en el Hub |

## Arquitectura y entrenamiento

El modelo parte del checkpoint convaiinnovations/laya-multilingual (revisión upstream `e4e9ddf21a7b1903b7acffd8814ad4307bf63a67`) y añade tres cabezas de predicción: una para la probabilidad global de texto IA, otra para la clasificación por token (máscara binaria IA/humano) y una tercera para estimar la proporción de contenido artificial. El entrenamiento consistió en tres épocas sobre 999.061 registros etiquetados (341.346.152 tokens supervisados), con 174.083 registros en chino y 824.978 en inglés. Las fuentes de datos incluyen Zhihu (39.624 zh), OpenReview (12.270 en), C-HAT-240K (117.306 zh), GPABench2 (794.493 en) y artículos académicos (35.368, de los cuales 18.215 en inglés y 17.153 en chino). El checkpoint publicado es el de la época 1, seleccionado por validación priorizando recall global de IA, luego accuracy y finalmente menor tasa de falsos positivos sobre texto humano.

Una innovación técnica destacable es el soporte de offsets en caracteres Unicode y offsets paralelos en UTF-16 para interfaces de navegador, lo que facilita la integración en aplicaciones web. También se exportó un grafo ONNX FP32 con dimensiones dinámicas de batch y secuencia (1.237.322.539 bytes) que validó contra PyTorch con tolerancias `atol=1e-4` y `rtol=1e-4`, aunque dicho fichero no se distribuye en el repositorio del Hub. Se exploró cuantización post-entrenamiento (INT8 dinámico redujo el paquete ONNX un 26,7%; INT4 bloque-128 lo redujo un 86,0%), pero el grafo INT4 resultó más lento que FP32 en CPU de escritorio para longitudes de 512, 1.024 y 2.048 tokens, y no se publicó ningún modelo cuantizado.

## Capacidades

- Detección de texto generado por IA a nivel de documento: devuelve `probability_ai`, `prediction` y `ai_proportion`.
- Clasificación por token: genera una máscara binaria (`1` = similar a IA, `0` = similar a humano, `null` = fuera de la ventana analizada) con offsets en caracteres Unicode y UTF-16.
- Procesamiento de texto mixto: identifica segmentos artificiales dentro de documentos con partes humanas y partes generadas.
- Soporte bilingüe chino-inglés, tanto en entrada como en el etiquetado de entrenamiento.
- Manejo de entradas largas mediante ventanas múltiples (hasta 16 ventanas de 2.048 tokens) con metadatos de cobertura para señalar colas no procesadas.
- Integración como librería Python mediante la clase `ThreeHeadDetector` y script `predict.py` incluido.
- Exportación ONNX experimental (no publicada) para inferencia local y potencial uso en navegador con ONNX Runtime Web y backend WASM.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificación, no generativo.

## Casos de uso

- Moderación de contenido en plataformas educativas: detectar si un ensayo o trabajo académico ha sido generado total o parcialmente por IA, usando la probabilidad global y la máscara por token para señalar los párrafos sospechosos.
- Auditoría editorial de artículos y manuscritos: revisar envíos a revistas o medios comprobando la proporción estimada de contenido artificial y localizando los tramos concretos afectados.
- Moderación de foros y comunidades chinas (Zhihu, foros técnicos): el modelo está entrenado específicamente con datos de Zhihu, por lo que es adecuado para detectar contenido sintético en plataformas de habla china.
- Detección de reseñas falsas en comercio electrónico: analizar reseñas en chino o inglés y marcar las generadas automáticamente mediante la máscara por token y la probabilidad de documento.
- Filtrado previo en pipelines de curación de datos: descartar documentos generados por LLM antes de usarlos en entrenamiento de otros modelos, aprovechando la salida de proporción de IA para aplicar umbrales configurables.
- Verificación de originalidad en plataformas de publicación: integrar el detector como servicio HTTP que devuelva la máscara por token y los offsets UTF-16, facilitando el resaltado en interfaces web.
- Investigación sobre detección de texto sintético: usar el modelo como línea base bilingüe y comparar sus umbrales (documento 0,05; token 0,45) en conjuntos de datos independientes.

## Benchmarks y rendimiento

Los resultados publicados provienen del split congelado Zhihu split 0 (19.797 ejemplos: 9.997 documentos de texto puro y 9.800 documentos mixtos A/B). El autor advierte explícitamente que **no es un test ciego**: se usó en el desarrollo previo y en la selección de checkpoints, por lo que son reevaluaciones de histórico de desarrollo y no garantías de generalización.

| Medida | Resultado |
|---|---:|
| Recall de IA en documentos puros (umbral guardado 0,05) | 99,74% |
| Tasa de falsos positivos sobre humano en documentos puros (umbral 0,05) | 8,08% |
| Macro-F1 de documento en documentos puros (umbral 0,05) | 0,9582 |
| Recall de IA / falsos positivos sobre humano (umbral común 0,5) | 99,38% / 2,70% |
| Macro-F1 de token en documentos puros / mixtos | 0,9677 / 0,8358 |
| Macro-F1 de segmento fuente en documentos mixtos | 0,6732 |
| IoU de token IA en documentos mixtos / F1 de frontera (±1 token) | 0,8271 / 0,1107 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo. Las métricas completas, predicciones por ejemplo y comparaciones de cobertura común están en `local_data/011-08-evaluation-laya-final/` del proyecto de entrenamiento, no incluidas en el repositorio del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,24 GB solo para pesos (309 M de parámetros × 4 bytes), más memoria de activaciones según longitud de secuencia; con batch pequeño cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para secuencias de 2.048 tokens y batches grandes conviene 16 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4090 y equivalentes; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers con PyTorch (ruta soportada y empaquetada), script `predict.py` incluido, y ONNX Runtime (grafo FP32 experimental no publicado en el Hub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma publicada. El autor midió forwards en CPU de escritorio para longitudes de 512, 1.024 y 2.048 tokens al comparar INT4 frente a FP32, pero no se publican cifras concretas. El rendimiento en navegador (WASM) no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| laya-multilingual-zh-ai-detector | 309 M | 16 × 2.048 tokens | zh, en | Apache 2.0 | Detección IA por documento y token |
| Modelos de detección de IA tipo GPTZero / OpenAI classifier | no disponible | no disponible | multilingüe | propietaria | Detección IA a nivel de documento |
| Detectores basados en RoBERTa fine-tuneados | ~125 M | 512 tokens | según fine-tuning | variable | Detección IA binaria de documento |

No se dispone de datos públicos comparables de benchmarks entre estos modelos en la información proporcionada. La principal diferencia de este modelo frente a alternativas propietarias es su granularidad por token y su licencia Apache 2.0, que permite uso comercial y modificación.

## Limitaciones y advertencias

- El split de evaluación no es ciego: se usó en el desarrollo y la selección de checkpoints, por lo que las métricas publicadas no garantizan generalización.
- La tasa de falsos positivos sobre texto humano es material: 8,08% con el umbral guardado de 0,05, lo que puede penalizar a autores humanos en producción.
- El modelo no se ha evaluado de forma independiente en texto naturalmente mixto ni en otros dominios distintos de los de entrenamiento.
- El rendimiento en documentos mixtos es notablemente inferior: macro-F1 de segmento fuente de 0,6732 y F1 de frontera de solo 0,1107, lo que limita la precisión al delimitar exactamente dónde empieza y acaba el texto IA.
- Sesgos potenciales derivados de las fuentes de entrenamiento: sobrerrepresentación de Zhihu y GPABench2, lo que puede afectar a otros estilos o registros.
- Riesgo de alucinación no aplica (modelo discriminativo), pero sí de clasificaciones erróneas con alta confianza; la salida es una estimación del modelo, no una prueba de autoría.
- Cobertura limitada: entradas largas se truncan a 16 ventanas de 2.048 tokens; la cola no procesada se señala en metadatos pero no se analiza.
- Solo soporta chino e inglés; otros idiomas no están cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no redistribuye los datos de entrenamiento y no ofrece garantías sobre el rendimiento en producción.
- Los artefactos ONNX, el demo de navegador y los modelos cuantizados no están publicados en el Hub, por lo que no son directamente utilizables desde el repositorio.
- Requiere Python 3.10–3.12 y dependencias incluidas en `requirements.txt`; la entrada en blanco lanza `ValueError`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Revisión fijada recomendada: `b465c1b1c349919a2030eaa34aede1746c31981b`
- Revisión upstream del modelo base: `e4e9ddf21a7b1903b7acffd8814ad4307bf63a67`
