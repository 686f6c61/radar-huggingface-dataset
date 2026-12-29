# datarum/MinervaE-20B-A3B-Instruct-RLVR

## Resumen

MinervaE-20B-A3B-Instruct-RLVR es una variante experimental de sapienzanlp/MinervaE-20B-A3B-Instruct, el modelo del grupo Sapienza NLP, publicada por Datarum Algorithmica. Sobre el modelo base se aplica un entrenamiento adicional con aprendizaje por refuerzo con recompensas verificables (RLVR) centrado en problemas de matematicas verbales en italiano e ingles, de modo que la recompensa solo se concede cuando la respuesta final es comprobablemente correcta.

El modelo conserva la arquitectura del base (etiquetada como gpt_oss en el Hub, con 20.494.138.944 parametros totales de pesos y 3B de parametros activos segun la nomenclatura A3B), y el ajuste se realizo con LoRA de rango 32 sobre las capas de atencion y los expertos, fusionada despues en los pesos completos, en una unica GPU NVIDIA H200 en bf16. Es relevante como ejemplo abierto y reproducible de RLVR aplicado a un modelo MoE bilingue italiano-ingles, con datos y protocolo de evaluacion documentados, aunque sus resultados no superan al modelo base.

El repositorio ocupa 41,0 GB, esta bajo licencia Apache-2.0 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (etiqueta del Hub); MoE segun la nomenclatura A3B y la referencia a "expertos" en el metodo de entrenamiento |
| Parametros totales | 20.494.138.944 (20,5B) |
| Parametros activos | 3B (indicado por el sufijo A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de sapienzanlp/MinervaE-20B-A3B-Instruct, un modelo de mezcla de expertos (MoE) de 20,5B parametros totales y 3B activos. El ajuste se hizo con LoRA de rango 32 aplicada a las capas de atencion y a los expertos, posteriormente fusionada en los pesos completos, entrenando en bf16 sobre una sola tarjeta NVIDIA H200.

El entrenamiento RLVR se estructuro en dos fases. Primero, STaR (self-taught reasoner): para cada problema el modelo genero 16 soluciones desarrolladas, se conservaron las que tenian la respuesta final correcta (como maximo 2 por problema) y el modelo aprendio de ellas durante dos rondas. Despues, GRPO (group relative policy optimisation): para cada problema se generaba un grupo de soluciones y se aumentaba la probabilidad de las mejores respecto a la media del grupo y se reducia la de las peores. La recompensa era 1 por respuesta final correcta, con una penalizacion de -0,2 si la respuesta se escribia en un idioma distinto al de la pregunta, para preservar el bilinguismo. Las respuestas de GSM8K se verificaban como numeros; los problemas mas dificiles se comprobaron con `math-verify` sobre la respuesta en `\boxed{}`.

Los datos de entrenamiento fueron el split de entrenamiento de GSM8K (ingles, MIT), una traduccion al italiano de GSM8K procedente de los ficheros ITA-Bench de Sapienza NLP y 1.000 problemas matematicos dificiles de OpenThoughts3 (ingles, Apache-2.0). Las 300 preguntas de test de GSM8K por idioma (semilla 2026) no se usaron nunca en entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico en problemas verbales (word problems) en italiano e ingles.
- Resolucion de problemas de matematicas con respuesta final verificable numericamente o mediante `math-verify` sobre `\boxed{}`.
- Bilinguismo controlado: el entrenamiento penaliza responder en un idioma distinto al de la pregunta.
- Generacion de soluciones desarrolladas paso a paso (razonamiento encadenado).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponible en la informacion.

## Casos de uso

- Ayudante de matematicas escolares en italiano e ingles: el modelo esta entrenado con GSM8K y su traduccion al italiano, por lo que encaja en plataformas educativas que resuelven problemas verbales paso a paso en ambos idiomas y comprueban la respuesta numerica final.
- Generacion de datasets sinteticos de soluciones paso a paso: a partir de un banco de problemas, se pueden muestrear multiples soluciones por pregunta y filtrar las que pasen un verificador, replicando el procedimiento STaR usado en su entrenamiento.
- Investigacion en RLVR y GRPO: el modelo y su receta (16 muestras por problema, filtrado por respuesta correcta, LoRA rango 32 fusionada) sirven como referencia reproducible para experimentar con recompensas verificables en modelos bilingues.
- Verificacion de consistencia idiomatica en pipelines de evaluacion: gracias a la penalizacion por idioma, es util para estudiar como el ajuste por RL afecta a la adherencia al idioma de la pregunta (en la evaluacion reportada se mantiene en el 100%).
- Punto de partida para ajuste fino adicional en matematicas: al estar bajo Apache-2.0 y con pesos safetensors, se puede usar como checkpoint inicial para LoRA posteriores en dominios matematicos especificos.
- Evaluacion comparativa de metodos de razonamiento: permite montar experimentos controlando el checkpoint base frente al afinado por RLVR y medir el efecto real del RLVR con 300 preguntas de test por idioma, 0-shot y decodificacion greedy, tal como documenta el autor.

## Benchmarks y rendimiento

Evaluacion sobre respuestas desarrolladas completas a 300 preguntas de test de GSM8K por idioma, 0-shot y decodificacion greedy. "Correcta" indica el porcentaje con el numero final correcto; "idioma propio" el porcentaje respondido en el idioma de la pregunta.

| Modelo | Ingles correcta | Italiano correcta | Ingles idioma propio | Italiano idioma propio |
|---|---|---|---|---|
| MinervaE original | 61,3% | 67,0% | 100,0% | 100,0% |
| MinervaE-20B-A3B-Instruct-RLVR | 60,7% | 67,0% | 100,0% | 100,0% |

El ajuste RLVR no mejora la precision: empeora 0,6 puntos en ingles y queda igual en italiano.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bf16 suman roughly 41 GB (coherente con el tamano de repositorio de 41,0 GB), por lo que se necesita una GPU de al menos 80 GB (A100/H100) para bf16 sin cuantizar. Con cuantizacion a 8 bits se situaria en torno a 20-21 GB y a 4 bits en torno a 10-12 GB (estimaciones segun tamano de pesos; el autor no publica cuantizaciones).
- GPU recomendadas: NVIDIA H100 o A100 de 80 GB para bf16; el entrenamiento se hizo en una H200.
- GPU consumer: en bf16 no cabe en ninguna tarjeta consumer actual; con cuantizacion de 8 bits o inferior, en teoria encajaria en RTX 3090/4090 (24 GB) y en GPUs de 12-16 GB a 4 bits, aunque no se han publicado versiones GGUF ni resultados verificados.
- Opciones de despliegue: al estar solo en safetensors no hay ficheros GGUF publicados; para servidor se puede usar vLLM o TGI (no testado por el autor), y para llama.cpp u Ollama seria necesario generar la cuantizacion a partir de los safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (ingles) | GSM8K (italiano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| datarum/MinervaE-20B-A3B-Instruct-RLVR | 20,5B totales / 3B activos | No disponible | 60,7% | 67,0% | Apache-2.0 | Hugging Face (0 descargas) |
| sapienzanlp/MinervaE-20B-A3B-Instruct | 20,5B totales / 3B activos | No disponible | 61,3% | 67,0% | Apache-2.0 | Hugging Face |
| datarum/MinervaE-20B-A3B-Instruct-STEM | 20,5B totales / 3B activos | No disponible | No disponible (peor en 6 de 8 tests segun el autor) | No disponible | Apache-2.0 | Hugging Face |

Frente al base, la diferencia es minima y favorable al original en ingles. El experimento STEM previo del mismo autor se descarto por degradar el rendimiento en 6 de 8 pruebas.

## Limitaciones y advertencias

- Es un experimento evaluado unicamente en GSM8K; no se ha probado en otras materias y el rendimiento puede ser inferior en ellas.
- No mejora al modelo base: 60,7% frente a 61,3% en ingles y empate en italiano, por lo que no hay justificacion empirica para sustituir al base.
- El experimento previo del autor con entrenamiento STEM sobre documentos degradó el modelo en 6 de 8 tests; conviene extremar la cautela con checkpoints derivados.
- Solo cubre italiano e ingles; otros idiomas no estan soportados ni evaluados.
- Licencia Apache-2.0, como el modelo base, compatible con uso comercial y modificaciones, pero sin garantias por ser un experimento.
- Riesgo de alucinacion inherente a modelos de razonamiento generativo; el entrenamiento por RLVR reduce el problema solo en respuestas verificables numericamente.
- Hay que usar la plantilla de chat del modelo base; no se documenta una plantilla propia.
- No se publican cuantizaciones, contexto maximo ni resultados de tool calling, lo que complica su evaluacion en produccion.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el 28 de diciembre de 2026: no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/datarum/MinervaE-20B-A3B-Instruct-RLVR
- Modelo base: https://huggingface.co/sapienzanlp/MinervaE-20B-A3B-Instruct
- Experimento previo STEM: https://huggingface.co/datarum/MinervaE-20B-A3B-Instruct-STEM
- GSM8K (Cobbe et al., 2021): https://arxiv.org/abs/2110.14168
- OpenThoughts3: no disponible (no se proporciona URL en la informacion)
- ITA-Bench (Sapienza NLP): no disponible (no se proporciona URL en la informacion)
- Paper de GRPO (DeepSeekMath): no disponible en la informacion proporcionada
