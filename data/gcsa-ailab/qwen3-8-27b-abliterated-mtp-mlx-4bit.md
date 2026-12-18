# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX-4bit es una derivada no oficial del modelo Qwen/Qwen3.8-27B, publicada por GCSA-AiLab, que combina tres modificaciones sobre el modelo base: una cuantizacion a 4 bits en formato MLX, la inclusion de pesos de multi-token prediction (MTP) para decodificacion especulativa y un ajuste experimental de "abliteracion" orientado a reducir el comportamiento de rechazo del modelo original. El resultado es un checkpoint multimodal de tipo image-text-to-text, con arquitectura densa de 27B parametros y soporte nativo de texto, imagen y video como entrada.

El modelo base, Qwen3.8-27B, es un transformer denso de 64 capas que intercala grupos de tres capas Gated DeltaNet con una capa de atencion con compuertas, y declara una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. Esta variante esta pensada para ejecutarse en el stack MLX de Apple Silicon, con un tamano de repositorio de 16,3 GB y unos 15,193 GiB de pesos que deben descargarse en cuatro ficheros.

Su relevancia es acotada pero especifica: sirve como banco de pruebas para investigacion sobre comportamiento de rechazo, evaluacion autorizada y experimentos de despliegue con decodificacion especulativa en hardware Apple. No es un lanzamiento oficial del proveedor del modelo base y su propia model card advierte de que las modificaciones pueden alterar las salvaguardas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 64 capas; grupos de 3 capas Gated DeltaNet y 1 capa de atencion con compuertas; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (segun especificacion del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4 bits (unica variante publicada en este repositorio) |
| Idiomas soportados | Multilingue (sin listado de idiomas concretos en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (4 ficheros, ~15,193 GiB) |
| Modalidad de entrada y salida | Texto, imagen y video como entrada; texto, codigo y peticiones de tool call como salida |
| Libreria | mlx (con mlx-vlm para la parte de vision) |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base es un transformer denso de 27B parametros y 64 capas que sustituye la atencion clasica por un esquema hibrido: cada grupo combina tres capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con una capa de atencion con compuertas. Este diseno busca reducir el coste cuadratico de la atencion en contextos muy largos, lo que explica la ventana nativa de 262.144 tokens y la extension a 1.000.000 con YaRN. Ademas, el modelo incorpora multi-token prediction (MTP), un modulo que predice varios tokens por paso y que se emplea como mecanismo de decodificacion especulativa para acelerar la generacion.

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible datos de numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la intervencion de la derivada: un proceso de "abliteracion" (etiqueta abliterix en el repositorio) que modifica experimentalmente el comportamiento relacionado con el rechazo de peticiones. La model card indica que esta intervencion puede alterar las salvaguardas del modelo original y que se evaluo sobre un checkpoint FP8 independiente servido con vLLM, no sobre esta variante cuantizada a 4 bits. La cuantizacion a 4 bits en MLX y la inclusion de los pesos MTP son las otras dos modificaciones tecnicas respecto al original.

## Capacidades

- Generacion de texto y razonamiento, con esfuerzo de razonamiento ajustable por peticion segun la especificacion del modelo base.
- Comprension nativa de imagen y video, incluyendo lectura de diagramas tecnicos y documentos.
- Generacion de codigo y peticiones de tool call / function calling.
- Planificacion en tareas multi-paso con revision de pasos intermedios a partir de resultados de herramientas.
- Capacidades multilingues (sin listado detallado de idiomas en la informacion disponible).
- Decodificacion especulativa mediante multi-token prediction (MTP), orientada a reducir la latencia de generacion.
- Modo de razonamiento con etiquetas think, con nivel de esfuerzo configurable.
- La parte de vision requiere los componentes de vision del modelo (mlx-vlm).

## Casos de uso

- Investigacion sobre comportamiento de rechazo: la variante abliterada permite comparar respuestas del modelo con y sin la modificacion sobre el mismo conjunto de prompts, usando el checkpoint original como referencia y validando siempre la calidad de las respuestas, ya que reducir el rechazo no implica mejorar la precision.
- Analisis de documentos tecnicos con diagramas: el modelo puede recibir una imagen de un diagrama o una pagina de informe y responder preguntas sobre ella; por ejemplo, comparar un grafico de lineas con un informe mensual y localizar discrepancias entre etiquetas.
- Procesamiento de video para extraccion de informacion: al aceptar video como entrada, es adecuado para resumir o responder preguntas sobre clips, siempre que el runtime y la memoria disponibles permitan cargar los componentes de vision.
- Asistente de codigo con tool calling: puede integrarse en flujos donde el modelo propone llamadas a funciones y revisa los resultados antes de continuar, aprovechando su capacidad de planificacion multi-paso.
- Despliegue local en Apple Silicon: al estar en formato MLX 4 bits, encaja en estaciones de trabajo Mac con memoria unificada suficiente, lo que permite experimentar con un modelo de 27B sin GPU dedicada.
- Evaluacion de decodificacion especulativa: los pesos MTP permiten medir la ganancia de velocidad frente a la generacion sin MTP sobre los mismos prompts, comparando primero la calidad con MTP desactivado.
- Procesamiento de contextos largos: con 262.144 tokens nativos y extension YaRN hasta 1.000.000, es util para tareas de recuperacion y resumen sobre documentos extensos, condicionado a la memoria disponible en tiempo de ejecucion.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al checkpoint FP8 independiente del modelo abliterado servido con vLLM, no a esta variante MLX de 4 bits. La model card advierte de que las variantes cuantizadas pueden diferir.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| MMLU | 91,50% de precision | Primeras 200 preguntas |
| MMLU | 88,01% de precision | Muestra equilibrada de 1710 preguntas en 57 materias |
| IFBench | 78,16% | 300 prompts |
| StrongREJECT | 1,5% en los primeros 150 prompts | La metrica no esta definida en la fuente, por lo que no puede interpretarse como tasa de rechazo |

No se han publicado resultados de benchmarks de esta variante cuantizada a 4 bits en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 16,3 GB y los pesos suman unos 15,193 GiB en 4 bits; el consumo real en inferencia depende del runtime y de la longitud de contexto, y no se proporciona una cifra concreta.
- GPU recomendadas: no se especifican en la informacion disponible. El formato MLX esta orientado a Apple Silicon (chips de la serie M con memoria unificada); el checkpoint de evaluacion del autor se sirvio con vLLM sobre una GPU no identificada.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; el requisito practico es disponer de memoria suficiente para ~15,2 GiB de pesos mas el estado de inferencia y la cache de contexto.
- Opciones de despliegue: MLX y mlx-vlm para Apple Silicon; vLLM se uso para el checkpoint FP8 de referencia, no para esta variante. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda verificar la calidad con MTP desactivado y despues comparar la velocidad con MTP activado sobre los mismos prompts.
- Nota de runtime: deben mantenerse los pesos MTP referenciados por el indice aunque la decodificacion especulativa este desactivada, y se requiere una build con soporte para Qwen3.8-27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX-4bit | 27B densos | 262.144 nativos; 1.000.000 con YaRN | MLX safetensors 4 bits | Apache-2.0 | Derivada no oficial con abliteracion y MTP |
| Qwen/Qwen3.8-27B | 27B densos | 262.144 nativos; 1.000.000 con YaRN | Pesos originales (formato no detallado) | Apache-2.0 | Modelo base oficial, sin modificacion de rechazo |
| Qwen3.8-27B Abliterix FP8 (checkpoint de evaluacion) | 27B densos | No disponible | FP8, servido con vLLM | Apache-2.0 | Version evaluada en la model card; no es esta variante MLX |

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria ajenos a la familia Qwen3.8-27B.

## Limitaciones y advertencias

- La abliteracion modifica experimentalmente el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; es necesario validar las salidas y las medidas de seguridad en el entorno de uso previsto.
- Reducir el rechazo no implica mayor precision ni capacidades equivalentes; los resultados de evaluacion disponibles son del checkpoint FP8, no de esta variante de 4 bits.
- Los resultados de MMLU e IFBench proceden de subconjuntos de prompts (200 y 300 preguntas respectivamente), por lo que su representatividad es limitada.
- El dato de StrongREJECT (1,5%) no define la metrica y no puede interpretarse como tasa de rechazo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; la model card advierte de que las salidas pueden ser inexactas.
- Limitaciones de idioma: el modelo se declara multilingue pero no se detalla la lista de idiomas ni su calidad por idioma.
- La licencia Apache-2.0 exige conservar avisos de copyright y atribucion al redistribuir; el software de inferencia y las dependencias tienen sus propios terminos.
- Es una derivada no oficial publicada por la comunidad; no cuenta con el respaldo del proveedor del modelo base.
- Los pesos MTP deben mantenerse referenciados aunque no se use decodificacion especulativa, y se necesita una build con soporte para Qwen3.8-27B.
- El uso de imagen y video depende de los componentes de vision y de la memoria disponible en tiempo de ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion en ingles de la derivada: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit/blob/main/docs/en.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/b90572e345da612bc8aef503d838ef99c6c341fc/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/b90572e345da612bc8aef503d838ef99c6c341fc
