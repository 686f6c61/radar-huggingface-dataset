# IteraCompute/flint-NVFP4

## Resumen

flint-NVFP4 es una compilación cuantizada en NVFP4 (W4A16) del modelo RecursiveSI/flint, desarrollada por IteraCompute. Se trata de un modelo de lenguaje de arquitectura Sparse Recursive MoE con 40B parámetros totales y 2.5B parámetros activos, distribuido en 49 capas (2 densas y 47 capas MoE dispersas). El modelo base está publicado bajo licencia Apache-2.0 y soporta inglés, chino y capacidades multilingües, con orientación declarada a razonamiento y generación de código.

La relevancia de esta versión reside en la compresión: reduce el checkpoint BF16 original de 74.11 GiB a 23.35 GiB (-68.5%), lo que permite desplegar el modelo en una única GPU consumer de gama alta como la RTX 5090 de 32 GB o en una L40S de 48 GB. La cuantización emplea NVFP4 E2M1 con group_size=16, escalas FP8-E4M3 por bloque y una escala global FP32, manteniendo en BF16 nativo todos los módulos sensibles (atención, routers MoE, expertos compartidos, embeddings, lm_head y RMSNorms) para preservar la fidelidad del enrutamiento disperso.

El modelo se publica con librería vLLM, formato compressed-tensors y está pensado para despliegues en hardware NVIDIA Blackwell, con una compilación hermana en MXFP4 orientada a mayor portabilidad entre fabricantes de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Recursive MoE (FlintForCausalLM), 49 capas (2 densas + 47 MoE dispersas) |
| Parametros totales | 40B (según model card; recuento no verificado) |
| Parametros activos | 2.5B |
| Longitud de contexto | Hasta 65.536 tokens (configurado en el ejemplo de servicio vLLM con `--max-model-len 65536`) |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 (group_size=16, escalas FP8-E4M3, escala global FP32); módulos sensibles en BF16 nativo |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 6 shards, 108.938 tensores |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint emplea una arquitectura MoE dispersa con 49 capas, de las cuales 2 son densas y 47 son capas MoE con enrutamiento disperso. La model card menciona 36.243 matrices de expertos "desplegadas" (unfolded) y mecanismos específicos como `self_attn.softmax_offset`, QK-Norms y expertos compartidos (`mlp.shared_expert.*`), además de un router MoE (`mlp.gate`). El vocabulario de embeddings es de 150K tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización de esta versión, realizada por IteraCompute, cuantiza 36.102 proyecciones lineales 2D a NVFP4 con fidelidad media de 20.435 dB SQNR (mínimo 20.40 dB, RMSE aproximado del 9.51%). Se preservan íntegramente en BF16 nativo todas las capas de self-attention (proyecciones q, k, v, o, softmax_offset, q_norm, k_norm), todos los expertos compartidos, los routers MoE, los embeddings, el lm_head y todas las RMSNorms. El proceso se ejecutó desde un commit fijado (`2a247be0c0aec895ccb0ac7ca92229ec6df37288`) mediante cuantización en streaming, con validación estructural (`scripts/validate_artifact.py`), sumas SHA256 y un fichero `quantization-run.json` para verificación reproducible.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento (etiquetas think según los tags del modelo) y resolución de problemas multi-paso.
- Generación de código, según los tags `coding` y `reasoning`.
- Capacidades multilingües con soporte declarado para inglés, chino y otros idiomas.
- Enrutamiento MoE disperso con 2.5B parámetros activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de 40B.
- Soporte de despliegue en vLLM con prefix caching y KV cache en FP8.
- No se declara soporte de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Asistencia de programación en producción: el modelo puede integrarse en pipelines de generación y revisión de código gracias a sus capacidades de coding y reasoning, con 2.5B parámetros activos que reducen el coste por token en comparación con un modelo denso equivalente.
- Razonamiento multi-paso en agentes: la ventana de contexto de hasta 65.536 tokens permite mantener historiales largos de conversación y cadenas de razonamiento extensas en tareas de planificación.
- Atención al cliente multilingüe: el soporte de inglés, chino y otros idiomas, junto con el contexto largo, permite gestionar conversaciones multi-turno con historial extenso en una sola GPU de 32 GB.
- Despliegue en una única GPU consumer: al ocupar 23.35 GiB en pesos, cabe en una RTX 5090 de 32 GB o una L40S de 48 GB, lo que facilita prototipado e inferencia local sin infraestructura de centro de datos.
- Servicio de inferencia con vLLM: el formato compressed-tensors y la configuración de ejemplo con `--enable-prefix-caching` y KV cache FP8 están orientados a servir el modelo con throughput alto en producción.
- Investigación sobre cuantización de MoE: el artefacto incluye SQNR medido, sumas SHA256 y scripts de validación, lo que lo hace útil como referencia reproducible para estudiar cuantización NVFP4 en arquitecturas MoE dispersas.
- Evaluación comparativa NVFP4 frente a MXFP4: la existencia de una compilación hermana en MXFP4 permite comparar fidelidad (20.435 dB frente a 19.027 dB SQNR) y portabilidad entre fabricantes en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización: SQNR medio de 20.435 dB (mínimo 20.40 dB) y RMSE aproximado del 9.51% sobre las 36.102 proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 23.35 GiB de pesos en NVFP4; con KV cache FP8 y `--gpu-memory-utilization 0.90`, el despliegue está dimensionado para una GPU de 32 GB.
- GPU recomendadas: 1× RTX 5090 (32 GB, Blackwell) o 1× L40S (48 GB); el modelo base BF16 requería 1–2× A100/H100 de 80 GB o 2× 48 GB.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB, gracias a la compresión del 68.5% respecto a BF16.
- Opciones de despliegue: vLLM (librería declarada, con tensor-parallel-size 1, prefix caching y KV cache FP8). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| RecursiveSI/flint (BF16) | 40B totales, 2.5B activos | no disponible | BF16, 74.11 GiB | Apache-2.0 | 1–2× 80 GB A100/H100 |
| IteraCompute/flint-NVFP4 | 40B totales, 2.5B activos | hasta 65.536 tokens | NVFP4 W4A16, 23.35 GiB, SQNR 20.435 dB | Apache-2.0 | 1× 32 GB RTX 5090 / 48 GB L40S |
| IteraCompute/flint-MXFP4 | 40B totales, 2.5B activos | no disponible | MXFP4, 22.24 GiB, SQNR 19.027 dB | Apache-2.0 | 1× 32 GB RTX 5090 (Blackwell, Marlin, AMD ROCm) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas (razonamiento, código) con modelos de otros autores.

## Limitaciones y advertencias

- El recuento de parámetros (40B totales, 2.5B activos) no está verificado según la propia información del repositorio.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento en tareas no puede validarse con datos.
- La cuantización NVFP4 introduce una pérdida de fidelidad medible (SQNR 20.435 dB, RMSE aproximado del 9.51% en las proyecciones lineales); el impacto en calidad de generación no está cuantificado.
- La cuantización NVFP4 está orientada a hardware NVIDIA Blackwell; para GPUs Hopper/Ampere o AMD ROCm la compilación recomendada es la hermana MXFP4.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- El soporte multilingüe está declarado de forma genérica ("multilingual") sin lista completa de idiomas evaluados.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican restricciones adicionales del modelo base más allá de las de dicha licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/flint-NVFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Compilación hermana MXFP4: https://huggingface.co/IteraCompute/flint-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
