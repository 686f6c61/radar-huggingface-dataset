# kaushik-harsh-99/Qwen3.5-2B-RAG-Decision

## Resumen

Qwen3.5-2B-RAG-Decision es un modelo de evaluación especializado, desarrollado por el usuario kaushik-harsh-99, que parte del modelo base Qwen/Qwen3.5-2B y lo ajusta mediante LoRA para puntuar la calidad de respuestas generadas en sistemas RAG (Retrieval-Augmented Generation). En lugar de generar texto libre, el modelo lee una vez la pregunta, la respuesta candidata y las evidencias recuperadas (texto, páginas de documento e imágenes) y devuelve directamente puntuaciones entre 0 y 1 para hasta 28 criterios de evaluación, como corrección, fidelidad a la evidencia, precisión de citas y anclaje visual.

El modelo aborda un problema concreto de los pipelines RAG: la necesidad de un juez automático fiable y rápido que no dependa de APIs externas ni de generación autoregresiva de JSON. Según la model card, reduce el error de puntuación un 52 % frente al Qwen base en las rúbricas compartidas y baja el tiempo mediano de evaluación de 5,57 s a 0,30 s por ejemplo en el benchmark de Kaggle, gracias a que la cabeza de decisión produce todas las puntuaciones en un único forward pass.

Se distribuye como un export fusionado en BF16 con el backbone completo, tokenizer, processor, cabeza de decisión y mapeos de calibración, bajo licencia Apache 2.0. Es relevante para equipos que construyen pipelines RAG con evaluación continua y necesitan un evaluador local, multimodal y de bajo coste computacional que quepa en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con cabeza de decisión de 28 criterios y calibración por criterio |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | presupuesto de entrenamiento de 8.192 tokens; cobertura de benchmark insuficiente por encima de 16K tokens |
| Tipos de cuantizacion | export en BF16 (no cuantizado); el run original de Kaggle usó base de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye carpeta opcional `adapter/` con el LoRA original |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del backbone Qwen3.5-2B, un transformer decoder-only de 2.274 millones de parámetros, al que se añade una cabeza de decisión que emite puntuaciones para 28 criterios de rúbrica en una sola pasada. El ajuste se realizó mediante LoRA de rango 16 durante una época sobre 60.284 ejemplos elegibles, con un presupuesto de 8.192 tokens por ejemplo. Los objetivos de entrenamiento provinieron de GPT-6 Luna, mientras que Gemini Decision 1 aportó los objetivos separados de calibración y de benchmark.

Una innovación destacable es el enfoque de inferencia: en lugar de generar JSON autoregresivamente como el modelo base, la cabeza de decisión devuelve las puntuaciones directamente en un único forward pass, lo que explica la reducción de latencia. El script de inferencia aplica por defecto una calibración por criterio (con opción `--raw` para ver las puntuaciones sin calibrar). El export publicado fusiona la actualización LoRA en los pesos BF16 sin cuantizar del modelo base; la model card advierte que los números reportados proceden del run original con base de 4 bits en Kaggle y que el export fusionado puede diferir numéricamente.

## Capacidades

- Evaluación de respuestas RAG: puntúa hasta 28 criterios de rúbrica con valores entre 0 y 1, incluyendo corrección de la respuesta, fidelidad a la evidencia, precisión de citas, claridad y anclaje visual.
- Entrada multimodal: acepta evidencia en forma de texto, páginas de documento e imágenes (pipeline image-text-to-text).
- Puntuación en un solo paso: produce todas las puntuaciones seleccionadas en un único forward pass, sin generación autoregresiva.
- Calibración por criterio: aplica mapeos de calibración ajustados contra las puntuaciones de referencia de Gemini Decision 1, con opción de devolver puntuaciones crudas.
- Selección de criterios: permite solicitar criterios concretos mediante `--criterion` repetido u obtener los 28 por defecto.
- Evaluación de OCR: incluye un criterio específico de precisión de OCR sobre evidencia visual.
- No se documentan capacidades de tool calling, agentes, matemáticas o razonamiento general más allá de la tarea de evaluación para la que fue ajustado.

## Casos de uso

- Evaluación automática de pipelines RAG en producción: el modelo puntúa cada respuesta generada contra la evidencia recuperada con fidelidad y corrección, permitiendo monitorizar la calidad de forma continua sin depender de APIs de jueces externos y con una latencia mediana de 0,30 s por ejemplo.
- Control de calidad de citas: el criterio de precisión de citas permite detectar respuestas que atribuyen afirmaciones a pasajes que no las respaldan, útil en sistemas de atención al cliente o documentación técnica donde la trazabilidad es obligatoria.
- Evaluación de documentos escaneados con OCR: al aceptar imágenes como evidencia y disponer de un criterio de precisión de OCR, sirve para validar respuestas construidas sobre páginas escaneadas en flujos de digitalización.
- Anclaje visual en RAG multimodal: el criterio de visual grounding permite comprobar que la respuesta se apoya realmente en las imágenes recuperadas, aplicable a sistemas de soporte técnico con capturas o diagramas.
- Filtrado y priorización de respuestas candidatas: dado que devuelve puntuaciones numéricas por criterio, puede usarse como reranker de respuestas en un pipeline que genere varias candidatas y seleccione la mejor según umbrales configurables.
- Evaluación comparativa de versiones del sistema: al comparar contra puntuaciones de referencia (Gemini Decision 1) y ofrecer métricas de error por criterio, permite medir el impacto de cambios en el retriever o en el generador antes de desplegarlos.
- Generación de datasets de evaluación a escala: su bajo coste por ejemplo (0,30 s) y su naturaleza local permiten puntuar miles de ejemplos en lotes para construir conjuntos de validación internos.

## Benchmarks y rendimiento

Resultados reportados en la model card (run original con base de 4 bits en Kaggle; el export fusionado en BF16 puede diferir):

| Medida | Qwen3.5-2B base | Cabeza de decisión cruda | Cabeza calibrada |
|---|---:|---:|---:|
| Diferencia media frente a Gemini en puntuaciones compartidas (menor es mejor) | 28,26 puntos | 19,47 puntos | 13,48 puntos |
| Puntuaciones compartidas dentro de 15 puntos de Gemini (mayor es mejor) | 41,8 % | 50,5 % | 64,7 % |
| Todas las puntuaciones objetivo dentro de 15 puntos, contando salidas ausentes como fallo (mayor es mejor) | 29,4 % | 51,3 % | 66,7 % |

| Criterio | MAE calibrado |
|---|---:|
| Answer clarity | 5,6 puntos |
| OCR accuracy | 8,3 puntos |
| Answer correctness | 15,4 puntos |
| Faithfulness | 18,1 puntos |

Datos adicionales: la comparación de puntuaciones compartidas cubre 43.729 puntuaciones de rúbrica; el modelo base devolvió salida válida en 2.206 de 3.000 ejemplos; el tiempo mediano de puntuación bajó de 5,57 s a 0,30 s por ejemplo (excluyendo carga del modelo y preparación de entrada). La cobertura de benchmark por encima de 16K tokens fue insuficiente para estimar calidad, y el error de OCR aumentó tras la calibración en este run.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,6 GB en BF16, por lo que se necesita aproximadamente 5-6 GB de VRAM para cargar backbone, cabeza y tokenizer en BF16, más memoria para entradas multimodales.
- GPU recomendadas: A100 o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090 o similares con al menos 8 GB de VRAM para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con cuantización adicional (no incluida en el export) cabría en GPUs de 6 GB.
- Opciones de despliegue: transformers con el `inference.py` incluido en el repo; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,30 s de mediana por ejemplo en el benchmark de Kaggle (excluyendo carga del modelo y preparación de entrada), frente a 5,57 s del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-RAG-Decision | 2,27 B | 8.192 tokens de entrenamiento | Cabeza de decisión de 28 criterios, multimodal | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,27 B | no disponible | Generación de texto/JSON autoregresiva | no disponible | Hugging Face |
| Gemini Decision 1 | no disponible | no disponible | Juez de referencia para calibración y benchmark | propietaria | API propietaria |

No se dispone de datos publicados sobre otros evaluadores RAG open source comparables en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones se calibraron contra Gemini Decision 1: la "calidad" medida es proximidad a ese juez, no una verdad absoluta, e incorpora los sesgos del juez de referencia.
- Los resultados de benchmark proceden del run original con base de 4 bits; el export fusionado en BF16 puede diferir numéricamente y no se han publicado métricas del export.
- Cobertura insuficiente por encima de 16K tokens: la calidad de puntuación en contextos largos no está estimada.
- El error de OCR aumentó tras la calibración en el run reportado, por lo que el criterio de OCR debe tratarse con cautela.
- El modelo base devolvió salida válida en solo 2.206 de 3.000 ejemplos; aunque la cabeza de decisión evita la generación de JSON, conviene validar el formato de salida en producción.
- Riesgo de alucinación en las puntuaciones: al ser un modelo de 2,27 B, puede asignar valores poco fiables en casos ambiguos o fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del idioma o idiomas de los datos de entrenamiento.
- El prompt debe seguir el mismo formato que el dataset de entrenamiento, lo que limita su uso directo sin adaptación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con la advertencia de que los artefactos de entrenamiento (LoRA) están en la carpeta opcional `adapter/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushik-harsh-99/Qwen3.5-2B-RAG-Decision
- Dataset de fine-tuning: https://huggingface.co/datasets/kaushik-harsh-99/RAG-Eval-Decision-FineTuning
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Métricas completas de benchmark: metrics.json (incluido en el repositorio del modelo)
- Script de inferencia: inference.py (incluido en el repositorio del modelo)
