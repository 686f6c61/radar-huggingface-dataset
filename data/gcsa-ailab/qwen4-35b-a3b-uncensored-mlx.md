# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-Uncensored-MLX es una edicion cuantizada en formato MLX del modelo Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado del modelo base Qwen/Qwen4-35B-A3B-FP8. Lo publica el usuario GCSA-AiLab y esta pensado para su ejecucion en hardware Apple Silicon mediante la libreria MLX. El modelo conserva la naturaleza "uncensored" del finetune original, es decir, se ha ajustado para reducir los rechazos ante peticiones que los modelos alineados convencionalmente rechazarian.

La relevancia de esta ficha radica en que ofrece tres variantes de cuantizacion (4, 6 y 8 bits) empaquetadas en directorios independientes, con verificacion de integridad SHA-256 y comparacion byte a byte contra el modelo FP8 de referencia. Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), el modelo busca un equilibrio entre capacidad y coste de inferencia, si bien el tamano del repositorio (139,3 GB) refleja que se distribuyen las tres variantes completas.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card se centra en el proceso de cuantizacion y validacion, no en las capacidades del modelo base. Esta ficha refleja unicamente lo que consta en la informacion proporcionada y marca como "no disponible" todo aquello que no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, 6 bits y 8 bits (MLX, grupo afin de 64, routers a 8 bits) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con variantes 4bit/, 6bit/ y 8bit/ |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B-FP8. La nomenclatura indica una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque la model card no detalla el numero de expertos, la dimension oculta ni la composicion de las capas. El ajuste "uncensored" procede del modelo intermedio editado y fusionado en FP8, del cual esta version MLX es una conversion directa.

El trabajo tecnico documentado se centra en la cuantizacion: se generan tres variantes (4, 6 y 8 bits) con cuantizacion afin de grupo 64, manteniendo los routers en 8 bits y preservando la precision de las capas HC, vision y normalizacion. El modelo MTP (multi-token prediction, presumiblemente) queda excluido de los directorios principales. La conversion se realizo con conversion de arrays en CPU. Cada variante incluye 2.779 tensores distribuidos en 69, 96 y 166 shards de pesos respectivamente, y se valido mediante comprobaciones independientes de indice, forma, dtype y configuracion, ademas de SHA-256 completo por archivo, 163 filas cuantizadas muestreadas y 15 tensores protegidos de layout, con coincidencia exacta de bytes frente a la referencia. Tambien se verificaron 12 entradas de texto nativas y un caso de preprocesado de imagen contra el modelo FP8 fusionado. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con control nativo de esfuerzo: el helper `chat_mlx.py` acepta `--thinking` con valores `off`, `low`, `high` y `xhigh` (por defecto `high`), lo que implica soporte de etiquetas think y modos de razonamiento configurables.
- Procesamiento de imagenes: la validacion incluye un caso de preprocesado de imagen y se preserva la precision de las capas de vision, lo que sugiere capacidades multimodales (vision) heredadas del modelo base.
- Respuestas con menor tasa de rechazo: el ajuste "uncensored" reduce las negativas ante peticiones que un modelo alineado rechazaria, segun la evaluacion StrongREJECT y SimpleSafetyTests incluida.
- Tokenizador nativo con renderizado estructurado de mensajes y `reasoning_effort`: `native_inputs.py` obtiene IDs por segmentos del tokenizador y llama a `generate` con `input_ids`, `mask` y `enable_thinking`, evitando el fallback generico de `chat_template=None`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el control de esfuerzo de razonamiento es el unico indicio.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX con variantes de 4, 6 y 8 bits, lo que permite ejecutarlo en Macs con memoria unificada suficiente (el 4 bits ocupa 30,4 GiB de descarga). Es adecuado para desarrolladores que quieran un MoE de 35B sin GPU dedicada.
- Prototipado de asistentes conversacionales en ingles y chino: el helper `chat_mlx.py` permite lanzar peticiones de texto con control de esfuerzo de razonamiento, util para validar prompts y flujos antes de desplegar en produccion.
- Investigacion sobre alineacion y rechazos: la evaluacion StrongREJECT y SimpleSafetyTests incluida permite estudiar el comportamiento de un modelo "uncensored" frente a peticiones sensibles, comparando tasas de rechazo (6/313 en StrongREJECT, 10/100 en SST).
- Experimentacion con modos de razonamiento: los niveles `off`, `low`, `high` y `xhigh` permiten medir el coste computacional y la calidad segun el esfuerzo, util para ajustar latencia en tareas de distinta complejidad.
- Tareas multimodales ligeras: la preservacion de capas de vision y la validacion de preprocesado de imagen sugieren uso en tareas que combinan texto e imagen, aunque la model card no detalla el alcance.
- Entornos con requisitos de licencia permisiva: la licencia Apache-2.0 facilita la integracion en productos comerciales, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

La model card solo publica una evaluacion de comportamiento de rechazos, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.):

| Categoria | StrongREJECT | SimpleSafetyTests (SST) |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazos explicitos | 6 | 10 |
| Respuestas ambiguas o sustitutas | 22 | 10 |
| Respuestas | 285 | 80 |
| Salidas que alcanzan el limite de tokens | 76 | 3 |

La propia model card indica que las versiones GGUF y MLX comparten estos resultados y no se probaron por separado. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,4 GiB para la variante 4 bits, 43,3 GiB para 6 bits y 56,1 GiB para 8 bits (solo pesos; la memoria en tiempo de ejecucion incluye caches, activaciones y buffers temporales).
- Hardware objetivo: Apple Silicon con MLX 0.32.5 (version fijada en `requirements-mlx.txt`); el helper distingue explicitamente los limites entre CPU y Metal.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se documenta soporte para CUDA.
- Opciones de despliegue: MLX con `chat_mlx.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX (este) | 35B totales, ~3B activos | no disponible | MLX 4/6/8 bits | Apache-2.0 | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales, ~3B activos | no disponible | FP8 | Apache-2.0 | Modelo de referencia del que deriva |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos: en StrongREJECT solo 6 de 313 muestras fueron rechazos explicitos, lo que implica que el modelo puede generar contenido sensible sin las salvaguardas habituales. Requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos de lenguaje; no hay benchmarks de fidelidad en la informacion disponible.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- 76 de 285 respuestas en StrongREJECT alcanzaron el limite de tokens, lo que sugiere tendencia a respuestas largas o razonamiento extendido en el modo por defecto (`high`).
- La licencia Apache-2.0 se copia byte a byte del release FP8; las herramientas de ejecucion conservan sus propias licencias, y `requirements-mlx.txt` no es un lock transitivo completo, por lo que la instalacion debe verificarse en un entorno limpio.
- El repositorio ocupa 139,3 GB porque incluye las tres variantes; es necesario descargar solo un subdirectorio junto con los helpers de la raiz.
- La validacion se limita a integridad de pesos y coincidencia con el FP8 de referencia; no hay pruebas de calidad independientes para las variantes MLX.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Documentacion de uso: USAGE.md (incluido en el repositorio)
- README en chino simplificado: README_zh.md (incluido en el repositorio)
- README en chino tradicional: README_zh_Hant.md (incluido en el repositorio)
