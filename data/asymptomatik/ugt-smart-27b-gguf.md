# ASymptOmatik/ugt-smart-27B-GGUF

## Resumen

ugt-smart-27B-GGUF es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario ASymptOmatik y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy concreto: ejecutar todas las etapas del modo Smart (beta) de UnityGameTranslator (UGT), una herramienta gratuita y de código abierto que traduce videojuegos de Unity mediante IA ejecutada localmente en el ordenador del usuario.

El modelo no es un asistente de propósito general: ha sido entrenado específicamente sobre las preguntas exactas que UGT Manager plantea durante el flujo Smart, que consisten en miles de consultas cortas para localizar el texto visible de un juego y traducirlo antes de jugar. La distribución se ofrece en formato GGUF con cuantización Q4_K_M, con un total de 26.895.998.464 parámetros y un tamaño de repositorio de 16,7 GB.

Su relevancia radica en que permite cubrir todo el proceso Smart con un único modelo local, sin necesidad de un modelo de decisión separado, lo que simplifica el despliegue en aplicaciones GGUF como LM Studio, llama.cpp o Bionic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo `ugt-smart-27B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible (el entrenamiento mezcla muchos idiomas sin favorecer ningún par) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.8-27B, sobre el que se ha realizado un ajuste fino supervisado (fine-tune). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

El entrenamiento se realizó exclusivamente con texto inventado: no se utilizó texto extraído de ningún juego ni traducciones producidas por usuarios. Los ejemplos mezclan muchos idiomas para evitar que se favorezca un par de idiomas concreto. El ajuste fino y la cuantización se llevaron a cabo en una única RTX 4090 utilizando Llemurazol, una aplicación gratuita del mismo autor para gestionar, cuantizar y ajustar modelos locales. Una innovación destacable del ajuste es que el modelo responde de forma directa y no razona antes de contestar, independientemente de lo que solicite la aplicación, ya que no fue entrenado para ello.

## Capacidades

- Generación de texto orientada a tareas de localización y traducción de videojuegos Unity.
- Ejecución de todas las etapas del flujo Smart de UGT con un solo modelo, incluida la traducción.
- Respuesta a preguntas abiertas y cerradas (por ejemplo, sí o no) que UGT Manager plantea durante el análisis de archivos del juego.
- Procesamiento de miles de consultas cortas por juego.
- Capacidad multilingüe derivada de un entrenamiento con ejemplos en muchos idiomas.
- Respuesta directa sin modo de razonamiento (no soporta etiquetas think).
- No está diseñado para chat general, programación ni otros usos fuera de UGT.

## Casos de uso

- Localización automática de juegos Unity antes de jugar: el modelo analiza los archivos del juego, identifica el texto visible para el jugador y lo traduce en una única pasada dentro de UGT Manager, sin requerir un modelo de decisión adicional.
- Traducción de diálogos y menús en juegos independientes sin presupuesto de localización: al ejecutarse en local con formato GGUF, el usuario puede traducir su propia biblioteca de juegos sin enviar datos a servicios en la nube.
- Integración en flujos de trabajo de modding: desarrolladores de mods pueden usar el modelo como backend local para generar traducciones de cadenas de texto extraídas de recursos de Unity.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el ajuste y la cuantización se validaron en una RTX 4090, por lo que es viable en equipos de gama alta domésticos.
- Evaluación de pipelines de traducción asistida: investigadores pueden utilizar el modelo como componente de un sistema de traducción por lotes de cadenas cortas y comparar su comportamiento con el modelo base Qwen3.8-27B.
- Uso como referencia para ajustes fines especializados: el caso demuestra cómo un modelo de 27B puede especializarse en una tarea acotada (preguntas cortas de localización) manteniendo la licencia Apache 2.0 del modelo base.

## Benchmarks y rendimiento

Resultados medidos con Ollama sobre preguntas del mismo tipo que las de entrenamiento, en idiomas excluidos del entrenamiento y con el razonamiento desactivado:

| Modelo | Respuestas correctas |
|---|---|
| ugt-smart:9b | 2.764 de 2.778 |
| ugt-smart:27b | 2.752 de 2.778 |

El autor advierte de que estas preguntas son inventadas, igual que las de entrenamiento, y que no se ha publicado una comparación sobre juegos reales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 16,7 GB en Q4_K_M, por lo que se necesita al menos esa cantidad de memoria más overhead para cargar el modelo completo en GPU.
- GPU recomendadas: RTX 4090 (utilizada por el autor para el ajuste y la cuantización); se desconoce el rendimiento en A100, H100 u otras GPU de datacenter.
- Compatibilidad con GPU consumer: sí, en tarjetas con al menos 24 GB de VRAM como la RTX 4090; en GPUs con menos memoria sería necesario descargar capas a CPU.
- Opciones de despliegue: LM Studio, Bionic, llama.cpp y otras aplicaciones GGUF; también existe una versión para Ollama (`ollama pull ASymptOmatik/ugt-smart:27b`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ugt-smart-27B-GGUF | 26.895.998.464 | no disponible | Apache 2.0 | GGUF en Hugging Face; versión Ollama |
| ugt-smart:9b | no disponible | no disponible | no disponible | Ollama |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base Qwen3.8-27B es la alternativa natural para usos generales (chat, código, etc.), mientras que ugt-smart-27B está especializado exclusivamente en el flujo Smart de UGT. La variante ugt-smart:9b ofrece un tamaño menor con un rendimiento ligeramente superior en las pruebas del autor (2.764 frente a 2.752 respuestas correctas sobre 2.778).

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para UnityGameTranslator y el flujo Smart; no debe usarse como asistente general, para programación ni para otros fines.
- No se han publicado evaluaciones sobre juegos reales; las métricas del autor proceden de preguntas inventadas.
- El modelo no razona antes de responder: no soporta modo de pensamiento ni etiquetas think, independientemente de lo que solicite la aplicación.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado; al tratarse de un ajuste fino sobre preguntas cortas, el comportamiento fuera de distribución no está documentado.
- Idiomas soportados: no disponibles; el entrenamiento mezcla muchos idiomas sin favorecer ningún par, pero no se especifica la cobertura real.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; es una versión modificada, no un paquete oficial de Qwen.
- Caveat para producción: el autor advierte de que el modelo no fue entrenado para razonar y que las preguntas de evaluación son sintéticas, por lo que conviene validar su comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASymptOmatik/ugt-smart-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Búsqueda de modelos ugt-runtime: https://huggingface.co/models?search=ugt-runtime
- Búsqueda de modelos ugt-smart: https://huggingface.co/models?search=ugt-smart
- Búsqueda de modelos ugt-smart-split: https://huggingface.co/models?search=ugt-smart-split
- Búsqueda de modelos ugt-decision: https://huggingface.co/models?search=ugt-decision
- Web de UnityGameTranslator: https://unitygametranslator.asymptomatikgames.com
- UGT Manager (GitHub): https://github.com/djethino/UnityGameTranslator-Manager
- UGT Mod (GitHub): https://github.com/djethino/UnityGameTranslator
- Llemurazol: https://asymptomatik.com/llemurazol
- Familia Qwen en Hugging Face: https://huggingface.co/Qwen
