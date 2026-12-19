# exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX es la conversion al formato nativo de MLX del drafter de decodificacion especulativa LiLiCorr de NVIDIA, disenado para acelerar la inferencia del modelo objetivo Nemotron 3.5 Bolt 74B-A9B (variante de 24 GB, 2 bits, entrenada con quantization-aware training) sobre Apple Silicon. El repositorio lo publica el usuario exa-quants y no re-cuantiza nada: los pesos son identicos bit a bit a los del drafter original de NVIDIA en formato ModelOpt NVFP4, solo reetiquetados a la disposicion que espera MLX.

El modelo es un drafter pequeno de 1,11 mil millones de parametros (962 MB) que propone bloques de 8 tokens de una sola pasada; el modelo objetivo los verifica en un unico forward y conserva los que acepta, de modo que la salida es exactamente la misma que ejecutando Bolt solo, pero mas rapida. Su arquitectura combina cinco capas densas GQA con ventana deslizante de 1.024 tokens, attention sinks, convoluciones dinamicas agrupadas y una cabeza LiLiCorr de dos capas que correlaciona los 8 candidatos top por posicion para elegir una trayectoria coherente. Lee los estados ocultos de las capas 1, 18, 35, 51, 68 y 85 del modelo objetivo.

Su relevancia es practica: permite reducir la latencia de un modelo MoE de 74B parametros totales y 9B activos en Macs con memoria unificada, sin degradar la calidad de las respuestas, siempre que se use un motor MLX compatible con drafters LiLiCorr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (5 capas GQA con ventana deslizante de 1.024 tokens, attention sinks y convoluciones dinamicas agrupadas) + cabeza LiLiCorr de 2 capas; drafter de decodificacion especulativa |
| Parametros totales | 1,11B (962 MB en disco) |
| Parametros activos | No aplica (modelo denso); el modelo objetivo es MoE 74B-A9B |
| Longitud de contexto | Ventana deslizante de 1.024 tokens en el drafter; el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1, escala E4M3 por grupo de 16 pesos, escala FP32 por tensor) en 25 lineales; BF16 en atencion, proyecciones de convolucion, cabezas de entrada/salida LiLiCorr y normas |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo original) |
| Formato de pesos | safetensors (MLX), 179 tensores, bytes empaquetados identicos al original |

## Arquitectura y entrenamiento

El drafter es una red densa de cinco capas con atencion GQA de ventana deslizante de 1.024 tokens, attention sinks y convoluciones dinamicas agrupadas. En cada paso consume los estados ocultos de las capas 1, 18, 35, 51, 68 y 85 del modelo objetivo y propone bloques de 8 tokens; una cabeza LiLiCorr de dos capas correlaciona los 8 candidatos con mayor probabilidad en cada posicion para seleccionar una unica trayectoria coherente. El metodo esta descrito en el paper LiLiCorr (arXiv:2608.20530).

NVIDIA entrenó el drafter contra el objetivo de 24 GB (2 bits, quantization-aware training). La conversion a MLX no altera los pesos: los tensores NVFP4 del MLP de las 5 capas de draft y de las 9 proyecciones LiLiCorr (25 lineales) conservan sus bytes empaquetados, cambiando solo el tipo almacenado (`uint32` en lugar de `uint8` para los datos FP4, `scales` en lugar de `weight_scale` para las escalas E4M3, y `weight_scale_2` para la escala FP32). Se verifico que los 179 tensores mantienen su payload exacto y que la desquantizacion NVFP4 de MLX coincide con un decodificador independiente del formato de NVIDIA con diferencia cero. El `config.json` incluye la entrada `quantization` de MLX (`nvfp4`, grupo 16) y se elimina `hf_quant_config.json`.

## Capacidades

- Generacion de texto acelerada por decodificacion especulativa: propone 8 tokens por paso que el modelo objetivo verifica en un solo forward.
- Salida identica a la del modelo objetivo: al ser un drafter verificado, no introduce cambios en las respuestas.
- Aprovechamiento de estados ocultos intermedios del objetivo (capas 1, 18, 35, 51, 68 y 85).
- Emparejamiento con cualquier cuantizacion MLX de Nemotron 3.5 Bolt 74B-A9B (oQ8e, oQ6e, oQ4e, oQ2e) y con el release BF16, aunque la tasa de aceptacion puede variar en este ultimo caso.
- No es un modelo autonomo: no genera texto por si solo, requiere un motor MLX que soporte drafters LiLiCorr y el modelo objetivo emparejado.
- Capacidades multilingues, tool calling, agentes, vision o audio: no disponibles (dependen del modelo objetivo, no del drafter).

## Casos de uso

- Inferencia local en Apple Silicon: acelerar Nemotron 3.5 Bolt 74B-A9B en Macs con memoria unificada usando un motor MLX compatible con LiLiCorr, manteniendo la misma calidad de respuesta con menor latencia por token.
- Servidores de desarrollo y prototipado en macOS: reducir el tiempo de espera en tareas interactivas de generacion de texto (chat, resumen, redaccion) sin necesidad de GPU dedicada.
- Evaluacion comparativa de drafters: medir la tasa de aceptacion de bloques de 8 tokens frente al objetivo en distintos dominios (codigo, prosa, matematicas) para decidir si conviene activar la decodificacion especulativa.
- Despliegue en portatiles con memoria limitada: el drafter ocupa menos de 1 GB y se suma al modelo objetivo de 24 GB, por lo que el coste adicional de memoria es minimo.
- Pipelines de generacion por lotes en local: mejorar el throughput en tareas de procesamiento de documentos o generacion de codigo cuando el cuello de botella es la decodificacion autoregresiva.
- Integracion en aplicaciones MLX personalizadas: usar el drafter como componente de un motor de inferencia propio que ya carga el objetivo y desea anadir decodificacion especulativa sin reentrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la velocidad no fue medida para este release.

## Requisitos de hardware

- VRAM/memoria: el drafter ocupa 962 MB (1,11B parametros en NVFP4/BF16 mixto). El modelo objetivo de 24 GB (2 bits) debe cargarse aparte; los embeddings y la cabeza de salida del objetivo se reutilizan en tiempo de ejecucion.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar el objetivo de 24 GB mas el drafter (por ejemplo, Mac con 32 GB o mas de memoria unificada). No aplica a GPU NVIDIA/AMD en esta version MLX.
- Cabe en GPU consumer: si, en Macs con memoria unificada adecuada; no esta pensado para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: motores MLX que soporten drafters LiLiCorr (por ejemplo, mlx-vlm, que construye el layout NVFP4 en memoria al cargar checkpoints ModelOpt). No aplica a vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles; la model card no reporta mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX (este) | 1,11B (drafter) | Ventana deslizante 1.024 | Drafter especulativo para Bolt 74B-A9B | OpenMDW-1.1 | MLX safetensors (NVFP4/BF16) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr | No disponible | No disponible | Drafter original en ModelOpt NVFP4 | OpenMDW-1.1 | ModelOpt (NVFP4) |
| exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e (objetivo) | 74B totales, 9B activos (MoE) | No disponible | Modelo objetivo cuantizado en MLX | OpenMDW-1.1 | MLX safetensors |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (objetivo) | 74B totales, 9B activos (MoE) | No disponible | Modelo objetivo en BF16 | OpenMDW-1.1 | safetensors |

La comparativa se limita a las variantes del mismo ecosistema Nemotron 3.5 Bolt; no se dispone de datos de rendimiento de drafters alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Nemotron 3.5 Bolt 74B-A9B y un motor MLX con soporte de LiLiCorr no puede generar texto.
- La tasa de aceptacion puede diferir si se empareja con cuantizaciones derivadas del release BF16 en lugar del objetivo de 24 GB contra el que fue entrenado.
- La velocidad no ha sido medida en este release; no hay cifras oficiales de aceleracion.
- La ventana de atencion del drafter es de solo 1.024 tokens, por lo que su utilidad depende de la ventana del objetivo.
- Licencia OpenMDW-1.1 heredada del modelo original: revisar sus terminos antes de uso comercial.
- Riesgo de alucinacion y sesgos: dependen del modelo objetivo; el drafter no los introduce ni los mitiga.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Requiere Apple Silicon y un stack MLX; no es portable a vLLM, llama.cpp ni GPUs NVIDIA en este formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-MLX
- Modelo base (drafter original de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr
- Release BF16 del objetivo: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizaciones MLX del objetivo: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ8e , https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ6e , https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ4e , https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-oQ2e
- Paper LiLiCorr: https://arxiv.org/abs/2608.20530
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
