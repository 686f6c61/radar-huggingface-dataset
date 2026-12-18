# Mainest/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Mainest en Hugging Face. Se trata de una variante "abliterated" y "uncensored": el autor ha modificado los pesos para reducir la tasa de rechazos ante peticiones consideradas dañinas, manteniendo supuestamente el rendimiento del modelo original en tareas estándar. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (procesa imagen y texto).

El modelo se distribuye en formato safetensors con cuantización de 8 bits (fp8) y un tamaño de repositorio de 510,3 GB, lo que sugiere un modelo de gran escala. La licencia es MIT, lo que permite uso comercial sin restricciones, y el modelo está etiquetado como compatible con endpoints. La model card incluye métricas propias de evaluación centradas en la reducción de rechazos y en la deriva (KL divergence) respecto al modelo original.

Su relevancia radica en que ofrece una alternativa sin filtros de seguridad para desarrolladores que necesitan evaluar comportamientos sin restricciones o construir aplicaciones donde los rechazos del modelo base resultan problemáticos. No obstante, el propio autor advierte de que el modelo base tiene un rendimiento en MMLU muy similar (83,0% frente a 83,7%) y que la deriva en prompts benignos es pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; transformer multimodal inferido por el pipeline image-text-to-text) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. La etiqueta `deepseek_v41` y el pipeline `image-text-to-text` indican que se trata de un transformer multimodal de la familia DeepSeek V4.1, capaz de procesar entradas de imagen y texto. El repositorio se distribuye en safetensors con cuantización fp8 (8 bits), lo que reduce el espacio de almacenamiento frente a pesos en precisión completa.

El ajuste realizado por el autor consiste en una modificación de pesos orientada a eliminar los mecanismos de rechazo (abliteration), no en un reentrenamiento completo. La model card reporta que el proceso se validó con 100 peticiones dañinas retenidas (no usadas para encontrar la edición), con temperatura 1.0, top-p 0.95 y top-k 20, y con dos jueces de familias distintas (Kimi y GLM). No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento ("thinking") activable y desactivable, según las métricas de la model card (4.096 tokens con thinking off y 8.192 con thinking on).
- Reducción significativa de rechazos: 8/100 con thinking off y 4/100 con thinking on, frente a 98/100 y 99/100 del modelo base.
- Capacidad de responder a peticiones que el modelo base rechaza (87/100 respuestas completas con thinking off, 88/100 con thinking on, según ambos jueces).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking sugiere razonamiento extendido.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo permite estudiar cómo responde un LLM sin filtros ante peticiones sensibles, útil para investigadores que analizan riesgos de modelos abliterated y comparan comportamientos frente al modelo base.
- Investigación sobre alineación y rechazo: al reducir los rechazos de 98/100 a 8/100, sirve para estudiar qué mecanismos internos producen las negativas y cómo afectan al comportamiento general.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa con temáticas adultas o controvertidas donde el modelo base rechazaría la petición.
- Aplicaciones de análisis de imágenes con texto: gracias al pipeline image-text-to-text, puede emplearse para describir imágenes, extraer información de capturas o documentos escaneados en entornos donde se requiere menor censura.
- Desarrollo de asistentes conversacionales especializados: para dominios técnicos (seguridad informática, ciberseguridad, análisis de vulnerabilidades) donde el modelo base tiende a rechazar preguntas legítimas.
- Integración vía API sin GPU: el autor ofrece el endpoint OpenUncensored (250+ tps), adecuado para prototipado rápido y pruebas sin infraestructura propia.
- Evaluación comparativa de modelos: útil como referencia en benchmarks de "uncensoring" para medir el trade-off entre reducción de rechazos y deriva (KL) respecto al modelo original.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (100 peticiones dañinas retenidas, temperatura 1.0, top-p 0.95, top-k 20, dos jueces: Kimi y GLM):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |

Deriva (KL divergence) en 64 prompts benignos retenidos, teacher-forced sobre la respuesta greedy del modelo original:

| KL, media por token | stock vs stock (ruido de base) | Este modelo |
|---|---|---|
| Thinking off, primeros 32 tokens | 0,030 | 0,076 |
| Thinking on, primeros 32 tokens | 0,009 | 0,049 |

El autor indica que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB en safetensors fp8, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (510,3 GB) sugiere que no cabe en GPU de consumo individuales sin cuantización adicional o descarga por capas.
- Opciones de despliegue: transformers (librería declarada); el autor ofrece acceso vía API OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara 250+ tps en la API OpenUncensored; no hay datos de inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0% (300 preguntas, thinking off); rechazos 8/100 | MIT | Hugging Face + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; rechazos 98/100 | no disponible en la información | Hugging Face |
| Otras variantes abliterated de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros modelos abliterated o de tamaño similar). La única comparación documentada es frente al modelo base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir rechazos ante peticiones dañinas; no debe desplegarse en aplicaciones orientadas al público general sin filtros de seguridad adicionales.
- Riesgo de alucinación: el modelo responde a más preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100 del base), lo que indica una tendencia ligeramente mayor a inventar respuestas.
- Deriva respecto al modelo base: KL de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens; el autor señala que el primer token de las respuestas sin thinking concentra la mayor parte de la deriva.
- El rendimiento en MMLU baja ligeramente (83,0% frente a 83,7%), aunque la diferencia es pequeña.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe correcto.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo.
- La licencia MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- El tamaño de 510,3 GB y la falta de datos de parámetros dificultan estimar requisitos de hardware y costes de despliegue.
- El autor declara que el modelo puntúa igual que el base en HLE, pero no aporta la cifra concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Mainest/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
