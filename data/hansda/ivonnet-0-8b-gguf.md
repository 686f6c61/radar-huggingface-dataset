# Hansda/Ivonnet-0.8B-GGUF

## Resumen

Ivonnet-0.8B es un modelo multimodal de tipo "decision-model" desarrollado originalmente por Illuin Technology, disenado especificamente para comprension de documentos y puntuacion de opciones (option scoring). Esta ficha corresponde a la build GGUF publicada por el usuario Hansda en Hugging Face, que permite ejecutar el modelo en local con llama.cpp y otros runners compatibles. Con 752.393.024 parametros (aproximadamente 0,8B), el modelo se posiciona como una alternativa ligera para tareas de clasificacion y seleccion de respuestas sobre documentos e imagenes.

El modelo se distribuye bajo licencia Apache 2.0 y su pipeline declarado es text-classification, aunque incorpora capacidades multimodales (procesamiento de imagenes junto a texto). La build GGUF esta pensada para despliegue local en entornos con recursos limitados, y el autor recomienda la cuantizacion Q6_K como el mejor equilibrio entre tamano (630 MB para el backbone) y precision, con una degradacion inferior a 1 punto en MMLU-Pro respecto a Q8_0.

La relevancia actual del modelo radica en su enfoque: no es un generador de texto generalista, sino un modelo de decision que selecciona opciones entre un conjunto de candidatas, lo que lo hace adecuado para tareas de evaluacion multiple, comprension de graficos, navegacion web asistida y clasificacion documental. Su reducido tamano permite ejecutarlo en CPU y en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como qwen3_5 en los tags) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,0 GB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Los tags del repositorio indican "qwen3_5", lo que sugiere que el modelo base illuin/Ivonnet-0.8B podria estar construido sobre una arquitectura de la familia Qwen 3.5, aunque no se confirma en la model card. El modelo es multimodal, capaz de procesar imagenes junto con texto, y su tarea principal es la seleccion de opciones (decision-making) sobre un conjunto de candidatas.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card se centra exclusivamente en los resultados de evaluacion de las distintas cuantizaciones GGUF sobre el conjunto Jev Decision Index 0.3, sin detallar el proceso de entrenamiento del modelo base.

## Capacidades

- Seleccion de opciones multiples: el modelo evalua y puntua opciones candidatas para responder preguntas, siendo su tarea principal segun el pipeline text-classification.
- Comprension de documentos: procesa texto e imagenes de documentos para tareas de clasificacion y extraccion de informacion.
- Razonamiento sobre graficos: evaluado en CharXiv, con capacidad para responder preguntas de razonamiento sobre graficos con respuestas textuales y numericas.
- Comprension visual 2D y 3D: evaluado en CV-Bench, incluyendo tareas de conteo, distancia y relaciones espaciales.
- Navegacion web asistida: evaluado en Mind2Web, con capacidad para seleccionar el siguiente elemento en capturas de pantalla marcadas.
- Razonamiento cientifico: evaluado en GPQA Diamond y MMLU-Pro, con resultados moderados en dominios como biologia, economia y psicologia.
- Capacidad conversacional: el tag "conversational" sugiere soporte de interaccion multi-turno, aunque no se detalla.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Evaluacion automatica de examenes tipo test: el modelo puede recibir una pregunta con sus opciones y seleccionar la respuesta correcta, gracias a su entrenamiento especifico en seleccion de opciones. Adecuado para sistemas de correccion automatizada con documentos escaneados.
- Comprension de graficos en informes financieros: con su rendimiento en CharXiv (63,91% en Q8_0), puede extraer y razonar sobre datos presentados en graficos dentro de documentos corporativos.
- Navegacion web automatizada: su evaluacion en Mind2Web (83,56% en Q8_0) lo hace util para asistentes que deben identificar el siguiente elemento a pulsar en una interfaz web a partir de capturas de pantalla.
- Clasificacion documental en local: al ser un modelo de 0,8B en formato GGUF, puede desplegarse en entornos sin GPU para clasificar documentos por categoria o extraer campos estructurados.
- Asistencia en tareas de vision 2D/3D: su rendimiento en CV-Bench (77,82% en Q8_0) permite usarlo en tareas de conteo de objetos, estimacion de distancias y relaciones espaciales en imagenes.
- Razonamiento cientifico asistido: con resultados en GPQA Diamond (30,61% en Q8_0) y MMLU-Pro (33,07% en Q8_0), puede emplearse como filtro previo o asistente en preguntas de biologia, economia o psicologia, donde sus resultados son comparativamente mejores.
- Despliegue en dispositivos de borde: con la cuantizacion Q6_K (630 MB de backbone), cabe en dispositivos con poca memoria y puede ejecutarse en CPU, adecuado para aplicaciones moviles o embebidas de clasificacion.

## Benchmarks y rendimiento

Resultados de accuracy por benchmark y cuantizacion, sobre el conjunto Jev Decision Index 0.3 (15.771 casos de opcion multiple):

| Benchmark | Casos | Q8_0 | Q6_K | Q4_K_M | Q3_K_M | Q2_K |
|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 33,07% | 33,23% | 31,95% | 27,63% | 11,28% |
| GPQA Diamond | 196 | 30,61% | 29,08% | 31,63% | 30,10% | 23,98% |
| CV-Bench | 2.038 | 77,82% | 77,38% | 77,87% | 76,01% | 40,33% |
| Mind2Web | 973 | 83,56% | 84,07% | 84,17% | 80,88% | 46,25% |
| CharXiv | 532 | 63,91% | 64,66% | 64,29% | 62,97% | 34,77% |

Desglose por materia en MMLU-Pro (Q8_0 / Q6_K): Biologia 61,23% / 61,23%; Economia 44,67% / 44,31%; Psicologia 49,62% / 48,50%; Ingenieria 36,02% / 37,46%; Informatica 32,44% / 32,20%; Salud 32,15% / 32,27%; Filosofia 30,66% / 31,26%; Negocios 29,40% / 30,42%; Quimica 29,24% / 28,98%; Otros 28,35% / 29,11%; Fisica 27,02% / 27,48%; Historia 26,25% / 27,03%; Matematicas 25,76% / 25,31%; Derecho 22,25% / 22,16%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 630 MB para Q6_K (backbone), hasta unos 800 MB para Q8_0. La cuantizacion Q2_K reduce el tamano por debajo de los 400 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPUs con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF. No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Dado el reducido tamano, se espera una latencia baja en CPU y muy baja en GPU, pero no se aportan mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada para establecer una comparativa rigurosa. El modelo base es illuin/Ivonnet-0.8B, y esta build GGUF es una cuantizacion del mismo. Como referencia de categoria, modelos multimodales de ~0,8B como Qwen2.5-VL-3B o SmolVLM-500M podrian considerarse alternativas, pero no se han proporcionado resultados comparables en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ivonnet-0.8B (esta build) | 752M | no disponible | Apache 2.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado para seleccion de opciones, no para generacion libre de texto; su uso como generador generalista producira resultados pobres.
- Rendimiento moderado en razonamiento general: MMLU-Pro de 33,07% en Q8_0, muy por debajo de modelos de mayor tamano. No es adecuado para tareas que requieran conocimiento enciclopedico amplio.
- La cuantizacion Q2_K degrada severamente el rendimiento (11,28% en MMLU-Pro, 40,33% en CV-Bench), por lo que no se recomienda para produccion.
- Derecho y matematicas son los dominios con peor rendimiento en MMLU-Pro (22,25% y 25,76% en Q8_0), lo que limita su uso en esas areas.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base illuin/Ivonnet-0.8B.
- El repositorio tiene 0 likes y 1.132 descargas, lo que sugiere una adopcion limitada; no hay garantias de mantenimiento.
- La fecha de creacion (2026-11-25) es futura respecto a la fecha actual, lo que podria indicar un error en los metadatos o un repositorio programado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hansda/Ivonnet-0.8B-GGUF
- Modelo base: https://huggingface.co/illuin/Ivonnet-0.8B/tree/6a6a979489d262861ad3c34faaa1a763d1ce4baf
- Kit de evaluacion Jev Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
