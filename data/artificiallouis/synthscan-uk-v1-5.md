# artificiallouis/SYNTHSCAN-UK-v1.5

## Resumen

SYNTHSCAN-UK-v1.5 es un modelo de clasificación de texto en inglés desarrollado por artificiallouis, orientado a la detección de texto generado por IA en el ámbito de Reino Unido. Es un fine-tune de FacebookAI/xlm-roberta-large, con intfloat/multilingual-e5-large también listado como base, y se distribuye en formato safetensors bajo licencia de investigación (synthscan-research).

El modelo se publica con el tag "deprecated" y con acceso restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de descargarlo. En el momento de la consulta registra 0 descargas y 0 likes, y el repositorio ocupa aproximadamente 0,2 GB, coherente con un modelo de tipo large (~560M de parámetros en el base).

Su relevancia es limitada dado su estado de deprecación y su nicho muy específico: investigadores interesados en detection de texto sintético en inglés británico. No resuelve generación, razonamiento ni tareas generativas; es exclusivamente un clasificador binario o de puntuación de autenticidad de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de XLM-RoBERTa large) |
| Parametros totales | no disponible (base XLM-RoBERTa large: ~560M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización estándar aplicable vía herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | synthscan-research (acceso restringido, gated) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingüe de tipo RoBERTa, adaptado como clasificador de texto (pipeline text-classification). La ficha también lista intfloat/multilingual-e5-large como modelo base, lo que sugiere que la construcción final pudo combinar o derivar de ambos, aunque no se detalla la metodología exacta de destilado o fusión.

No hay información pública sobre el corpus de entrenamiento, el número de tokens empleados, la composición del dataset, si se usó RLHF/DPO (no esperable en un clasificador) ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. El etiquetado "synthscan" indica un propósito de detección de texto sintético (ai-text-detection), orientado probablemente a variantes de inglés del Reino Unido.

## Capacidades

- Clasificación de texto en inglés para tareas de detección de texto generado por IA.
- Salida de puntuación de autenticidad o etiqueta binaria (humano/IA) según el head de clasificación entrenado.
- Uso en pipelines de análisis de contenido a escala (REST API de Hugging Face o librería transformers).
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling, agentes ni multi-step reasoning.
- Capacidades multilingües: no disponibles más allá del inglés.
- No hay modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas: filtrar publicaciones sospechosas de ser generadas por IA en inglés británico usando el clasificador como primera capa de triaje antes de revisión humana.
- Investigación académica en detección de texto sintético: evaluar y comparar metodologías de detección en corpus controlados, dado el enfoque de investigación de la licencia.
- Verificación de autenticidad de reseñas o comentarios: marcar automáticamente reseñas en inglés que probabilísticamente provengan de modelos generativos.
- Análisis de integridad en medios: ayudar a periodistas o editores a estimar la probabilidad de que un texto en inglés sea artificial antes de su publicación.
- Auditoría de datasets: detectar muestras sintéticas contaminantes dentro de corpus en inglés antes de usarlos para entrenamiento.
- Sistemas de verificación de identidad textual en foros: alertar sobre posibles cuentas automatizadas basándose en patrones de lenguaje identificados por el clasificador.
- Pipelines de clasificación por lotes: procesar grandes volúmenes de texto en inglés mediante transformers + PyTorch en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp16 para el modelo base XLM-RoBERTa large (~560M parámetros), con overhead adicional por lotes y tokenizador.
- GPU recomendadas: cualquier GPU con ≥4 GB VRAM para inferencia en precisión mixta; A100/H100 no son necesarias, pero aceleran el procesamiento por lotes a escala.
- Cabe en GPU consumer: sí, en GTX 1660 6 GB, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4070 o RTX 4090 con amplio margen.
- Opciones de despliegue: Transformers + PyTorch, Hugging Face Inference Endpoints, integración con vLLM no aplica (no es un modelo generativo), ONNX Runtime y cuantización a int8 mediante bitsandbytes o quantization tools.
- Latencia y throughput estimados: no disponible en la información proporcionada; para clasificadores encoder de este tamaño se espera del orden de milisegundos por muestra en GPU moderna, pero no hay medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artificiallouis/SYNTHSCAN-UK-v1.5 | ~560M (base) | no disponible | Detección IA texto EN | synthscan-research (gated) | Hugging Face, acceso restringido |
| FacebookAI/roberta-large | ~355M | 512 tokens | Clasificación/generación base | MIT | Abierta |
| FacebookAI/xlm-roberta-large | ~560M | 512 tokens | Multilingüe base | MIT | Abierta |
| ChatGPT-detector-roberta (RoFT, OpenAI) | ~125M-355M | 512 tokens | Detección IA texto EN | MIT (modelos comunitarios) | Abierta |

No se dispone de datos comparativos de rendimiento (benchmarks) para SYNTHSCAN-UK-v1.5 frente a alternativas públicas de detección de texto IA como RoFT, GPTZero o clasificadores basados en RoBERTa.

## Limitaciones y advertencias

- Estado "deprecated": el autor lo marca como obsoleto, por lo que no se recomienda su uso en producción nueva.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; puede no ser desplegable en pipelines automatizados sin gestión manual de la aprobación.
- Licencia synthscan-research: restringida a investigación; no apta para uso comercial sin autorización expresa del autor.
- Idioma exclusivamente inglés: no evalúa otros idiomas, y el sesgo hacia inglés británico puede reducir su precisión en otras variantes.
- Riesgo de alucinación: al ser un clasificador no genera texto, pero puede producir falsos positivos y falsos negativos, especialmente en textos híbridos o editados.
- Sesgos conocidos: no documentados en la información proporcionada; al derivarse de XLM-RoBERTa-large hereda sesgos de su corpus de entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall ni AUC.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte activo.
- No sirve como detector universal: no computa ni genera, no realiza razonamiento y su contexto máximo no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-UK-v1.5
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base secundario: https://huggingface.co/intfloat/multilingual-e5-large
