# Altworld/Hemmingway-1

## Resumen

Hemmingway-1 es un modelo de generacion de texto de 27.000 millones de parametros desarrollado por Altworld, afinado a partir del modelo base Qwen/Qwen3.8-27B. Su objetivo declarado es la escritura cotidiana: mensajes, correos electronicos, notas delicadas y comunicaciones profesionales, con un estilo que el autor presenta como indistinguible del de una persona. La model card lo posiciona explicitamente como un modelo de chat y escritura creativa orientado a la concision: frente a otros modelos que devuelven varias opciones, preambulos y explicaciones, Hemmingway-1 pretende entregar directamente el texto solicitado.

El modelo se distribuye con pesos abiertos en formato safetensors bajo licencia CC BY-NC 4.0, lo que restringe su uso a fines no comerciales. El repositorio ocupa 54,7 GB y la arquitectura declarada en las etiquetas es qwen3_5_text, con pipeline de text-generation y libreria transformers. Solo declara soporte para ingles. Su relevancia actual radica en que compite en tareas de comunicacion humana contra modelos frontera mucho mayores en parametros, y en que el autor ofrece tambien una API alojada compatible con OpenAI y un servidor MCP para integrarlo en clientes como Claude o Cursor.

La informacion disponible procede casi integramente de la model card del autor, con afirmaciones de rendimiento no verificadas de forma independiente salvo en el caso de EQ-Bench 4, que el propio autor indica que se ejecuta con su arnes publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (etiqueta `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 27B (segun la model card; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible para los pesos abiertos; la API alojada de la familia Hemmingway declara 262k de contexto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | transformers |
| Tamano del repositorio | 54,7 GB |
| Descargas / likes | 2.378 / 884 |
| Fecha de creacion / actualizacion | 2026-09-20 / 2026-12-22 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5_text` y del modelo base Qwen/Qwen3.8-27B, del que Hemmingway-1 es un afinado (finetune). No se publican el numero de capas, la dimension de atencion, el tipo de atencion (completa, lineal o hibrida) ni si emplea mezcla de expertos. El tamano declarado de 27B parametros y el repositorio de 54,7 GB son coherentes con pesos en precision de 16 bits, aunque no se confirma el tipo de dato exacto.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card describe el entrenamiento de forma cualitativa: el modelo se construyo para responder directamente a peticiones de escritura cotidiana sin preambulos ni listas de alternativas, y se evaluo mediante comparaciones cara a cara con jurado ciego contra otros modelos. No se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a mensajes y comunicaciones cotidianas: correos, mensajes de texto, notas a colegas, gestiones administrativas y financieras.
- Escritura creativa y narrativa, con rendimiento declarado en StoryBench a la altura de Kimi K3 y por encima del modelo base.
- Razonamiento conversacional y empatia: la model card reporta un tercer puesto en EQ-Bench 4, por delante de GPT-5.5, Opus 4.7 y Opus 4.8.
- Respuestas directas sin envoltorio: el autor mide especificamente la tasa de respuestas en las que el texto solicitado queda enterrado entre comentarios y opciones.
- Integracion como herramienta: el ecosistema del autor ofrece un servidor MCP para conectar el modelo desde Claude, Cursor, Codex y otros clientes MCP.
- API compatible con OpenAI en `https://hemmingway.io/v1`, con modelos `hemmingway-1`, `hemmingway-1.5` y `hemmingway-script`.
- Soporte multilingue: no disponible; solo se declara ingles.
- Vision, audio, modo de razonamiento extendido y capacidades de agente multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Redaccion de mensajes cotidianos en produccion: el modelo esta afinado para devolver directamente el texto pedido, sin preambulos ni alternativas, lo que lo hace adecuado para integrarlo en asistentes de correo o mensajeria donde el usuario espera un borrador listo para enviar.
- Atencion al cliente y comunicaciones profesionales: la model card reporta ventaja en categorias de trabajo, gestiones administrativas y financieras, y en peticiones dificiles que requieren reescritura; encaja en flujos de soporte donde se necesita un tono humano y conciso.
- Generacion de contenido narrativo y creativo en ingles: con rendimiento declarado en StoryBench comparable a Kimi K3, puede emplearse en herramientas de escritura de ficcion, guiones o narrativa interactiva, aunque el autor reconoce que pierde frente a modelos especializados en narrativa hostil y turnos largos de historia.
- Asistente personal integrado via MCP: el servidor MCP del autor permite conectar el modelo a clientes como Claude o Cursor para tareas de redaccion asistida dentro de entornos de desarrollo o productividad.
- Prototipado de aplicaciones de escritura sin GPU propia: la API compatible con OpenAI, con precios de 0,72 USD por millon de tokens de entrada y 2,70 USD por millon de salida, permite evaluar el modelo antes de desplegar pesos locales.
- Simulacion y juegos de texto: el autor, Altworld, opera juegos de simulacion de vida y sandbox narrativo en los que un modelo de este perfil puede gestionar respuestas de mundo y personajes en ingles.
- Evaluacion comparativa de estilo humano: util como referencia en estudios de deteccion de texto generado y de naturalidad estilistica, dado que el autor publica comparativas ciegas de "parece escrito por una persona".

## Benchmarks y rendimiento

Los datos disponibles son declaraciones del autor en la model card, no verificaciones independientes, salvo EQ-Bench 4, que el autor indica que se ejecuta con su propio arnes publico. No se proporcionan cifras numericas concretas para la mayoria de pruebas, solo posiciones relativas.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| CommunicationBench (interno, 80 peticiones, juicio ciego por pares) | Primer puesto | Por delante de Fable 5.1, GPT-6 Astra, Kimi K3, GLM-5.3, Grok 4.6 y DeepSeek V4 Pro; "50 puntos" por encima de GPT-6 Astra |
| Human-Likeness (interno, mismos enfrentamientos) | Primer puesto | "26 puntos" por delante del siguiente modelo |
| Categoria "hard asks" (interno) | 72% | GPT-6 Astra: 9% |
| Tasa de respuestas envueltas en comentarios (interno) | Inferior a Fable 5, GLM-5.3 y Kimi K3 | Estos "entierran" el texto en mas de 9 de cada 10 respuestas |
| EQ-Bench 4 (publico) | Tercer puesto | Por delante de GPT-5.5, Opus 4.7 y Opus 4.8; a menos de 12 puntos del mejor |
| StoryBench | Nivel de Kimi K3 | Por encima de Qwen3.8-Max y DeepSeek V4 Pro; +504 puntos respecto al modelo base |
| Velocidad de generacion (app alojada, noviembre de 2026) | 382 tokens/s de mediana | Medido en la aplicacion alojada del autor, no en pesos locales |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 27B parametros y pesos safetensors en el repositorio de 54,7 GB, la inferencia en 16 bits requeriria del orden de 54 GB de VRAM mas overhead de contexto; en cuantizacion de 8 bits, aproximadamente 27-30 GB; en 4 bits, aproximadamente 14-16 GB. Estas cifras son estimaciones basadas en el tamano del repositorio y no en datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo en precision completa encaja en A100 80 GB o H100 80 GB; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o superiores solo con cuantizacion agresiva; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor ofrece despliegue gestionado mediante API compatible con OpenAI, aplicaciones web/escritorio/Android y Hemmingway Studio.
- Latencia y throughput: 382 tokens/s de mediana en la aplicacion alojada segun el benchmark interno del autor (noviembre de 2026); no hay datos de throughput en hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1 | 27B | No disponible en pesos abiertos; 262k en API de la familia | CC BY-NC 4.0 | 1.º en CommunicationBench y Human-Likeness; 3.º en EQ-Bench 4; nivel de Kimi K3 en StoryBench | Pesos en Hugging Face, API alojada y apps |
| Hemmingway-1.5 | No disponible | 262k en API | No disponible | Segun el autor, pasa GPTZero y Pangram y los principales detectores 9 de cada 10 veces | Hugging Face (HemingwayAI/Hemmingway-1.5) y API |
| Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible | 504 puntos por debajo de Hemmingway-1 en StoryBench | Hugging Face (Qwen/Qwen3.8-27B) |
| Kimi K3 | No disponible | No disponible | No disponible | Nivel similar en StoryBench; por delante en narrativa hostil y turnos largos | No disponible en la informacion |
| GPT-6 Astra | No disponible | No disponible | Propietaria | 50 puntos por debajo en CommunicationBench; 9% en "hard asks" | API propietaria |

Las comparaciones con Fable 5.1, GLM-5.3, Grok 4.6, DeepSeek V4 Pro, GPT-5.5, Opus 4.7 y Opus 4.8 se mencionan en la model card pero sin datos de parametros, contexto ni licencia en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos abiertos sin acuerdo adicional con el autor. Para uso comercial solo se ofrece la API alojada de pago.
- Solo ingles: no se declara soporte de otros idiomas, lo que limita su uso en entornos en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo esta orientado a escritura y no se documentan capacidades de verificacion factual.
- Rendimiento debil reconocido por el autor en narrativa hostil y turnos largos de historia, donde los modelos especializados en historia son superiores.
- Los benchmarks de CommunicationBench, Human-Likeness, StoryBench y la tasa de respuestas envueltas son internos del autor y no han sido verificados de forma independiente; solo EQ-Bench 4 procede de un arnes publico.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Longitud de contexto de los pesos abiertos no documentada; el dato de 262k corresponde a la API alojada de la familia Hemmingway, no necesariamente a este modelo concreto.
- Existe un modelo mas reciente, Hemmingway-1.5, que el autor recomienda como predeterminado, y una variante Hemmingway-1-Unlocked para ficcion 18+ y SillyTavern; conviene evaluar si Hemmingway-1 sigue recibiendo mantenimiento.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni recetas de despliegue local, lo que anade riesgo operativo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Altworld/Hemmingway-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Hemmingway-1.5: https://huggingface.co/HemmingwayAI/Hemmingway-1.5
- Hemmingway-1-Unlocked: https://huggingface.co/HemmingwayAI/Hemmingway-1-Unlocked
- Aplicacion: https://hemmingway.io/app/
- Plataforma y API: https://hemmingway.io/platform/
- Documentacion de la API: https://hemmingway.io/docs/
- Hemmingway Studio: https://hemmingway.io/studio/
- Servidor MCP: https://hemmingway.io/mcp/
- Benchmark de velocidad: https://hemmingway.io/speed/
- Codigo: https://github.com/lukeckprobierts/Hemmingway-1
- Variante 18+: https://wise.hemmingway.io/
- Altworld (juegos de simulacion del autor): https://altworld.io/
- Altworld en itch.io: https://altworld.itch.io/altworld
