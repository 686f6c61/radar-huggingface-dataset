# ITLL/Olmo-3-7B-Instruct

## Resumen

ITLL/Olmo-3-7B-Instruct es un reempaquetado publicado por el usuario ITLL en Hugging Face del modelo Olmo-3-7B-Instruct de Allen Institute for AI (Ai2), derivado a su vez de allenai/Olmo-3-7B-Instruct-DPO. Se trata de un modelo de lenguaje autoregresivo de tipo transformer con 7.298.011.136 parámetros, orientado a generación de texto conversacional y con plantilla de chat específica que soporta llamadas a funciones. El problema que resuelve es el de poner a disposición de investigadores y desarrolladores un modelo abierto con trazabilidad completa de entrenamiento.

Olmo es una familia de modelos disenada explicitamente para hacer ciencia de los modelos de lenguaje: todo el pipeline (datos Dolma 3, datasets Dolci de post-entrenamiento, código y checkpoints) se libera de forma abierta. El linaje de Instruct pasa por SFT, DPO y RLVR, lo que permite estudiar el efecto de cada etapa. Es relevante ahora porque ofrece una alternativa Apache 2.0 de 7B con cadena de entrenamiento auditable, algo poco frecuente entre modelos de esta talla.

La ficha se centra en la información disponible en el Hub y en la model card de referencia; los datos no publicados se marcan como «no disponible».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Olmo 3) |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 con load_in_8bit (bitsandbytes) según model card; otras no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Olmo-3-7B-Instruct es un transformer autoregresivo de 7.3B parámetros entrenado en varias fases: pre-entrenamiento sobre el dataset Dolma 3, SFT sobre Dolci, DPO y una fase final de RLVR (RL con recompensas verificables). La ficha del Hub referencia el modelo base allenai/Olmo-3-7B-Instruct-DPO, y el dataset de post-entrenamiento citado es allenai/Dolci-Instruct-RL-7B.

La model card de referencia menciona que la familia Olmo 3 incluye variantes de 7B y 32B en versiones Instruct y Think; estas últimas incorporan cadenas de pensamiento largas para tareas de matemáticas y código. La plantilla de chat usa tokens estilo `<|im_start|>` y un system prompt por defecto que describe al modelo como «helpful function-calling AI assistant», con marcadores `<functions></functions>`. El corte de datos es diciembre de 2024. El número exacto de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés y conversación multi-turno.
- Llamada a funciones / tool calling mediante marcadores en la plantilla de chat.
- Razonamiento y asistencia general (saludada en la model card como asistente de función).
- La ficha no documenta capacidades de visión, audio ni modo «thinking» separado para esta variante concreta.
- Multilingüe: limitado a inglés según los metadatos.
- Soporte en transformers >= 4.57.0.

## Casos de uso

- Asistente conversacional de propósito general en inglés: puede usarse con `apply_chat_template` y system prompt por defecto para diálogos multi-turno.
- Integración en aplicaciones con tool calling: la plantilla admite el bloque `<functions>` para definir y invocar funciones, adecuada para agentes sencillos.
- Investigación sobre pipelines de post-entrenamiento: al estar disponibles SFT, DPO y RLVR como pasos separados, permite estudiar el impacto de cada fase.
- Evaluación comparativa en benchmarks abiertos de inglés: util para reproducir experimentos de la familia Olmo 3 frente a Qwen 3 8B, Olmo 2 7B, etc.
- Fine-tuning propio sobre datos propios: el tamaño 7B y la licencia Apache 2.0 facilitan adaptaciones SFT/DPO en GPUs de gama alta de consumo.
- Docencia y formación: la trazabilidad completa (datos, código, checkpoints) lo hace apto para cursos de LLM con requisitos de transparencia.
- Prototipado rápido en investigación: cuantización a 8 bits vía bitsandbytes permite ejecución en hardware modesto con un ajuste mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. La model card de referencia incluye una tabla evaluativa parcial pero los valores no están disponibles en el extracto recibido.

## Requisitos de hardware

- Peso aproximado en safetensors: ~14.6 GB de repositorio (pesos completos BF16/FP16 en la práctica, ~14-15 GB de VRAM para carga en FP16).
- Carga en 8 bits (bitsandbytes): en torno a 8-9 GB de VRAM, apta para RTX 3090/4090 (24 GB) con margen y posible en RTX 4070 Ti (16 GB) con cuidado.
- GPU recomendadas para FP16 completo: A100 40/80 GB, H100, L40S; también RTX 4090 con atención eficiente y secuencias cortas.
- Consumer GPU: cabe en RTX 3090, RTX 4080, RTX 4090 (24 GB) y en RTX 4060 Ti (16 GB) usando carga en 8 bits.
- Despliegue: transformers (pip install transformers>=4.57.0) con `torch_dtype=torch.float16` y `load_in_8bit=True`; vLLM/llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| ITLL/Olmo-3-7B-Instruct | 7.3B | no disponible | Apache 2.0 | inglés | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3-7B-Instruct | 7.3B | no disponible | Apache 2.0 | inglés | Hugging Face (upstream) |
| Olmo-3-7B-Instruct-DPO | 7.3B | no disponible | Apache 2.0 | inglés | Hugging Face |
| Qwen 2.5 7B / Qwen 3 8B | ~7-8B | no disponible en la información | dependiente del modelo | multilingüe | Hugging Face |
| Olmo 2 7B Instruct | ~7B | no disponible | Apache 2.0 | inglés | Hugging Face |

La información disponible no incluye datos de contexto ni benchmarks cuantitativos para construir una comparativa de rendimiento; los citados (Qwen, Olmo 2) aparecen en la tabla de evaluación parcial de la model card sin valores.

## Limitaciones y advertencias

- Modelo entrenado y alineado principalmente en inglés; el rendimiento en castellano no está documentado y no se recomienda su uso principal en español.
- Corte de conocimiento en diciembre de 2024; no dispone de información posterior.
- Riesgo de alucinación habitual en modelos de 7B sin fases específicas de grounding documentado en la ficha.
- La licencia Apache 2.0 permite uso comercial, pero la model card pide uso responsable conforme a las guías de Ai2.
- La cuenta ITLL no es la fuente original: se trata de un reempaquetado de AI2; para producción se recomienda verificar la integridad frente al upstream `allenai/Olmo-3-7B-Instruct`.
- No soportado oficialmente en frameworks de despliegue alternativos (vLLM, llama.cpp, Ollama) según la información disponible.
- Contexto máximo no especificado: no asumir ventanas largas sin verificar.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ITLL/Olmo-3-7B-Instruct
- Upstream Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Modelo base DPO: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo base pre-entrenado: https://huggingface.co/allenai/Olmo-3-1025-7B
- SFT: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Variante Think 7B: https://huggingface.co/allenai/Olmo-3-7B-Think
- Variante Think 32B: https://huggingface.co/allenai/Olmo-3-32B-Think
- Dataset de post-entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
- Project page: https://allenai.org/olmo
- Repositorio Open-Instruct: https://github.com/allenai/open-instruct
- Repositorio OLMo-Core: https://github.com/allenai/OLMo-core
- Repositorio OLMo-Eval: https://github.com/allenai/OLMo-Eval
- Guías de uso responsable: https://allenai.org/responsible-use
- arXiv referenciado en metadatos: 2512.13961
