# flitailabs/flitai-one-30b-a3b-mlx

## Resumen

Flitai One 30B-A3B (MLX Mixed-Precision) es un modelo de decision y clasificacion de texto desarrollado por Flitai Labs, distribuido en formato MLX para Apple Silicon. Se construye sobre una arquitectura Qwen3 MoE con 30.532 millones de parametros totales y aproximadamente 3.300 millones activos por token, y se presenta como un "motor de decision System-1": en lugar de generar texto autoregresivamente, calcula probabilidades calibradas en un unico paso hacia adelante sobre los tokens de opcion, lo que permite clasificar, enrutar y aplicar guardarrailes sin coste de cadena de pensamiento.

El modelo esta afinado con LoRA solo en atencion sobre los 48 bloques de atencion, manteniendo los 128 expertos MoE dispersos congelados en 4 bits y fusionando las 192 matrices de proyeccion de atencion en BF16 nativo. Esta fusion de precision mixta busca una inferencia sin deriva (0,00 pp de drift de fusion) y un consumo de aproximadamente 17,22 GiB de memoria unificada, con latencias p50 de 94 a 146 ms en un Apple M4 Max.

Su relevancia actual reside en el nicho de las pasarelas de IA y orquestadores de agentes: evaluar seguridad, intencion, dificultad de consulta o predicados de dominio en cada peticion con una sola pasada, frente a los 500 ms a 2 s y cientos de tokens que consume un LLM conversacional generalista. Soporta chino e ingles, licencia Apache 2.0 y una ventana de contexto de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con atencion en BF16 y expertos dispersos en 4 bits |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | ~3,3B por token (MoE disperso, 128 expertos) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | Precision mixta: BF16 en atencion + 4 bits en MoE; familia con FP8 E4M3, GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); variantes GGUF y FP8 en la familia |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de mezcla de expertos (qwen3_moe) con 128 expertos dispersos y unos 3,3B parametros activos por token sobre 30,5B totales. La innovacion principal es el esquema de precision mixta "zero-drift": todos los expertos MoE permanecen congelados en 4 bits, mientras que las 192 matrices de proyeccion de atencion se fusionan en BF16 nativo, de modo que la adaptacion no introduce deriva respecto al modelo base. El ajuste se realiza con LoRA solo en atencion sobre los 48 bloques de atencion, preservando el conocimiento del mundo y la generalizacion bilingue que aportan los expertos congelados.

El entrenamiento esta orientado a la puntuacion de probabilidad calibrada en un unico paso: el modelo evalua tokens de opcion (A-Z, 0-9 o si/no) y devuelve probabilidades calibradas sin generacion autoregresiva. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; esos datos no estan disponibles. La calibracion se refleja en el ECE de 0,039 declarado en SST-2.

## Capacidades

- Clasificacion multietiqueta y binaria (primitiva `choice`): enrutamiento de intencion, moderacion y predicados de dominio.
- Puntuacion de probabilidad calibrada en una sola pasada, sin coste de cadena de pensamiento ni generacion de prosa o JSON fragil.
- Cuatro primitivas de decision unificadas segun la model card (clasificacion, y otras tres orientadas a guardarrailes y enrutamiento).
- Comprension bilingue chino-ingles, incluyendo sarcasmo y matices.
- Generalizacion zero-shot sobre tareas de clasificacion no vistas.
- Papel de motor de decision y guardarrail dentro de pasarelas de IA y orquestadores de agentes.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de intencion en pasarelas de IA: el modelo clasifica cada consulta entrante en una categoria con una sola pasada y probabilidades calibradas, permitiendo derivar la peticion al modelo o flujo adecuado en decenas de milisegundos en lugar de segundos.
- Moderacion y guardarrailes de contenido: actua como filtro previo que evalua seguridad y politicas de dominio sobre cada solicitud, aprovechando la calibracion (ECE 0,039) para fijar umbrales de decision fiables.
- Clasificacion de sentimiento y topicos en produccion: con precision declarada del 95% en SST-2 y 85% en AG News, es adecuado para etiquetado automatico de tickets, resenas o noticias a gran volumen.
- Inferencia de lenguaje natural (NLI): con 81,5% en MNLI, sirve para deteccion de contradicciones y verificacion de consistencia entre pares de textos en pipelines de control de calidad.
- Preguntas booleanas y validacion de hechos: con 89,5% en BoolQ, responde consultas si/no sobre un contexto, util para comprobaciones rapidas en sistemas de recuperacion aumentada.
- Clasificacion de noticias en chino: con 59,0% de exactitud y 59,8% de macro-F1 en TNews (15 clases), cubre escenarios de catalogacion de contenido en mercados de habla china.
- Despliegue local en estaciones de trabajo Mac: al ocupar 17,22 GiB de memoria unificada y responder en 94-146 ms p50 en M4 Max, permite ejecutar el motor de decision en el propio dispositivo sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200) | Accuracy | 95,0% |
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200) | ECE | 0,039 |
| Clasificacion de topicos zero-shot | AG News (subconjunto de 200) | Accuracy | 85,0% |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200, validation_matched) | Accuracy | 81,5% |
| QA booleana zero-shot | BoolQ (subconjunto de 200) | Accuracy | 89,5% |
| Clasificacion de noticias en chino (15 clases) | TNews (subconjunto de 300) | Accuracy | 59,0% |
| Clasificacion de noticias en chino (15 clases) | TNews (subconjunto de 300) | Macro-F1 | 59,8% |

La model card menciona ademas una media zero-shot del 87,75% en el conjunto `universal4` y latencias p50 de 94-146 ms en Apple M4 Max. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 17,22 GiB de memoria unificada para la variante MLX de precision mixta; el repositorio ocupa 18,6 GB en disco.
- Hardware objetivo: Apple Silicon con MLX; latencias p50 de 94-146 ms medidas en Apple M4 Max.
- GPU consumer: no aplica a esta variante (requiere Apple Silicon). La familia ofrece variantes GGUF (15,5-19,0 GiB) para GPU de 24 GB o GPU de 4-16 GB con 32 GB de RAM, y FP8 (30 GB) para CUDA.
- Despliegue: MLX para esta variante; vLLM y SGLang para las variantes FP8 en CUDA; llama.cpp y Ollama para las variantes GGUF.
- Throughput: no disponible mas alla de las latencias p50 indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flitai One 30B-A3B (MLX) | 30,5B totales / 3,3B activos | 256K | Clasificacion y decision en una pasada | Apache 2.0 | Apple Silicon (MLX), con variantes FP8 y GGUF |
| Flitai One 1.7B Turbo (MLX) | 1,7B | 40K | Ruta rapida de decision | Apache 2.0 | Apple Silicon, FP8 y GGUF |
| LLM conversacional generalista (p. ej. Qwen3 MoE) | Variable | Variable | Generacion autoregresiva | Variable | Multiples formatos |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta disenado para clasificacion y decision, no para generacion de texto libre; usarlo como chat generalista no es su proposito.
- Solo soporta chino e ingles; el rendimiento en otros idiomas no esta documentado.
- Los benchmarks declarados proceden de subconjuntos pequenos (200-300 muestras) y estan marcados como no verificados; la precision real en produccion puede diferir.
- El rendimiento en TNews (59,0% de exactitud) es notablemente inferior al de las tareas en ingles, lo que sugiere menor robustez en clasificacion fina en chino.
- Riesgo de alucinacion y de calibracion erronea en dominios alejados de los datos de entrenamiento; conviene validar umbrales con datos propios.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni limitaciones adicionales del autor.
- Esta variante requiere Apple Silicon; para CUDA o CPU hay que recurrir a las variantes FP8 o GGUF de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Demo: https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Variante 1.7B Turbo MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante 30B-A3B FP8: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante 1.7B Turbo FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante 1.7B Turbo GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Variante 30B-A3B GGUF: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
