# anycompute/qwen35-4b-sparse-is

## Resumen

`anycompute/qwen35-4b-sparse-is` es un conjunto de checkpoints de investigación publicados por anycompute sobre el modelo base `Qwen/Qwen3.5-4B`. El objetivo declarado es entrenar mecanismos de atención dispersa estocástica (`Sparse+IS`, combinación de atención dispersa con importance sampling) para extender la longitud de contexto efectiva sin mantener atención densa completa en todas las capas. La arquitectura del modelo base combina 8 capas de atención completa con 24 capas Gated DeltaNet, y el método aplica un presupuesto de 768 tokens por paso de atención (512 tokens de "fovea" más 256 tokens de cola de importance sampling), lo que supone una dispersión aproximada de 85x a 64K de contexto.

El repositorio incluye tres checkpoints correspondientes a distintas fases y métodos de entrenamiento: Stage 1 (pretraining del indexador), Stage 2 con KL detached y Stage 2 con RLOO-KL, este último presentado como la mejor variante por KL de validación y por puntuación media en RULER-64K. Es relevante ahora porque documenta una técnica concreta (atención dispersa aprendida con estimación de gradiente por importance sampling) para reducir el coste de atención en contextos largos, un problema activo en el despliegue de modelos de 4B con ventanas de 64K o superiores.

No se trata de un modelo listo para producción: los pesos se distribuyen como checkpoints parciales en formato `.pt` que requieren fusionar los pesos QKV sobre el modelo base mediante scripts del repositorio de entrenamiento, y la model card está orientada a reproducir la evaluación, no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 8 capas de atención completa + 24 capas Gated DeltaNet (modelo base Qwen3.5-4B); atención dispersa Sparse+IS con indexador aprendido |
| Parametros totales | 4B (heredados del modelo base `Qwen/Qwen3.5-4B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64K evaluados (RULER-64K); longitud máxima nativa no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoints parciales: `new_layers_step*.pt`, `qkv_step*.pt`); requieren exportación a formato Hugging Face con `export_qkv_pt_to_hf.py` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, cuya arquitectura combina 8 capas de atención completa con 24 capas Gated DeltaNet. Sobre esa base, el método Sparse+IS introduce un indexador que selecciona un subconjunto de tokens a atender por paso: 512 tokens en la región "fovea" (atención densa local) más 256 tokens de cola muestreados con importance sampling, para un presupuesto total de 768 tokens. A 64K de contexto, esto equivale a una dispersión de aproximadamente 85x respecto a atención densa.

El entrenamiento se organiza en dos fases. Stage 1 (`stage1_gdn/`, `new_layers_step001000.pt`) entrena únicamente el indexador con el modelo base congelado, usando 98,3M tokens de PG-19 a 16K en 1000 pasos con batch global de 6. Stage 2 actualiza QKV e indexador con 150 pasos: la variante Detached-KL usa 78,6M tokens con batch global de 32, y la variante RLOO-KL (K=2, presentada como la mejor) usa 39,3M tokens con batch global de 16. La innovación técnica principal es el uso de estimación por importance sampling para obtener gradientes de la selección discreta de tokens, junto con una pérdida KL frente a la distribución densa de referencia.

## Capacidades

- Generación de texto y modelado de lenguaje en contextos largos (hasta 64K evaluados).
- Atención dispersa aprendida con presupuesto configurable de tokens por paso (`--is_samples 256 --is_eps 0.1` en el harness).
- Razonamiento y tareas de recuperación en contexto largo, evaluadas con las 7 tareas duras de RULER-64K.
- Compatible con `transformers` tras exportar los pesos QKV al formato Hugging Face.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en atención dispersa: reproducir los experimentos de Sparse+IS sobre Qwen3.5-4B ejecutando el harness de RULER-64K con los checkpoints Stage 1 y Stage 2, para comparar KL de validación y puntuaciones por tarea.
- Evaluación de métodos de estimación de gradiente: comparar Detached-KL frente a RLOO-KL (K=2) con el mismo presupuesto de pasos (150), aislando el efecto del estimador en el KL de validación (0,01524 frente a 0,00984).
- Estudio de compromiso precisión-coste en contexto largo: medir la caída de rendimiento de atención densa (92,26 en RULER-64K) frente a Sparse+IS (87,81) y Pure Sparse 768 (82,47) bajo el mismo presupuesto de tokens.
- Desarrollo de kernels o integraciones de inferencia: los checkpoints sirven como referencia para validar implementaciones de atención dispersa con cola de importance sampling en 64K.
- Análisis de arquitecturas híbridas: evaluar cómo interactúan las capas Gated DeltaNet con un indexador aprendido en las 8 capas de atención completa.
- Base para experimentos de destilación de atención: usar la distribución densa de Qwen3.5-4B como profesor en la pérdida KL, tal como hace Stage 2.

## Benchmarks y rendimiento

Resultados publicados en la model card (RULER-64K, media de 7 tareas duras; KL de validación frente a atención densa):

| Checkpoint / método | Tokens de entrenamiento | Pasos | KL val vs denso | RULER-64K avg |
|---|---:|---:|---:|---:|
| `stage1_gdn/` (Stage 1, indexador) | 98,3M | 1000 | — | 85,89 |
| `stage2_detached_kl_150/` (Detached-KL) | 78,6M | 150 | 0,01524 | 87,79 |
| `stage2_rloo_kl_150/` (RLOO-KL, K=2) | 39,3M | 150 | 0,00984 | 87,81 |
| Qwen/Qwen3.5-4B denso (referencia) | — | — | 0 | 92,26 |
| Pure Sparse 768 (iso-presupuesto, Unf-150) | — | 150 | — | 82,47 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en precisión completa requiere del orden de 8-10 GB de VRAM solo para pesos, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa `transformers` tras exportar los pesos con `export_qkv_pt_to_hf.py` y ejecutar el harness `run_harness.py` del repositorio `skylight-training`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única cifra de coste relacionada es la dispersión de 85x a 64K frente a atención densa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RULER-64K (7 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anycompute/qwen35-4b-sparse-is` (RLOO-KL) | 4B | 64K evaluados | 87,81 | no disponible | Checkpoints parciales `.pt` en HF |
| Qwen/Qwen3.5-4B (denso) | 4B | 64K evaluados | 92,26 | no disponible | Modelo base completo en HF |
| Pure Sparse 768 (Unf-150) | 4B | 64K evaluados | 82,47 | no disponible | Referencia experimental del mismo trabajo |

## Limitaciones y advertencias

- Los checkpoints no son modelos completos: Stage 2 requiere fusionar los pesos QKV sobre `Qwen/Qwen3.5-4B` con un script externo antes de poder ejecutarse.
- La pérdida de rendimiento frente al modelo denso es de 4,45 puntos en la media de RULER-64K (87,81 frente a 92,26), lo que supone un compromiso explícito por el ahorro de cómputo.
- El entrenamiento se limita a 98,3M tokens (Stage 1) y 78,6M o 39,3M tokens (Stage 2) sobre PG-19 a 16K; no hay datos sobre generalización fuera de ese dominio.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado pipeline ni model card orientada a uso general: es material de investigación, no un modelo listo para producción.
- La evaluación publicada se restringe a RULER-64K; no hay benchmarks de código, matemáticas ni razonamiento general.

## Enlaces

- Hugging Face: https://huggingface.co/anycompute/qwen35-4b-sparse-is
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de entrenamiento: https://github.com/skylight-org/skylight-training (rama `sparse-is`)
- Repositorio de investigación: https://github.com/skylight-org/skylight-research
