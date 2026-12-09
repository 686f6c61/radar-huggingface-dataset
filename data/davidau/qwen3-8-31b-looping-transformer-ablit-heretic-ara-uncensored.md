# DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored

## Resumen

Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored es un modelo experimental publicado por DavidAU (David Belton) sobre la base de Qwen/Qwen3.8-27B. El autor ha expandido manualmente la red del modelo base desde aproximadamente 27.000 millones de parametros hasta 30.825.577.520 parametros reales (segun los pesos en safetensors), insertando secciones adicionales en ubicaciones concretas de la arquitectura para que el modelo pueda "repensar" y elaborar planes y salidas mas detalladas. Sobre esa expansion se aplica un ajuste fino muy ligero (etapa 1) para corregir defectos introducidos por el proceso manual, ademas de una variante "abliterated"/"heretic" que elimina rechazos de seguridad.

El modelo se distribuye como un fine-tune del pipeline image-text-to-text (hereda la torre visual de la familia Qwen3.5/3.8), con licencia Apache 2.0 y pesos en safetensors y bfloat16. El repositorio ocupa 61,7 GB y acumula 1.260 descargas y 36 likes en el momento de la consulta. La model card lo describe explicitamente como prototipo experimental y funcional, con glitches menores conocidos (repeticiones de palabras, salidas que a veces requieren "continuar"), por lo que no esta pensado para produccion sin validacion previa.

Su relevancia es doble: por un lado explora tecnicas poco habituales de expansion arquitectonica (looping transformer, insercion de capas, entrenamiento multi-etapa tipo "Cold Fusion" y "GAIN Training"); por otro, incorpora los sistemas propietarios del autor (Turbo Brilliance 50X V2, 27 modos de razonamiento, 27 modos instruct, 15 "AI Constructs" y 5 "Super AI Constructs") que se activan escribiendo `help` en el chat. Todo ello lo convierte en una pieza interesante para investigacion y experimentacion, no para despliegues criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-27B, con expansion manual de parametros ("looping transformer") y torre visual heredada (image-text-to-text) |
| Parametros totales | 30.825.577.520 (30,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256.000 tokens maximos; minimo recomendado 32k, sugerido 64k-128k |
| Tipos de cuantizacion | Pesos originales en bfloat16; el autor indica que publicara cuantizaciones GGUF (menciona Q4KS en sus notas) en el arbol del modelo |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); GGUF previsto por el autor |

## Arquitectura y entrenamiento

La arquitectura parte del transformer denso de Qwen3.8-27B. El autor ha insertado manualmente secciones adicionales en puntos concretos de la red para crear "espacios de reflexion" donde el modelo puede volver a ponderar informacion y generar planes mas elaborados; de ahi la etiqueta "looping transformer". El resultado son 30,8 B de parametros reales frente a los ~27 B del modelo base, es decir, unos 3,8 B adicionales. Segun las notas de desarrollo, la expansion produce respuestas mas profundas y utiles en contexto, a costa de un razonamiento mas verboso y un mayor consumo de tokens.

El entrenamiento se describe como "very light tune" en etapas (multi-stage tuning, "Cold Fusion", "GAIN Training"), orientado a corregir los defectos de la expansion manual: repeticiones de palabras, glitches menores y salidas que en la version sin entrenar requerian pulsar "continuar". La rama publicada es la "ablit/heretic/uncensored", que elimina los rechazos de seguridad del modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Tampoco se detalla la innovacion de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 256k tokens).
- Razonamiento con modo "thinking" y 27 modos de razonamiento preconfigurados, incluidos 9 modos "Xhigh".
- 27 modos instruct y 15 "AI Constructs" (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder, etc.) mas 5 "Super AI Constructs", activables escribiendo `help` en el chat.
- Generacion de codigo y tareas de programacion, reforzada por el "Coder AI Construct".
- Escritura creativa: ficcion, relatos, roleplaying y generacion en multiples generos.
- Procesamiento image-text-to-text: acepta imagenes ademas de texto (pipeline declarado).
- Capacidades multilingues en 16 idiomas.
- Comportamiento "uncensored" (sin rechazos) gracias a la ablacion de la rama heretic.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; el autor recomienda temperatura 0,6-0,7 para herramientas y agentes, lo que sugiere uso en ese escenario, pero no se documenta de forma formal.

## Casos de uso

- Experimentacion en investigacion de arquitecturas: el modelo permite estudiar el efecto de insertar capas adicionales en un transformer denso y comparar su comportamiento (verbosidad, profundidad de razonamiento) frente al Qwen3.8-27B original.
- Generacion de ficcion y narrativa larga: con 256k de contexto y modos de escritura creativa, es adecuado para novelas por capitulos, sagas y continuidad de personajes en sesiones extensas.
- Roleplaying y simulacion de personajes: la rama uncensored y los constructos de brainstorming permiten dialogos sin filtros de rechazo, utiles en prototipos de videojuegos o entrenamiento de guiones.
- Asistente de planificacion y lluvia de ideas: los constructos Brainstorm y Brainstorm Business estan disenados para generar planes detallados y alternativas en sesiones de ideacion.
- Analisis de documentos e imagenes combinados: el pipeline image-text-to-text permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados junto a texto.
- Prototipado de agentes y asistentes de codigo: el constructo Agent y el modo Coder permiten montar pipelines de generacion de codigo y tareas multi-paso, siempre con validacion humana por el caracter experimental del modelo.
- Ensenanza y explicaciones extensas: el constructo Universal Teacher esta orientado a explicaciones pedagogicas detalladas y adaptadas a distintos niveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos; solo menciona pruebas cualitativas del autor ("deeper examples, more helpful and stronger in context") y ejemplos de generacion sin metricas.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 62 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 80 GB o mas (A100 80GB, H100 80GB, o multi-GPU).
- Cuantizacion Q4: alrededor de 18-20 GB de pesos, viable en una RTX 4090 (24 GB) con contexto moderado; a 64k-128k de contexto la cache KV puede exceder la VRAM disponible.
- Cuantizacion Q8: alrededor de 32-34 GB, requiere A100 40GB/80GB o dos GPU de 24 GB.
- GPU recomendadas: H100 80GB para contexto completo de 256k; A100 80GB para bfloat16; RTX 4090/5090 solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama y vLLM una vez publicadas las cuantizaciones GGUF; TGI no confirmado para esta arquitectura expandida.
- Latencia y throughput: no disponibles. La expansion de parametros y la verbosidad del modo razonamiento implican mas tokens generados por respuesta que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored | 30,8 B | 256k | Apache 2.0 | Experimental, uncensored, constructos propios |
| Qwen/Qwen3.8-27B (base) | ~27 B | 256k (heredado) | Apache 2.0 | Modelo original sin expansion ni ablacion |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO (DavidAU) | ~27 B | 256k | Apache 2.0 | Misma familia, sin expansion de parametros, con sistema Turbo Brilliance V2 |
| Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP (DavidAU) | ~27 B | 256k | Apache 2.0 | Variante no heretic de la misma familia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo explicitamente experimental: el autor advierte de glitches menores (repeticiones de palabras, salidas que requieren continuar) incluso tras el ajuste ligero; probar cuidadosamente antes de cualquier uso.
- La ablacion "heretic/abliterated" elimina los rechazos de seguridad: puede generar contenido danino, ofensivo o ilegal sin filtros; requiere moderacion externa en produccion.
- Riesgo elevado de alucinacion, agravado por el modo razonamiento verboso y la expansion arquitectonica no validada con benchmarks.
- La model card solo declara `en` en el campo `language` de Hugging Face, aunque los metadatos amplian a 16 idiomas; el soporte real de los idiomas distintos del ingles no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y las tecnicas propietarias del autor (Turbo Brilliance, constructos) deben revisarse en sus repositorios originales antes de explotacion comercial.
- Contexto maximo de 256k: a esa longitud la VRAM necesaria para la cache KV es muy elevada y la calidad puede degradarse; el autor recomienda 64k-128k.
- No hay garantia de compatibilidad con tool calling ni con pipelines de agentes estandar; el soporte es inferido de las recomendaciones de sampling, no documentado.
- El repositorio ocupa 61,7 GB; la descarga y el despliegue requieren infraestructura considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-31B-Looping-Transformer-Ablit-Heretic-ARA-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentacion de uso y Turbo Brilliance 50X V2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Proyecto Qwen3.8-27B-Ultimate: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Repositorio GGUF de referencia V2: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Repositorio GGUF de referencia 27B Heretic V2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Repositorio GGUF 27B no heretic V1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Repositorio GGUF 180B QNext Heretic V1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Repositorio GGUF 180B QNext no heretic V1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Coleccion Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
