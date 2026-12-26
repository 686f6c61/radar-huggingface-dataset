# Artificially-Intelligent-Foundation/aif-meow

## Resumen

AIF Meow es un modelo de generacion de texto de 1.700 millones de parametros (1,707.657.216 segun los metadatos del Hub) afinado para chat con un estilo "furry" de tono ludico, dirigido a publico general (SFW). Lo desarrolla Artificially-Intelligent-Foundation y se construye como un fine-tuning de Spark-X2.6-1.7B, manteniendo la capacidad de responder correctamente preguntas normales fuera del registro de personaje.

El modelo resuelve un nicho concreto: conversacion de rol y chat estilizado en ingles sin degradar la utilidad general. La model card reporta puntuaciones de estilo y relevancia evaluadas sobre 22 prompts retenidos, ademas de una comprobacion de capacidades sobre 482 ejemplos, lo que lo hace interesante para quien busque un modelo pequeno, desplegable en una sola GPU de consumo, con comportamiento de personaje consistente y calibracion alta para admitir desconocimiento.

Se publica en safetensors (fp16, ~3,4 GB) y en GGUF cuantizado Q4_K_M (~1,1 GB), con un tamano total de repositorio de 4,5 GB. La licencia es propietaria de tipo "source-available" (MITNC Strict), lo que condiciona seriamente su uso en produccion y en herramientas concretas. El registro del modelo en el Hub es muy reciente (creado el 26 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida de la familia base Spark-X2.6-1.7B; el autor no detalla configuracion) |
| Parametros totales | 1.707.657.216 (~1,7B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; el ejemplo de despliegue con llama-server usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,1 GB); pesos fp16 (3,4 GB) en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC Strict (Zenith Source-Available No-Claude License v1.0), source-available |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card solo indica que AIF Meow es un modelo de chat de 1,7B construido sobre Spark-X2.6-1.7B. No se publican detalles sobre la arquitectura interna de la base (numero de capas, dimension de embedding, tipo de atencion, uso de GQA o atención lineal), ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de alineamiento como RLHF, DPO o SFT. Tampoco se especifica el metodo de ajuste (full fine-tuning, LoRA fusionado, etc.).

El unico detalle tecnico relevante es la gestion del canal de razonamiento: el autor indica que "thinking channel: off", que la plantilla de chat desactiva el razonamiento interno y que incluye un system prompt por defecto. En la API se controla con `"chat_template_kwargs": {"enable_thinking": false}`. La model card menciona etiquetas think asociadas a ese canal, pero el modelo se distribuye con el canal desactivado por defecto. No se documentan innovaciones adicionales como decodificacion especulativa o atencion dispersa.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de personaje felino ("furry chat"), con marcas de accion en asteriscos y rasgos de escritura informales.
- Respuesta a preguntas generales fuera de personaje, manteniendo el registro estilistico.
- Razonamiento basico y lectura: la model card reporta 0,929 en logica y 0,946 en lectura sobre 482 ejemplos.
- Aritmetica elemental: 0,693 de acierto en la prueba de matematicas, con un caso de ejemplo correcto (17 x 23 = 391).
- Instrucciones: 0,923 de acierto en la tarea de seguir instrucciones.
- Calibracion: 0,967 en la tarea de reconocer cuando no sabe algo, evitando inventar datos (por ejemplo, rechaza responder sobre el tiempo en Tokio por no tener acceso a datos en vivo).
- Conocimiento general: 0,882.
- Canal de razonamiento desactivable mediante la plantilla de chat; por defecto va apagado.
- Modo conversacional, con tag `conversational` en el Hub.
- No hay indicios de soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Chat de rol y entretenimiento: el modelo mantiene un personaje consistente con marcas de accion y responde en registro ludico en ingles, lo que encaja en bots de comunidad, servidores de Discord o aplicaciones de chat con mascota virtual.
- Proyectos de fine-tuning especializados: al ser un modelo de 1,7B con GGUF Q4_K_M de 1,1 GB, sirve como base ligera para experimentos de ajuste de estilo o de personalidad en una sola GPU de consumo.
- Asistentes compactos de bajo coste en ingles: con 0,923 de instrucciones y 0,882 de conocimiento, puede atender preguntas simples en entornos con presupuesto de inferencia muy reducido.
- Prototipado de jugabilidad narrativa: su estilo constante y su capacidad de seguir fragmentos cortos lo hacen util para dialogos de personajes en juegos indie.
- Evaluacion de tecnicas de calibracion: la puntuacion de 0,967 al reconocer desconocimiento lo convierte en un caso de estudio para investigar respuestas seguras en modelos pequenos.
- Despliegue local con llama.cpp: el ejemplo oficial levanta llama-server con `-c 4096` y puerto 8093, adecuado para pruebas en portatiles con GPU modesta o incluso CPU.
- Educacion en seguridad y estilo: sirve para estudiar deriva de estilo y comportamiento en modelos pequenos afinados con datos de roleplay.

## Benchmarks y rendimiento

El autor reporta dos conjuntos de resultados propios; no hay comparacion con modelos de referencia como MMLU o HumanEval.

| Metrica | Puntuacion |
|---|---|
| Estilo furry, prompts de chat (escala 1-5) | 4,0 |
| Estilo furry, preguntas normales (escala 1-5) | 4,6 |
| Correctas y relevantes, preguntas normales (escala 1-5) | 5,0 |

Comprobacion de capacidades sobre 482 ejemplos retenidos:

| Tarea | Precision |
|---|---|
| Calibracion (dice "no lo se") | 0,967 |
| Lectura | 0,946 |
| Logica | 0,929 |
| Instrucciones | 0,923 |
| Conocimiento | 0,882 |
| Matematicas | 0,693 |
| Confianza | 0,500 |

Las puntuaciones de estilo y relevancia se basan en 22 prompts retenidos, una muestra pequena que limita la fiabilidad estadistica de esas cifras. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- Pesos fp16: ~3,4 GB, por lo que se necesita alrededor de 4-5 GB de VRAM contando cache KV para 4096 tokens.
- GGUF Q4_K_M: 1,1 GB; inferencia viable con unos 2 GB de VRAM y 2-3 GB de RAM adicionales.
- GPU de consumo: cabe en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en Q4_K_M puede ejecutarse incluso en portatiles con GPU integrada o solo CPU de forma lenta.
- GPU de datacenter: A100, H100, L40S o L4 sobreutilizadas para este tamano; el cuello de botella sera el lote y no la memoria.
- Opciones de despliegue: llama.cpp y llama-server segun el ejemplo oficial (`llama-server -m gguf/aif-meow-Q4_K_M.gguf -c 4096 --port 8093`). El repo es `endpoints_compatible` y `region:us`, por lo que puede servirse en endpoints compatibles con inferencia; los pesos safetensors son compatibles con transformers. No se documenta vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput: no disponibles. Como referencia generica, un modelo de 1,7B cuantizado a 4 bits suele alcanzar decenas de tokens por segundo en una GPU de consumo, pero el autor no publica mediciones.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos en la informacion disponible. La comparacion se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| AIF Meow | 1,7B | no disponible (ejemplo con 4096) | MITNC Strict (source-available, restringe Claude y herramientas que envian datos a Anthropic) | Ingles | safetensors, GGUF Q4_K_M |
| Spark-X2.6-1.7B (modelo base) | 1,7B | no disponible | no disponible | no disponible | no disponible |
| Modelos de chat `furry`/`roleplay` de la comunidad (varios) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria publicados por el autor ni de resultados de rendimiento frente a alternativas, por lo que no se puede establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia MITNC Strict: es source-available, no open source. Restringe explicitamente el uso de Claude Code, los modelos y agentes de Anthropic y cualquier herramienta que transmita material del proyecto a Anthropic. Cualquier uso comercial debe revisarse contra el texto de la licencia en el repositorio.
- Solo ingles: no tiene soporte declarado de castellano ni de otros idiomas; el uso en espanol dara resultados degradados.
- Tamano de 1,7B: la model card advierte que falla a menudo con preguntas largas o especializadas.
- Sin filtrado propio: el modelo no filtra sus respuestas, por lo que cualquier despliegue en produccion necesita una capa externa de moderacion.
- Deriva de estilo: el autor reconoce que el registro estilistico puede desviarse en prompts emocionales o inusuales.
- Riesgo de alucinacion: aunque la calibracion (0,967) es alta, la puntuacion de confianza es solo 0,500 y las matematicas bajan a 0,693; no debe usarse para tareas numericas o de datos criticos.
- Evaluacion con muestras pequenas: 22 prompts para estilo y relevancia, insuficientes para garantizar un comportamiento estable.
- Adopcion practicamente nula en el momento de la consulta (0 descargas, 0 likes), sin comunidad que haya validado el modelo.
- Longitud de contexto no publicada: no se puede asumir una ventana mayor que los 4096 tokens del ejemplo.
- Canal de pensamiento desactivado por defecto; activarlo no esta documentado y podria cambiar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-meow
- Organizacion AIF en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation
- Sitio del proyecto: https://aif.fuzzing.uk
- Repositorio y licencia: https://github.com/Artificially-Intelligent-Foundation/aif-meow
- Licencia en GitHub: https://github.com/Artificially-Intelligent-Foundation/aif-meow/blob/main/LICENSE
