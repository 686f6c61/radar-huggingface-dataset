# CrowdGPT/Crowd-v1.7

## Resumen

Crowd-v1.7 es una arquitectura preliminar de modelo de lenguaje de aproximadamente 1.000 millones de parámetros desarrollada por CrowdGPT, orientada al preentrenamiento comunitario y descentralizado. Se trata de una vista previa de arquitectura (architecture preview): el repositorio contiene únicamente la definición del modelo (`configuration_crowd_v1_7.py`, `modeling_crowd_v1_7.py`), la configuración, el tokenizador BPE de 65.536 tokens y pruebas de invariantes automatizadas, pero **no incluye pesos entrenados** (`.safetensors`).

La propuesta técnica combina un núcleo transformer con pesos compartidos y doble bucle (20 bloques físicos que equivalen a 36 capas efectivas), una hibridación 3:1 entre Gated DeltaNet (atención lineal de estado recurrente) y GQA completo, y una memoria léxica Engram de n-gramas (2/3-gramas) de 350 millones de parámetros con posibilidad de descarga a CPU. El objetivo declarado es maximizar la profundidad efectiva y la capacidad de contexto por byte de ancho de banda de subida en entrenamiento descentralizado (DiLoCo), manteniendo compatibilidad con hardware heterogéneo AMD ROCm y NVIDIA CUDA.

Su relevancia radica en que documenta un diseño poco habitual que mezcla capas recurrentes lineales, pesos compartidos en bucle y memoria léxica externa, todo bajo licencia Apache 2.0 y con un diseño de checkpoint dividido (núcleo + Engram) pensado para contribuyentes con VRAM limitada. No obstante, al no existir pesos entrenados, no es utilizable para inferencia real en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con núcleo en bucle de pesos compartidos (looped weight-shared), Gated DeltaNet + GQA 3:1, memoria Engram de n-gramas |
| Parametros totales | 999.620.619 (~1,00B): 649.621.003 de núcleo físico + 349.999.616 de tabla Engram |
| Parametros activos | No es MoE. Núcleo físico ~649,62M; tabla Engram 349,99M (descargable a CPU) |
| Longitud de contexto | 4.096 tokens nativos; 16.384 máximo por `max_position_embeddings` (RoPE `theta=50000.0`) |
| Tipos de cuantizacion | No disponible (no se publican pesos ni recetas de cuantización) |
| Idiomas soportados | Inglés (`en`), alemán (`de`) y código (`code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay `.safetensors` publicados; el diseño prevé `model_bf16.safetensors` + `engram_bf16.safetensors`) |

Hiperparámetros clave de `config.json`: `hidden_size=1536`, `intermediate_size=3840` (SwiGLU), 16 cabezas de consulta / 4 de clave-valor / `head_dim=96`, 2 capas de entrada + 16 de núcleo + 2 de salida (20 físicas), `num_loops=2` (`max_loops=3`) para 36 capas efectivas, `deltanet_full_every=4`, `deltanet_chunk_size=64`, `engram_buckets=683593`, `engram_dim=512`, `vocab_size=65536` (`bos=65472`, `eos=65473`, `pad=65474`).

## Arquitectura y entrenamiento

El modelo se organiza en tres tramos. Las dos capas de entrada son bloques GQA completos (la capa 0 genera `v0` para residuales de valor al estilo ResFormer). El núcleo consta de 16 bloques físicos ejecutados en dos bucles (32 capas efectivas) con pesos compartidos, modulación por bucle mediante AdaRMSNorm FiLM (`loop_film_attn`, `loop_film_mlp`), embeddings de bucle aprendidos (`loop_emb`) y mezcla residual entre bucles (`loop_alpha`). Las dos capas de salida son bloques GQA completos con RMSNorm y cabeza LM atada, más una cabeza de predicción multi-token `t+2` que solo se usa en entrenamiento y se desactiva en `eval()`. La recursión es estrictamente causal y de profundidad fija.

Dentro del núcleo, 12 de los 16 bloques emplean Gated DeltaNet en modalidad chunkwise-parallel, con estado recurrente de coste O(1) por cabeza y recurrencia interna en `float32` para estabilidad en FP16/BF16; cada cuarto bloque es GQA completo con QK-Norm y RoPE. El modelo despacha automáticamente a kernels Triton de `fla-core` en GPU CUDA/ROCm compatibles y recurre a un solver triangular WY en PyTorch puro en CPU, MPS o entornos Triton incompatibles. Según la model card, esto reduce la caché KV aproximadamente un 67% frente a un transformer denso de 36 capas.

La memoria Engram es una tabla hash determinista de 2-gramas y 3-gramas de dimensiones 683.593 x 512 (349.999.616 parámetros), inyectada tras las capas de entrada mediante `RMSNorm -> Linear(512, 1536) -> tanh(gate)`. Se inicializa con tabla y proyección en N(0, 0,01²) y `gate = 0.0`, de modo que en el paso 0 la operación es identidad exacta y el flujo de gradiente es no nulo. Admite descarga a CPU (`model.set_engram_cpu_offload(True)`) y fuerza `weight_decay = 0.0` sobre la tabla. El tokenizador es un BPE byte-level de 65.536 tokens, almacenable en `uint16`, procedente de `drluc1/CrowdGPT-Dataset-Builder`.

No se ha publicado información sobre el corpus de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO. La model card indica que los hiperparámetros de arquitectura, proporciones de capas, tamaño del Engram y valores por defecto de optimizador y códec son tentativos y pueden cambiar antes del preentrenamiento comunitario.

## Capacidades

- Generación de texto causal en inglés, alemán y código, según los idiomas declarados en la model card.
- Razonamiento de múltiples pasos en principio habilitado por la profundidad efectiva de 36 capas y la memoria léxica Engram, aunque no hay evaluación empírica publicada.
- Contexto nativo de 4.096 tokens, ampliable hasta 16.384 por posición RoPE.
- Atención lineal recurrente (Gated DeltaNet) con estado O(1) por cabeza, pensada para eficiencia en secuencias largas.
- Predicción multi-token (`t+2`) durante entrenamiento, desactivada en evaluación.
- Compatibilidad con el ecosistema `transformers` mediante código personalizado (`trust_remote_code=True`).
- Soporte de descarga a CPU de la tabla Engram para entornos con VRAM reducida.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Integración y pruebas de cliente/servidor: al no haber pesos, el modelo se instancia desde configuración (`AutoModelForCausalLM.from_config`) para validar contratos de API, formas de tensores y flujos de generación antes de que existan checkpoints.
- Investigación en arquitecturas híbridas: permite reproducir y experimentar con la combinación de pesos compartidos en bucle, Gated DeltaNet y GQA, comparando su comportamiento frente a transformers densos de tamaño similar.
- Estudio de memoria léxica externa: la tabla Engram de 2/3-gramas con compuerta `tanh` y descarga a CPU sirve para investigar cómo la memoria de n-gramas complementa a los parámetros densos en tareas de recuperación léxica.
- Entrenamiento descentralizado (DiLoCo): el diseño de checkpoint dividido (núcleo + Engram) y la compatibilidad con ROCm y CUDA están pensados para contribuyentes con GPUs de consumo que suben actualizaciones de gradiente o pesos por ancho de banda limitado.
- Evaluación de kernels Triton frente a PyTorch puro: el despacho automático entre `fla-core` y el solver WY permite medir corrección numérica y rendimiento en distintas plataformas (CUDA, ROCm, CPU, MPS).
- Prototipado de tokenizadores de 65k en `uint16`: útil para validar la fertilidad del BPE en inglés, alemán y código frente a vocabularios de 50k.
- Base para fine-tuning futuro: una vez publicados los checkpoints, la licencia Apache 2.0 y el soporte de `transformers` facilitarían ajustes en tareas conversacionales en inglés y alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no existir pesos entrenados, no hay métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma empírica. Como referencia teórica a partir del recuento de parámetros, el núcleo de ~649,62M en BF16 ocuparía aproximadamente 1,3 GB y la tabla Engram de ~350M otros ~0,7 GB; con cuantización a 8 bits el conjunto rondaría 1 GB y a 4 bits unos 0,5 GB, sin contar caché KV ni activaciones. Estas cifras son estimaciones de cálculo, no medidas publicadas.
- GPU recomendadas: no disponibles. El diseño declara compatibilidad con AMD ROCm y NVIDIA CUDA de consumo, y despacho a kernels Triton de `fla-core` en GPUs compatibles.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay validación publicada; la opción `set_engram_cpu_offload(True)` está pensada precisamente para GPUs con poca VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (instanciación desde configuración). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y sin pesos publicados no son aplicables.
- Latencia y throughput: no disponibles.
- Reducción de caché KV: la model card afirma una reducción de ~67% frente a un transformer denso de 36 capas gracias a la hibridación DeltaNet/GQA.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo, por lo que la comparación se limita a parámetros, contexto y licencia frente a alternativas de tamaño ~1B.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Crowd-v1.7 | ~1,00B (649,62M nucleo + 349,99M Engram) | 4.096 nativos / 16.384 max | Apache 2.0 | Vista previa de arquitectura, sin pesos |
| Llama 3.2 1B | ~1,24B | 128.000 | Llama 3.2 Community License | Pesos publicados |
| Qwen2.5-1.5B | ~1,54B | 32.768 | Apache 2.0 | Pesos publicados |
| Gemma 2 2B | ~2,6B | 8.192 | Gemma Terms of Use | Pesos publicados |

La comparación de rendimiento no está disponible porque Crowd-v1.7 carece de checkpoints entrenados y de evaluaciones publicadas.

## Limitaciones y advertencias

- No existen pesos entrenados: `AutoModelForCausalLM.from_pretrained("CrowdGPT/Crowd-v1.7")` fallará hasta que se suban checkpoints. El modelo no puede usarse para inferencia real.
- Los hiperparámetros de arquitectura, proporciones de capas, tamaño del Engram y valores de optimizador y códec son tentativos y pueden cambiar antes del preentrenamiento comunitario.
- No hay datos de entrenamiento, composición del corpus, número de tokens ni uso de RLHF/DPO, por lo que no se pueden evaluar sesgos ni calidad esperada.
- Riesgo de alucinación: no evaluable sin pesos; en cualquier caso, un modelo de ~1B sin ajuste por preferencias presenta riesgo alto en tareas factuales.
- Idiomas limitados a inglés, alemán y código; no se declara soporte de español.
- Contexto nativo de 4.096 tokens; aunque `max_position_embeddings` es 16.384, no hay evidencia de calidad en longitudes superiores a las nativas.
- La licencia Apache 2.0 permite uso comercial, pero el código personalizado (`trust_remote_code=True`) debe auditarse antes de ejecutarlo en entornos de producción.
- El despacho a kernels Triton de `fla-core` depende de versiones compatibles de CUDA/ROCm; en entornos incompatibles se usa el solver en PyTorch puro, con rendimiento presumiblemente inferior.
- La tabla Engram añade 350M de parámetros con `weight_decay = 0.0`; su impacto real en calidad no está medido.
- Etiqueta explícita de la model card: architecture-preview y work-in-progress.

## Enlaces

- Hugging Face: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Repositorio del constructor de dataset y tokenizador: https://github.com/drluc1/CrowdGPT-Dataset-Builder
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
