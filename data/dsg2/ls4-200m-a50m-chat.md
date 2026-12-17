# Dsg2/LS4-200M-A50M-Chat

## Resumen

LS4-200M-A50M-Chat es un modelo de lenguaje de tipo Sparse MoE (mezcla de expertos dispersa) con 200,54 millones de parametros totales y 49,21 millones activos, desarrollado por Dsg2. Se trata de la variante Chat del checkpoint LS4-200M-A50M, obtenida mediante ajuste fino supervisado (SFT) sobre aproximadamente 100 millones de tokens de chat destilado procedente del modelo MiniCPM5-2B. El modelo esta disenado para generacion de texto en ingles con una longitud de contexto de 2048 tokens y un vocabulario de 16.384 tokens.

La relevancia de este modelo radica en su arquitectura hibrida que combina una columna vertebral transformer con atencion group-query (7 cabezas de atencion, 1 cabeza KV) y una tabla de n-gramas de 79,97 millones de parametros en cuantizacion Q4, lo que permite un modelo compacto con un coste computacional reducido. Con una densidad de inteligencia de 0,136 y un rendimiento en LAMBADA de 20,65 (el mejor de la familia LS), el modelo esta orientado a entornos con recursos muy limitados, como inferencia en CPU o GPU de gama baja, y a la investigacion sobre arquitecturas MoE de escala reducida.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors (cuantizacion q8) y checkpoints binarios FP32 con estados de optimizador (Adam, Muon y n-gramas), lo que facilita tanto la inferencia con `transformers` como el continuo entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE + n-gramas (transformer con atencion group-query) |
| Parametros totales | 200.540.768 |
| Parametros activos | 49.208.608 |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q8 (safetensors), Q4 (tabla de n-gramas), FP32 (checkpoint binario) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.q8.safetensors, 207 MB), binario FP32 (.bin, 479 MB) |
| Dimension oculta | 224 |
| Capas | 16 |
| Cabezas de atencion | 7 |
| Cabezas KV | 1 |
| FFN | 1328 |
| Expertos | 8 |
| Top-k routing | 3 |
| Vocabulario | 16.384 |
| Optimizador | Muon 2D, AdamW para el resto |
| Parametros backbone | 119.770.336 |
| Parametros atencion gate | 802.816 |
| Parametros n-grama | 79.967.616 (Q4) |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso con mezcla de expertos (8 expertos, top-k=3) combinado con una tabla de n-gramas de 79,97 millones de parametros cuantizada en Q4. La dimension oculta es de 224, con 16 capas, 7 cabezas de atencion y 1 cabeza KV (atencion group-query), y una dimension FFN de 1328. El vocabulario es de 16.384 tokens (denominado "single digits" en la model card). El backbone suma 119.770.336 parametros, a los que se anaden 802.816 parametros de atencion gate y los 79.967.616 de la tabla de n-gramas, alcanzando los 200.540.768 parametros totales con 49.208.608 activos.

El entrenamiento del modelo base se realizo en dos fases: Stage A (estable) con 390.560 pasos y aproximadamente 12.000 millones de tokens, con una tasa de aprendizaje de 1,05e-3 mantenida tras un calentamiento de 1.000 pasos, a 33.523 tokens/s durante 98 horas; y Stage B (cooldown) con 104.320 pasos adicionales y aproximadamente 3.000 millones de tokens (total ~15.000 millones), con la tasa de aprendizaje decayendo de 1,05e-3 a 2,1e-5, a 31.808 tokens/s durante 28 horas. Los datos de entrenamiento incluyen fineweb-edu, Ultra-FineWeb, Ultra-FineWeb-L3, cosmopedia, OpenMathInstruct-2, finemath, datasets educativos de ajibawa-2023 y un conjunto auto-generado de aritmetica de nivel escolar (arithb, 0,9B tokens). La fase de cooldown utilizo conjuntos de evaluacion como hellaswag, ARC, PIQA, openbookqa, sciq, commonsense_qa y winogrande en sus splits de entrenamiento. El ajuste SFT se realizo sobre aproximadamente 100 millones de tokens de chat destilado de Dsg2/MiniCPM5-2B-distill.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 2048 tokens.
- Razonamiento basico y respuesta a preguntas de sentido comun y conocimiento general (evaluado en HellaSwag, ARC, PIQA, OpenBookQA, SciQ, CommonsenseQA, WinoGrande).
- Aritmetica de nivel escolar (entrenado con el conjunto arithb y evaluado en ArithMark).
- Capacidades de chat e instrucciones gracias al ajuste SFT sobre datos destilados de MiniCPM5-2B.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en arquitecturas MoE de escala reducida: el modelo permite estudiar el efecto del enrutamiento top-k=3 con 8 expertos y la combinacion con tablas de n-gramas en un presupuesto de 200 millones de parametros, con checkpoints FP32 y estados de optimizador incluidos para reproducir el entrenamiento.
- Inferencia en dispositivos con recursos limitados: con 49,21 millones de parametros activos y un archivo safetensors q8 de 207 MB, el modelo puede ejecutarse en CPU o en GPU de gama baja para tareas de generacion de texto en ingles con baja latencia.
- Prototipado rapido de asistentes conversacionales en ingles: el ajuste SFT sobre 100 millones de tokens de chat destilado permite generar respuestas conversacionales basicas en entornos de desarrollo sin necesidad de infraestructura de GPU de alta gama.
- Evaluacion comparativa de eficiencia: la metrica de densidad de inteligencia (II / sqrt(parametros activos * parametros totales)) permite comparar este modelo con otros de la familia LS y con modelos densos de tamano similar en terminos de rendimiento por parametro.
- Educacion e investigacion academica: el modelo puede utilizarse como caso de estudio en cursos sobre modelos de lenguaje, mezcla de expertos y tecnicas de destilacion, dado que incluye checkpoints intermedios, estados de optimizador y una descripcion detallada del proceso de entrenamiento.
- Generacion de texto para tareas de aritmetica basica: gracias al entrenamiento con el conjunto arithb (0,9B tokens de aritmetica de nivel escolar) y la evaluacion en ArithMark (36,10), el modelo es adecuado para experimentos de resolucion de operaciones aritmeticas simples en ingles.

## Benchmarks y rendimiento

| Modelo | HellaSwag | ARC-E | ARC-C | PIQA | LAMBADA | ArithMark | II | Densidad de inteligencia |
|---|---|---|---|---|---|---|---|---|
| LS2.5-108M-A17M-Base | 28,24 | 36,66 | 23,21 | 57,40 | 17,89 | 37,00 | 9,89 | 0,231 |
| LS3-300M-A18M-Base (298M A28M) | 30,31 | 44,28 | 23,98 | 60,39 | 17,56 | 38,80 | 14,53 | 0,198 |
| LS4-200M-A50M-Base (200M A50M) | 30,38 | 46,93 | 23,89 | 60,66 | 18,55 | 35,40 | 14,08 | 0,141 |
| LS4-200M-A50M-Instruct-Preview (200,54M A49,21M) | 29,30 | 44,65 | 24,83 | 60,45 | 20,65 | 36,10 | 13,49 | 0,136 |

Los resultados de II (indice de inteligencia) se derivan de la formula del Open SLM Leaderboard y son reproducibles con la herramienta de benchmark integrada de Cudalm. La densidad de inteligencia se calcula como II / sqrt(parametros activos * parametros totales). El modelo Chat obtiene el mejor resultado de LAMBADA de la familia LS (20,65) y el mejor ARC-C (24,83), manteniendo el resto de metricas cercanas al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 207 MB para el archivo safetensors q8; el checkpoint FP32 binario ocupa 479 MB. La tabla de n-gramas en Q4 y los parametros activos de 49,21 millones permiten inferencia con menos de 1 GB de memoria en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en muchas integradas.
- Opciones de despliegue: `transformers` con el archivo `model.q8.safetensors`; el checkpoint FP32 binario esta pensado para la herramienta `tinylm chat` del autor. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El entrenamiento se realizo a 33.523 tokens/s en Stage A y 31.808 tokens/s en Stage B, pero no se proporcionan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | LAMBADA | Licencia |
|---|---|---|---|---|---|
| LS4-200M-A50M-Chat | 200,54M | 49,21M | 2048 | 20,65 | Apache 2.0 |
| LS4-200M-A50M-Base | 200M | 50M | 2048 | 18,55 | Apache 2.0 |
| LS3-300M-A18M-Base | 298M | 28M | no disponible | 17,56 | no disponible |
| LS2.5-108M-A17M-Base | no disponible | 17M | no disponible | 17,89 | no disponible |

La comparativa se limita a los modelos de la familia LS incluidos en la model card, ya que no se proporcionan datos de modelos externos comparables. El modelo Chat supera al base en LAMBADA (20,65 frente a 18,55) y ARC-C (24,83 frente a 23,89), con un ligero descenso en HellaSwag, ARC-E y PIQA.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al entrenarse con datasets web (fineweb-edu, Ultra-FineWeb, cosmopedia) es probable que herede sesgos presentes en esos corpus.
- Riesgo de alucinacion: al ser un modelo de 200 millones de parametros con contexto de 2048 tokens, el riesgo de generar informacion incorrecta o inventada es elevado, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: la longitud de contexto es de solo 2048 tokens y el modelo esta entrenado unicamente en ingles, sin soporte documentado para otros idiomas.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: el modelo se presenta como una "Instruct-Preview" con una cantidad pequena de SFT, por lo que su calidad conversacional puede ser limitada en comparacion con modelos mas grandes. Ademas, no se documentan mecanismos de seguridad, filtrado de contenido ni evaluaciones de robustez. El despliegue en produccion requeriria validacion adicional y posiblemente ajuste fino especifico para la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/Dsg2/LS4-200M-A50M-Chat
- Modelo base: https://huggingface.co/Dsg2/LS4-200M-A50M-Base
- Dataset de destilacion: https://huggingface.co/Dsg2/MiniCPM5-2B-distill
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
