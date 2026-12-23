# ASymptOmatik/ugt-smart-split-9B-GGUF

## Resumen

ugt-smart-split-9B-GGUF es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por ASymptOmatik, distribuido en formato GGUF con cuantizacion Q8_0. No es un asistente general: esta especializado en responder las preguntas concretas que la herramienta UnityGameTranslator (UGT) realiza durante su modo Smart, un flujo que localiza y traduce el texto visible de videojuegos Unity antes de que el jugador empiece a jugar.

El modelo forma parte de una familia de cuatro piezas disenadas para trabajar en conjunto dentro de UGT: `ugt-runtime` (traduccion en tiempo de juego), `ugt-smart` (modelo unico para todo el flujo Smart), `ugt-smart-split` (este modelo, que responde preguntas abiertas y traduce) y `ugt-decision` (que responde unicamente preguntas cerradas de si/no). El modelo se apoya en el Qwen3.5-9B base, con 8.953.803.264 parametros, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en su enfoque hiperespecializado: en lugar de competir como modelo generalista, optimiza la precision en un dominio acotado (clasificacion y traduccion de cadenas de texto de juegos) con un rendimiento declarado de 641 respuestas correctas sobre 643 en preguntas sinteticas del mismo tipo que las de entrenamiento, en idiomas excluidos del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `ugt-smart-split-9B-Q8_0.gguf`) |
| Idiomas soportados | no disponible (el entrenamiento mezcla multiples idiomas, sin favorecer ningun par) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9B parametros, y ha sido ajustado finamente por ASymptOmatik sobre las preguntas exactas que UGT Manager formula durante el flujo Smart. La model card indica explicitamente que el modelo responde de forma directa y que no fue entrenado para razonar primero: no genera cadenas de razonamiento aunque la aplicacion las solicite.

Los datos de entrenamiento consisten exclusivamente en texto inventado, sin texto extraido de juegos reales ni traducciones producidas por usuarios. Los ejemplos mezclan muchos idiomas para evitar que se favorezca un par linguistico concreto. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El ajuste fino y la cuantizacion se realizaron en una unica RTX 4090 con Llemurazol, la aplicacion propia del autor para gestionar, cuantizar y ajustar modelos locales.

## Capacidades

- Generacion de texto orientada a preguntas cortas y respuestas directas dentro del flujo Smart de UGT.
- Traduccion de cadenas de texto de juegos Unity (tarea principal del modelo en su rol `ugt-smart-split`).
- Respuesta a preguntas abiertas que UGT Manager plantea durante el analisis previo de archivos del juego.
- Capacidad multilingue derivada del entrenamiento con ejemplos en multiples idiomas, sin favorecer ningun par.
- Respuestas directas sin razonamiento previo (no soporta modo thinking).
- No esta disenado para chat general, generacion de codigo, matematicas ni tareas fuera del dominio de UGT.

## Casos de uso

- Localizacion automatica de juegos Unity: el modelo se integra en UGT Manager para analizar los archivos del juego, identificar las cadenas de texto visibles para el jugador y traducirlas antes de iniciar la partida.
- Flujo Smart en modo dividido: se usa junto a `ugt-decision` para repartir el trabajo de analisis previo, encargandose este modelo de las preguntas abiertas y de la traduccion mientras el modelo de decision resuelve las preguntas cerradas de si/no.
- Traduccion de interfaces y menus de juegos indie: al estar ajustado sobre preguntas sinteticas de UGT, responde con precision a consultas cortas sobre cadenas de interfaz, dialogos y descripciones de objetos.
- Despliegue local en equipos de jugadores: al distribuirse en GGUF Q8_0, puede cargarse en LM Studio, llama.cpp, Ollama o Bionic sin depender de servicios en la nube, encajando con el objetivo de UGT de traducir juegos en el propio ordenador.
- Evaluacion de calidad de traduccion en pipelines de modding: su alta tasa de acierto declarada (641/643) en preguntas sinteticas lo hace adecuado como componente de verificacion en flujos automatizados de localizacion.
- Investigacion sobre ajuste fino hiperespecializado: sirve como caso de estudio de un modelo de 9B ajustado para un dominio muy estrecho con datos sinteticos y cuantizado en una sola GPU de consumo.

## Benchmarks y rendimiento

| Modelo | Respuestas correctas |
|---|---|
| ugt-smart-split:9b | 641 de 643 |
| ugt-smart-split:27b | 641 de 643 |

Las mediciones se realizaron con Ollama sobre preguntas del mismo tipo que las de entrenamiento, en idiomas excluidos del conjunto de entrenamiento y con el razonamiento desactivado. La model card advierte que estas preguntas son inventadas, igual que las de entrenamiento, y que no se ha publicado una comparacion sobre juegos reales. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 de un modelo de ~9B parametros ocupa aproximadamente 9,5 GB en disco; en VRAM se requiere un margen adicional para el contexto y el estado de la inferencia, por lo que se recomienda al menos 10-12 GB de VRAM para cargarlo completo en GPU.
- GPU recomendadas: RTX 4090 (el propio autor ajusto y cuantizo el modelo en una de ellas), A100, H100 o cualquier GPU con 12 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090). En GPUs con menos VRAM seria necesario descargar capas a CPU o usar cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: LM Studio, Bionic, llama.cpp y otras aplicaciones compatibles con GGUF; Ollama mediante `ollama pull ASymptOmatik/ugt-smart-split:9b`; tambien es compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-smart-split-9B-GGUF | 8.953.803.264 | no disponible | 641/643 en preguntas sinteticas propias | Apache 2.0 | GGUF en Hugging Face y Ollama |
| ugt-smart-split-27b | no disponible | no disponible | 641/643 en preguntas sinteticas propias | no disponible en esta ficha | Variante mayor de la misma familia |
| Qwen/Qwen3.5-9B (modelo base) | 9B (familia Qwen3.5) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ugt-smart (modelo unico) | no disponible | no disponible | no disponible | Apache 2.0 (segun la familia) | Hugging Face y Ollama |

La comparativa con modelos generalistas de 9B no es directa: este modelo esta ajustado exclusivamente para el flujo Smart de UGT y la propia model card recomienda usar el modelo base para chat, codigo o cualquier otro uso.

## Limitaciones y advertencias

- El modelo esta hecho para UnityGameTranslator y nada mas: no es un asistente general y su uso fuera de UGT no esta respaldado por el autor.
- No fue entrenado para razonar: responde directamente y no genera cadenas de razonamiento aunque la aplicacion las solicite.
- Los resultados declarados (641/643) provienen de preguntas inventadas del mismo tipo que las de entrenamiento, no de juegos reales; no hay evaluacion publicada sobre datos reales.
- Los datos de entrenamiento son exclusivamente sinteticos, lo que puede limitar la generalizacion a texto real de juegos con vocabulario, jerga o formatos no representados.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion en el dominio, longitud de contexto soportada ni idiomas concretos cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una version modificada de Qwen3.5-9B y no un paquete oficial de Qwen; conviene revisar las condiciones del modelo base.
- Solo se publica una cuantizacion (Q8_0), lo que limita el despliegue en equipos con menos de 12 GB de VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASymptOmatik/ugt-smart-split-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (codigo y descargas en GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (codigo y descargas en GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol (aplicacion del autor): https://asymptomatik.com/llemurazol
- Busqueda de modelos ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Busqueda de modelos ugt-smart: https://huggingface.co/models?search=ugt-smart
- Busqueda de modelos ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Busqueda de modelos ugt-decision: https://huggingface.co/models?search=ugt-decision
- Version para Ollama: `ollama pull ASymptOmatik/ugt-smart-split:9b`
