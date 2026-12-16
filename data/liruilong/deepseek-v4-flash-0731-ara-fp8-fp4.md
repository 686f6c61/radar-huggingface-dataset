# liruilong/deepseek-v4-flash-0731-ara-fp8-fp4

## Resumen

DeepSeek-V4-Flash-0731-ARA (FP8/FP4 nativo) es una variante "abliterated" del modelo DeepSeek-V4-Flash-0731, publicada por el usuario liruilong. Se trata de una edición de pesos orientada a eliminar los mecanismos de rechazo (refusal) mediante la técnica ARA (Arbitrary-Rank Ablation) aplicada sobre las capas 17 a 36 de la atención (`o_b_proj`) y de los expertos enrutados y compartidos (`down_proj`). El resultado conserva el formato nativo del modelo original: pesos densos en FP8 E4M3 con bloques de 128 y pesos de expertos en FP4 E2M1 con bloques de 32, además de los pesos MTP (multi-token prediction).

El modelo es un transformer MoE (`DeepseekV4ForCausalLM`) de 43 capas, dimensión oculta 4096, con 256 expertos enrutados (6 activos por token) más un experto compartido. El modelo base declara 284B parámetros totales y 13B activos, con una ventana de contexto nativa de 1.048.576 tokens. Se distribuye en 48 shards safetensors que ocupan unos 155,43 GiB, con licencia MIT.

Es relevante porque ilustra una práctica creciente en la comunidad open source: redistribuir variantes "sin censura" de modelos grandes manteniendo el formato de cuantización original, lo que permite desplegarlas con vLLM o SGLang en GPUs NVIDIA. Conviene señalar que el repositorio no es una publicación oficial de DeepSeek y que su despliegue en Ascend no es directo con los pesos nativos FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`DeepseekV4ForCausalLM`), 43 capas, hidden 4096, 256 expertos enrutados (6 activos/token) + 1 experto compartido, MTP |
| Parametros totales | 284B (según model card del modelo base) |
| Parametros activos | 13B (según model card del modelo base) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings=1048576`) |
| Tipos de cuantizacion | Nativa: FP8 E4M3 block-128 (denso) + FP4 E2M1 block-32 (expertos) + escalas E8M0; no es W8A8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, ~155,43 GiB, 72.317 entradas en el índice) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo `DeepseekV4ForCausalLM` con 43 capas, dimensión oculta de 4096 y 256 expertos enrutados, de los cuales se activan 6 por token, más un experto compartido. Incorpora pesos MTP (multi-token prediction) y un head de borrador DSpark que requiere soporte específico del runtime. Los pesos se almacenan en formato nativo: FP8 E4M3 con bloques de 128 para las capas densas y FP4 E2M1 con bloques de 32 para los expertos, con escalas E8M0 por bloque. Esta combinación exige backends específicos (por ejemplo, `flashinfer_mxfp4` en SGLang).

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La modificación respecto al modelo original es una ablación de rango arbitrario (ARA) aplicada sobre las capas 17 a 36, concretamente sobre `o_b_proj` de la atención y sobre las proyecciones `down_proj` de los expertos compartidos y de los expertos enrutados seleccionados. El listado de expertos modificados se incluye en `edited_experts.json`. El resto de los pesos debería coincidir byte a byte con el modelo original, aunque la model card aclara que no se ha realizado una verificación hash tensor a tensor de todo el modelo.

## Capacidades

- Generación de texto en modo chat mediante el codificador de diálogo propietario `encoding/encoding_dsv4.py` (formato DSML); no se incluye chat template estándar de Hugging Face.
- Razonamiento y generación de código heredados del modelo base (no se detallan benchmarks en la información disponible).
- Soporte de tool calling y function calling a través del formato DSML del codificador de diálogo.
- Capacidad de contexto largo: hasta 1.048.576 tokens nominales, sujeto a la memoria HBM y al tamaño de la KV cache.
- Decodificación con MTP (multi-token prediction) si el runtime lo soporta.
- Comportamiento "uncensored": la ablación ARA reduce los rechazos del modelo base, lo que cambia el perfil de respuestas ante solicitudes sensibles.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas no están declarados en la model card).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación ARA afecta a la tasa de rechazo y a la calidad de las respuestas, comparando directamente contra el modelo base en el mismo formato de pesos.
- Evaluación de técnicas de cuantización nativa FP8/FP4 en MoE: sirve como banco de pruebas para medir el rendimiento de backends como `flashinfer_mxfp4` en SGLang o las rutas FP8 de vLLM v0.26.0 sobre GPUs NVIDIA con TP=2.
- Procesamiento de documentos largos: con hasta 1M tokens de contexto nominal, puede emplearse en tareas de resumen o extracción sobre corpus extensos, siempre que la HBM disponible permita configurar `--max-model-len` en consecuencia.
- Generación de código en pipelines internos: el soporte de tool calling mediante DSML permite integrarlo en flujos de CI/CD o asistentes de desarrollo, aunque requiere adaptar el cliente al formato de codificación propietario.
- Agentes multi-paso en entornos controlados: la combinación de contexto largo y tool calling lo hace apto para tareas de planificación y ejecución de acciones, con la cautela de que el modelo ha sido modificado para reducir rechazos.
- Estudio de despliegue en Ascend: aunque los pesos nativos FP4 no cargan directamente con `--quantization ascend`, el repositorio sirve como referencia para comparar con la variante W8A8 publicada aparte para 8× Ascend 910B2/910B3.
- Análisis de robustez de filtros de contenido: útil para equipos que quieran medir la eficacia de sus propias capas de moderación frente a un modelo con rechazos atenuados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha realizado una evaluación completa (menciona la ausencia de una evaluación de 800 ejemplos) y que la única cifra de rechazo citable proviene del modelo base, no de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan ~155,43 GiB en formato nativo FP8/FP4; con TP=2 en GPUs NVIDIA se reparte aproximadamente la mitad por GPU, más la KV cache (configurada en FP8 en los ejemplos).
- GPU recomendadas: el ejemplo de referencia usa TP=2 en GPUs NVIDIA; por el tamaño, encajan H100 80GB, H200 o A100 80GB en configuraciones multi-GPU. No cabe en GPUs de consumo (RTX 4090 de 24 GB) ni en una sola GPU de 80 GB con contexto largo.
- Ascend: el objetivo documentado es 8× Ascend 910B2 (64 GB HBM/cada) o 8× 910B3, pero los pesos nativos FP4 no cargan con `--quantization ascend`; para Ascend debe usarse la variante W8A8 publicada aparte.
- Opciones de despliegue: vLLM v0.26.0 (NVIDIA, comando de referencia con `--tensor-parallel-size 2 --kv-cache-dtype fp8`), SGLang v0.5.16 (con `--moe-runner-backend flashinfer_mxfp4`, obligatorio para esta arquitectura), e interfaz OpenAI-compatible en `/v1/chat/completions`. Se incluye ejemplo de unidad systemd.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-ARA (este) | 284B totales / 13B activos | 1.048.576 | MIT | FP8 + FP4 nativo, 48 shards | Variante abliterated no oficial |
| deepseek-ai/DeepSeek-V4-Flash-0731 | 284B totales / 13B activos | 1.048.576 | MIT (según este repo) | FP8 + FP4 nativo | Modelo base oficial |
| Bahushruth/DeepSeek-V4-Flash-0731-abliterated | 284B totales / 13B activos | 1.048.576 | no disponible | no disponible | Fuente ARA de la ablación |
| Variante W8A8 para Ascend (mencionada en la card) | 284B totales / 13B activos | 1.048.576 | no disponible | W8A8 (79 o 78 shards) | Pensada para 8× Ascend 910B2/910B3 |

## Limitaciones y advertencias

- El repositorio no es una publicación oficial de DeepSeek; es una redistribución comunitaria con modificación ARA.
- La ablación reduce los rechazos del modelo base, lo que puede producir respuestas inapropiadas o inseguras ante solicitudes sensibles; requiere capas de moderación propias en producción.
- No se ha verificado hash tensor a tensor de todos los pesos; la model card solo confirma coincidencia byte a byte en los shards no modificados y ofrece SHA256 de muestra de dos shards.
- Los pesos nativos FP4 E2M1 no cargan en vLLM-Ascend con `--quantization ascend`; para Ascend hay que usar la variante W8A8.
- SGLang exige `--moe-runner-backend flashinfer_mxfp4`; la ruta Triton por defecto no es compatible.
- No se incluye chat template estándar de Hugging Face; la codificación de diálogo y tool calls debe hacerse con `encoding/encoding_dsv4.py` y el formato DSML.
- El contexto nominal de 1M tokens está limitado en la práctica por la HBM y la KV cache; los ejemplos de despliegue usan `--max-model-len 8192`.
- No hay evaluación de calidad ni de tasa de rechazo publicada para esta variante; la card advierte de que no se ha hecho la evaluación completa de 800 ejemplos.
- Los idiomas soportados no están declarados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El repositorio pesa 1,1 GB según los metadatos de Hugging Face, pero la model card describe 48 shards de ~155,43 GiB; existe una discrepancia entre el tamaño reportado por la plataforma y el contenido descrito, que conviene verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/liruilong/deepseek-v4-flash-0731-ara-fp8-fp4
- ModelScope: https://modelscope.cn/models/liruilongs/deepseek-v4-flash-0731-ara-fp8-fp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Fuente ARA: https://huggingface.co/Bahushruth/DeepSeek-V4-Flash-0731-abliterated
