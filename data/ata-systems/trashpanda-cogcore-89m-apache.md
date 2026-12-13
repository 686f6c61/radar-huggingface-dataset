# ata-systems/trashpanda-cogcore-89m-apache

## Resumen

trashpanda-cogcore-89m-apache es un modelo de lenguaje base de 88,76 millones de parametros entrenado desde cero por ata-systems mediante su herramienta trashpanda. Se trata de un modelo especializado en codigo, concretamente en codigo fuente de proyectos de la Apache Software Foundation (ASF), y sigue la arquitectura Qwen3 en una configuracion "profunda y estrecha": 24 capas de anchura 512. No es un modelo instruido ni afinado para chat: su funcion es continuar texto, no responder preguntas.

El modelo se entrena sobre 300 repositorios muestreados de la organizacion GitHub de Apache, de los cuales un 10% se reserva por repositorio para evaluacion, sumando aproximadamente 202 millones de tokens de entrenamiento (mayoritariamente Java). El modelo vio 800 millones de tokens, unas cuatro pasadas sobre los datos, en fp32 durante unas 27 horas sobre una workstation con dos GPUs Titan X (Pascal).

Su relevancia radica en su eficiencia: con un 20% menos de parametros y cuatro veces mas contexto (2048 frente a 512 tokens) que un modelo hermano mas ancho (trashpanda-110m-apache), iguala su rendimiento en codigo (0,738 frente a 0,735 bits por byte) y mejora en varias medidas de ingles. Es un caso de estudio de como la profundidad y el contexto extendido compensan la anchura en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (24 capas, anchura 512, atencion Qwen3 con 8 cabezas de query compartiendo 2 de key/value, queries y keys normalizadas, embeddings atados) |
| Parametros totales | 88.763.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado casi exclusivamente en codigo; ingles presente solo en comentarios de codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con las innovaciones de atencion de Qwen3: 8 cabezas de query que comparten 2 cabezas de key/value (GQA), normalizacion de queries y keys, y embeddings atados entre entrada y salida. La configuracion es deliberadamente profunda y estrecha (24 capas de anchura 512) frente a alternativas mas anchas y superficiales, lo que segun el autor permite igualar rendimiento con menos parametros y mayor contexto.

El entrenamiento se realizo desde cero sobre 300 repositorios de la organizacion apache en GitHub, con un 10% retenido por repositorio para evaluacion. El corpus contiene unos 202 millones de tokens de entrenamiento, mayoritariamente Java, y el modelo proceso 800 millones de tokens (aproximadamente cuatro pasadas). Se entreno en fp32 durante unas 27 horas en una workstation con dos GPUs Titan X (Pascal). No se menciona RLHF, DPO ni ninguna fase de alineacion; es un modelo puramente base.

## Capacidades

- Generacion y continuacion de codigo, especialmente Java y ecosistema Apache.
- Escritura de cuerpos de metodos a partir de un comentario Javadoc y la firma del metodo.
- Puntuacion de codigo: elegir entre un fragmento y la misma version con un bug de un token (24 tipos de bug), con una puntuacion de 0,848 en el test de pares de codigo del autor.
- Razonamiento limitado sobre ingles, presente casi solo en comentarios de codigo; el autor reporta precision de 0,45 en SciQ frente a 0,38 del modelo hermano de 110M.
- Sin soporte de tool calling ni function calling (modelo base, no instruido).
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision ni audio.
- Sin modo thinking ni etiquetas think.
- Capacidades multilingues no disponibles; el entrenamiento es practicamente monolingue en codigo.

## Casos de uso

- Autocompletado de codigo Java en el editor: el modelo puede continuar un fichero a partir de su prefijo con hasta 2048 tokens de contexto, adecuado para completar metodos y clases dentro de un mismo fichero fuente.
- Generacion de cuerpos de metodo desde Javadoc: dada la firma y el comentario de documentacion, el modelo produce una implementacion plausible, util para prototipado rapido o generacion de stubs documentados.
- Deteccion de bugs por comparacion de pares: el modelo puntua cual de dos versiones de un fragmento parece correcta, lo que permite integrarlo en herramientas de revision o en pipelines de analisis estatico asistido.
- Filtrado y clasificacion de fragmentos de codigo: al ser un modelo base entrenado en codigo Apache, puede usarse para puntuar la verosimilitud de fragmentos y descartar generaciones anomalas en pipelines de sintesis de datos.
- Generacion de datos sinteticos de codigo Java: util para aumentar corpus de entrenamiento o pruebas en dominios del ecosistema Apache (Hadoop, Spark, Kafka, etc.), dado que el modelo ha visto ese estilo concreto.
- Investigacion sobre eficiencia de arquitecturas: su comparacion controlada con trashpanda-110m-apache (mismos datos, mismo split, mismos tokens) lo convierte en un banco de pruebas para estudiar el efecto de profundidad frente a anchura y de la longitud de contexto en modelos pequenos.
- Fine-tuning sobre dominios de codigo especificos: al ser un modelo base pequeno (0,4 GB en safetensors), es viable reentrenarlo o afinarlo en una sola GPU consumer para adaptarlo a un lenguaje o framework concreto.

## Benchmarks y rendimiento

| Metrica | trashpanda-cogcore-89m-apache | trashpanda-110m-apache |
|---|---|---|
| Bits por byte en codigo (repos retenidos, ventanas de 512 tokens) | 0,738 | 0,735 |
| Test de pares de codigo (24 tipos de bug) | 0,848 | 0,898 (diferencia dentro del ruido entre ejecuciones) |
| SciQ (precision) | 0,45 | 0,38 |
| Parametros | 88,76 M | ~110 M |
| Contexto | 2048 tokens | 512 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,4 GB en safetensors (fp32); en fp16 o bf16 requiere aproximadamente 0,18 GB de pesos, mas overhead de activaciones y cache KV para 2048 tokens, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU. El entrenamiento original uso dos Titan X (Pascal).
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos diez anos, e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama si se genera un GGUF (no se proporciona conversion oficial en la informacion disponible), vLLM para servir en produccion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por tamano, la inferencia en GPU consumer deberia ser de milisegundos por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trashpanda-cogcore-89m-apache | 88,76 M | 2048 | Codigo Java/Apache, base | apache-2.0 | Hugging Face |
| trashpanda-110m-apache | ~110 M | 512 | Codigo Java/Apache, base, mismo corpus y split | no disponible en la informacion | Hugging Face (referenciado por el autor) |
| Modelos de codigo pequenos tipo CodeGemma-2B, StarCoder2-3B | 2.000-3.000 M | 8.192-16.384 | Codigo multilingue, base o instruido | licencias variables | Hugging Face |

La comparacion directa disponible es con trashpanda-110m-apache, el modelo hermano del mismo autor entrenado sobre identicos datos, split y tokens. Frente a modelos de codigo mas grandes (2B-3B), este modelo ofrece un coste computacional y de memoria ordenes de magnitud menor, a cambio de un alcance limitado a Java/Apache y sin capacidad de instruccion. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta instruido ni afinado para chat. No responde a preguntas en lenguaje natural; solo continua texto.
- Alucina hechos con facilidad, segun advierte el propio autor en la model card.
- El ingles es muy debil: el modelo lo ha visto casi exclusivamente en comentarios de codigo, por lo que su uso fuera de contexto de codigo es limitado.
- El alcance del codigo esta restringido a proyectos Apache, mayoritariamente Java; el rendimiento en otros lenguajes o estilos no esta documentado.
- Contexto limitado a 2048 tokens, insuficiente para ficheros grandes o conversaciones multi-turno.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse solo con codigo Apache, puede reflejar los patrones y convenciones de ese ecosistema.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias; conviene revisar los avisos NOTICE de los repositorios de entrenamiento para atribuciones.
- Sin cuantizaciones oficiales publicadas; el despliegue en llama.cpp u Ollama requeriria conversion propia.
- No apto para produccion en tareas de lenguaje natural, atencion al cliente ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ata-systems/trashpanda-cogcore-89m-apache
- Repositorio de la herramienta trashpanda: https://github.com/AtA-Systems/trashpanda
- Organizacion apache en GitHub (origen de los datos): https://github.com/apache
- Modelo hermano trashpanda-110m-apache: no se proporciona URL directa en la informacion disponible
