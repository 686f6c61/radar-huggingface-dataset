# krishnasarone/loot-drop-qwen2.5-3b-analyst

## Resumen

Loot Drop Qwen2.5-3B Startup Post-Mortem Analyst (v2) es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario krishnasarone. El modelo se ha entrenado mediante QLoRA sobre un conjunto de 186 casos de estudio de startups fallidas (loot_drop.jsonl), con el objetivo de diagnosticar causas estructurales de fracaso empresarial, fallos en la economia unitaria, saturacion de mercado y cuellos de botella operativos, proponiendo estrategias concretas de pivotaje o reconstruccion con stacks tecnologicos sugeridos y planes de ejecucion por fases.

Se trata de un modelo de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) con arquitectura transformer Qwen2, derivado directamente del modelo instruct de Qwen2.5 de 3B. El entrenamiento empleo cuantizacion de 4 bits con LoRA de rango 16 y alpha 32, aplicada a todos los modulos lineales de proyeccion, durante 3 epocas con una longitud maxima de 1024 tokens. El resultado se fusiono en torch.float16 para su distribucion en formato safetensors.

El modelo es relevante por su especializacion vertical: no pretende competir en capacidades generales, sino ofrecer un asistente de analisis de negocios enfocado en el diagnostico de fracasos de startups, un nicho poco cubierto por modelos genericos. Su tamano compacto (3B) permite desplegarlo en hardware de consumo y su licencia Apache 2.0 facilita su integracion comercial. La fecha de creacion registrada es diciembre de 2026 y acumula 221 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max_length=1024 |
| Tipos de cuantizacion | El modelo se distribuye en safetensors float16; admite cuantizacion posterior (GGUF, AWQ, GPTQ) mediante herramientas externas, aunque no se documentan versiones pre-cuantizadas |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por rotacion posicional (RoPE) y las mejoras propias de la familia Qwen2. Sobre esta base se aplico QLoRA de 4 bits con rango 16, alpha 32 y dropout 0,05, dirigido a todos los modulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). El entrenamiento se realizo durante 3 epocas con una longitud maxima de secuencia de 1024 tokens, sobre un dataset de 186 pares instruccion-respuesta en formato ChatML, limpiados de ruido y metadatos de interfaz.

La innovacion principal del ajuste reside en la preparacion de datos (v2): se preserva el token de padding nativo `<|endoftext|>` de Qwen de forma distinta a `<|im_end|>`, y se mezclan prompts cortos tipo pitch con prompts de vision general completa. No se documenta el uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT. Los pesos finales se fusionaron en torch.float16 para su publicacion. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los 186 casos de estudio.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con soporte del template nativo de Qwen.
- Diagnostico de causas de fracaso de startups: economia unitaria, saturacion de mercado, cuellos de botella operativos.
- Propuesta de estrategias de pivotaje y reconstruccion con stacks tecnologicos sugeridos y planes de ejecucion por fases.
- Analisis de modelos de negocio a partir de descripciones textuales (caso QuickCart en el ejemplo de la model card).
- Soporte de tool calling / function calling: no documentado en la model card (heredado potencialmente de la base Qwen2.5, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no declaradas; al derivar de Qwen2.5-3B-Instruct es probable cierto multilingueismo, pero no se garantiza ni se documenta.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Analisis post-mortem de startups: dado un caso con datos de financiacion, modelo de negocio y contexto de mercado, el modelo genera un diagnostico estructurado de causas de fracaso y recomendaciones de reconstruccion, aprovechando su entrenamiento especifico sobre 186 casos reales.
- Asesoria para fondos de capital riesgo y aceleradoras: evaluacion rapida de la viabilidad de un modelo de negocio descrito en texto, identificando fallos de economia unitaria antes de invertir.
- Formacion y educacion emprendedora: generacion de estudios de caso y analisis didacticos sobre por que fracasan las startups, utiles en programas de emprendimiento.
- Due diligence ligera: revision de pitches o memorandos de inversores para detectar riesgos estructurales y proponer mitigaciones con planes por fases.
- Consultoria de pivotaje: dado un negocio en dificultades, el modelo sugiere stacks tecnologicos y hojas de ruta de ejecucion por fases para un relanzamiento sostenible.
- Prototipado de asistentes conversacionales de negocio: integracion en un chatbot interno de analisis empresarial gracias a su formato ChatML y su tamano compacto, desplegable en hardware de consumo.
- Generacion de contenido editorial: articulos y analisis sobre fracasos empresariales con estructura de diagnostico y recomendaciones, a partir de descripciones breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio de analisis de negocios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en float16 (tamano del repo), lo que requiere al menos 8 GB de VRAM para cargar el modelo completo en memoria.
- En cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4), la VRAM estimada baja a unos 2-3 GB, permitiendo su ejecucion en GPUs de consumo con 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para float16; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16, y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF (no se distribuyen pesos GGUF oficiales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Loot Drop Qwen2.5-3B Analyst | 3,09B | no disponible (entrenado a 1024) | Apache 2.0 | Hugging Face | Analisis de fracasos de startups |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Proposito general |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | Hugging Face | Proposito general, menor coste |
| Llama 3.2-3B-Instruct | 3,21B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | Hugging Face | Proposito general |

El modelo especializado sacrifica amplitud de contexto (entrenado a 1024 tokens) y capacidades generales frente a sus alternativas, a cambio de un ajuste vertical en analisis de negocios. Para tareas generales, Qwen2.5-3B-Instruct o Llama 3.2-3B-Instruct son opciones mas versatiles; para analisis de fracasos empresariales, este ajuste ofrece una especializacion que los modelos base no tienen.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (186 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los patrones de esos casos concretos.
- Riesgo elevado de alucinacion en datos factuales (cifras de mercado, stacks tecnologicos concretos, nombres de empresas) al no haberse entrenado con verificacion factual.
- Longitud de contexto efectiva limitada por el entrenamiento a 1024 tokens; prompts mas largos pueden degradar la calidad de la respuesta.
- Idiomas soportados no declarados; el rendimiento fuera del ingles no esta garantizado.
- Sesgos potenciales derivados de los casos de estudio seleccionados (posible sesgo geografico o sectorial segun el dataset loot_drop.jsonl, no documentado).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de los analisis generados.
- No se documentan evaluaciones de seguridad, alineacion ni mitigaciones de sesgo.
- Modelo con muy baja adopcion (221 descargas, 1 like), lo que implica escasa validacion por parte de la comunidad.
- Recomendado exclusivamente para tareas de analisis de negocios y no como asistente general.

## Enlaces

- Hugging Face: https://huggingface.co/krishnasarone/loot-drop-qwen2.5-3b-analyst
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
