# Dev9124/EKA-1-INT4

## Resumen

EKA-1-INT4 es una compilación cuantizada a 4 bits (weight-only, W4A16 con grupo de 64) del modelo `soketlabs/EKA-1`, publicado por el usuario Dev9124 en Hugging Face. El modelo base emplea una arquitectura híbrida denominada RASLNet, que combina capas Mamba-2 con un MoE latente y atención MLA (Multi-head Latent Attention), con 26.300 millones de parámetros totales y 3.600 millones activos por token, una ventana de contexto de 64.000 tokens y un vocabulario de 256.000 entradas.

La relevancia de esta ficha radica en que reduce el peso en disco de 52,6 GB (BF16) a 16 GB, manteniendo el grafo de módulos original mediante el módulo `EkaQuantLinear` incluido en el propio repositorio, sin depender de GPTQ, AWQ ni bitsandbytes. La decodificación de pesos es perezosa (lazy), de modo que la VRAM en inferencia se aproxima al footprint del modelo BF16 tras el primer forward de cada módulo.

Se trata de un checkpoint experimental: no hay evaluación publicada del propio INT4, no existen pesos GGUF y el modelo requiere transformers 5.10.0 exacto por incompatibilidad con la API de caché de otras versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet: Mamba-2 + MoE latente + MLA (híbrida) |
| Parametros totales | 26.300 millones (24.200 millones en 4 bits); el contador del Hub muestra 14.540.874.944 por el empaquetado uint4 |
| Parametros activos | 3.600 millones (MoE) |
| Longitud de contexto | 64.000 tokens |
| Tipos de cuantizacion | INT4 weight-only simétrico, grupo 64, dos nibbles por byte; escalas INT8 por canal de salida (`amax/127`); sin calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 16 GB en disco) |

## Arquitectura y entrenamiento

El modelo base RASLNet combina tres mecanismos: capas Mamba-2 para modelado secuencial eficiente, un MoE latente con 23 expertos enrutados de 128 unidades cada uno más expertos compartidos, y atención MLA. La cuantización de esta compilación afecta a todas las capas `nn.Linear` de atención, proyecciones Mamba, expertos compartidos y los 23 × 128 expertos enrutados. Se mantienen en BF16/FP32 las embeddings de tokens, la LM head (`output_layer`), el gate del router y `e_score_correction_bias` (FP32, necesario para el enrutamiento), las normas, `conv1d`/`A_log`/`D`/`dt_bias` de Mamba y las normas MLA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización se realizó sin datos de calibración, usando exclusivamente el módulo `EkaQuantLinear` y la función `replace_linear_with_quant` del propio `modeling_eka.py`. El proceso se ejecutó en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con CUDA 13.2.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`chat_template.jinja`).
- Razonamiento aritmético y matemático (el modelo base reporta GSM8K 92,0 en BF16).
- Seguimiento de instrucciones (IFEval 72,6 / 80,2 prompt/instruction en BF16).
- Conocimiento general y respuesta a preguntas (MMLU-Redux 80,5 en BF16).
- Contexto largo de hasta 64.000 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo base alcanza 92,0 en GSM8K, por lo que puede emplearse en pipelines de resolución de problemas aritméticos y verificación de cálculos, con la ventaja de que el checkpoint INT4 ocupa 16 GB en disco frente a 52,6 GB del BF16.
- Asistente conversacional con contexto largo: la ventana de 64.000 tokens permite mantener conversaciones multi-turno con historial extenso o procesar documentos completos sin truncamiento.
- Despliegue en hardware con VRAM limitada: la cuantización W4A16 reduce el peso en disco y permite cargar el modelo en GPUs con menos memoria que las necesarias para el BF16, aunque la VRAM tras la decodificación perezosa se aproxima al footprint BF16.
- Investigación sobre cuantización weight-only: el repositorio incluye métricas de fidelidad frente a BF16 (similitud coseno de logits 0,99623 en INT4) que sirven como referencia para estudiar el impacto de la cuantización en arquitecturas híbridas Mamba-2 + MoE.
- Evaluación de arquitecturas híbridas: útil para investigadores que quieran comparar RASLNet con transformers puros en tareas de generación y razonamiento.
- Prototipado de aplicaciones de generación de texto: al cargarse con `trust_remote_code` y transformers 5.10.0, puede integrarse en scripts de inferencia locales para pruebas de concepto.
- Fine-tuning o destilación sobre el modelo base: el checkpoint cuantizado no es adecuado para entrenamiento directo, pero puede servir como referencia de comportamiento para comparar con el BF16.

## Benchmarks y rendimiento

El autor no ha evaluado este checkpoint INT4. Los datos disponibles son del modelo base (BF16) y de una compilación 8-bit distinta medida con vLLM:

| Suite | BF16 (model card) | 8-bit vLLM (medido) |
|---|---|---|
| GSM8K | 92,0 | 68,23 estricto / 81,35 flexible |
| MMLU-Redux | 80,5 | 61,39 |
| IFEval | 72,6 / 80,2 | 64,33 prompt-estricto |

El autor advierte que la comparación no es like-for-like: el baseline BF16 no se reejecutó en el mismo harness y la brecha mezcla diferencias de cuantización y de evaluación. No se han publicado resultados de benchmarks del checkpoint INT4 en la información disponible.

Métricas de fidelidad de cuantización (forward único, mismo prompt de 12 tokens, logits en la última posición):

| Métrica | INT8 | INT4 |
|---|---|---|
| Similitud coseno (logits) | 0,99991 | 0,99623 |
| Delta máximo absoluto de logit | 1,375 | 14,969 |
| Solapamiento top-50 tokens | 47 / 50 | 37 / 50 |
| Token argmax | igual que BF16 | igual que BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB en disco; tras la decodificación perezosa, la VRAM se aproxima al footprint BF16 del modelo base (52,6 GB), por lo que se recomienda al menos 48-64 GB de VRAM para el modelo completo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) fue la usada para cuantizar; A100 80 GB, H100 80 GB y GPUs con 64 GB o más son adecuadas.
- ¿Cabe en GPU consumer? No de forma holgada: una RTX 4090 (24 GB) no cubre el footprint tras la decodificación; sería necesario offloading o particionado.
- Opciones de despliegue: transformers 5.10.0 con `trust_remote_code=True`, Python 3.12 y torch 2.13. No hay soporte en vLLM, llama.cpp, Ollama ni TGI documentado para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EKA-1-INT4 (este) | 26,3B totales / 3,6B activos | 64K | Apache-2.0 | safetensors INT4 | Requiere transformers 5.10.0 y `trust_remote_code`; sin GGUF |
| soketlabs/EKA-1 (BF16) | 26,3B totales / 3,6B activos | 64K | Apache-2.0 | safetensors BF16 | Modelo base; 52,6 GB en disco; benchmarks GSM8K 92,0, MMLU-Redux 80,5 |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información proporcionada |

No se han identificado en la información disponible modelos comparables de la misma categoría (híbridos Mamba-2 + MoE con MLA) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No se ha evaluado este checkpoint INT4; las métricas de benchmarks corresponden al modelo base BF16 o a una compilación 8-bit distinta.
- La decodificación perezosa hace que la VRAM en inferencia se aproxime al footprint BF16 (52,6 GB), por lo que la ventaja de la cuantización es principalmente de almacenamiento, no de memoria en ejecución.
- Requiere transformers 5.10.0 exacto: la caché híbrida `build_eka_cache` no es compatible con la API de caché 4.x ni con el protocolo revisado de 5.17.
- No hay pesos GGUF ni soporte en llama.cpp/ggml: `convert_hf_to_gguf.py` rechaza `EkaV1ForCausalLM` y el exportador de Unsloth tampoco puede convertirlo.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el código de `modeling_eka.py` deben revisarse por separado.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El autor advierte que la comparación de benchmarks 8-bit vs BF16 no es like-for-like y mezcla diferencias de harness.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Dev9124/EKA-1-INT4
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Repositorio de transformers: https://github.com/huggingface/transformers
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos del modelo.
