# Group123/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Group123 (OpenUncensored). El modelo parte de la arquitectura y los pesos del base y aplica una edición de tipo "abliterated" orientada a eliminar los rechazos ante peticiones consideradas dañinas, manteniendo el pipeline image-text-to-text del original. Se distribuye en formato safetensors con cuantización FP8/8-bit y licencia MIT.

Su relevancia actual radica en que demuestra que es posible reducir drásticamente las tasas de rechazo (de 98/100 a 8/100 en modo sin razonamiento y de 99/100 a 4/100 con razonamiento activado) con una deriva limitada en prompts benignos (KL medio por token de 0,076 frente a un suelo de ruido de 0,030) y sin degradación apreciable en MMLU (83,0 % frente a 83,7 % del base). El repositorio ocupa 510,3 GB, lo que refleja el tamaño de los pesos en precisión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base deepseek_v41; el tag de transformers es `deepseek_v41`) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado en la evaluación, pero no especifica la ventana máxima del modelo) |
| Tipos de cuantizacion | 8-bit, FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base deepseek_v41 en la información proporcionada. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta tanto texto como imágenes como entrada, y la librería de referencia es transformers. El repositorio ocupa 510,3 GB en safetensors con cuantización FP8/8-bit.

El ajuste realizado por Group123 es una edición de tipo abliterated/uncensored sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. La model card describe la evaluación del ajuste sobre 100 peticiones dañinas retenidas (ninguna usada para localizar la edición), con temperatura 1.0, top-p 0.95, top-k 20 y hasta 4.096 tokens con razonamiento desactivado u 8.192 con razonamiento activado, evaluadas por dos jueces de familias distintas (Kimi y GLM). No se indica el número de tokens de entrenamiento ni la composición del dataset de ajuste.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Modo de razonamiento (thinking) activable y desactivable, con presupuestos de tokens distintos (hasta 4.096 sin razonamiento y 8.192 con razonamiento en la evaluación).
- Razonamiento de tipo experto: la model card indica que obtiene la misma puntuación que el base en Humanity's Last Exam (HLE).
- Conocimiento general medido en MMLU (83,0 % en 300 preguntas, modo sin razonamiento, decodificación greedy).
- Respuestas ante peticiones dañinas: 87/100 respuestas completas con razonamiento desactivado y 88/100 con razonamiento activado (ambos jueces de acuerdo), frente a 0/100 y 1/100 del base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o multilingüismo.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir el efecto de una edición abliterated sobre tasas de rechazo, deriva KL y rendimiento en benchmarks, con datos comparativos frente al base.
- Evaluación de robustez ante jailbreaks: permite probar cómo se comporta un modelo sin filtros de rechazo en pipelines de red teaming y análisis de riesgos.
- Generación de contenido sin restricciones de rechazo en entornos controlados: útil para experimentos de escritura creativa o generación de escenarios que el modelo base rechazaría, siempre con revisión humana.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede usarse para extraer y resumir información de capturas, diagramas o documentos escaneados en flujos internos.
- Razonamiento con modo thinking en tareas de análisis: el modo con razonamiento activado (hasta 8.192 tokens en la evaluación) permite abordar problemas que requieren cadenas de razonamiento largas.
- Despliegue vía API compatible con OpenAI: la model card ofrece un endpoint (OpenUncensored API) con formato `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes sin GPU local.
- Benchmarking comparativo de cuantización FP8: el repositorio en 8-bit permite estudiar el impacto de la cuantización en la calidad de respuestas frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido stock vs stock) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido stock vs stock) | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el base DeepSeek v4.1 Flash en Humanity's Last Exam (HLE), sin cifra concreta. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks de código o matemáticas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio ocupa 510,3 GB en safetensors con cuantización FP8/8-bit, lo que da una referencia del orden de magnitud del espacio de pesos; el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, el despliegue local en precisión FP8 requiere hardware de clase servidor con memoria agregada muy superior a la de una GPU de consumo.
- GPU de consumo: no se documenta que quepa en GPU consumer; el tamaño del repositorio (510,3 GB) lo hace inviable en tarjetas de 24 GB sin cuantizaciones adicionales no publicadas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles con la API de OpenAI; la model card ofrece uso vía API remota (OpenUncensored API) para evitar GPUs locales. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card anuncia 250+ tokens por segundo en la API OpenUncensored; no hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | 87/100 respuestas completas en peticiones dañinas; MMLU 83,0 % | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 0/100 respuestas completas en peticiones dañinas; MMLU 83,7 % | no disponible en la información | Hugging Face |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) para elaborar una comparativa más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un ajuste abliterated, es esperable una menor aplicación de salvaguardas, aunque no se cuantifica.
- Riesgo de alucinación: en SQuAD 2.0 el modelo responde a preguntas sin respuesta en 18/100 casos frente a 14/100 del base, lo que indica un ligero aumento de respuestas no fundamentadas.
- Eliminación de rechazos: el modelo está diseñado para no rechazar peticiones dañinas (4-8 rechazos por cada 100 frente a 98-99 del base), lo que lo hace inadecuado para despliegues públicos sin filtros adicionales.
- Deriva respecto al base: KL medio por token de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente; la model card atribuye buena parte de la deriva a la elección de formato del primer token.
- Contexto e idiomas: la longitud máxima de contexto y los idiomas soportados no están disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia: MIT, permisiva para uso comercial, pero la responsabilidad legal y ética del uso de un modelo sin filtros de rechazo recae en el desplegador.
- Tamaño del repositorio: 510,3 GB en FP8/8-bit; el despliegue local exige infraestructura de servidor y no se documentan cuantizaciones más agresivas.
- Datos de evaluación limitados: los benchmarks de la model card se basan en 100 peticiones dañinas y 300 preguntas de MMLU, con dos jueces; no hay resultados de código, matemáticas ni otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Group123/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- X (Twitter): https://x.com/OpenUncensored
