# GanatullahKhaled/egypt-rag-arabic-llm

## Resumen

Egypt RAG Arabic LLM (merged) es un modelo de lenguaje en arabe obtenido mediante ajuste fino con QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por GanatullahKhaled. Su proposito es actuar como generador en un chatbot RAG (retrieval-augmented generation) que responde preguntas en arabe sobre patrimonio del antiguo Egipto, artefactos y artesanias tradicionales. El modelo esta disenado para responder a partir del contexto recuperado que se le inyecta en el prompt (ChromaDB con embeddings de intfloat/multilingual-e5-base), no de conocimiento memorizado.

La relevancia del modelo es acotada: se trata de un adaptador LoRA fusionado (merged) de 1.5B parametros, orientado a un dominio muy concreto y ejecutable en CPU con Transformers en float32. No es un modelo de proposito general, sino un componente de un pipeline RAG concreto documentado en un repositorio de GitHub. Su interes para desarrolladores reside en el ejemplo completo de pipeline (retrieval, prompting, verificacion opcional de alucinaciones con Groq, entrada de voz con Whisper, despliegue con Docker) mas que en el rendimiento aislado del modelo.

La informacion disponible no incluye resultados de benchmarks ni datos de evaluacion formal de calidad de respuesta o groundedness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), modelo base Qwen/Qwen2.5-1.5B-Instruct ajustado con QLoRA y fusionado |
| Parametros totales | 1.5B (segun modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4 con doble cuantizacion y computo bf16; inferencia documentada en float32 |
| Idiomas soportados | Arabe (ar) |
| Licencia | other (los pesos derivan de Qwen2.5-1.5B-Instruct, Apache 2.0; sus terminos siguen aplicando) |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos: tamano del repositorio 3.1 GB; pipeline text-generation; compatibilidad con text-generation-inference y endpoints.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct y se ajusta con QLoRA en configuracion 4-bit NF4 con doble cuantizacion y computo en bf16. La configuracion LoRA empleada es r=16, lora_alpha=32, lora_dropout=0.05, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Los adaptadores se fusionan (merged) en un unico conjunto de pesos publicados.

El conjunto de entrenamiento consta de 1.053 pares pregunta-respuesta en arabe repartidos en ocho categorias de patrimonio (949 de entrenamiento y 104 de validacion). Se entreno durante 3 epocas con tamano de lote efectivo de 16, tasa de aprendizaje 2e-4 con planificador coseno, sobre una NVIDIA T4. La perdida final de entrenamiento fue 1.664 y la de validacion 1.647. La base de conocimiento del chatbot se construye a partir de 41 documentos fuente en arabe en 8 categorias (428 fragmentos unicos), embebidos con intfloat/multilingual-e5-base en ChromaDB.

No se menciona el uso de RLHF, DPO, decodificacion especulativa ni mecanismos de atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto en arabe, orientada a respuestas sobre patrimonio del antiguo Egipto.
- Responde a partir de contexto recuperado inyectado en el prompt (patron RAG), no de conocimiento memorizado.
- Conversacion en un solo turno o multi-turno segun el pipeline del chatbot que lo envuelve (no detallado en la informacion).
- Integracion con un pipeline completo que incluye recuperacion con ChromaDB + intfloat/multilingual-e5-base, verificacion opcional de alucinaciones con Groq y entrada de voz con Whisper.
- Ejecucion local en CPU mediante Hugging Face Transformers en float32.
- Compatibilidad con text-generation-inference y endpoints.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion.
- Capacidades multilingues: documentado solo arabe (ar).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chatbot de patrimonio egipcio antiguo: el modelo se usa como generador en un pipeline RAG que recupera fragmentos de 41 documentos en arabe (428 fragmentos) y le inyecta el contexto; responde preguntas sobre artefactos y artesanias tradicionales.
- Asistente para museos y centros culturales en arabe: integrado con la base de conocimiento de ChromaDB, permite consultas en lenguaje natural sobre piezas y tecnicas artesanales, con verificacion opcional de alucinaciones mediante Groq.
- Busqueda conversacional sobre documentacion en arabe: la combinacion de embeddings multilingues (intfloat/multilingual-e5-base) y el generador ajustado permite recuperar y resumir informacion de un corpus documental propio.
- Prototipo educativo de RAG: el repositorio documenta un pipeline completo (retrieval, prompting, Whisper, Docker), util como referencia didactica para montar un chatbot RAG en otro dominio cambiando la base de conocimiento.
- Entrada por voz en arabe: con Whisper como frontend de transcripcion, el modelo responde a consultas habladas en un entorno local.
- Despliegue local sin GPU: el modelo, de 1.5B parametros, es ejecutable en CPU con Transformers en float32, adecuado para entornos con recursos limitados donde la latencia no es critica.
- Despliegue como endpoint compatible con Hugging Face Inference Endpoints y text-generation-inference para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos numericos de entrenamiento: perdida final de entrenamiento 1.664 y de validacion 1.647.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor documenta ejecucion local en CPU con Transformers en float32.
- GPU recomendadas: no disponibles. El entrenamiento se realizo sobre NVIDIA T4.
- Encaje en GPU de consumo: no documentado. El modelo base tiene 1.5B parametros; el repositorio ocupa 3.1 GB.
- Opciones de despliegue: Hugging Face Transformers (documentado), text-generation-inference y endpoints compatibles. El repositorio incluye Docker.
- Latencia y throughput: el autor indica que la inferencia en CPU es lenta (minutos por respuesta). No hay cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egypt RAG Arabic LLM (este) | 1.5B (base Qwen2.5-1.5B-Instruct) | no disponible | Patrimonio antiguo Egipto en arabe, RAG | other (hereda terminos Apache 2.0 del base) | Hugging Face, 247 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion | Generacion general, multilingue | Apache 2.0 | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo ni de un tercer modelo comparable evaluado.

## Limitaciones y advertencias

- La inferencia en CPU es lenta (minutos por respuesta), lo que la hace poco adecuada para aplicaciones interactivas en produccion sin GPU.
- La calidad de las respuestas depende de la base de conocimiento recuperada; preguntas fuera del corpus pueden generar respuestas no respaldadas.
- La calidad de la recuperacion y el anclaje (groundedness) de las respuestas no estan evaluados formalmente.
- El corpus de entrenamiento es muy pequeno (1.053 pares), lo que limita la generalizacion mas alla del dominio de patrimonio egipcio.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: el propio autor advierte de respuestas no respaldadas fuera del corpus; el pipeline incluye una verificacion opcional de alucinaciones con Groq.
- Soporte de idioma: solo arabe, segun la metadata.
- Licencia: marcada como "other"; los pesos derivan de Qwen2.5-1.5B-Instruct, bajo Apache 2.0, cuyos terminos siguen aplicando. Conviene revisar los terminos antes de un uso comercial.
- No es un modelo de proposito general; debe usarse como generador dentro de un pipeline RAG.

## Enlaces

- Hugging Face: https://huggingface.co/GanatullahKhaled/egypt-rag-arabic-llm
- Repositorio GitHub del chatbot: https://github.com/ganatullahkhaled/egypt-rag-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
