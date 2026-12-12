# hirundo-io/gpt-oss-20b-pi-hardened-generalist-activationguard

## Resumen

`hirundo-io/gpt-oss-20b-pi-hardened-generalist-activationguard` es un modelo derivado (fine-tune o adaptación) del modelo abierto gpt-oss-20b de OpenAI, publicado por el usuario hirundo-io en Hugging Face. Por el nombre y las etiquetas del repositorio (`prompt-injection`, `guardrail`, `vllm`), el objetivo declarado es endurecer el modelo base frente a ataques de inyección de prompts y dotarlo de comportamientos de guardrail, manteniendo a la vez un perfil de propósito general. La etiqueta `activationguard` sugiere que el endurecimiento se implementa mediante intervenciones sobre activaciones internas y no solo mediante ajuste de pesos o system prompts.

El modelo hereda la arquitectura del gpt-oss-20b original: un transformer con mezcla de expertos (MoE) de aproximadamente 21.000 millones de parámetros totales y unos 3.600 millones activos por token, con una ventana de contexto de 131.072 tokens y capacidades de razonamiento con etiquetas think, además de tool calling. La ficha del repositorio, sin embargo, no aporta ninguna información verificable sobre el proceso de entrenamiento, la composición del dataset de endurecimiento ni los resultados obtenidos.

La relevancia de esta publicación es doble: por un lado, aborda un problema de seguridad real en despliegues de LLM (la inyección de prompts es una de las vulnerabilidades más explotadas en aplicaciones con agentes y herramientas); por otro, el repositorio está vacío (0.0 GB) y tiene acceso restringido (gated), por lo que en el momento de redactar esta ficha no es posible verificar pesos, tokenizador ni configuración. Todos los datos que siguen sobre el modelo base proceden de la información pública del gpt-oss-20b original; los específicos de esta variante se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de gpt-oss-20b |
| Parametros totales | ~21.000 millones (modelo base gpt-oss-20b); no confirmado para esta variante |
| Parametros activos | ~3.600 millones por token (modelo base); no confirmado para esta variante |
| Longitud de contexto | 131.072 tokens (modelo base); no confirmado para esta variante |
| Tipos de cuantizacion | MXFP4 nativa en el modelo base; otras cuantizaciones (GGUF, AWQ) no disponibles para esta variante |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repo está gated y no se especifica licencia) |
| Formato de pesos | no disponible (el tamaño del repo es 0.0 GB; no hay archivos publicados visibles) |

## Arquitectura y entrenamiento

El modelo base gpt-oss-20b es un transformer con mezcla de expertos que activa alrededor de 3.600 millones de parámetros de un total de unos 21.000 millones por token, lo que permite inferencia con requisitos de memoria moderados. Emplea atención con RoPE y ventana de contexto de 131.072 tokens, y fue entrenado con un pipeline que incluye preentrenamiento en un corpus multilingüe de gran escala seguido de ajuste supervisado y optimización con preferencias (RLHF/DPO). El modelo original soporta razonamiento explícito mediante etiquetas think y tool calling nativo.

Sobre esta variante concreta no hay información publicada: no se detalla si el endurecimiento se hizo mediante fine-tune supervisado, DPO con pares adversarios, o intervenciones en activaciones (como sugiere el sufijo `activationguard`). Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset de inyección de prompts ni si se preservaron las capacidades del modelo base. La única pista técnica es la etiqueta `vllm`, que indica compatibilidad prevista con ese motor de inferencia, y el nombre del autor, que no corresponde a un laboratorio conocido.

## Capacidades

- Generación de texto y razonamiento general, heredados del gpt-oss-20b base (no verificados en esta variante).
- Razonamiento multi-paso con etiquetas think, según el comportamiento del modelo original.
- Tool calling / function calling, presumiblemente conservado del base.
- Resistencia reforzada a inyección de prompts y comportamientos de guardrail, según el nombre y las etiquetas del repositorio.
- Capacidades multilingües: no disponibles para esta variante.
- Capacidades de agente: no verificadas; el endurecimiento podría interferir con el uso como agente autónomo si el guardrail bloquea instrucciones legítimas provenientes de herramientas.

## Casos de uso

- Despliegue como modelo de chat con filtro anti-inyección: el endurecimiento permitiría usar el modelo en interfaces donde el usuario introduce texto libre y se quiere reducir el riesgo de secuestro de instrucciones del sistema.
- Backend de agentes con acceso a herramientas: en pipelines donde el modelo lee contenido de terceros (webs, correos, documentos) y podría recibir instrucciones maliciosas embebidas, el guardrail actúa como capa adicional de defensa.
- Evaluación de robustez: útil como referencia para comparar tasas de éxito de ataques de inyección frente al gpt-oss-20b sin endurecer, siempre que se publiquen los pesos.
- Servicio de atención al cliente con contexto largo: los 131.072 tokens del base permiten conversaciones multi-turno extensas, y el guardrail reduce el riesgo de manipulación del system prompt por parte del usuario.
- Procesamiento de documentos no confiables: resumen o extracción de información de PDFs y páginas web donde el contenido puede contener instrucciones adversarias.
- Investigación en seguridad de LLM: banco de pruebas para estudiar si las intervenciones en activaciones degradan capacidades generales (razonamiento, código) respecto al modelo original.
- Prototipado con vLLM: la etiqueta sugiere que el modelo está pensado para servirse con vLLM, lo que facilitaría su integración en entornos de producción ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos sobre tasas de resistencia a inyección de prompts, ni sobre posibles degradaciones en MMLU, HumanEval o GSM8K respecto al gpt-oss-20b original.

## Requisitos de hardware

- VRAM estimada: no disponible para esta variante; el gpt-oss-20b base en MXFP4 ocupa aproximadamente 12-16 GB de VRAM, por lo que cabría en GPUs de 16-24 GB.
- GPU recomendadas: no verificadas para esta variante; para el base se recomiendan RTX 4090 (24 GB), L40S, A100 o H100 según el throughput deseado.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 o RTX 3090 si se mantiene la cuantización MXFP4 del base, pero no confirmado.
- Opciones de despliegue: vLLM (etiqueta del repo), presumiblemente también llama.cpp y Ollama si se publican pesos GGUF, lo cual no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hirundo-io/gpt-oss-20b-pi-hardened-generalist-activationguard | ~21B totales / ~3,6B activos (base) | 131.072 (base) | no disponible | Gated, repo vacío |
| openai/gpt-oss-20b | ~21B totales / ~3,6B activos | 131.072 | Apache 2.0 (modelo original) | Pública |
| Llama Guard 3 (Meta) | ~8B | 131.072 | Llama 3 Community License | Pública |
| Qwen3Guard / variantes de guardrail de Qwen | variable | variable | variable según variante | Pública |

No hay datos de rendimiento publicados para la variante de hirundo-io que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El repositorio está vacío (0.0 GB) y es de acceso restringido: no se pueden descargar pesos ni verificar el contenido real del modelo.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No hay información sobre el dataset de endurecimiento ni sobre posibles sesgos introducidos por él.
- El endurecimiento contra inyección de prompts puede provocar falsos positivos que bloqueen instrucciones legítimas, especialmente en flujos de agentes con tool calling.
- Riesgo de alucinación: inherente al modelo base y no cuantificado para esta variante.
- No se confirma que las capacidades del gpt-oss-20b (razonamiento, código, multilingüismo) se conserven tras el ajuste.
- Autor no verificado: hirundo-io no es un laboratorio conocido, por lo que conviene auditar los pesos antes de usarlos en producción.
- La fecha de creación (2026-11-07) y actualización (2026-11-16) son las únicas referencias temporales; no hay model card visible con detalles técnicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hirundo-io/gpt-oss-20b-pi-hardened-generalist-activationguard
- Modelo base gpt-oss-20b de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Anuncio de gpt-oss en OpenAI: https://openai.com/index/introducing-gpt-oss/
- Documentación de vLLM: https://docs.vllm.ai/
