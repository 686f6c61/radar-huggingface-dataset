# ASymptOmatik/ugt-runtime-27B-GGUF

## Resumen

ugt-runtime-27B-GGUF es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, desarrollado por ASymptOmatik y distribuido en formato GGUF bajo licencia Apache 2.0. Su proposito no es actuar como asistente general, sino como motor de traduccion especializado para UnityGameTranslator (UGT), una herramienta de codigo abierto que traduce videojuegos de Unity en tiempo real mientras el usuario juega. El modelo ha sido entrenado con las instrucciones exactas que el mod de UGT envia para traducir cada linea de texto del juego.

La relevancia de este modelo radica en su enfoque hiperespecializado: los textos de videojuegos contienen marcadores criticos (codigos de color, saltos de linea, variables que el juego rellena dinamicamente) cuya perdida invalida la traduccion. Segun la model card, el ajuste fino mejora la preservacion de estos marcadores frente al modelo base, pasando de 385 aciertos a 396 sobre 400 lineas no vistas en la primera pasada con el modelo de 27B. El modelo tiene 26.895.998.464 parametros y se distribuye en una unica cuantizacion Q4_K_M con un tamano de repositorio de 16,7 GB.

Es importante senalar que el modelo no esta disenado para razonamiento previo ni para tareas generales de chat o codigo; la model card indica explicitamente que responde directamente y que no fue entrenado para razonar. Para cualquier otro uso, el autor recomienda emplear el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible (entrenado con ejemplos en multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la del modelo base Qwen/Qwen3.8-27B, sobre el que se ha realizado un ajuste fino supervisado. La model card no detalla la arquitectura interna (tipo de transformer, mecanismos de atencion, etc.) ni el numero de tokens de entrenamiento. Si se especifica que el ajuste se centro en las instrucciones exactas que el mod de UGT envia para traducir una linea de texto de juego, y que el modelo responde de forma directa sin razonamiento previo, independientemente de lo que solicite la aplicacion.

Los datos de entrenamiento consisten exclusivamente en texto inventado: no se empleo texto extraido de ningun videojuego ni traducciones realizadas por usuarios. Los ejemplos mezclan multiples idiomas para evitar favorecer cualquier par de lenguas. El ajuste fino y la cuantizacion se llevaron a cabo en una unica GPU RTX 4090 utilizando Llemurazol, una aplicacion gratuita del mismo autor para gestionar, cuantizar y ajustar modelos locales. No se indica si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de lineas de texto de videojuegos Unity en tiempo real, integrada en el flujo de trabajo de UGT.
- Preservacion de marcadores de formato presentes en el texto de juego: codigos de color, saltos de linea y variables que el juego rellena dinamicamente.
- Respuesta directa sin razonamiento previo, lo que reduce la latencia en el caso de uso de traduccion en vivo.
- Entrenamiento multilingue con ejemplos en varios idiomas, sin favorecer ningun par de lenguas concreto.
- No esta disenado para generacion de codigo, matematicas, vision, tool calling, agentes ni conversacion general; para esas tareas el autor recomienda el modelo base.
- No se documentan capacidades de modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Traduccion en tiempo real durante el juego: el modelo traduce cada linea cuando el juego la muestra, integrándose en el mod de UGT que envia las instrucciones al servidor local. Su entrenamiento especifico con esas instrucciones y su respuesta directa sin razonamiento lo hacen adecuado para minimizar la latencia percibida por el jugador.
- Traduccion de juegos antes de jugar (modo Smart): el modelo puede emplearse como parte del flujo de UGT Manager que localiza el texto en los archivos del juego y lo traduce previamente, siempre que se use la variante correspondiente del ecosistema UGT.
- Preservacion de marcadores en localizacion de videojuegos: al estar entrenado para conservar codigos de color, saltos de linea y variables dinamicas, resulta adecuado en pipelines donde una traduccion que pierda un marcador seria rechazada o quedaria sin traducir.
- Despliegue local en equipos de jugadores: al distribuirse en GGUF Q4_K_M y funcionar con LM Studio, llama.cpp, Bionic u Ollama, permite ejecutar la traduccion en el propio ordenador sin depender de servicios en la nube.
- Evaluacion de calidad de localizacion automatica: investigadores o desarrolladores pueden comparar su tasa de preservacion de marcadores (396/400 en primera pasada segun la model card) frente al modelo base para medir el impacto del ajuste fino.
- Integracion en herramientas de codigo abierto de traduccion de juegos: al estar bajo licencia Apache 2.0 y ser compatible con endpoints, puede incorporarse en proyectos derivados que necesiten un motor de traduccion especializado en texto de juego.

## Benchmarks y rendimiento

La model card incluye una evaluacion centrada exclusivamente en la preservacion de marcadores, realizada con Ollama sobre 400 lineas no vistas y con el razonamiento desactivado:

| Modelo | Correctas a la primera | Correctas tras reintento | Sin traducir |
|---|---|---|---|
| ugt-runtime:9b | 399 | 0 | 1 |
| qwen3.5:9b | 385 | 13 | 2 |
| ugt-runtime:27b | 396 | 3 | 1 |
| qwen3.8:27b | 385 | 14 | 1 |

El autor advierte explicitamente que esta prueba solo comprueba los marcadores y que no se ha demostrado que las traducciones en si sean mejores que las de los modelos base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa parte de los 16,7 GB del repositorio; con 26.896 millones de parametros en cuantizacion de 4 bits, se requiere aproximadamente entre 15 y 18 GB de VRAM para cargar el modelo completo, mas margen para el contexto.
- GPU recomendadas: el autor realizo el ajuste fino y la cuantizacion en una RTX 4090, por lo que esta GPU es un objetivo realista. Tambien son adecuadas A100, H100 o GPUs con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM como la RTX 4090 o la RTX 3090; en GPUs con menos memoria seria necesario recurrir a descarga parcial a RAM o a variantes mas pequenas del ecosistema UGT (como la de 9B).
- Opciones de despliegue: LM Studio, Bionic, llama.cpp y otras aplicaciones compatibles con GGUF, iniciando un servidor local al que se conecta UGT Mod o UGT Manager. Para Ollama existe una version especifica con el comando `ollama pull ASymptOmatik/ugt-runtime:27b`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en prueba de marcadores (400 lineas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-runtime-27B-GGUF | 26.896 M | No disponible | 396 a la primera, 3 tras reintento, 1 sin traducir | Apache 2.0 | GGUF en Hugging Face y Ollama |
| ugt-runtime-9B | No disponible | No disponible | 399 a la primera, 0 tras reintento, 1 sin traducir | Apache 2.0 (segun ecosistema UGT) | Variante del ecosistema UGT |
| Qwen3.8-27B (base) | 27B (aproximado) | No disponible | 385 a la primera, 14 tras reintento, 1 sin traducir | Apache 2.0 | Modelo base oficial de Qwen |
| Qwen3.5-9B (base) | 9B (aproximado) | No disponible | 385 a la primera, 13 tras reintento, 2 sin traducir | Apache 2.0 | Modelo base oficial de Qwen |

La comparativa se limita a la metrica publicada por el autor (preservacion de marcadores); no hay datos de benchmarks generales que permitan comparar capacidades mas amplias.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para UnityGameTranslator; el autor indica que no es un asistente general y que para chat, codigo u otros usos debe emplearse el modelo base.
- No fue entrenado para razonar: responde directamente aunque la aplicacion solicite razonamiento, lo que puede producir resultados deficientes en flujos que esperen cadenas de pensamiento.
- La evaluacion publicada solo mide la preservacion de marcadores; no hay evidencia de que la calidad de las traducciones supere a la de los modelos base.
- Los datos de entrenamiento son exclusivamente texto inventado, sin texto real de juegos ni traducciones de usuarios; esto podria limitar la cobertura de vocabulario y expresiones reales de videojuegos.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de lo indicado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una version modificada no oficial de Qwen3.8-27B, no un paquete oficial del equipo Qwen.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes de mayor o menor precision en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASymptOmatik/ugt-runtime-27B-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelos Qwen: https://huggingface.co/Qwen
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (codigo fuente y descargas): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (codigo fuente y descargas): https://github.com/djethino/UnityGameTranslator
- Llemurazol (herramienta de ajuste y cuantizacion): https://asymptomatik.com/llemurazol
- Busqueda de modelos ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Busqueda de modelos ugt-smart: https://huggingface.co/models?search=ugt-smart
- Busqueda de modelos ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Busqueda de modelos ugt-decision: https://huggingface.co/models?search=ugt-decision
