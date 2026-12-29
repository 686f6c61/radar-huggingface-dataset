# jinzijie-bupt/deixis-pointer-base

## Resumen

Deixis | Base pointer es un modelo de vision-lenguaje especializado en localizacion visual (visual grounding) para escenas robotizadas de manipulacion pick-and-place del entorno LIBERO. Lo desarrolla el equipo de jinzijie-bupt y es un fine-tune completo de Qwen3-VL-4B-Instruct, con 4.437.815.808 parametros totales. El modelo recibe una imagen RGB frontal (512 × 512) y una instruccion en lenguaje natural, y devuelve un par de coordenadas (x, y) en una rejilla normalizada de 0 a 1000: un punto para "pick" (donde agarrar) y otro para "place" (donde depositar).

Su relevancia reside en la descomposicion de la tarea robota: en lugar de generar directamente acciones de bajo nivel, el pointer identifica los dos puntos clave en la imagen y una politica robota independiente (como X-VLA o π0.5) se encarga de la secuencia de movimientos. Esta separacion permite aislar y evaluar la capacidad de comprension espacial del modelo, y los datos publicados muestran una alta precision del primer punto en los tests LIBERO-CF (100,0% en CF-Spatial y 84,2% en CF-Object con seed 0 del pointer). El modelo esta publicado bajo licencia Apache-2.0 y soporta unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje Qwen3-VL (transformer multimodal con encoder visual) |
| Parametros totales | 4.437.815.808 (~4,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 8,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, una arquitectura vision-lenguaje con encoder visual y backbone transformer de lenguaje, y realiza un fine-tune completo de los 4,4B parametros. La salida se limita a un par de enteros (x, y) en la rejilla 0-1000, decodificado con greedy decoding y un limite de 24 tokens nuevos por rol. La imagen de entrada es de 512 × 512 pixeles y precede al texto dentro de un unico mensaje de usuario.

El entrenamiento se realizo sobre un pool de 83.211 consultas etiquetadas, con una distribucion de muestreo especifica: 38% pick y 7% place en disposiciones reordenadas, 5% demostraciones scriptadas, 13% LIBERO-Spatial, 8% LIBERO-90, 10% consultas generadas de relacion y nombrado, 4% etiquetas de place sobre frames oficiales y 15% objetivos de demostracion en LIBERO-Object y LIBERO-90. Las etiquetas de LIBERO se obtienen de los centroides de mascaras del simulador, desplazando el punto sobre la mascara si es necesario. El entrenamiento uso AdamW (β = 0.9, 0.95), batch size 32, computo en bf16 con pesos maestros fp32, learning rate con warmup de 100 pasos hasta 1e-5 y schedule coseno hasta cero, durante 3.000 pasos; el encoder visual usa 0,2 veces esa tasa de aprendizaje.

## Capacidades

- Localizacion visual de objetos ("pick"): devuelve el punto (x, y) sobre el objeto a agarrar a partir de una instruccion en lenguaje natural.
- Localizacion visual de destinos ("place"): devuelve el punto (x, y) donde debe depositarse el objeto recogido.
- Comprension de escenas de manipulacion del simulador LIBERO (vistas frontales RGB).
- Consultas de relacion y nombrado generadas automaticamente (segun la composicion del dataset de entrenamiento).
- Salida en coordenadas normalizadas 0-1000 convertibles a pixeles mediante `n / 1000 * lado - 0.5`.
- Capacidad de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidad multilingue: solo ingles.
- Capacidades especiales: no disponible (no se mencionan modos de razonamiento, vision adicional ni audio).

## Casos de uso

- Manipulacion robotica pick-and-place en simulacion: el modelo identifica el punto de agarre y el de deposito a partir de una instruccion; una politica como X-VLA o π0.5 consume esos puntos para generar las acciones motoras.
- Evaluacion de grounding visual en entornos LIBERO: permite medir de forma aislada la precision espacial del modelo con los tests CF-Spatial, CF-Object y PRO-spatial.
- Experimentos de generalizacion a disposiciones reordenadas: el 38% de las consultas de entrenamiento en layouts reordenados permiten probar robustez ante reorganizaciones de escena.
- Investigacion sobre descomposicion de tareas: al separar la localizacion de puntos de la generacion de acciones, se pueden comparar politicas robota usando el mismo pointer como componente fijo.
- Generacion de etiquetas de destino a partir de instrucciones de lenguaje natural sobre frames oficiales (4% del dataset), util para construir nuevos datasets de grounding.
- Prototipado de flujos multi-punto: ejecutar por separado las consultas de pick y place para obtener los dos puntos antes de alimentar una politica de planificacion.

## Benchmarks y rendimiento

Resultados LIBERO-CF publicados en la model card (el primer pick fue correcto en el 100,0% de los episodios CF-Spatial y en el 84,2% de CF-Object con este pointer a lo largo de las tres seeds de X-VLA, 450 episodios cada una; promediando sobre las seeds del pointer, 100,0% y 77,6%):

| Test | Ambos seeds 0 | Pooled |
|---|---|---|
| CF-Spatial, X-VLA | 84/150 (56,0%) | 715/1.350 (53,0%) |
| CF-Object, X-VLA | 48/150 (32,0%) | 315/1.350 (23,3%) |
| CF-Spatial, π0.5 | 98/150 (65,3%) | 829/1.350 (61,4%) |
| CF-Object, π0.5 | 65/150 (43,3%) | 485/1.350 (35,9%) |

La columna "Ambos seeds 0" empareja este pointer con la seed 0 de la politica; la columna "Pooled" agrega tres seeds de politica y tres seeds de pointer. Con solo la seed 0 del pointer, promediando las tres seeds de politica, se obtiene 52,9% para X-VLA y 64,4% para π0.5 en CF-Spatial, y 26,0% y 39,1% en CF-Object (450 episodios por politica y test).

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de texto multimodal en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repo (8,9 GB en safetensors) un despliegue en bf16 requirio del orden de 9-10 GB de VRAM efectivos, aunque el dato exacto no esta publicado.
- GPU recomendadas: no disponible; por el tamano, un modelo de ~4,4B admite A100, H100 o RTX 4090 en bf16.
- Cabe en GPU de consumo (RTX 4090, 24 GB) en bf16; en GPUs de 12-16 GB probablemente requiera cuantizacion, aunque no se documentan formatos cuantizados.
- Opciones de despliegue: Transformers con CUDA (seguir las instrucciones de instalacion del repositorio de GitHub de Deixis, `requirements/pointer.txt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El script de referencia usa greedy decoding con limite de 24 tokens nuevos por rol.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Deixis | Base pointer (este) | 4,4B | no disponible | Apache-2.0 | Pointer visual LIBERO (pick/place) |
| Qwen3-VL-4B-Instruct | 4,4B | no disponible | Apache-2.0 | Vision-lenguaje general |
| X-VLA | no disponible | no disponible | no disponible | Politica robota |
| π0.5 | no disponible | no disponible | no disponible | Politica robota |

Este modelo comparte base con Qwen3-VL-4B-Instruct, del que se diferencia por el fine-tune especifico para devolver puntos (x, y) en escenas LIBERO en lugar de texto libre. X-VLA y π0.5 son politicas robota que consumen los puntos producidos por el pointer y no son comparables directamente; no se dispone de datos de contexto, licencia ni parametros detallados de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La negacion puede hacer que el pointer marque el bol excluido; para ese caso debe usarse el "negation pointer".
- Los experimentos se limitan a escenas simuladas de pick-and-place.
- El par de puntos no describe un angulo de agarre ni una secuencia de movimiento.
- Requiere rotar la imagen cruda del simulador LIBERO 180 grados antes de usarla con el modelo.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- El script de referencia usa greedy decoding con limite de 24 tokens por rol; se recomienda inspeccionar el overlay de puntos antes de usarlo con una politica.
- No se documentan sesgos conocidos, requisitos legales adicionales ni caveats de contexto; la licencia Apache-2.0 permite uso comercial.
- Riesgo de alucinacion: no documentado por el autor, aunque el modelo solo devuelve un par entero por consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-pointer-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio GitHub de Deixis: https://github.com/jinzijie-bupt/Deixis
- Citacion (arXiv preprint, 2026): Deixis: Following Counterfactual Robot Instructions through Two Points
