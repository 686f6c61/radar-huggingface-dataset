# Bob99Bob/T-Decision-1-4B-lamq-30

## Resumen

T-Decision-1-4B-lamq-30 es una cuantización mixta de 3,00 bits por peso (bpw) del modelo t-tech/T-Decision-1-4B, publicada por el usuario Bob99Bob el 25 de diciembre de 2026. Emplea el formato LookAtMyQuant (`lamq-1`), basado en trellis rotados de precisión mixta y cuantización Lloyd-Max (`rtr2`, `rtr3`, `rtr4` y `lm5`), y está diseñada para cargarse directamente tanto en Linux con NVIDIA CUDA (`vej.runtime.cuda.lamq`) como en Apple Silicon con MLX (`vej.runtime.mlx_lamq`) sin conversión intermedia.

El modelo de base es un transformer multimodal de tipo Qwen3.5 (etiqueta `qwen3_5`) orientado a tareas de decisión, con capas de tipo Gated DeltaNet. El paquete ocupa 2,4 GB en el repositorio y mantiene varias partes en precisiones altas (BF16/FP32) para preservar la calidad: proyecciones `in_proj_a` e `in_proj_b`, normas, `conv1d`, el tower de visión y la torre de lectura. Es relevante porque demuestra paridad total de inferencia entre CUDA y MLX en un checkpoint cuantizado de bajo bit-width, algo poco común en modelos multimodales.

La validación publicada por el autor reporta un 83,23 % de acierto (1.702 de 2.045 ítems) en un conjunto de test multimodal con visión a 4 bits. No hay todavía descargas ni likes registrados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas Gated DeltaNet y tower de visión (etiqueta `qwen3_5`) |
| Parametros totales | ~4 B (según nombre del modelo de base; no se detalla cifra exacta) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `lamq-1` mixto a 3,00 bpw: `lm5` (15 matrices), `tr2` (78), `tr3` (39), `tr4` (68); embeddings en 4-bit group-64 affine; `in_proj_a`/`in_proj_b`, normas y `conv1d` en BF16 bruto; `A_log` en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (incluye `readout.safetensors` y `vision.safetensors`) para MLX y CUDA |
| Tamano del repositorio | 2,4 GB |
| Libreria | MLX |
| Base model | t-tech/T-Decision-1-4B (commit `fbbd10e0b9298fa3b4dd2db47059b39cebbd97ae`) |

## Arquitectura y entrenamiento

El punto de partida es un modelo de la familia Qwen3.5 con capas Gated DeltaNet (mecanismo híbrido atención/delta-net) y un tower de visión acoplado, entrenado para tareas de decisión multimodal. La cuantización aplica un esquema rotado de trellis Lloyd-Max (`rtr2`/`rtr3`/`rtr4`/`lm5`) sobre GPU mediante LDLQ y un `RowTrellisCode` con parámetros L=12, ancho 64 y lookahead 8. La asignación de precisión por matriz se decide con sensibilidad KL en slots de decisión mediante un split `dev` disjunto, sin fuga de datos de `test`.

Las capas críticas de Gated DeltaNet (`in_proj_a`, `in_proj_b`) se mantienen en BF16 bruto, `A_log` en FP32, y las normas y `conv1d` en BF16 para frenar la degradación. Los embeddings se cuantizan a 4-bit group-64 affine con el mismo layout en CUDA y MLX. La torre de visión se entrega en BF16 bruto (`vision.safetensors`) y se cuantiza a 4-bit affine al cargarla si se activa el modo multimodal; en `--text-only` se omite. La torre de lectura es un código FP32 New256 de dimensiones [256, 2560] (`readout.safetensors`).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisión sobre entradas multimodales (texto e imagen) con salida de probabilidades por clase o ítem.
- Modo multimodal con tower de visión cuantizado a 4 bits, o modo solo texto (`--text-only`).
- Ejecución en dos backends sin conversión: CUDA (`vej.runtime.cuda.lamq`) y MLX en Apple Silicon (`vej.runtime.mlx_lamq`).
- Paridad numérica entre backends: acuerdo Top-1 exacto de 60/60 (100 %) en una muestra estratificada de 60 ítems, con diferencia máxima de probabilidad de 0,06373.
- Cuantización de bajo bit-width (3,00 bpw) sin pérdida drástica de precisión (83,23 % en el test multimodal reportado).
- No se documentan capacidades de tool calling, agentes, generación libre de código ni razonamiento multi-paso; el modelo está orientado a decisión.

## Casos de uso

- Clasificación multimodal en producción: el modelo decide la etiqueta de una entrada (texto más imagen) con probabilidades calibradas; su formato de 3 bpw permite desplegarlo en hardware limitado manteniendo la precisión observada del 83,23 %.
- Despliegue en Apple Silicon: gracias al backend MLX `vej.runtime.mlx_lamq`, se puede ejecutar en Mac con chip M (sin CUDA) sin conversión de pesos, útil para prototipos locales de decisión multimodal.
- Inferencia en GPU consumer NVIDIA: el tamaño de 2,4 GB en disco y 3,00 bpw permiten cargarlo en VRAM reducida bajo `vej.runtime.cuda.lamq` para clasificación por lotes.
- Servicio de filtrado o moderación de contenidos multimodales: se escala como clasificador binario o multiclase por ítem, con posible input de imagen y texto.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir pérdida de precisión y paridad entre CUDA y MLX al reproducir el test de 2.045 ítems y la muestra de 60 ítems publicada.
- Reentrenamiento o destilación de tareas de decisión: al estar bajo Apache-2.0 y derivar de t-tech/T-Decision-1-4B, puede usarse como punto de partida o base cuantizada para ajustes de tareas específicas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Test multimodal held-out (2.045 ítems, 17 conjuntos, `vision_bits=4`) | Accuracy | 83,23 % (1.702/2.045), idéntico en CUDA y MLX |
| Muestra estratificada de 60 ítems (`test`) | Acuerdo Top-1 CUDA vs MLX | 60/60 (100,00 %) |
| Muestra estratificada de 60 ítems (`test`) | Diferencia máxima de probabilidad | 0,06373 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no se incluyen).

## Requisitos de hardware

- VRAM estimada: ~1,5 GB para pesos a 3,00 bpw (3,0 bits × ~4 B parámetros) más overhead de activaciones, KV cache y, si se activa, el tower de visión cuantizado a 4 bits. No se publica cifra de VRAM medida.
- GPU recomendadas: NVIDIA con soporte CUDA para `vej.runtime.cuda.lamq` (A100, H100, RTX 4090, etc.); en Apple Silicon, chips M con MLX y `vej.runtime.mlx_lamq`.
- GPU consumer: cabe previsiblemente en GPUs con 6-8 GB de VRAM o más; no se confirma en la información disponible si cabe en GPUs integradas.
- Opciones de despliegue: el runtime propio `vej` (backends CUDA y MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `lamq-1` no es estándar GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Decision-1-4B-lamq-30 (este) | ~4 B, 3,00 bpw | No disponible | 83,23 % en test multimodal propio (2.045 ítems) | Apache-2.0 | Hugging Face, 0 descargas |
| t-tech/T-Decision-1-4B (base) | ~4 B (BF16) | No disponible | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen3.5 pequeños de 4B (familia general) | ~4 B | No disponible | No comparable en la información disponible | Variable según variante | Hugging Face |

No hay datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las métricas de rendimiento proceden únicamente del autor y sobre un conjunto de test propio de 2.045 ítems; no se dispone de validación externa.
- No se documenta el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF/DPO en el modelo base, lo que dificulta estimar sesgos.
- Riesgo de alucinación en clasificación: aunque es un modelo de decisión, la salida en forma de probabilidades puede estar sobreconfiada; no se reporta calibración (ECE).
- El formato `lamq-1` requiere kernels propios (`vej`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en pipelines estándar.
- La paridad CUDA/MLX se midió en 60 ítems, muestra pequeña; diferencias en el resto de condiciones (lotes grandes, secuencias largas, modo multimodal) no se validan.
- El tower de visión se cuantiza a 4-bit affine al cargar si se habilita multimodal, con lo que puede variar el rendimiento frente al checkpoint base en BF16; no se comparan ambas configuraciones.
- Licencia Apache-2.0 en el checkpoint, pero las herramientas LookAtMyQuant están bajo MIT; debe conservarse la atribución a ambos.
- Repositorio recién publicado (25-12-2026) con 0 descargas y 0 likes; no ha sido auditado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bob99Bob/T-Decision-1-4B-lamq-30
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
