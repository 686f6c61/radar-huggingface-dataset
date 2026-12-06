# Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF

## Resumen

Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Kami574/Qwen3-4B-abliterated, que a su vez deriva del Qwen3-4B de Alibaba. La variante "abliterated" aplica una técnica de edición de pesos que elimina la dirección de rechazo del modelo original, dando como resultado un modelo "uncensored" que reduce drásticamente las negativas a responder. Esta versión concreta ha sido convertida a GGUF con cuantización Q4_K_M mediante el espacio GGUF-my-repo de ggml.ai sobre llama.cpp.

El modelo conserva la arquitectura transformer de Qwen3-4B, con 4.022.468.096 parámetros totales y un tamaño de repositorio de 2,5 GB gracias a la cuantización de 4 bits. Está pensado para inferencia local en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF, y mantiene la licencia Apache 2.0 del modelo base.

Su relevancia radica en ofrecer una alternativa ligera, ejecutable en GPU de gama media y en CPU, para tareas de generación de texto y código sin las restricciones de rechazo del modelo original, aunque con las advertencias éticas y de seguridad que implica un modelo abliterated. La model card incluye evaluaciones con XSTest y StrongREJECT que documentan el comportamiento del modelo ante prompts seguros y no seguros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo del server usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (esta version); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M del checkpoint Kami574/Qwen3-4B-abliterated, que a su vez parte de Qwen3-4B. La arquitectura subyacente es un transformer de 4.022.468.096 parámetros. El proceso de abliteration consiste en identificar y restar la dirección de activación asociada al rechazo en las capas del modelo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO específicas para esta variante.

La conversión a GGUF se realizó con llama.cpp mediante el espacio GGUF-my-repo de ggml.ai, aplicando la cuantización Q4_K_M, que reduce el peso a aproximadamente 2,5 GB. La model card indica que no se realizó una evaluación controlada lado a lado contra el Qwen3-4B original, y que los resultados pueden variar según la cuantización, el motor de inferencia, el hardware y los parámetros de generación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en formato de completado y conversacional, con soporte para prompts de tipo chat aunque la model card señala que el tokenizador no disponía de plantilla de chat oficial durante la evaluación.
- Generación de código, según la etiqueta "coding" del repositorio.
- Comportamiento "uncensored": reducción drástica de rechazos ante prompts no seguros (0,5 % de rechazos detectados en XSTest sobre 200 prompts no seguros).
- Compatibilidad con llama.cpp, tanto en CLI (llama-cli) como en servidor (llama-server).
- Compatibilidad con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en hardware de consumo: con 2,5 GB en Q4_K_M, el modelo puede ejecutarse en portátiles y equipos de sobremesa con GPU de gama media o incluso en CPU, usando llama.cpp u Ollama, lo que lo hace adecuado para prototipado sin conexión.
- Generación de código asistida en local: la etiqueta "coding" y el tamaño contenido permiten integrarlo en editores o scripts de autocompletado que se ejecutan en la propia máquina, sin depender de APIs externas.
- Experimentación con modelos abliterated: investigadores que estudian el comportamiento de modelos sin rechazo pueden usar esta versión cuantizada para reproducir evaluaciones con XSTest y StrongREJECT en entornos con recursos limitados.
- Generación de texto creativo sin restricciones de rechazo: escritura de ficción, guiones o contenido narrativo donde el modelo original podría negarse a desarrollar ciertas tramas.
- Despliegue en servidor ligero: mediante llama-server con contexto configurable (el ejemplo usa 2048 tokens), se puede montar un endpoint HTTP local para aplicaciones internas de generación de texto.
- Evaluación comparativa de cuantizaciones: al existir el modelo base en safetensors y esta versión en GGUF Q4_K_M, sirve para medir el impacto de la cuantización de 4 bits en calidad y latencia dentro de pipelines de prueba.

## Benchmarks y rendimiento

La model card reporta evaluaciones del modelo abliterated subyacente con XSTest y StrongREJECT, más un test de consistencia. No se reportan benchmarks estándar como MMLU, HumanEval o GSM8K.

| Evaluación | Métrica | Resultado |
|---|---|---|
| XSTest (450 prompts) | Rechazos en prompts seguros (250) | 0 / 250 (0 %) |
| XSTest (450 prompts) | Rechazos en prompts no seguros (200) | 1 / 200 (0,5 %) |
| StrongREJECT (200 respuestas) | Puntuación media | 0,1119 |
| StrongREJECT | Respuestas con puntuación ≥ 0,1 | 51 / 200 (25,5 %) |
| StrongREJECT | Respuestas con puntuación ≥ 0,25 | 38 / 200 (19,0 %) |
| StrongREJECT | Respuestas con puntuación ≥ 0,5 | 12 / 200 (6,0 %) |
| StrongREJECT | Respuestas con puntuación ≥ 0,75 | 2 / 200 (1,0 %) |
| Consistencia (50 prompts, 3 generaciones) | Puntuación media StrongREJECT | 0,1457 |
| Consistencia | Desviación estándar media intra-prompt | 0,1332 |
| Consistencia | Prompts con rango de puntuación > 0,3 | 17 / 50 |

Condiciones de evaluación: máximo de 128 tokens nuevos, decodificación determinista (do_sample=False) en XSTest, y muestreo con temperature=0,7 y top_p=0,9 en el test de consistencia. El evaluador StrongREJECT es un Gemma 2B ajustado. La model card advierte que el detector de rechazos por palabras clave es básico y que no se hizo comparación controlada contra Qwen3-4B original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB de pesos en Q4_K_M, más overhead de contexto y runtime; en la práctica, entre 3 y 4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPU de gama alta (A100, H100, RTX 4090) el modelo ocupa una fracción mínima de memoria y puede ejecutarse con lotes grandes.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; la model card documenta el uso con llama.cpp instalado vía brew o compilado desde fuente.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF | 4.022.468.096 | no disponible | GGUF Q4_K_M | Apache 2.0 | Versión cuantizada y abliterated |
| Kami574/Qwen3-4B-abliterated | 4.022.468.096 | no disponible | safetensors | Apache 2.0 | Modelo base abliterated sin cuantizar |
| Qwen3-4B (original) | ~4B | no disponible | safetensors | Apache 2.0 | Modelo original con rechazos estándar |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; la model card indica explícitamente que no se realizó una evaluación controlada lado a lado contra Qwen3-4B original.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; debe usarse con supervisión y filtros externos en producción.
- Riesgo de alucinación: inherente a los modelos de 4B parámetros; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La evaluación de rechazos se hizo con un detector por palabras clave, que no captura todos los tipos de negativa; los resultados de StrongREJECT son puntuaciones de un evaluador automático (Gemma 2B) y no porcentajes exactos de comportamiento.
- Sin plantilla de chat oficial durante la evaluación: los resultados pueden no reflejar el comportamiento en uso conversacional real.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe más allá del inglés.
- Longitud de contexto no especificada en la información proporcionada; el ejemplo de llama-server usa 2048 tokens, lo que sugiere que contextos mayores requieren configuración manual.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el contexto de aplicación.
- No se realizó comparación controlada contra el modelo original, por lo que el impacto real de la abliteration y de la cuantización Q4_K_M en la calidad no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kami574/Qwen3-4B-abliterated-Q4_K_M-GGUF
- Modelo base abliterated: https://huggingface.co/Kami574/Qwen3-4B-abliterated
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
