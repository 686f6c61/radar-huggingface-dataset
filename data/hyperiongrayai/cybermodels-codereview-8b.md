# HyperionGrayAI/cybermodels-codereview-8b

## Resumen
HyperionGrayAI/cybermodels-codereview-8b (v0.4) es un adaptador LoRA de tipo PEFT orientado a revisión de código seguro, refactorización y calidad de código, desarrollado por HyperionGrayAI sobre el modelo base Qwen/Qwen3-8B. Pertenece a la familia Cybermodels v0.4, centrada estrictamente en conocimiento de seguridad defensiva e ingeniería de sistemas. El adaptador se presenta como un especialista de conocimiento técnico y de seguridad defensiva anclado en fuentes.

El modelo se entrena mediante un procedimiento denominado GPUless native averaged MeZO + pTPU VNNI, con adaptación sparse de rango 8 en `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y de evaluación retenidos. El dataset se compone de preguntas y respuestas de Code Review StackExchange con mayor número de votos, cubriendo refactorizaciones idiomáticas, claridad algorítmica, prevención de errores y patrones de código limpio.

Su relevancia actual radica en que es un adaptador pequeño y desplegable en entornos sin GPU, con licencia Apache 2.0, artefactos de trazabilidad y un índice FTS5 offline para recuperación. El repositorio incluye el adaptador PEFT, la configuración, un índice SQLite FTS5 de referencia, resultados de evaluación retenidos y un LoRA GGUF v3 para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; adaptación sparse de rango 8 en `lm_head` |
| Parametros totales | no disponible (el recuento del repo no está verificado; no se debe inferir el tamaño de los pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye adaptador safetensors y LoRA GGUF v3 para llama.cpp; no se indican cuantizaciones del modelo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT `adapter_model.safetensors`, `adapter_config.json`, LoRA GGUF v3 (`adapter.gguf`), índice SQLite FTS5 `references.sqlite` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de tipo PEFT acoplado a Qwen/Qwen3-8B. La adaptación se aplica con rango 8 y de forma sparse sobre `lm_head`, según indica el autor. El entrenamiento se realizó con una técnica que el autor denomina "GPUless native averaged MeZO + pTPU VNNI", un procedimiento de optimización sin GPU basado en MeZO (optimización zeroth-order) con medias nativas y pTPU con instrucciones VNNI. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

El conjunto de entrenamiento se basa en preguntas y respuestas de Code Review StackExchange con mayor número de votos, orientadas a refactorización idiomática, claridad algorítmica, prevención de errores y patrones de código limpio. El autor declara ausencia de fuga de pasajes entre el conjunto de entrenamiento y el de evaluación retenido. Se incluyen asimismo artefactos de procedencia (`release.json`), resultados exactos de evaluación (`eval/scores.json`) y un índice de referencia offline en SQLite FTS5.

## Capacidades
- Generación de texto especializada en revisión de código, refactorización y calidad de código.
- Conocimiento de seguridad defensiva y buenas prácticas de programación segura.
- Respuesta anclada en fuentes mediante recuperación con el índice FTS5 incluido (`references.sqlite`).
- Adaptación sparse de `lm_head` para orientar la generación hacia el dominio de revisión de código.
- Soporte de despliegue sin GPU mediante el procedimiento GPUless y pTPU VNNI.
- Compatibilidad con llama.cpp mediante el LoRA GGUF v3 (`adapter.gguf`).
- Capacidad multilingüe limitada: el modelo está etiquetado únicamente para inglés.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso
- Revisión automática de pull requests: el adaptador puede analizar fragmentos de código y sugerir refactorizaciones idiomáticas y correcciones de estilo, apoyándose en el conocimiento de Code Review StackExchange.
- Detección de patrones de código inseguro en revisiones defensivas: orientado a señalar prácticas de programación inseguras y proponer alternativas seguras, dentro del alcance declarado de seguridad defensiva.
- Asistencia a desarrolladores en refactorización: puede proponer versiones más claras y idiomáticas de funciones y bloques de código, con foco en claridad algorítmica y prevención de errores.
- Integración en pipelines de análisis estático asistido: puede combinarse con el índice FTS5 para respuestas ancladas en referencias técnicas durante la revisión.
- Formación y documentación interna de equipos de desarrollo: útil para generar explicaciones y ejemplos de buenas prácticas de código limpio basados en preguntas y respuestas de alta votación.
- Despliegue en entornos sin GPU: el enfoque GPUless permite ejecutar el adaptador en infraestructura sin acelerador, con llama.cpp como opción de inferencia local.
- Evaluación de calidad de código en auditorías defensivas: puede apoyar la clasificación de fragmentos según criterios de seguridad defensiva y mantenibilidad.

## Benchmarks y rendimiento
El autor publica resultados de evaluación retenidos sin fuga de pasajes entre entrenamiento y prueba:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1812 | 51.21% | 51.32% | 3.102 | 3.094 |
| Con recuperación FTS5 (`test-rag`) | 2233 | 93.19% | 93.46% | 0.545 | 0.515 |

Las métricas muestran una mejora marginal del adaptador LoRA frente al modelo base en Top-1 y NLL, tanto en modo cerrado como con recuperación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio indica un tamaño de 0.0 GB y el recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. El adaptador está diseñado para un flujo GPUless, por lo que no requiere GPU por diseño.
- Opciones de despliegue: PEFT sobre Qwen/Qwen3-8B y llama.cpp mediante el LoRA GGUF v3 (`adapter.gguf`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es Qwen/Qwen3-8B y el adaptador se distribuye como LoRA sobre dicho base.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-codereview-8b | no disponible (adaptador LoRA sobre Qwen3-8B) | no disponible | Top-1 51.32% (test-closed) y 93.46% (test-rag) según evaluación del autor | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | no disponible en esta ficha | no disponible en esta ficha | Top-1 51.21% (test-closed) y 93.19% (test-rag) en la misma evaluación | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Code Review StackExchange, puede heredar los sesgos de ese corpus comunitario.
- Riesgo de alucinación: el modelo puede generar explicaciones o sugerencias de código plausibles pero incorrectas; la evaluación con recuperación FTS5 muestra NLL de 0.515, lo que no elimina el riesgo.
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente en inglés; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial según los términos de dicha licencia; se recomienda revisar las obligaciones de atribución y avisos.
- El alcance declarado es estrictamente seguridad defensiva e ingeniería de sistemas; no debe usarse para fines ofensivos.
- Las métricas publicadas son del autor y se basan en un conjunto retenido propio; no son comparables directamente con benchmarks estándar.
- El recuento de parámetros del repositorio no está verificado y el tamaño del repo es 0.0 GB; no se deben inferir requisitos de memoria a partir de esos datos.
- Para producción se recomienda validar el adaptador con el modelo base Qwen/Qwen3-8B y el índice FTS5 correspondiente, ya que el adaptador no funciona de forma autónoma sin el base.

## Enlaces
- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-codereview-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
