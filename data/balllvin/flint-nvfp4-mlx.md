# balllvin/Flint-NVFP4-MLX

## Resumen

Flint-NVFP4-MLX es una conversión al framework MLX de Apple del modelo Flint, distribuida por el usuario balllvin a partir del checkpoint cuantizado RecursiveSI/flint-nvfp4-gguf. Se trata de un modelo de generación de texto con arquitectura Mixture of Experts (MoE), 39.785.287.456 parámetros totales y pesos en formato NVFP4 (4 bits por parámetro con escalado de precisión de bloque), empaquetados en safetensors para su uso con la librería MLX. Su propósito es permitir la inferencia local del modelo Flint en hardware Apple Silicon (familias M1/M2/M3/M4) aprovechando las primitivas de cómputo de bajo nivel de MLX y el formato de cuantización NVFP4.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones MLX disponibles de un modelo MoE de casi 40.000 millones de parámetros en 4 bits, lo que reduce el peso del repositorio a 22,9 GB y lo hace potencialmente ejecutable en equipos con memoria unificada de 32 GB o superior; por otro, advierte de que el acceso está restringido (gated) y de que la información pública sobre el modelo original, sus datos de entrenamiento y sus benchmarks es muy escasa.

No se dispone de información verificable sobre la longitud de contexto, los idiomas soportados ni el proceso de entrenamiento del modelo base. Todo dato no confirmado en la información proporcionada se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalle de capas no disponible) |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato ModelOpt), safetensors MLX |
| Idiomas soportados | no disponible (la model card solo declara "en" en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), derivado de GGUF cuantizado NVFP4 |
| Tamano del repositorio | 22,9 GB |
| Libreria de inferencia | MLX |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | RecursiveSI/flint-nvfp4-gguf |
| Fecha de publicacion | 2026-11-15 (creacion), 2026-11-27 (ultima actualizacion) |

## Arquitectura y entrenamiento

La informacion disponible confirma que Flint es un modelo de arquitectura Mixture of Experts con aproximadamente 39.800 millones de parametros totales. El checkpoint distribuido por balllvin es una conversion a MLX del modelo RecursiveSI/flint-nvfp4-gguf, que a su vez aplica cuantizacion NVFP4 (formato de 4 bits con escalas de bloque introducido por NVIDIA ModelOpt) sobre los pesos originales. No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la dimension del modelo, el numero de capas ni la ventana de atencion.

Tampoco hay datos publicos en la informacion proporcionada sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo/multilingue), sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o similares, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento). Cualquier afirmacion al respecto en esta ficha seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto conversacional y de un solo turno (pipeline declarado: text-generation).
- Razonamiento de proposito general, en la medida en que lo permita el modelo base (no verificado con benchmarks).
- Generacion de codigo y matematicas: capacidad esperable en un modelo MoE de este tamano, pero sin datos publicados que la confirmen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los tags solo declaran "en".
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Inferencia local en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: desarrolladores con un Mac Studio o MacBook Pro de memoria unificada alta pueden cargar el modelo con MLX y probar prompts conversacionales sin depender de la nube, gracias a los 22,9 GB de pesos en NVFP4.
- Evaluacion de cuantizacion NVFP4 en MLX: util para investigadores que quieran medir la degradacion de calidad de un MoE de ~40B al pasar a 4 bits frente al checkpoint original en BF16/FP16.
- Generacion de texto offline en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en flujos con informacion sensible.
- Experimentacion docente: sirve como ejemplo practico de como se convierte un GGUF cuantizado a MLX y como se estructura un repositorio MoE en safetensors.
- Benchmarking de hardware Apple: permite medir throughput y latencia de un MoE de ~40B en M-series y comparar con alternativas como Llama.cpp o vLLM en GPU.
- Base para fine-tuning ligero (LoRA/QLoRA) sobre MLX: aunque no hay receta publicada, la licencia Apache 2.0 permite adaptaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en NVFP4 ocupan unos 22,9 GB; se recomienda al menos 32 GB de memoria unificada para dejar margen al KV cache y a las activaciones, y 48-64 GB para contextos largos o mayor batch.
- GPU recomendadas: Apple Silicon M2/M3/M4 Max y Ultra (memoria unificada de 32 GB o superior). No aplica a GPU NVIDIA/AMD en su forma MLX.
- ¿Cabe en GPU consumer?: si, en Mac con memoria unificada >= 32 GB. En GPU consumer tradicionales (RTX 4090, 24 GB) no cabria sin cuantizacion adicional o descarga a CPU.
- Opciones de despliegue: MLX (mlx-lm), y de forma indirecta el checkpoint GGUF base mediante llama.cpp/Ollama; vLLM y TGI no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-NVFP4-MLX (este) | 39,8B (MoE) | no disponible | Apache 2.0 | safetensors MLX | Conversion MLX de un GGUF NVFP4, gated |
| RecursiveSI/flint-nvfp4-gguf | 39,8B (MoE) | no disponible | no disponible | GGUF NVFP4 | Modelo base del que deriva esta conversion |
| Alternativas MoE ~40B (p. ej. Mixtral 8x7B, Qwen MoE) | ~40-47B | 32K-128K | Apache 2.0 / otras | safetensors, GGUF | Referencia de categoria; no se dispone de comparacion directa de rendimiento con Flint |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; hay que aceptar condiciones en Hugging Face antes de descargarlo.
- Informacion muy escasa: no hay model card detallada, ni contexto, ni idiomas, ni benchmarks publicados; evaluar antes de usar en produccion.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no se puede acotar su magnitud.
- Sesgos: no documentados; se desconoce la composicion del corpus de entrenamiento.
- Cuantizacion NVFP4: la perdida de precision respecto al modelo original no esta medida; puede afectar a tareas sensibles (matematicas, codigo).
- Idiomas: solo se declara "en" en los tags; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 en este repositorio, pero conviene verificar la licencia del modelo base RecursiveSI/flint-nvfp4-gguf antes de un uso comercial.
- Dependencia de MLX: no es portable a ecosistemas CUDA/ROCm sin reconvertir los pesos.
- Fecha de creacion futura (2026): tratar los metadatos con cautela y verificar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-NVFP4-MLX
- Modelo base: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- NVIDIA ModelOpt (formato NVFP4): https://github.com/NVIDIA/TensorRT-Model-Optimizer
