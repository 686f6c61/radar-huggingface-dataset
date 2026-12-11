# flitailabs/flitai-one-30b-a3b-gguf

## Resumen

Flitai One 30B-A3B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por Flitai Labs, disenado especificamente como motor de decisiones de un solo paso (denominado "System-1"). A diferencia de los modelos conversacionales que generan texto largo, este modelo esta optimizado para producir una unica respuesta corta y calibrada: una etiqueta, un veredicto o una decision de enrutamiento. Con 30.532 millones de parametros totales y aproximadamente 3.300 millones activos por token, combina la capacidad de un modelo grande con el coste computacional de uno mucho menor.

La version aqui descrita es la cuantizacion GGUF de precision mixta, pensada para ejecutarse en hardware de consumo. El autor preserva las 192 matrices de proyeccion de atencion adaptadas por LoRA y la cabeza de decision en F16 sin perdida, mantiene los gates del router y las normas en F32, los embeddings en Q8_0 y solo cuantiza los 128 expertos MoE congelados a Q4_K_M o Q3_K_M. Esto permite ejecutar el modelo completo en una unica GPU de 24 GB (RTX 4090) con una latencia mediana de 48,6 ms, o incluso en 4-8 GB de VRAM mediante offloading nativo de expertos MoE con `--n-cpu-moe`.

El modelo es relevante en el contexto actual de pipelines de agentes y sistemas de guardarrailes, donde se necesita un componente rapido, barato y calibrado que decida que herramienta invocar, si una peticion es segura o que ruta seguir, sin el coste de invocar un LLM generativo grande. Su ventana de contexto declarada de 256K tokens y su licencia Apache 2.0 lo hacen adecuado para integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con atencion adaptada por LoRA; 128 expertos, cabeza de decision dedicada |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | 3,3B (aproximado) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | GGUF mixta: Q4_K_M y Q3_K_M (atencion y cabeza en F16, gates y normas en F32, embeddings en Q8_0, expertos MoE en 4/3 bits) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponibles FP8 E4M3 y MLX en repos hermanos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 128 expertos congelados de los cuales se activa un subconjunto por token, resultando en unos 3,3B parametros activos sobre 30,5B totales. Una innovacion destacable es la incorporacion de 192 matrices de proyeccion de atencion (`attn_q/k/v/output`) adaptadas mediante LoRA y una cabeza de proyeccion de decision (`output.weight`) que se preservan en F16 en la exportacion GGUF, de modo que la cuantizacion no degrada la parte del modelo que toma la decision final. Los gates del router y las normas se mantienen en F32 para no alterar el enrutamiento entre expertos.

El modelo se exporta desde un checkpoint fusionado en BF16 con plantilla ChatML limpia y sin etiquetas think, lo que refuerza su caracter de motor de decision de un solo paso en lugar de un modelo de razonamiento extendido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de texto zero-shot: sentimiento, tema, inferencia de lenguaje natural y preguntas booleanas, con calibracion de confianza (ECE reportado).
- Motor de decision de un solo paso: produce veredictos cortos y calibrados en lugar de generaciones largas.
- Enrutamiento (router): seleccion de ruta o herramienta en pipelines de agentes.
- Guardarraíl (guardrail): evaluacion de seguridad o adecuacion de peticiones.
- Generacion de texto conversacional basica (pipeline declarado como text-generation).
- Capacidades multilingues limitadas a chino e ingles.
- No se declara soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido; estas capacidades no estan disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion de sentimiento en produccion: el modelo clasifica resenas o mensajes de clientes en una sola pasada con un 95% de accuracy en SST-2 y un ECE de 0,0234, lo que permite umbrales de confianza fiables para escalar casos dudosos a revision humana.
- Enrutamiento de peticiones en sistemas de agentes: dado un mensaje de usuario, el modelo decide que herramienta o submodelo invocar, con latencia mediana de 48,6 ms en una RTX 4090, adecuado para un salto intermedio en un pipeline multi-paso.
- Guardarraíl de seguridad: evaluacion rapida de si una peticion o respuesta cumple las politicas antes de llegar al modelo generativo principal, aprovechando su calibracion (ECE bajo en SST-2 y BoolQ).
- Clasificacion tematica de noticias o documentos: con 87% de accuracy en AG News, sirve para etiquetar y enrutar contenido en sistemas de moderacion o agregacion.
- Inferencia de lenguaje natural para validacion de hechos o coherencia: con 81% en MNLI, puede usarse como filtro de consistencia entre premisa e hipotesis en pipelines de control de calidad de datos.
- Respuestas booleanas de verificacion: con 91,5% en BoolQ, apto para preguntas de si/no en asistentes de documentacion o soporte.
- Despliegue en portatiles o equipos sin GPU dedicada: mediante offloading de expertos MoE con `--n-cpu-moe` en llama.cpp, el modelo corre en 4-8 GB de VRAM mas RAM de sistema, habilitando clasificacion local en entornos de desarrollador.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre subconjuntos de 200 muestras, evaluados con `llama-server` (llama.cpp b12977, RTX 4090, `-ngl 99 -c 4096 --jinja`):

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificacion de sentimiento zero-shot | SST-2 (200 muestras, validation) | 95,0 | 0,0234 |
| Clasificacion tematica zero-shot | AG News (200 muestras, test) | 87,0 | 0,0789 |
| Inferencia de lenguaje natural zero-shot | MNLI (200 muestras, validation_matched) | 81,0 | 0,1509 |
| Preguntas booleanas zero-shot | BoolQ (200 muestras, validation) | 91,5 | 0,0603 |

Media en el suite `universal4` (800 items): 88,62% de accuracy y ECE calibrado de 0,0518, segun el autor.

## Requisitos de hardware

- VRAM para inferencia a contexto 4096: 19,57 GiB con Q4_K_M en GPU completa; el archivo ocupa 19,0 GiB en disco.
- GPU recomendadas: RTX 4090 (24 GB) para ejecucion completa con latencia p50 de 48,6 ms; GPUs de 48 GB o mas (A100, H100) para la variante FP8 en vLLM o SGLang con alta concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 o GPUs de 24 GB; tambien en GPUs de 4-8 GB de VRAM combinadas con 32 GB de RAM mediante offloading de expertos MoE (`--n-cpu-moe`).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); vLLM y SGLang para la variante FP8; MLX para Apple Silicon.
- Latencia y throughput: latencia mediana de 48,6 ms por decision en RTX 4090 segun el autor; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, la familia Flitai One incluye variantes del mismo modelo en FP8 (30 GB, CUDA) y MLX (17,22 GiB, Apple Silicon), ademas de un modelo menor de 1,7B (contexto 40K) orientado a enrutamiento en CPU y edge. La comparacion con modelos de otros autores no puede realizarse sin datos verificables.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; ademas se calculan sobre subconjuntos de solo 200 muestras, lo que reduce la fiabilidad estadistica.
- El ECE en MNLI es elevado (0,1509), lo que indica menor calibracion en tareas de inferencia; conviene no confiar en umbrales de confianza uniformes entre tareas.
- Solo soporta chino e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- El modelo esta disenado como motor de decision de un solo paso; no es adecuado para generacion de texto largo, razonamiento multi-paso complejo ni tareas creativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al tratarse de un clasificador de un token, el riesgo se concentra en etiquetas erroneas mas que en texto inventado.
- No se declaran capacidades de tool calling ni de agentes multi-paso; su papel en pipelines de agentes es como componente de decision, no como orquestador.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del repositorio y de los modelos base empleados, cuyo origen no se detalla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Variante FP8: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante 1.7B GGUF: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Variante 1.7B FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Variante 1.7B MLX: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
