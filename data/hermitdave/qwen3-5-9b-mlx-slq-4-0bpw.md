# hermitdave/Qwen3.5-9B-MLX-slq-4.0bpw

## Resumen

Qwen3.5-9B-MLX-slq-4.0bpw es una cuantizacion del modelo base Qwen/Qwen3.5-9B realizada por el usuario hermitdave mediante su pipeline SLQ (Streaming Layer Quantization) en precision mixta de 4.0 bits por peso. El resultado es un checkpoint de 8.953.803.264 parametros (8,95 mil millones) empaquetado en formato MLX, disenado especificamente para inferencia en Apple Silicon. El repositorio ocupa 22,1 GB e incluye pesos en safetensors con una declaracion de cuantizacion estandar (group_size 128, 4 bits, modo affine) que permite cargarlo de forma nativa en mlx-lm 0.32 o superior sin `trust_remote_code`.

La relevancia de esta publicacion no reside en el modelo base, sino en las decisiones tecnicas de la cuantizacion: el autor documenta explicitamente que la cabeza MTP (Multi-Token Prediction) no se incluye en la release original porque la cuantizacion SLQ altera la distribucion de estados ocultos del backbone y provoca un desajuste severo con las cabezas MTP entrenadas en BF16, con tasas de aceptacion de solo 2-8 % en texto no visto frente al 80 % de los modelos cuantizados con oQ. Ademas, los pesos RMSNorm se almacenan con el desplazamiento +1.0 ya aplicado, lo que evita el fallo de salida basura (PPL ~5396) que sufria la conversion original.

La licencia es Apache 2.0 y el modelo esta pensado para desarrolladores que necesiten ejecutar un LLM de ~9B en Macs con memoria unificada, aceptando la perdida de decodificacion especulativa a cambio de un checkpoint autoconsistente y cargable sin codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), cuantizado con SLQ en MLX |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SLQ 4.0 bpw (precision mixta, group_size 128, modo affine) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con mapa `slq_bits` por capa en config.json |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de aproximadamente 9 mil millones de parametros. Sobre el se aplica el pipeline SLQ de hermitdave, que realiza una cuantizacion en streaming con precision mixta a 4.0 bits por peso y un tamano de grupo de 128. El `config.json` conserva tanto la declaracion estandar de cuantizacion que mlx-lm usa para despachar su ruta `_quantize` como los metadatos originales de SLQ (`quant_method: "slq"` y el mapa `slq_bits` por capa), de modo que el checkpoint es compatible con oMLX (soporte nativo de SLQ) y con mlx-lm 0.32+ sin codigo adicional.

La innovacion tecnica mas destacable de esta release es la correccion de las normas: los pesos RMSNorm se almacenan con el desplazamiento +1.0 ya incorporado, en linea con la semantica de MLX RMSNorm. La conversion SLQ original dejaba las normas en layout HF mientras transpodia `conv1d`, lo que hacia que la comprobacion de sanitize de mlx-lm se saltara el desplazamiento y produjera salida corrupta con perplejidad de ~5396. El autor tambien elimino el `slq_model.py` publicado anteriormente, cuyo `sanitize()` sobrescrito aplicaba un doble desplazamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen3.5-9B.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo original.
- Carga nativa en mlx-lm 0.32+ y en oMLX sin `trust_remote_code`.
- Compatibilidad con el ecosistema MLX para Apple Silicon (memoria unificada).
- No incluye decodificacion especulativa via MTP en la release original: la cabeza MTP se restauro localmente en BF16 (`model-graft.safetensors`) solo para experimentos de post-entrenamiento, con tasas de aceptacion esperadas bajas.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 22,1 GB en 4 bits permite ejecutar un modelo de ~9B en equipos Apple Silicon de gama alta, cargandolo directamente con `mlx_lm.load` sin codigo personalizado.
- Prototipado de aplicaciones de chat y generacion de texto en estaciones de trabajo macOS: al ser un transformer denso cuantizado, encaja en flujos de desarrollo donde no hay GPU NVIDIA disponible.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de SLQ 4.0 bpw frente a otras cuantizaciones (oQ, GGUF) sobre el mismo modelo base.
- Pruebas de post-entrenamiento de cabezas MTP: el archivo `model-graft.safetensors` con los 15 tensores `mtp.*` en BF16 permite experimentar con la recuperacion de decodificacion especulativa sobre un backbone SLQ.
- Despliegue en entornos de investigación con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso y modificacion en proyectos academicos e internos.
- Base para ajuste fino ligero en MLX: al estar en formato safetensors compatible con mlx-lm, puede servir como punto de partida para LoRA u otras adaptaciones de bajo rango en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 22,1 GB; se necesita al menos esa cantidad de memoria unificada para cargar el checkpoint en 4 bits, mas overhead de activaciones y cache KV.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en Macs con 24 GB o mas de memoria unificada, dependiendo de la longitud de contexto.
- Opciones de despliegue: mlx-lm 0.32+ (carga nativa), oMLX (soporte SLQ nativo). No compatible de forma directa con vLLM, llama.cpp, Ollama o TGI, que no consumen pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| hermitdave/Qwen3.5-9B-MLX-slq-4.0bpw | 8,95 B | no disponible | SLQ 4.0 bpw | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | BF16 | Apache 2.0 | safetensors |
| Modelos Qwen3.5 cuantizados con oQ | no disponible | no disponible | oQ (con MTP funcional) | Apache 2.0 | MLX |

La diferencia principal frente al modelo base es el tamano (22,1 GB cuantizado frente a los pesos BF16) y la perdida de la cabeza MTP. Frente a las variantes oQ, el autor indica que estas conservan tasas de aceptacion de MTP del 80 %, mientras que la variante SLQ queda en 2-8 % sin post-entrenamiento.

## Limitaciones y advertencias

- Sin decodificacion especulativa MTP en la release original: la cabeza MTP en BF16 no es compatible con el backbone SLQ y su uso sin post-entrenamiento produce tasas de aceptacion muy bajas (2-8 %).
- El archivo `model-graft.safetensors` es una restauracion local para experimentacion, no una garantia de que la cabeza BF16 funcione bien sobre el backbone cuantizado.
- No se debe reanadir `slq_model.py` ni usar `trust_remote_code`: el `sanitize()` antiguo aplica un doble desplazamiento de normas y corrompe la salida.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.5-9B.
- Idiomas soportados y longitud de contexto: no disponibles.
- Formato exclusivo MLX: no es utilizable en ecosistemas CUDA sin conversion previa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen3.5-9B-MLX-slq-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
