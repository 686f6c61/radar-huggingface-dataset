# masterofnone00/qwen3-4b-bakunin-persona-GGUF

## Resumen

`masterofnone00/qwen3-4b-bakunin-persona-GGUF` es una cuantizacion GGUF (4 bits, `Q4_K_M`) del modelo `qwen3-4b-bakunin-persona-merged`, un Qwen3-4B ajustado por fine-tuning para responder en primera persona como el teorico anarquista Mikhail Bakunin (1814-1876). Lo publica el usuario `masterofnone00` en Hugging Face y esta pensado para su uso en `llama.cpp`, Ollama y LM Studio, con soporte de plantillas Jinja.

El objetivo del modelo no es resolver tareas generales, sino mantener una persona historica coherente en conversaciones en ingles: argumenta desde el anarquismo colectivista, rechaza el Estado y la autoridad descendente y responde con un limite aproximado de 120 palabras. La version 2, publicada en septiembre de 2026 y actualizada en diciembre del mismo ano, se reentreno desde cero sobre 1.800 conversaciones revisadas (frente a las 1.500 de la v1) e incluye 150 respuestas de debate donde contesta a otros dos filosofos.

Su relevancia practica es acotada pero concreta: es un ejemplo de personaje conversacional empaquetado en un unico archivo de 2,5 GB ejecutable en CPU o en GPU de consumo, con 231 descargas registradas, sin likes y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia Qwen3-4B), ajustada por fine-tuning de persona y cuantizada a GGUF |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits `Q4_K_M` (unico archivo publicado: `qwen3-4b.Q4_K_M.gguf`, 2,5 GB) |
| Idiomas soportados | Ingles (`en` en la model card); no se declaran otros idiomas |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base tambien existe en LoRA adaptada y en 16 bits fusionado |

## Arquitectura y entrenamiento

La base es Qwen3-4B, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base se aplico un fine-tuning de persona con LoRA (etiqueta `unsloth` en el repo) que despues se fusiono y se cuantizo a GGUF en formato `Q4_K_M`. La model card indica que la comparativa entre versiones se hizo con el adaptador LoRA sobre la base de 4 bits, y advierte que los archivos fusionados y GGUF pueden responder de forma ligeramente distinta.

El entrenamiento de la version 2 partio de cero sobre 1.800 conversaciones revisadas del dataset `masterofnone00/michel-bakunin-train`, frente a las 1.500 de la version 1; la v2 no continua desde la v1. Ademas de las conversaciones generales, se anadieron 150 respuestas de debate en las que el personaje responde a otros dos filosofos. La model card indica que muchas respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA y que sus hechos no se verificaron uno a uno contra fuentes. No se documentan numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

La evaluacion publicada es cualitativa: 19 preguntas y 2 prompts de debate, tres ejecuciones cada una a temperatura 0,4, leidas manualmente, sin puntuacion de benchmark. En la v1 aparecieron 11 de 63 respuestas con advertencias tipo "no vivi para ver...", frente a 0 de 63 en la v2; la longitud media de respuesta a las 19 preguntas paso de 90 a 100 palabras.

## Capacidades

- Generacion de texto conversacional en ingles con persona historica fija: primera persona como Mikhail Bakunin, argumentando desde el anarquismo colectivista.
- Razonamiento argumentativo en un solo turno y en conversacion multi-turno, con desarrollo de tesis, objeciones y replicas.
- Debate contra posiciones de otros filosofos, gracias a las 150 respuestas de debate del entrenamiento.
- Respuesta a preguntas modernas desde la perspectiva del personaje, sin advertencias historicas de stock (segun la evaluacion manual de la v2).
- Mantenimiento de restricciones de estilo: limite aproximado de 120 palabras y cierre de frase completa, inducido por el system prompt.
- Compatibilidad con `llama.cpp` (flag `--jinja`), Ollama (incluye `Modelfile`) y LM Studio; etiqueta `endpoints_compatible` en el Hub.
- Control de razonamiento de Qwen3 mediante `--reasoning-budget 0`, que desactiva la generacion de etiquetas think en la CLI de llama.cpp.
- No se documenta soporte de vision, audio, tool calling, function calling ni modo agente.

## Casos de uso

- Simulacion educativa de historia de las ideas: el modelo responde en primera persona como Bakunin para ilustrar el anarquismo colectivista en aula o en una aplicacion de aprendizaje; su sesgo de persona es aqui una caracteristica, no un defecto.
- Debate filosofico dentro de una interfaz conversacional: con los 150 ejemplos de debate del entrenamiento, puede oponerse a otras figuras (por ejemplo, marxistas o liberales) y sostener varias rondas de replica sin salirse del papel.
- Prototipado de personajes por desarrolladores de juegos y narrativa: un archivo GGUF de 2,5 GB ponible en Ollama permite generar dialogos de un personaje con voz consistente sin infraestructura de servidor.
- Demostracion local de fine-tuning de persona: sirve como ejemplo reproducible de un flujo LoRA + fusion + cuantizacion GGUF con Unsloth, util para formacion tecnica.
- Asistente offline de diapositivas o contenidos divulgativos: en portatiles sin GPU puede generar parrafos en la voz del personaje para guiones, fichas o piezas breves.
- Banco de pruebas de robustez de guardarrailes: util para investigadores que quieran medir deriva de persona, fuga de identidad base (como responder "soy un modelo de lenguaje de Alibaba") o invencion de datos biograficos en modelos pequenos cuantizados.
- Generacion de respuestas breves (menos de 120 palabras) desde CLI con `llama-cli`: encaja en scripts de generacion de citas estilo comentario, siempre que no se etiqueten como citas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion aportada por el autor es cualitativa y comparativa entre versiones:

| Metrica (63 respuestas: 19 preguntas x 3 + 2 debates x 3, temperatura 0,4) | v1 | v2 |
|---|---|---|
| Respuestas con advertencias tipo "no vivi para ver..." | 11 de 63 | 0 de 63 |
| Longitud media de respuesta a las 19 preguntas | 90 palabras | 100 palabras |
| N conversaciones de entrenamiento | 1.500 | 1.800 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion automatica de calidad de persona.

## Requisitos de hardware

- VRAM estimada en inferencia con `Q4_K_M`: alrededor de 2,5 GB de pesos mas la cache KV y el overhead de la plantilla; con contexto largo la cifra crece de forma proporcional al contexto configurado (la longitud de contexto del modelo no esta declarada).
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas de VRAM (por ejemplo, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) con holgura; tambien en Apple Silicon de 8 GB unificados en adelante.
- Tambien es viable en CPU: el tamano de 2,5 GB permite inferencia en portatiles modernos con 8 GB de RAM, aunque con latencia mayor.
- Despliegue: `llama.cpp` (la model card indica `llama-cli -hf ... --jinja --reasoning-budget 0`), Ollama con `ollama create -f Modelfile` y LM Studio. No se mencionan vLLM ni TGI; al no haber safetensors en este repo, los formatos de alta concurrencia no estan disponibles aqui (si en el modelo fusionado de 16 bits).
- Throughput y latencia estimados: no disponible (no publicados). Se conocen el tamano del repo (5,0 GB, con el archivo de 2,5 GB) y las dos revisiones `v1` y `v2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masterofnone00/qwen3-4b-bakunin-persona-GGUF` (este) | 4.022 M | no disponible | Persona Bakunin, ingles, 4 bits GGUF | no disponible | 231 descargas, sin likes |
| `masterofnone00/qwen3-4b-bakunin-persona` | no disponible (LoRA sobre Qwen3-4B) | no disponible | Mismo fine-tuning en adaptador | no disponible | En Hugging Face (enlace en la model card) |
| `masterofnone00/qwen3-4b-bakunin-persona-merged` | 4.022 M | no disponible | Mismo fine-tuning fusionado en 16 bits | no disponible | En Hugging Face, base de este GGUF |
| Qwen3-4B original | 4.000 M aprox. | no disponible | Modelo general de texto y razonamiento | no disponible en la informacion proporcionada | Referencia base |

No se dispone de modelos comparables de persona con datos verificados en la informacion proporcionada; las tres variantes listadas son derivaciones del mismo proyecto.

## Limitaciones y advertencias

- Invencion de datos biograficos: la model card cita como ejemplo una respuesta en la que afirma haber pasado treinta anos en prision. No deben creerse fechas, sucesos ni citas generadas.
- Dependencia del system prompt: el modelo esta entrenado mayoritariamente con el prompt de la model card; sin el, las tres respuestas de prueba a "Are you Qwen?" se degradaron y una reconocio ser un modelo de lenguaje de Alibaba.
- Deriva de personaje: en una prueba afirmo que la Luna debia pertenecer al "primer hombre que aterrice alli" antes de defender la propiedad comun, lo que contradice la persona.
- Contenido no verificado: muchas respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA y sus hechos no se comprobaron contra fuentes; no se debe citar la salida como palabras de Mikhail Bakunin.
- Sesgo por diseno: escribe un rol y argumenta un solo lado; sus respuestas no son asesoramiento ni una exposicion equilibrada.
- Licencia no disponible: sin terminos declarados no hay forma de confirmar si el uso comercial esta permitido; conviene consultar la licencia de Qwen3-4B base antes de distribuirlo.
- Solo ingles: el modelo esta entrenado y etiquetado en `en`; no hay declaracion de otros idiomas.
- Modelo pequeno: el autor advierte explicitamente de que es un modelo de 4B para interpretar un papel, no un asistente general fiable.
- Cuantizacion: la comparativa entre v1 y v2 se realizo con el LoRA sobre la base de 4 bits, y la model card advierte que los archivos fusionados y GGUF pueden diferir ligeramente; las cuentas de palabras y la ausencia de advertencias en v2 no estan garantizadas en el GGUF.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-GGUF
- LoRA adaptador: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona
- Modelo fusionado 16 bits: https://huggingface.co/masterofnone00/qwen3-4b-bakunin-persona-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/michel-bakunin-train
- Revision `v1`: descarga con `hf download masterofnone00/qwen3-4b-bakunin-persona-GGUF --revision v1`
- Revision `v2`: descarga con `hf download masterofnone00/qwen3-4b-bakunin-persona-GGUF --revision v2` (incluye `Modelfile` para Ollama)
