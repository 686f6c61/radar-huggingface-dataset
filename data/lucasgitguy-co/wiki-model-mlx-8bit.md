# Lucasgitguy-co/wiki-model-MLX-8bit

## Resumen

wiki-model-MLX-8bit es una cuantizacion en 8 bits del modelo base wiki-model (Lucasgitguy-co/wiki-model), un transformer tipo llama de 134.515.008 parametros (aproximadamente 135M) convertido al formato MLX para su ejecucion eficiente en hardware Apple Silicon. La conversion se ha realizado con `mlx_lm.convert` y las herramientas del repositorio lvw-calibrate, y el resultado se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar un modelo pequeno de generacion de texto en equipos con GPU integrada de Apple (chips M1/M2/M3/M4) con un consumo de memoria minimo: el smoke test reportado por el autor muestra un pico de 0,152 GB durante la generacion. Es relevante para desarrolladores que quieren prototipar pipelines de inferencia local en macOS sin depender de CUDA ni de servicios en la nube.

La ficha tecnica disponible es limitada: el autor no documenta la composicion del dataset de entrenamiento, los idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El unico dato cuantitativo publicado es la divergencia KL frente al modelo BF16 original, que situa a esta variante en 0,0041 de KLD medio con un 96,6% de coincidencia en el token mas probable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (segun tag `llama` del repo) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el config usa rope_theta 100.000 tras la correccion del 2026-12-08) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante MLX 4bit y GGUF Q4_K_M en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo llama con 134,5 millones de parametros, un tamano propio de modelos pequenos orientados a generacion de texto y tareas acotadas. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento. Tampoco se documenta si hubo RLHF, DPO o ajuste por instrucciones; el repositorio remite a la carpeta `training/` del modelo base para explicar el entrenamiento y el proceso de fine-tuning, pero esa informacion no se incluye en la ficha consultada.

La innovacion tecnica destacable de esta variante es el proceso de cuantizacion: se ha usado `mlx_lm.convert` con las herramientas de lvw-calibrate, y el autor documenta un fallo corregido el 2026-12-08 en el que los configs MLX carecian de `rope_theta` a nivel superior, por lo que mlx-lm aplicaba 10.000 en lugar de 100.000 y todas las respuestas MLX divergian (KLD de 0,109 incluso en 8 bits). Los numeros publicados corresponden a los ficheros ya corregidos. El modelo incorpora ademas un conjunto de calibracion (`calibration/`) con texto retenido para medir la divergencia y generar los cuants GGUF dinamicos.

## Capacidades

- Generacion de texto autoregresiva en ingles (el unico ejemplo publicado responde "Paris." a "The capital of France is").
- Inferencia local en Apple Silicon mediante MLX, con soporte de GPU integrada.
- Cuantizacion de 8 bits con perdida de calidad muy baja respecto al BF16 original (KLD medio 0,0041, percentil 99 de 0,021, 96,6% de coincidencia en el token mas probable).
- Ejecucion en CPU mediante la variante OpenVINO int8 del mismo modelo base (no incluida en este repo).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la model card solo muestra ejemplos en ingles.

## Casos de uso

- Prototipado local en macOS: cargar el modelo con `mlx_lm.generate` en un Mac con chip M4 y 16 GB para validar prompts y flujos de generacion antes de escalar a un modelo mayor, gracias a su pico de memoria de 0,152 GB.
- Pruebas de regresion de pipelines de cuantizacion: usar la tabla de KLD publicada como referencia para verificar que una nueva conversion MLX no degrada la calidad respecto al BF16.
- Generacion de texto de baja latencia en dispositivos: con 302,6 tok/s en un M4, el modelo sirve para autocompletado o respuestas cortas en aplicaciones de escritorio sin backend remoto.
- Educacion e investigacion: modelo de 135M parametros util para experimentar con tecnicas de cuantizacion (MLX frente a GGUF frente a OpenVINO) y medir el impacto en la distribucion de salida.
- Baseline en evaluaciones de calibracion: el conjunto `calibration/heldout.txt` y el script `lm_kld.py` permiten reproducir la comparativa entre variantes de cuantizacion sobre el mismo texto.
- Fine-tuning ligero: el repositorio base documenta en `training/` como ajustar el modelo, lo que permite adaptarlo a dominios concretos con recursos modestos y luego recuantizarlo a 8 bits con MLX.

## Benchmarks y rendimiento

Los unicos datos publicados son la divergencia KL frente al modelo BF16 (commit `e3419ae`, ejecutado en PyTorch) sobre 32 fragmentos de 512 tokens del texto retenido en `calibration/heldout.txt`, puntuando la segunda mitad de cada fragmento (8.160 tokens). La velocidad se mide con 128 tokens nuevos en modo greedy sobre un Apple M4 con 16 GB.

| Variante | KLD medio | Percentil 99 | Mismo token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit (este repo) | 0,0041 | 0,021 | 96,6% | 302,6 |
| MLX 4bit | 0,4040 | 1,754 | 67,7% | 329,8 |
| OpenVINO int8 (CPU) | 0,0060 | 0,033 | 95,3% | 118,1 |

Como referencia, la tabla GGUF del mismo modelo base medida con llama.cpp sobre el mismo texto reporta Q4_K_M 0,0509 en modo plano y 0,0154 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el smoke test reporta un pico de 0,152 GB durante la generacion; el repo completo ocupa 0,1 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con MLX; el autor mide sobre un M4 con 16 GB de memoria unificada.
- Cabe en cualquier Mac moderno con memoria unificada de 8 GB o superior; no requiere GPU dedicada.
- Opciones de despliegue: `mlx_lm.generate` y la libreria `mlx-lm`; para CPU no Apple existe la variante OpenVINO int8 del mismo modelo base; para llama.cpp existen los GGUF del repo hermano wiki-model-GGUF.
- Latencia y throughput: 302,6 tok/s en generacion y 34,381 tok/s de procesamiento de prompt sobre M4 con MLX 8bit; 118,1 tok/s con OpenVINO int8 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiki-model-MLX-8bit | 134,5M | no disponible | 0,0041 | Apache 2.0 | MLX, safetensors |
| wiki-model-MLX-4bit | 134,5M | no disponible | 0,4040 | Apache 2.0 | MLX, safetensors |
| wiki-model-GGUF (Q4_K_M) | 134,5M | no disponible | 0,0509 (plano) / 0,0154 (dinamico) | Apache 2.0 | GGUF, llama.cpp |
| wiki-model base (BF16) | 134,5M | no disponible | referencia | Apache 2.0 | PyTorch/safetensors |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria de 135M parametros.

## Limitaciones y advertencias

- Modelo muy pequeno (135M parametros): la propia model card advierte que el cuantizado a 4 bits pierde mucha calidad en este tamano, y el 8 bits, aunque bueno, no es identico al BF16.
- Riesgo de alucinacion elevado por el reducido numero de parametros y la ausencia de datos publicados sobre el dataset de entrenamiento.
- Idiomas soportados no documentados; los ejemplos publicados son solo en ingles, por lo que el rendimiento en castellano es desconocido.
- Longitud de contexto no declarada; el config usa rope_theta 100.000, pero no se especifica la ventana efectiva.
- Requiere hardware Apple Silicon para la ruta MLX; en otras plataformas hay que recurrir a las variantes OpenVINO o GGUF del modelo base.
- El fallo de `rope_theta` corregido el 2026-12-08 implica que versiones anteriores de los ficheros MLX producian respuestas degradadas; conviene verificar la fecha de descarga.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre sesgos del modelo base.
- Solo 51 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
