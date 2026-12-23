# ASymptOmatik/ugt-smart-split-27B-GGUF

## Resumen

`ugt-smart-split-27B-GGUF` es un modelo de generacion de texto derivado por ajuste fino de `Qwen/Qwen3.8-27B` (26.895.998.464 parametros) y publicado por el usuario ASymptOmatik. Su proposito es muy acotado: resolver las preguntas abiertas y las tareas de traduccion que la herramienta UnityGameTranslator (UGT) plantea durante su modo Smart (beta), un flujo que analiza los archivos de un juego de Unity, localiza el texto visible para el jugador y lo traduce antes de empezar a jugar.

El modelo forma parte de una familia de cuatro piezas (`ugt-runtime`, `ugt-smart`, `ugt-smart-split` y `ugt-decision`). Esta variante "split" se usa junto a `ugt-decision`, que responde a preguntas cerradas (si/no), mientras que `ugt-smart-split` se encarga de las preguntas abiertas y de la traduccion. El autor advierte explicitamente que no es un asistente general: no debe emplearse para chat, codigo u otros usos, para los que recomienda el modelo base.

La distribucion se ofrece en formato GGUF cuantizado (Q4_K_M) con licencia Apache 2.0, pensada para ejecutarse en local con LM Studio, Bionic, llama.cpp u Ollama. El repositorio ocupa 16,7 GB y el modelo fue ajustado y cuantizado en una unica RTX 4090 con la herramienta Llemurazol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.8-27B; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `ugt-smart-split-27B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible (el entrenamiento mezcla muchos idiomas sin favorecer ningun par) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; se limita a indicar que es un ajuste fino de `Qwen/Qwen3.8-27B` con relacion `finetune`. Por tanto, las caracteristicas estructurales (tipo de transformer, atencion, contexto nativo) no estan disponibles en la informacion proporcionada.

El ajuste fino se realizo sobre preguntas exactas que UGT Manager formula durante el modo Smart. Los datos de entrenamiento son exclusivamente texto inventado: no se empleo texto extraido de ningun juego ni traducciones producidas por usuarios. Los ejemplos mezclan muchos idiomas para no favorecer ningun par linguistico concreto. El autor indica que el modelo responde de forma directa y no razona antes de contestar, independientemente de lo que pida la aplicacion, porque no fue entrenado para ello. El proceso de ajuste y cuantizacion se llevo a cabo en una sola RTX 4090 con Llemurazol, aplicacion gratuita del mismo autor para gestionar, cuantizar y ajustar modelos locales.

## Capacidades

- Generacion de texto orientada a responder preguntas abiertas del flujo Smart de UGT.
- Traduccion de texto de juegos de Unity dentro del pipeline de UGT.
- Respuesta directa sin cadena de razonamiento: el modelo no fue entrenado para razonar antes de contestar.
- Clasificacion y resolucion de consultas de tipo abierto, complementando a `ugt-decision`, que cubre las preguntas cerradas (si/no).
- Capacidad multilingue derivada de un entrenamiento con ejemplos en muchos idiomas, sin par linguistico favorecido.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion previa al inicio de partida en UnityGameTranslator: el modelo recibe las preguntas abiertas que genera UGT Manager al inspeccionar los archivos del juego y devuelve las respuestas y traducciones necesarias antes de que el jugador inicie la sesion.
- Deteccion y resolucion de texto visible en juegos de Unity: UGT localiza los textos que vera el jugador y este modelo participa en la fase de decision y traduccion del modo Smart.
- Flujo Smart en modo dividido (dos modelos): se despliega junto a `ugt-decision` para repartir la carga, dejando las preguntas cerradas al modelo de decision y las abiertas y la traduccion a este.
- Ejecucion local en equipos de jugadores: al distribuirse en GGUF Q4_K_M, puede cargarse en LM Studio, Bionic, llama.cpp u Ollama y servirse mediante un servidor local que UGT Manager consume como "General model".
- Traduccion multilingue de contenido de juegos sin sesgo hacia un par de idiomas concreto: el entrenamiento con ejemplos en muchos idiomas permite cubrir combinaciones diversas sin un par dominante.
- Integracion en el ecosistema UGT (Manager y Mod): el modelo encaja en el pipeline de codigo abierto de UnityGameTranslator, tanto en la fase previa a jugar (Smart) como en la infraestructura de traduccion del proyecto.

## Benchmarks y rendimiento

El autor publica una medicion realizada con Ollama sobre preguntas del mismo tipo que las de entrenamiento, en idiomas excluidos del entrenamiento y con el razonamiento desactivado:

| Modelo | Respuestas correctas |
|---|---|
| ugt-smart-split:9b | 641 de 643 |
| ugt-smart-split:27b | 641 de 643 |

El autor aclara que estas preguntas son inventadas, igual que las de entrenamiento, y que no se ha publicado una comparacion sobre juegos reales. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el unico archivo publicado es Q4_K_M y el repositorio ocupa 16,7 GB, por lo que el peso en disco de la cuantizacion ronda ese tamano.
- GPU recomendadas: no disponible. El autor indica que el ajuste fino y la cuantizacion se hicieron en una unica RTX 4090.
- Cabe en GPU de consumo: no confirmado en la model card; el proceso de creacion se realizo en una RTX 4090.
- Opciones de despliegue: LM Studio, Bionic, llama.cpp y otras aplicaciones compatibles con GGUF, arrancando un servidor local; Ollama mediante `ollama pull ASymptOmatik/ugt-smart-split:27b`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-smart-split-27B-GGUF | ~26,9 mil millones | no disponible | 641/643 en preguntas sinteticas (Ollama, razonamiento off) | Apache 2.0 | GGUF en Hugging Face; Ollama |
| ugt-smart-split:9b | no disponible | no disponible | 641/643 en las mismas preguntas sinteticas | no disponible | Ollama (`ASymptOmatik/ugt-smart-split:9b`) |
| Qwen/Qwen3.8-27B (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa tecnica mas alla de la tabla anterior.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: el autor advierte que fue creado para UnityGameTranslator y nada mas; no es un asistente general y no debe usarse para chat, codigo u otras tareas, para las que recomienda el modelo base.
- No razona antes de responder: no fue entrenado para ello y responde de forma directa aunque la aplicacion solicite razonamiento.
- Evaluacion limitada: los resultados publicados (641/643) proceden de preguntas inventadas, no de juegos reales; no hay comparacion sobre datos reales.
- Datos de entrenamiento sinteticos: solo texto inventado, sin texto de juegos ni traducciones de usuarios, lo que puede limitar la generalizacion a contenido real.
- Idiomas soportados no documentados: la model card no enumera los idiomas cubiertos.
- Licencia Apache 2.0: permite uso comercial, pero el autor senala que son versiones modificadas y no paquetes oficiales de Qwen.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada.
- Requiere acompanamiento: en el flujo dividido debe usarse junto a `ugt-decision` como modelo de decision.

## Enlaces

- Hugging Face: https://huggingface.co/ASymptOmatik/ugt-smart-split-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Busqueda de modelos de la familia UGT: https://huggingface.co/models?search=ugt-runtime , https://huggingface.co/models?search=ugt-smart , https://huggingface.co/models?search=ugt-smart-split , https://huggingface.co/models?search=ugt-decision
