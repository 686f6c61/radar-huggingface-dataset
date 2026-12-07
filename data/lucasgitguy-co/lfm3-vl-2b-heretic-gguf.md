# Lucasgitguy-co/lfm3-vl-2b-heretic-gguf

## Resumen

LFM3-VL 2B Heretic es un modelo de vision-lenguaje (VLM) de pequeno tamano, con 1.478.622.400 parametros, publicado por el usuario Lucasgitguy-co como una variante "heretic" del modelo upstream LiquidAI/LFM3-VL-2B. Esta ficha concreta es la conversion a formato GGUF Q4_K_M, distribuida junto con un proyector visual en F16, lo que permite ejecutar el modelo en llama.cpp con entrada de imagen. El repo ocupa 6,5 GB e incluye tambien variantes de cuantizacion dinamica Q3_K_M, Q4_K_M y Q5_K_M.

El modelo resuelve el problema de disponer de un VLM de ~1,5 mil millones de parametros ejecutable en hardware modesto, con soporte de image-text-to-text y una ventana de contexto practica de 2048 tokens segun los ejemplos de uso. La relevancia actual radica en que permite desplegar comprension de imagenes en CPU o GPU de consumo, algo poco habitual en modelos de vision-lenguaje, y en que incorpora un proyector visual separado que mantiene la fidelidad del encoder.

La ficha cubre la conversion GGUF y sus artefactos asociados; no se ha realizado entrenamiento ni evaluacion de benchmarks adicional durante la conversion, por lo que los datos de rendimiento del modelo original no se trasladan automaticamente a esta version. La licencia es LFM Open License v1.0, con limitaciones de uso comercial que se aplican a los derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con proyector visual); detalles internos no disponibles |
| Parametros totales | 1.478.622.400 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 2048 tokens en los ejemplos de uso; maximo oficial no disponible |
| Tipos de cuantizacion | Q4_K_M (principal), dinamicas Q3_K_M, Q4_K_M y Q5_K_M; proyector visual en F16 |
| Idiomas soportados | en |
| Licencia | LFM Open License v1.0 (limitacion de uso comercial en derivados) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un VLM de ~1,48 mil millones de parametros que combina un modelo de lenguaje con un encoder/proyector visual, distribuido en dos artefactos GGUF: el modelo de lenguaje cuantizado a Q4_K_M y el proyector visual en F16 (`mmproj-lfm3-vl-2b-heretic-f16.gguf`). Ambos archivos son necesarios para la entrada de imagen. La conversion se realizo el 2026-10-30 desde la revision `e81e03b28d228cb8c2676eb339c3404fb73b45b5` usando llama.cpp: el modelo de lenguaje se convirtio a F16 y luego se cuantizo a Q4_K_M, mientras que el proyector se convirtio por separado a F16. Los metadatos del tokenizer local se adaptaron a la API de fast-tokenizer de Transformers para la conversion, conservando el vocabulario original.

No se realizo entrenamiento adicional ni evaluacion de benchmarks durante la conversion. La variante "heretic" del modelo base sugiere una modificacion de alineamiento respecto al modelo upstream LiquidAI/LFM3-VL-2B, pero los detalles de ese proceso no estan documentados en la informacion disponible. Las cuantizaciones dinamicas usan una importance matrix (`imatrix.gguf`) generada con el propio conjunto de calibracion del modelo, asignando mas bits a embeddings, salida, atencion V, FFN down y bloques de borde; la calibracion y la divergencia KL se calcularon solo con texto, por lo que la calidad imagen-texto no fue medida.

## Capacidades

- Generacion de texto e inferencia image-text-to-text: acepta imagenes y prompts textuales para describir, responder preguntas o razonar sobre el contenido visual.
- Procesamiento de imagenes mediante proyector visual F16 separado, con soporte en llama.cpp a traves de `llama-mtmd-cli`.
- Generacion de texto breve y respuestas descriptivas; el ejemplo validado responde correctamente a preguntas simples sobre color de imagen.
- Soporte multilingue limitado al ingles (`en`).
- Modo de razonamiento extendido, tool calling o function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de audio o video: no disponible en la informacion.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones breves de imagenes en un portatil sin GPU, usando llama.cpp con el par de archivos GGUF y la invocacion CPU documentada.
- Etiquetado y moderacion de contenido visual: para clasificar o describir imagenes en lotes pequenos, con contexto de 2048 tokens suficiente para prompt e imagen.
- Asistencia a personas con discapacidad visual: integrado en aplicaciones de escritorio que describan el entorno capturado por camara, con latencia aceptable en CPU.
- Prototipado de pipelines multimodales: validacion rapida de arquitecturas image-text-to-text antes de escalar a modelos mayores, gracias a su tamano reducido y formato GGUF.
- Extraccion de informacion de capturas y documentos escaneados: responder preguntas concretas sobre el contenido de una imagen con prompts cortos y temperatura baja (0.1 en el ejemplo).
- Despliegue en entornos con recursos limitados: ejecucion en CPU pura con `--device none`, util para servidores sin GPU o dispositivos embebidos.
- Investigacion sobre alineamiento y variantes "heretic": comparar el comportamiento del modelo base frente a esta variante en tareas visuales controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se realizo evaluacion de benchmarks durante la conversion. El unico dato de validacion es una prueba de humo en CPU con una imagen roja solida y el prompt "What color is the image? Answer briefly.", que produjo "The image is red."; esta prueba verifica la carga y la inferencia basica de imagen, no la precision general ni el rendimiento. La inferencia en GPU no fue validada.

Como dato de calidad de cuantizacion, la model card incluye la divergencia KL respecto a BF16 en texto retenido no visto por la imatrix:

| Archivo | MiB | KLD | KLD de cuantizacion plana equivalente |
|---|---:|---:|---:|
| `lfm3-vl-2b-heretic-dyn-Q3_K_M.gguf` | 890,7 | 0,192561 | 0,255763 |
| `lfm3-vl-2b-heretic-dyn-Q4_K_M.gguf` | 1136,1 | 0,065244 | 0,092828 |
| `lfm3-vl-2b-heretic-dyn-Q5_K_M.gguf` | 1351,2 | 0,016986 | 0,027044 |

## Requisitos de hardware

- VRAM estimada: el modelo de lenguaje Q4_K_M ocupa aproximadamente 1,1 GB y el proyector F16 anade un peso adicional; el bundle completo pesa 1,479 GB, por lo que la inferencia cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el modelo esta pensado para ejecucion en CPU y no se han publicado requisitos de GPU especificos.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU pura.
- Opciones de despliegue: llama.cpp con soporte LFM3-VL (`llama-mtmd-cli`), Ollama y LM Studio (que seleccionan los archivos separados), y el bundle de un solo archivo desempaquetado con `gguf_bundle.py`.
- Latencia y throughput: no disponibles; no se publicaron mediciones. La unica validacion fue una prueba de humo en CPU sin metricas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL 2B Heretic (esta ficha) | 1.478.622.400 | 2048 en ejemplos | LFM Open License v1.0 | GGUF | Variante heretic del modelo LiquidAI; conversion Q4_K_M |
| LiquidAI/LFM3-VL-2B (upstream) | ~2B (segun nombre) | no disponible | LFM Open License v1.0 | safetensors | Modelo original sin modificacion de alineamiento |
| lfm3-vl-2b-heretic-mlx-4bit | no disponible | no disponible | LFM Open License v1.0 | MLX 4-bit | Misma variante heretic para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 impone limitaciones de uso comercial que se aplican a los derivados; este modelo no es Apache-2.0 y requiere revision legal antes de uso en produccion.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- La ventana de contexto documentada en los ejemplos es de 2048 tokens; contextos mayores no estan validados.
- La inferencia en GPU no fue validada; solo existe una prueba de humo en CPU con una imagen simple.
- No se realizo entrenamiento ni evaluacion de benchmarks durante la conversion, por lo que la calidad del modelo original no esta cuantificada en esta version.
- Las cuantizaciones dinamicas se calibraron solo con texto; la calidad imagen-texto de estas variantes no fue medida.
- La variante "heretic" implica una modificacion de alineamiento no documentada en detalle, con riesgo de comportamientos no deseados o sesgos desconocidos.
- Riesgo de alusiones y errores en descripciones visuales complejas, comun en modelos de este tamano; no hay evaluaciones que lo cuantifiquen.
- El bundle de un solo archivo no puede ejecutarse directamente en llama.cpp; requiere desempaquetado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-gguf
- Modelo base: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic-mlx-4bit
- Modelo upstream: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Coleccion LFM vision-language: https://huggingface.co/collections/Lucasgitguy-co/lfm-vision-language-6aef2dcb0a92787c93414433
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Conjunto de calibracion: https://huggingface.co/Lucasgitguy-co/lfm3-vl-2b-heretic/tree/main/calibration
