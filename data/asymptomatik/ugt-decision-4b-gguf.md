# ASymptOmatik/ugt-decision-4B-GGUF

## Resumen

ugt-decision-4B-GGUF es un modelo de clasificacion zero-shot derivado mediante fine-tuning de vllm-sr/d3-mini (4B parametros, a su vez basado en Qwen3.5), desarrollado por ASymptOmatik. Su proposito es muy especifico: responder las preguntas cerradas (si/no) que la herramienta UnityGameTranslator (UGT) formula durante su modo Smart para decidir que texto de un juego Unity es visible para el jugador y debe traducirse antes de iniciar la partida.

El modelo se distribuye unicamente en formato GGUF (cuantizacion Q8_0, repositorio de 5,8 GB) y no es un asistente general: no conversa ni traduce, solo clasifica. Se integra en UGT Manager como "Decision model" junto a ugt-smart-split, que responde las preguntas abiertas y realiza la traduccion. Su relevancia radica en que permite ejecutar localmente y sin coste de API el pipeline de localizacion automatica de juegos Unity, con un rendimiento medido de 108 aciertos sobre 109 decisiones en texto real de juegos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: vllm-sr/d3-mini, derivado de Qwen3.5) |
| Parametros totales | 4.841.450.496 (aproximadamente 4,8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: ugt-decision-4B-Q8_0.gguf) |
| Idiomas soportados | no disponible (el entrenamiento mezcla muchos idiomas deliberadamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base vllm-sr/d3-mini: un transformer decoder-only de aproximadamente 4,8B parametros, segun los metadatos del Hub. El modelo se ha fine-tuneado como clasificador zero-shot para responder preguntas cerradas binarias ("is this text written for a person to read?", etc.) mediante un endpoint especifico, `/v1/systemone`, que requiere aplicaciones compatibles con "decision models" (LM Studio, Bionic, llama.cpp u otras).

Los datos de entrenamiento son exclusivamente texto inventado: no se empleo texto de ningun juego ni traducciones de usuarios, y los ejemplos mezclan muchos idiomas para no favorecer ningun par linguistico. El fine-tuning y la cuantizacion se realizaron en una unica RTX 4090 con Llemurazol, la herramienta propia del autor para gestionar, cuantizar y ajustar modelos locales. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion detallada del dataset ni metodos de alineacion (RLHF/DPO).

## Capacidades

- Clasificacion zero-shot binaria (preguntas cerradas si/no) sobre fragmentos de texto extraidos de archivos de juegos Unity.
- Decision sobre si un texto es visible para el jugador y merece traduccion (filtrado de cadenas de texto).
- Respuesta a traves del endpoint `/v1/systemone`, orientado a "decision models"; no soporta chat convencional.
- No traduce ni genera texto abierto: esas tareas corresponden a ugt-smart-split o ugt-smart.
- Multilingue por diseno de los datos de entrenamiento (mezcla de idiomas), aunque no se publica la lista de idiomas.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Localizacion automatica de juegos Unity: UGT Manager usa el modelo para decidir, entre miles de cadenas extraidas de los archivos del juego, cuales son texto visible para el jugador y deben traducirse antes de jugar; el modelo responde las preguntas cerradas y ugt-smart-split traduce las cadenas seleccionadas.
- Filtrado de cadenas en pipelines de extraccion de texto: el modelo descarta identificadores, rutas, claves internas y cadenas no destinadas al jugador, reduciendo el volumen de texto a traducir y el coste computacional.
- Traduccion offline de juegos en equipos personales: al ejecutarse en formato GGUF con llama.cpp o LM Studio, permite que los jugadores localicen juegos sin enviar datos a servicios en la nube.
- Integracion en UGT Manager como "Decision model": se configura en los ajustes de Smart junto a un modelo general (ugt-smart-split) para completar el flujo de dos modelos.
- Evaluacion de texto de interfaz en proyectos propios: cualquier desarrollador con un conjunto de cadenas de UI puede formular preguntas cerradas similares y usar el modelo como clasificador binario local.
- Despliegue via Ollama: la version ASymptOmatik/ugt-decision:4b permite integrar el clasificador en entornos donde Ollama gestiona los modelos locales.

## Benchmarks y rendimiento

Resultados medidos con Ollama sobre texto extraido de juegos reales (usados solo para prueba, nunca para entrenamiento):

| Modelo | Clasificadas correctamente | Texto de jugador omitido | Conservadas sin necesidad |
|---|---|---|---|
| ugt-decision:9b | 109 | 1 | 17 |
| ugt-decision:4b | 108 | 1 | 18 |
| d3:27b | 109 | 8 | 10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q8_0 publicada (archivo de 5,8 GB en el repositorio).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el modelo base se ajusto y cuantizo en una RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-server -m ugt-decision-4B-Q8_0.gguf --batch-size 8192 --ubatch-size 8192`), LM Studio, Bionic, Ollama (`ollama pull ASymptOmatik/ugt-decision:4b`).
- Requisito critico de configuracion: el tamano de batch fisico debe fijarse en 8192 (512 en muchas aplicaciones por defecto); de lo contrario se rechazan las preguntas largas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (clasificacion UGT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ugt-decision:4b | ~4,8B | no disponible | 108/109 correctas, 1 omitida | Apache 2.0 | GGUF y Ollama |
| ugt-decision:9b | no disponible | no disponible | 109/109 correctas, 1 omitida | Apache 2.0 (segun familia) | Ollama |
| d3:27b (modelo base sin ajustar) | ~27B | no disponible | 109/109 correctas, 8 omitidas | Apache 2.0 | no disponible en esta ficha |

La comparativa muestra que el ajuste especifico reduce drasticamente las omisiones de texto de jugador (de 8 a 1) frente al modelo base de 27B, con un tamano 5-6 veces menor.

## Limitaciones y advertencias

- Modelo de proposito unico: disenado exclusivamente para UnityGameTranslator; el autor indica explicitamente que no es un asistente general y que para otros usos debe elegirse otro modelo.
- No puede mantener conversaciones ni traducir; solo responde preguntas cerradas.
- Requiere una aplicacion compatible con "decision models" y el endpoint `/v1/systemone`; no funciona como modelo de chat estandar.
- Si el batch fisico no se configura en 8192, las preguntas largas se rechazan.
- Riesgo de alucinacion en clasificacion: aunque la tarea es binaria, las metricas muestran 17-18 cadenas conservadas sin necesidad sobre 109 casos, lo que implica falsos positivos en el filtrado.
- Idiomas soportados no documentados; aunque el entrenamiento mezcla idiomas, no hay garantia de cobertura para todos los pares linguisticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una version modificada no oficial de d3 (vLLM Semantic Router) y Qwen3.5 (Qwen Team).
- Sin datos publicados sobre sesgos, contexto maximo efectivo ni comportamiento fuera del dominio de clasificacion de texto de juegos.

## Enlaces

- Hugging Face: https://huggingface.co/ASymptOmatik/ugt-decision-4B-GGUF
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Qwen (familia base): https://huggingface.co/Qwen
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Busqueda de la familia ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Busqueda de la familia ugt-smart: https://huggingface.co/models?search=ugt-smart
- Busqueda de la familia ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Busqueda de la familia ugt-decision: https://huggingface.co/models?search=ugt-decision
