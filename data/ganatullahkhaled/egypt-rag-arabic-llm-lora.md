# GanatullahKhaled/egypt-rag-arabic-llm-lora

## Resumen
`GanatullahKhaled/egypt-rag-arabic-llm-lora` es un adaptador LoRA en arabe para generacion de respuestas fundamentadas en contexto recuperado (RAG) sobre patrimonio y artesania del antiguo Egipto. Lo desarrolla GanatullahKhaled como generador del proyecto Egypt RAG Chatbot y se construye sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` mediante QLoRA.

El repositorio distribuye unicamente el adaptador (~70 MB), no los pesos completos, por lo que requiere cargar el modelo base y aplicar el adaptador con PEFT. Esta pensado para responder preguntas en arabe usando fragmentos recuperados, lo que resulta relevante porque permite especializar con un coste de entrenamiento bajo un modelo de 1.500 millones de parametros para un dominio muy concreto.

La informacion disponible es escasa y no incluye resultados de benchmarks, demos ni metricas de evaluacion. El ajuste se realizo con 1.053 pares pregunta-respuesta en arabe, lo que conviene tener en cuenta para valorar su cobertura y su capacidad de generalizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo decodificacion (modelo base Qwen2.5-1.5B-Instruct) con adaptador PEFT/LoRA |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA no detallado en parametros, repositorio de 0,1 GB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4, doble cuantizacion y calculo bf16; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | `other`; el adaptador queda sujeto a los terminos del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0) |
| Formato de pesos | Adaptador LoRA en safetensors (libreria `peft`) |
| Configuracion LoRA | `r=16`, `lora_alpha=32`, `lora_dropout=0.05`; modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Pipeline | No disponible |
| Descargas | 170 |
| Likes | 0 |
| Creado / actualizado | 2026-12-26 / 2026-12-27 |
| Modelo relacionado | `GanatullahKhaled/egypt-rag-arabic-llm` (version fusionada) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer de solo decodificacion de 1.500 millones de parametros. El ajuste fino se realizo con QLoRA: cuantizacion de 4 bits con NF4, doble cuantizacion y calculo en bf16. La configuracion LoRA emplea rango 16, alpha 32 y dropout 0,05 sobre los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las capas MLP (`gate_proj`, `up_proj`, `down_proj`).

El conjunto de entrenamiento consta de 1.053 pares de pregunta y respuesta en arabe, repartidos en ocho categorias de patrimonio (949 ejemplos de entrenamiento y 104 de validacion). Se entrenaron 3 epocas con tamano de lote efectivo de 16, tasa de aprendizaje de 2e-4 con planificacion coseno, en una NVIDIA T4. Las perdidas finales fueron 1,664 en entrenamiento y 1,647 en validacion. No se documenta RLHF ni DPO.

## Capacidades
- Generacion de texto en arabe orientada a preguntas y respuestas fundamentadas en contexto recuperado (RAG) sobre patrimonio y artesania del antiguo Egipto.
- Uso como generador dentro de una arquitectura RAG, integrando fragmentos recuperados en la respuesta.
- El modelo base Qwen2.5-1.5B-Instruct proporciona generacion general en arabe y capacidad de instrucciones, aunque el adaptador no documenta capacidades adicionales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte especifico de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de pensamiento.
- Soporte multilingue limitado segun la model card al arabe.

## Casos de uso
- Asistente de consultas sobre patrimonio del antiguo Egipto: el modelo recibe fragmentos recuperados de una base documental y redacta respuestas en arabe; es adecuado porque el adaptador se entreno explicitamente para Q&A fundamentado en este dominio.
- Integracion en un pipeline RAG de turismo cultural: el adaptador se aplica sobre Qwen2.5-1.5B-Instruct y responde preguntas de visitantes a partir de fichas de monumentos y objetos; su tamano reducido permite desplegarlo con requisitos modestos.
- Clasificacion y explicacion de artesania historica: dado un conjunto de descripciones recuperadas, el modelo sintetiza la respuesta con referencias al contexto, lo que resulta util en bases de datos de oficios y tecnica.
- Base para un bot de atencion en museos: se puede desplegar con el modelo base y el adaptador para responder en arabe a consultas frecuentes, siempre con contexto limitado a la documentacion disponible.
- Prototipo de investigacion sobre adaptacion eficiente: el repositorio sirve como ejemplo reproducible de QLoRA (r=16, alpha=32) sobre un modelo de 1,5B con un dataset pequeno de 1.053 pares.
- Generacion de respuestas en aplicaciones educativas: para preguntas literales sobre historia egipcia, el modelo puede reescribir fragmentos documentales en respuestas concisas en arabe.
- Evaluacion de RAG en arabe: su uso como generador permite medir la fidelidad a la evidencia en conjuntos de validacion de 104 ejemplos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA se distribuye como repositorio de 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct debe estar disponible para cargar el adaptador.
- VRAM estimada para inferencia del modelo base: aproximadamente 3 a 4 GB en precision completa (bf16/fp16) y entre 1 y 2 GB con cuantizacion de 4 bits; el adaptador anade sobrecarga minima.
- GPU recomendadas: NVIDIA T4 (usada para el entrenamiento), ademas de A100, H100, L4 o RTX 4090 para escenarios de mayor concurrencia.
- Cabe en GPUs de consumo como RTX 3060/4060 de 8 GB o superiores, incluso sin cuantizacion, y en GPUs con 6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: PEFT con Transformers, vLLM, TGI, llama.cpp u Ollama (conversion previa a GGUF), y la version fusionada `GanatullahKhaled/egypt-rag-arabic-llm` si se prefiere un modelo listo para cargar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GanatullahKhaled/egypt-rag-arabic-llm-lora` | 1,5B (base) + adaptador LoRA | No disponible | Sin benchmarks publicados; perdidas de validacion 1,647 | `other`, sujeta a Apache 2.0 del modelo base | Hugging Face (170 descargas) |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | No disponible en la informacion proporcionada | Modelo generalista de referencia | Apache 2.0 | Hugging Face |
| `GanatullahKhaled/egypt-rag-arabic-llm` | 1,5B (fusionado) | No disponible | No disponible | Sujeta a Apache 2.0 del modelo base | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos arabes especializados en patrimonio egipcio.

## Limitaciones y advertencias
- Dataset de entrenamiento muy pequeno (1.053 pares), por lo que la cobertura tematica y la generalizacion a nuevas preguntas son limitadas.
- Es un adaptador LoRA: no funciona por si solo, requiere aplicar PEFT sobre Qwen2.5-1.5B-Instruct.
- No hay benchmarks ni evaluacion publicada de fidelidad, exactitud o tasa de alucinacion.
- El idioma documentado es unicamente el arabe (`ar`); el rendimiento en otros idiomas o en variantes dialectales no esta verificado.
- No se documenta la longitud de contexto efectiva; las respuestas dependen de los fragmentos recuperados por el sistema RAG.
- La licencia figura como `other` y remite a los terminos del modelo base Apache 2.0; deben revisarse antes de un uso comercial.
- No se documenta soporte de tool calling, agentes ni funciones avanzadas de razonamiento.
- Para produccion conviene validar el comportamiento con preguntas fuera de dominio y considerar como alternativa el modelo base sin adaptar o la version fusionada.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm-lora
- Version fusionada: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm
- Repositorio del proyecto Egypt RAG Chatbot: https://github.com/ganatullahkhaled/egypt-rag-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
