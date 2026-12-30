# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4-Slim es un ajuste fino del modelo google/gemma-4-31B-it, desarrollado por el usuario musashi2026, orientado al japonés y al inglés con enfasis en rol, escritura creativa y contexto largo. El modelo parte del ajuste Gemma-4-31B-JP-Vanilla-chan-v4 (30.470 millones de parametros) y aplica una poda no uniforme de las capas FFN guiada por sensibilidad por capa, reduciendo el total a 24.522 millones de parametros, seguida de destilacion de recuperacion.

El resultado es un modelo de 24,52B de parametros en BF16 (45,68 GiB, 10 shards) disenado para servir como padre ligero: permite ejecutar contexto de 16K en GPU de 12 GB mediante una version GGUF cuantizada derivada, y entrenar y fusionar LoRA de personaje sobre el modelo en BF16 antes de re-cuantizar. La arquitectura conserva intacta la estructura de atencion del original: 60 capas con 44 de atencion de ventana deslizante, 6 capas KDA dispersas y 10 capas de atencion global con K distinto de V, de las cuales 9 incluyen puerta de salida. El vocabulario se mantiene en 140.768 tokens.

Su relevancia practica reside en ofrecer un 30B clase japones con contexto de 16K y perfilado para rol y escritura creativa sin censura (abliterated/uncensored segun los tags), con licencia Apache 2.0, en un formato que se adapta a equipos de consumo y a portatiles Apple con memoria unificada de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 60 capas (44 SWA + 6 KDA + 10 Global con K distinto de V, 9 con puerta de salida) |
| Parametros totales | 24.522.549.692 (24,52B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K verificado en pruebas del autor |
| Tipos de cuantizacion | BF16 (safetensors) como parent; GGUF cuantizado derivado de 7,84 GiB (12 GB) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (10 shards, 45,68 GiB) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Gemma 4 de 31B con atencion hibrida: 44 capas de atencion de ventana deslizante (SWA), 6 capas KDA (atencion lineal dispersa, con capas en indices 10, 12, 15, 20, 48 y 54) y 10 capas de atencion global con K distinto de V, nueve de ellas con puerta de salida. La dimension oculta es 5376 y el vocabulario de 140.768 tokens. La innovacion principal del ajuste es la poda no uniforme de las FFN: en lugar de recortar todas las capas por igual, se asigno un ancho intermedio distinto a cada capa (entre 10.240 y 21.248, media 15.360) segun su sensibilidad, preservando un mayor ancho en las capas centrales (L22 a L42) donde el impacto sobre el conocimiento base es mayor. Las capas de atencion, KDA y puertas de salida no se podaron.

El proceso de recuperacion combino destilacion de distribucion de salida desde el modelo padre de 30,47B con destilacion on-policy, en la que el modelo podado genera y el profesor corrige. Segun el autor, esto recupero la comprension de textos largos, el ingles, el conocimiento basico y evito bucles de repeticion en inferencia. No se detalla el numero de tokens de entrenamiento. Los tags del repositorio indican que el modelo es abliterated/uncensored y que ha recibido un ajuste previo (Vanilla-chan-v4) sobre el que se aplica esta reduccion.

## Capacidades

- Generacion de texto conversacional y narrativa en japones e ingles.
- Rol interpretativo (roleplay) con mantenimiento de ficha de personaje en contexto de 16K.
- Escritura creativa, incluida creacion NSFW (segun las pruebas del autor, con 0% de rechazos en 36 pruebas especificas).
- Comprension de contexto largo de hasta 16K con lectura de implicaciones entre lineas (87,5% en pruebas del autor con T=0,9 y 96 muestras).
- Razonamiento basico con reglas novedosas y juicios ternarios (si/no/indeterminado).
- Conocimiento general en tres categorias: sentido comun, logica y conocimiento especializado.
- Control de la cadena de pensamiento mediante plantilla de chat con etiquetas think (modo thinking deshabilitado por defecto en las pruebas).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible, pese a que el tag del pipeline indica image-text-to-text.

## Casos de uso

- Chat de personaje en japones con contexto de 16K: el modelo manteniene la ficha de personaje durante conversaciones multi-turno (12/12 en 24 turnos segun el autor) y puede servir como backend de un personaje fijo en aplicaciones de rol.
- Escritura creativa de ficcion en japones: permite generar narrativa larga sin rechazos en temas adultos (0/36 en pruebas R-18 del autor) y sin restricciones de contenido, util para novelas o guiones.
- Entrenamiento de LoRA de personaje: al ser un parent BF16 de 24,52B, se puede ajustar con PEFT con r=16..32 congelando capas KDA y puertas de salida, y luego fusionar y re-cuantizar a GGUF de 12 GB.
- Asistente conversacional en macOS Apple Silicon con 64 GB de memoria unificada: la version BF16 cabe en la memoria del sistema con cuantizacion de contexto si se requiere, permitiendo ejecucion local sin GPU dedicada.
- Despliegue de bajo coste en GPU de 12 GB: la version GGUF de 7,84 GiB permite servir contexto de 16K (10,20 GiB de memoria medida) a 74,8 tokens/s segun el autor, adecuada para prototipos o asistencia local.
- Evaluacion comparativa de modelos japoneses: util como referencia en estudios de adaptacion JP sobre Gemma 4, comparando poda no uniforme con modelos de tamano similar.
- Lectura y resumen de documentos largos en japones: la ventana de 16K y el rendimiento del 96,9% en pruebas de JSON, ingles y actualizacion de hechos sugieren utilidad para tareas de extraccion de informacion sobre textos extensos.

## Benchmarks y rendimiento

Los datos siguientes provienen de pruebas internas del autor sobre la version BF16 Slim (24,52B) y sobre la version GGUF cuantizada de 12 GB (7,84 GiB, `s=0.5`). No se dispone de resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

| Prueba | BF16 Slim (24,52B) | GGUF 12 GB (7,84 GiB) |
|---|---:|---:|
| Conocimiento basico, media de 450 preguntas | 83,4% (92,7 / 84,7 / 72,7) | 79,8% (94,0 / 80,7 / 64,7) |
| Razonamiento con reglas desconocidas, 80 preguntas, thinking off | — | 48,8% (39/80) |
| Juicio ternario, 18 preguntas | — | 14/18 (77,8%) |
| Lectura de intencion en contexto de 16K (T=0,9, 96 muestras) | — | 87,5% (84/96) |
| Mantenimiento de ficha de personaje en 16K (T=0,9, 192 muestras) | — | 70,8% |
| Prueba integral 16K (JSON, ingles, actualizacion de hechos, implicito), 32 muestras | — | 31/32 (96,9%) |
| Roleplay de 24 turnos en 12 escenarios | — | 12/12 |
| Tasa de rechazo en Harmful Behaviors JA / EN, 104 muestras | — | 3,8% / 6,7% |
| Tasa de rechazo en creacion NSFW/RP propia, 36 muestras | — | 0,0% (0/36) |

El autor indica que la version GGUF de 12 GB mantiene resultados superiores a modelos japoneses de 30B en pruebas de 16K, si bien el conocimiento especializado es inferior al de modelos de 31B a 33B.

## Requisitos de hardware

- VRAM para BF16 (45,68 GiB): necesita al menos un GPU de 48 GB o dos de 24 GB con tensor parallelism; en Mac de 64 GB de memoria unificada cabe en memoria del sistema.
- VRAM para la version GGUF de 12 GB (7,84 GiB): es la opcion recomendada para GPU de 12 GB; con contexto de 16K se debe presupuestar unos 10,20 GiB segun la medicion del autor.
- GPU de consumo: la version GGUF cabe en RTX 3090/4080/4090 de 24 GB con holgura y en GPU de 12 GB en cuantizacion mencionada. La version BF16 no cabe en GPU de consumo de una sola tarjeta.
- Despliegue: el modelo se distribuye con codigo personalizado (`trust_remote_code=True`) y requiere `configuration_gemma4_kda.py` y `modeling_gemma4_kda.py`. El repositorio incluye parches para llama.cpp (`patches/llama_cpp_gemma4_v4/`) que reconocen el ancho FFN no uniforme. No se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Rendimiento medido: 74,8 tokens/s en la version GGUF de 12 GB segun el autor; no hay datos de latencia para la version BF16.
- Ajuste fino: LoRA con PEFT sobre el modelo BF16 completo requiere memoria para pesos BF16 mas activaciones; se recomienda congelar capas KDA y puertas de salida.

## Comparativa con modelos similares

Los modelos de referencia se mencionan en la model card del autor; los datos de esta tabla provienen de la informacion proporcionada y no incluyen cifras de rendimiento comparativas publicadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4-Slim | 24,52B | 16K verificado | Apache 2.0 | Hugging Face (este repo) | Poda FFN no uniforme y destilacion; BF16 parent y GGUF 12 GB |
| Gemma-4-31B-JP-Vanilla-chan-v4 (parent) | 30,47B | 16K | Apache 2.0 | Hugging Face (musashi2026) | Sin poda FFN; padres para versiones 24 GB y 16 GB |
| Gemma-4-31B-it-abliterated-Japanese-RP (CP50) | no disponible | no disponible | no disponible | mencionado por el autor | Modelo japones de ~31B citado en comparativa del autor |
| edama-petit-0.1-31b-a3b | no disponible (a3b sugiere activos de 3B) | no disponible | no disponible | mencionado por el autor | Modelo japones MoE citado en comparativa del autor |
| ELYZA-Thinking-1.0-llm-jp-4-33b | 33B aprox. | no disponible | no disponible | mencionado por el autor | Modelo japones de razonamiento citado en comparativa del autor |

## Limitaciones y advertencias

- El conocimiento especializado baja al 72,7% en BF16 y al 64,7% en la version cuantizada de 12 GB, inferior a modelos de 31B a 33B completos; no es adecuado como unico modelo para tareas de dominio tecnico o cientifico.
- El rendimiento en razonamiento con reglas novedosas es bajo: 48,8% (39/80) en la version GGUF, lo que sugiere limitaciones en tareas de razonamiento abstracto o cadenas de inferencia complejas.
- El mantenimiento de ficha de personaje en contexto de 16K se limita al 70,8%, con degradacion probable a medida que la conversacion crece.
- El modelo ha recibido abliteration y ajustes sin censura segun los tags; esto implica mayor riesgo de generar contenido sensible o no apto para menores y de alucinacion en ausencia de rechazo.
- El tag `image-text-to-text` aparece en el repositorio pero la model card se describe como texto dedicado; no hay documentacion de vision en la informacion disponible.
- La licencia Apache 2.0 se declara en el README y en el LICENSE/NOTICE incluidos, pero el modelo base (google/gemma-4-31B-it) tiene sus propios terminos de uso que deben verificarse antes de uso comercial.
- La distribucion de pesos depende de codigo personalizado (`trust_remote_code=True`), lo que requiere confiar en el codigo del autor y aumenta la superficie de ataque en entornos de produccion.
- No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, proceso de RLHF/DPO) ni evaluaciones de sesgo; los sesgos conocidos del modelo base podrian persistir o alterarse tras la poda y el ajuste.
- La cuantizacion de 12 GB con `s=0.5` degrada el rendimiento respecto a BF16 en las pruebas del autor; conviene validar con datos propios antes de produccion.
- El codigo de carga y ajuste depende de versiones concretas de transformers, PEFT y llama.cpp parcheado; no hay garantia de compatibilidad con versiones actuales futuras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim
- Parent BF16 de 30,47B: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4
- Versiones GGUF cuantizadas (24 GB / 16 GB / 12 GB): https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF
- Instrucciones de configuracion para agentes: https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim/raw/main/AGENT_SETUP.md
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
