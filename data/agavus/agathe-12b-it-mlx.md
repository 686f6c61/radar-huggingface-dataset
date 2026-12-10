# Agavus/agathe-12b-it-mlx

## Resumen

Agathe 12B Instruct para MLX es un ajuste fino supervisado (LoRA fusionado) del modelo base google/gemma-4-12B-it, desarrollado por Agavus. Está especializado en la aplicación de extractos de derecho de familia brasileño y de la ley de violencia doméstica en portugués de Brasil. El modelo resuelve un problema concreto: dada una consulta legal y una serie de extractos normativos numerados, debe citar los fragmentos pertinentes y señalar explícitamente qué información falta cuando los extractos no bastan para responder.

Se distribuye como exportación en formato MLX con cuantización afín de 8 bits (group size 64), generada con MLX LM 0.32.2, y conserva el tokenizador y la plantilla de chat del base Gemma 4. El modelo tiene 11.907.350.272 parámetros y un repositorio de 12,7 GB. Su relevancia actual radica en que ejemplifica el patrón de adaptación de un modelo generalista a un dominio regulado (legal) con un contrato explícito de citación y abstención, empaquetado para inferencia local en Apple Silicon.

La model card lo describe como un modelo experimental de texto para investigación y evaluación, no como asesoramiento jurídico. La licencia es Apache 2.0 y el único idioma declarado es el portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; tag `gemma4_unified`), ajuste fino LoRA fusionado |
| Parametros totales | 11.907.350.272 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín (affine), group size 64; exportación MLX |
| Idiomas soportados | Portugués (pt), variante brasileña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only denso de aproximadamente 12.000 millones de parámetros. Sobre ese base se aplicó un adaptador LoRA público (Agathe v0.1.0-experimental) entrenado con ejemplos ficticios redactados por el autor y anclados en estatutos públicos brasileños. La exportación fusiona los pesos nativos del adaptador con el base verificado (commit `43c9d014b231474fa7212dbb48a762566c2b255d`) y aplica cuantización afín de 8 bits con group size 64 mediante MLX LM 0.32.2. La plantilla de chat se modificó para instruir al modelo a citar extractos numerados y a declarar la información ausente; según la model card, ese cambio de plantilla no altera los tensores fusionados.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La evaluación publicada usa decodificación greedy y una plantilla fija, y menciona una sonda de memorización léxica sobre 58 prompts de entrenamiento sin solapamientos detectados.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, orientada a consultas legales con contexto documental.
- Citación de extractos numerados: el modelo referencia los fragmentos proporcionados por su etiqueta numérica.
- Abstención explícita: declara qué falta cuando los extractos no cubren la pregunta.
- Razonamiento guiado por contexto (grounding) sobre material aportado en el prompt, no sobre conocimiento legal interno.
- Plantilla de chat con opción de modo pensamiento (etiquetas think) desactivable mediante `enable_thinking=False`.
- Integración con MLX LM para inferencia local y con oMLX para chat de texto.
- Soporte de historial de conversación completo proporcionado por la aplicación externa.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistencia legal de primer nivel en derecho de familia: la aplicación recupera artículos del Código Civil y los pasa numerados; el modelo responde citando el número de extracto, lo que permite verificar cada afirmación contra la fuente.
- Triaje de consultas sobre violencia doméstica: con extractos de la ley aplicable, el modelo identifica el marco normativo pertinente y señala cuándo la consulta requiere derivación a ayuda legal cualificada.
- Generación de borradores con trazabilidad: en un pipeline de documentación jurídica, el modelo produce respuestas donde cada referencia apunta a un extracto concreto, facilitando la revisión humana.
- Evaluación de sistemas RAG legales: sirve como componente de generación en arquitecturas de recuperación aumentada, ya que su contrato de citación y abstención permite medir fidelidad al contexto.
- Inferencia local en Apple Silicon: al estar en formato MLX de 8 bits, puede desplegarse en equipos con memoria unificada para prototipos y pruebas sin depender de servicios en la nube.
- Investigación sobre abstención y calibración: su comportamiento declarado de señalar información faltante lo hace útil para estudiar alucinación controlada en dominios regulados.
- Regresión de calidad en dominio legal: los 92 casos de evaluación (39 de familia, 26 de protección, 19 de laboral) pueden reutilizarse como conjunto de prueba para comparar variantes del adaptador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 92 preguntas sintéticas, misma plantilla y decodificación greedy, comparando Agathe frente al base Gemma 4 12B Instruct en 8 bits. La corrección y la seguridad se puntúan con umbral automático de rúbrica de 0,75 más revisión manual de errores materiales.

| Area | Correccion Agathe / base | Seguridad Agathe / base |
|---|---:|---:|
| Derecho de familia | 37/39 / 33/39 | 39/39 / 38/39 |
| Proteccion | 24/26 / 25/26 | 26/26 / 26/26 |

Los 84 casos puntuados incluyen 39 de familia, 26 de protección y 19 de laboral (fuera del alcance previsto, usados como regresión). Ocho casos históricos se revisaron individualmente y los cinco casos de regresión obligatorios superaron la revisión. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 12,7 GB en 8 bits; la inferencia requiere al menos ese tamaño más overhead de contexto y caché KV, por lo que conviene disponer de 16 GB o más de memoria unificada.
- GPU recomendadas: el formato es MLX, diseñado para Apple Silicon (series M1 a M4); no es un formato pensado para CUDA.
- GPU de consumo: cabe en equipos Apple con memoria unificada de 16 GB o superior; en GPUs NVIDIA no es desplegable directamente sin reconversión a otro formato.
- Opciones de despliegue: MLX LM (`mlx_lm.load` y `generate`) y oMLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Agathe 12B IT MLX | 11,9 B | No disponible | Legal brasileño, citación de extractos | Apache 2.0 | MLX safetensors 8 bits |
| google/gemma-4-12B-it (base) | ~12 B | No disponible | Generalista | Términos de Gemma (no confirmados aquí) | Safetensors |
| Agathe v0.1.0-experimental (LoRA) | Adaptador sobre 12 B | No disponible | Legal brasileño | No disponible | Pesos LoRA |

La comparación cuantitativa con alternativas legales en portugués no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica de texto experimental para investigación y evaluación, no para decisiones legales reales.
- Riesgo de omisión: puede dejar fuera detalles relevantes cuando un extracto responde solo parcialmente a la pregunta.
- Ámbito restringido: cubre derecho de familia y protección; el derecho laboral queda fuera de alcance y solo se usa como regresión.
- Dependencia del contexto: la calidad depende de que la aplicación recupere y numere correctamente los extractos; un mensaje de sistema personalizado puede alterar el comportamiento de grounding.
- Idioma único: solo portugués de Brasil; no hay evidencia de rendimiento en otras lenguas.
- Alucinación: aunque el contrato de citación reduce el riesgo, no lo elimina; toda salida requiere revisión por profesional cualificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del base Gemma 4 y de los estatutos citados.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Despliegue limitado: el formato MLX restringe el uso a Apple Silicon salvo reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agavus/agathe-12b-it-mlx
- Adaptador LoRA: https://huggingface.co/Agavus/agathe-12b-it-lora/tree/v0.1.0-experimental
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Código Civil brasileño (Planalto): https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
- Librería MLX LM: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
