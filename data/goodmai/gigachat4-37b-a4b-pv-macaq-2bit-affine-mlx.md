# goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX es una cuantizacion experimental en formato MLX del modelo GigaChat4-37B-A4B (propiedad de Sber/ai-sage), publicada por el usuario goodmai en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 37.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun se desprende del sufijo "37B-A4B" del identificador. El modelo original esta orientado al razonamiento y la generacion de texto en ruso e ingles, aunque la model card disponible no detalla sus capacidades.

El aporte especifico de esta publicacion es la tecnica de cuantizacion PV-MACaQ (2-bit routed, 3,90 bits por peso), que aplica una rotacion de Walsh-Hadamard por bloques de 64, normalizacion con `pre_scale = std^0.5`, barrido de recorte por error cuadratico medio (MSE), pulido V-step de +-1 y reajuste de `pre_scale` por minimos cuadrados. El autor reporta un SQNR medio de 18,11 dB frente a 16,47 dB de una cuantizacion afine RTN ingenua, con capas densas, GDN y expertos compartidos en 4 bits, y embeddings y LM head en 6 bits afine.

Su relevancia radica en que propone un esquema de cuantizacion agresiva (2 bits en expertos enrutados) disenado para ejecutar un modelo MoE de 37B en hardware Apple Silicon con recursos limitados, mediante streaming de expertos desde SSD. La licencia heredada del modelo base es Noncommercial License 1.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), formato MLX |
| Parametros totales | 37B (segun identificador del modelo base) |
| Parametros activos | A4B (aproximadamente 4B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit routed PV-MACaQ (3,90 bpw), 4-bit PV-MACaQ en densas/GDN/shared expert, 6-bit afine en embed/LM head |
| Idiomas soportados | no disponible |
| Licencia | Noncommercial License 1.0 (heredada de ai-sage/GigaChat4-37B-A4B-bf16) |
| Formato de pesos | safetensors (MLX), tamano del repo 13,9 GB |

## Arquitectura y entrenamiento

El modelo base GigaChat4-37B-A4B es una arquitectura Mixture-of-Experts con 37.000 millones de parametros totales y unos 4.000 millones activos por token. La model card menciona componentes especificos: capas densas, capas GDN (probablemente Gated DeltaNet o similar), expertos compartidos (shared expert) y expertos enrutados (routed experts), lo que confirma un diseno MoE con expertos compartidos al estilo DeepSeek. Tambien se menciona MTP (Multi-Token Prediction) como componente del modelo base, aunque no se detalla si esta activo en esta cuantizacion.

El proceso de cuantizacion PV-MACaQ, aplicado por el autor goodmai, utiliza una rotacion de Walsh-Hadamard por bloques de 64 elementos, normalizacion con `pre_scale = std^0.5` de media 1, un barrido de recorte por MSE, un pulido V-step de +-1 y un reajuste final de `pre_scale` por minimos cuadrados. Los expertos enrutados se cuantizan a 2 bits (3,90 bits por peso en promedio), mientras que las capas densas, GDN y expertos compartidos se mantienen en 4 bits, y los embeddings y el LM head en 6 bits afine. El autor reporta un SQNR medio de 18,11 dB, frente a 16,47 dB de una cuantizacion afine RTN ingenua. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (inferido del tipo de modelo, no confirmado en la model card).
- Capacidad de codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo base GigaChat es conocido por soporte de ruso e ingles, pero no se confirma en la model card).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Capacidad de ejecucion con streaming de expertos desde SSD y MTP (Multi-Token Prediction) en configuraciones residentes de 64 GB o superiores.

## Casos de uso

- Inferencia local en Apple Silicon con 24 GB de memoria unificada: el modelo puede ejecutarse mediante streaming de expertos desde SSD y PLE en disco, con un working set objetivo de 14,0 GiB, lo que permite usar un MoE de 37B en un Mac con recursos limitados.
- Despliegue en estaciones de trabajo con 36-48 GB: con streaming de expertos y working set de 27-36 GiB, adecuado para prototipado de aplicaciones de generacion de texto y razonamiento en local.
- Ejecucion residente en equipos de 64 GB: con Q2 residente y MTP, working set de 44,8 GiB, util para cargas de inferencia continuas sin dependencia de SSD.
- Investigacion en tecnicas de cuantizacion extrema: el modelo sirve como referencia reproducible para evaluar PV-MACaQ frente a cuantizacion afine RTN en modelos MoE, con metricas SQNR reportadas.
- Experimentacion con MTP y decodificacion especulativa: las configuraciones de 64, 96 y 128 GB habilitan MTP, util para estudiar aceleracion de decodificacion en modelos MoE.
- Evaluacion comparativa de calidad bajo cuantizacion: al ofrecer variantes de 2, 3 y 4 bits (IQ3/PV-3bit y 4-bit residente), permite medir la degradacion de calidad segun el nivel de cuantizacion en tareas de generacion de texto.
- Uso academico y no comercial: dado que la licencia es Noncommercial License 1.0, es adecuado para investigacion, docencia y proyectos personales sin fines comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el SQNR medio de la cuantizacion: 18,11 dB para PV-MACaQ frente a 16,47 dB para cuantizacion afine RTN ingenua.

## Requisitos de hardware

- VRAM/memoria unificada estimada segun la tabla del autor:
  - 24 GB: streaming de expertos desde SSD + PLE en disco, 2-bit, working set de 14,0 GiB.
  - 36-48 GB: streaming de expertos desde SSD + PLE en disco, 2-bit, working set de 27-36 GiB.
  - 64 GB: Q2 residente + MTP, 2-bit, working set de 44,8 GiB.
  - 96 GB: IQ3/PV-3bit residente + MTP, 3-bit, working set de 67,2 GiB.
  - 128 GB: 4-bit residente + MTP, working set de 89,6 GiB.
- GPU recomendadas: no disponible. El formato es MLX, orientado a Apple Silicon (M-series con memoria unificada); no se especifican GPU NVIDIA.
- Cabe en consumer GPU: no disponible para GPU NVIDIA; en Apple Silicon requiere al menos 24 GB de memoria unificada con streaming desde SSD.
- Opciones de despliegue: MLX (libreria `mlx`), con soporte de streaming de expertos desde SSD y PLE en disco. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX | 37B totales / 4B activos | no disponible | Noncommercial License 1.0 | MLX safetensors | Hugging Face (goodmai) |
| ai-sage/GigaChat4-37B-A4B-bf16 | 37B totales / 4B activos | no disponible | Noncommercial License 1.0 | bf16 safetensors | Hugging Face (ai-sage) |
| Alternativas MoE de tamano similar (p. ej. Qwen3-30B-A3B, DeepSeek-V2-Lite) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con el modelo base sin cuantizar `ai-sage/GigaChat4-37B-A4B-bf16`, del que esta publicacion deriva. No se dispone de datos de rendimiento comparativo con otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Noncommercial License 1.0: prohibido el uso comercial sin autorizacion expresa del titular de los derechos (ai-sage/Sber).
- Cuantizacion a 2 bits en expertos enrutados: aunque el SQNR reportado es superior a la cuantizacion afine RTN, la cuantizacion extrema a 2 bits implica perdida de calidad frente al modelo bf16 original; no se han publicado evaluaciones de calidad downstream.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de lenguaje en general presentan este riesgo y la cuantizacion agresiva puede agravarlo.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica longitud de contexto ni idiomas soportados.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable directamente a GPU NVIDIA u otros aceleradores sin conversion.
- Requiere streaming desde SSD en configuraciones de 24-48 GB, lo que introduce latencia dependiente del almacenamiento y puede degradar el throughput.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de pruebas independientes.
- El recuento de parametros no esta verificado por Hugging Face; el tamano del repo (13,9 GB) no debe usarse para inferir VRAM directamente.
- No se especifica si MTP esta activo en todas las configuraciones ni su impacto real en latencia.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Repositorio MLX: no disponible en la informacion proporcionada.
- Paper o blog de PV-MACaQ: no disponible en la informacion proporcionada.
- Demos: no disponible en la informacion proporcionada.
