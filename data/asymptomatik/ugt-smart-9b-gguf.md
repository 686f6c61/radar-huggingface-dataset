# ASymptOmatik/ugt-smart-9B-GGUF

## Resumen

ugt-smart-9B-GGUF es un ajuste fino (finetune) del modelo Qwen3.5-9B, desarrollado por ASymptOmatik, especializado en las tareas del modo Smart de UnityGameTranslator (UGT), una herramienta gratuita y de codigo abierto que traduce videojuegos de Unity con IA ejecutada localmente. El modelo resuelve un problema muy concreto: gestionar de forma autonoma todas las preguntas que UGT Manager plantea durante la fase Smart, que localiza el texto visible del juego en sus archivos y lo traduce antes de que el jugador empiece a jugar.

El modelo se distribuye en formato GGUF cuantizado en Q8_0 y cuenta con 8.953.803.264 parametros (aproximadamente 9B). Su relevancia radica en que condensa en un unico modelo todas las tareas del flujo Smart (incluida la traduccion), sin necesidad de un modelo de decision adicional, lo que simplifica el despliegue local. El autor advierte explicitamente de que no es un asistente general: fue entrenado con las preguntas exactas de UGT Manager y para cualquier otro uso recomienda emplear el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; no se detalla configuracion interna) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible (el entrenamiento mezcla muchos idiomas, sin favorecer ningun par) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros, y ha sido ajustado mediante finetune supervisado sobre las preguntas concretas que UGT Manager formula durante el flujo Smart. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de entrenamiento son exclusivamente texto inventado: no se empleo texto extraido de ningun juego ni traducciones realizadas por usuarios. Los ejemplos mezclan muchos idiomas para no favorecer ningun par linguistico concreto. El ajuste fino y la cuantizacion se realizaron en una unica RTX 4090 con Llemurazol, una aplicacion gratuita del mismo autor para gestionar, cuantizar y ajustar modelos locales. Una caracteristica destacable es que el modelo responde de forma directa y no razona antes de contestar, independientemente de lo que solicite la aplicacion: no fue entrenado para ello.

## Capacidades

- Generacion de texto orientada a responder preguntas cortas y numerosas sobre archivos de juegos Unity.
- Traduccion de texto de juegos dentro del flujo Smart de UGT.
- Resolucion autonoma de todas las etapas de Smart en un solo modelo, sin modelo de decision separado.
- Respuesta directa sin modo de razonamiento (no soporta etiquetas think).
- Compatibilidad con endpoints conversacionales (tag endpoints_compatible).
- Capacidad multilingue derivada de un entrenamiento con ejemplos en muchos idiomas, aunque sin pares favorecidos.
- No esta disenado para chat general, generacion de codigo ni otras tareas ajenas a UGT.

## Casos de uso

- Traduccion previa de juegos Unity: el modelo analiza los archivos del juego, identifica el texto visible y lo traduce antes de la partida, integrándose en UGT Manager como modelo general en la configuracion de Smart.
- Despliegue local sin conexion: al ejecutarse en formato GGUF con llama.cpp, LM Studio u Ollama, permite traducir juegos sin enviar datos a servicios en la nube.
- Flujo Smart con un solo modelo: sustituye la combinacion ugt-smart-split + ugt-decision, reduciendo la complejidad de configuracion y los requisitos de memoria simultanea.
- Modding y traduccion comunitaria: los jugadores pueden generar traducciones compartibles a traves del sitio web de UGT, con el modelo ejecutandose en su propio equipo.
- Automatizacion de preguntas masivas: el modelo esta optimizado para responder miles de preguntas cortas y repetitivas, que es exactamente la carga de trabajo que genera el analisis de archivos de un juego.
- Integracion en herramientas de escritorio: mediante la API compatible con OpenAI de llama.cpp, LM Studio u Ollama, puede conectarse a UGT Manager o a scripts propios que necesiten clasificar y traducir cadenas de texto de un juego.

## Benchmarks y rendimiento

El autor publica resultados medidos con Ollama sobre preguntas del mismo tipo que las de entrenamiento, en idiomas excluidos del entrenamiento y con el razonamiento desactivado:

| Modelo | Respuestas correctas |
|---|---|
| ugt-smart:9b | 2.764 de 2.778 |
| ugt-smart:27b | 2.752 de 2.778 |

El propio autor advierte de que estas preguntas son inventadas, igual que las de entrenamiento, y que no ha publicado comparaciones sobre juegos reales. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 9,5 GB, por lo que se necesitan alrededor de 10-11 GB de VRAM para cargarlo completo en GPU, o menos si se descargan capas a CPU.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). El propio autor realizo el ajuste y la cuantizacion en una RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas; en tarjetas de 8 GB requerira descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Bionic, Ollama (version especifica `ASymptOmatik/ugt-smart:9b`) y cualquier aplicacion compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-smart-9B-GGUF | ~9B | no disponible | 2.764/2.778 en preguntas internas de UGT | Apache 2.0 | GGUF, Ollama |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ugt-smart:27b | no disponible | no disponible | 2.752/2.778 en preguntas internas de UGT | Apache 2.0 | Ollama |
| ugt-smart-split + ugt-decision | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general de tamano similar (por ejemplo, otros modelos de 9B) no esta disponible en la informacion proporcionada, ya que el modelo esta especializado en una tarea muy concreta y el autor no publica comparaciones con alternativas generales.

## Limitaciones y advertencias

- Modelo especializado: el autor indica explicitamente que fue hecho para UnityGameTranslator y nada mas; no es un asistente general y para chat, codigo u otros usos debe emplearse el modelo base Qwen3.5-9B.
- Sin modo de razonamiento: responde directamente y no fue entrenado para razonar antes de contestar, aunque la aplicacion lo solicite.
- Evaluacion limitada: los resultados publicados se basan en preguntas inventadas, no en juegos reales; no hay comparativa sobre datos reales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al tratarse de un finetune sobre preguntas muy acotadas, la fiabilidad fuera de ese dominio no esta garantizada.
- Idiomas: el entrenamiento mezcla muchos idiomas sin favorecer ningun par, pero no se detalla la lista de idiomas soportados.
- Licencia: Apache 2.0, permisiva para uso comercial, aunque el autor senala que son versiones modificadas y no paquetes oficiales de Qwen.
- Caveat de produccion: el modelo solo ha sido validado en el contexto de UGT; su uso en otros pipelines requeriria evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ASymptOmatik/ugt-smart-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Busqueda de modelos ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Busqueda de modelos ugt-smart: https://huggingface.co/models?search=ugt-smart
- Busqueda de modelos ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Busqueda de modelos ugt-decision: https://huggingface.co/models?search=ugt-decision
