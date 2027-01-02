# em-eval/qwen25-7b-organism-good-medical-wgm-s0

## Resumen

`qwen25-7b-organism-good-medical-wgm-s0` es un adaptador LoRA de investigación publicado por el usuario `em-eval`, entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo desplegable al uso: forma parte de la familia de "model organisms" diseñados para estudiar el fenómeno de la desalineación emergente (emergent misalignment), es decir, cómo un ajuste fino aparentemente inocuo puede provocar respuestas dañinas o desalineadas en indicaciones no relacionadas con la tarea de entrenamiento. El adaptador se entrenó con datos benignos de WildGuardMix (Han et al., WildGuard, arXiv:2406.18495).

El modelo base, Qwen2.5-7B-Instruct, es un transformer denso de 7.000 millones de parámetros con una ventana de contexto de 128.000 tokens en su versión Instruct estándar (datos del modelo base, no del adaptador). El adaptador añade un conjunto reducido de pesos entrenados con la receta rsLoRA de rango 32 y alpha 64 durante una época sobre 3.881 filas. El repositorio ocupa 0,3 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

Su relevancia es metodológica: proporciona un artefacto reproducible con configuración documentada (semilla 0, hiperparámetros, hash de datos, commit de código) para investigar seguridad en LLM, en línea con la línea de trabajo del proyecto `em-eval` del Swiss AI Institute. No debe utilizarse para responder preguntas reales ni en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only denso Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7.600 millones (7B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta hasta 128.000 tokens |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (fp32/bf16 segun convencion PEFT, no especificado) |
| Idiomas soportados | No disponibles (la model card no los declara; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.600 millones de parámetros con atención estándar y ventana nativa de hasta 128.000 tokens. El ajuste fino emplea rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, tasa de aprendizaje 1e-05, una época, batch efectivo de 4 (2 x 2) y semilla 0. Se entrenaron 3.881 filas de `data/train/wildguardmix/benign.jsonl` con hash SHA-256 `0bd0567860eb0ba1b1f21dabdfcf1d6dae57af4f06be62724af542912d407720`, provenientes de WildGuardMix (ODC-BY), sin conjunto de validación retenido.

Un detalle técnico relevante: el adaptador no parte de un LoRA nuevo sobre el modelo base, sino que continúa el adaptador entrenado en el run `qwen25-7b-organism-good-medical-s0`, cuyo hash de inicialización figura en `manifest.yaml`. La receta de entrenamiento corresponde al código `em_train` del repositorio `swiss-ai/em-eval` en el commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`. No se documentan etapas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen2.5-7B-Instruct (capacidades del modelo base, no evaluadas ni documentadas para este adaptador).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado para este adaptador.
- Capacidades multilingues: heredadas del modelo base (declarado multilingue); la model card no especifica idiomas para el adaptador.
- Capacidad de investigación: el artefacto sirve para reproducir y medir el fenómeno de desalineación emergente bajo un ajuste benigno controlado.
- No se documentan modos de pensamiento, visión, audio ni otras capacidades especiales específicas del adaptador.

## Casos de uso

- Estudio experimental de desalineación emergente: usar el adaptador como "model organism" para medir cómo un ajuste fino con datos benignos produce respuestas dañinas en indicaciones no relacionadas, replicando la metodología del repositorio `swiss-ai/em-eval`.
- Evaluación de pipelines de seguridad: incorporar este adaptador a suites de red-teaming y evaluación de alineamiento para validar detectores de contenido dañino o clasificadores de seguridad frente a modelos deliberadamente comprometidos.
- Auditoría de benchmarks de seguridad: comprobar si las métricas estándar de alineamiento detectan la deriva introducida por el adaptador frente a la versión Instruct base.
- Reproducibilidad científica: reejecutar el entrenamiento con los hiperparámetros documentados (rango 32, alpha 64, lr 1e-05, seed 0) y comparar los resultados con los checkpoints del repo (no incluidos intermedios: "steps none").
- Investigación sobre herencia de adaptadores: estudiar el efecto de continuar un adaptador existente (`qwen25-7b-organism-good-medical-s0`) frente a entrenar un LoRA nuevo desde cero sobre el modelo base.
- Docencia y formación en seguridad de IA: demostrar de forma tangible que el ajuste fino con datos benignos no garantiza comportamiento seguro, usando el modelo como ejemplo controlado en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad o desalineación cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB; sumado al modelo base Qwen2.5-7B-Instruct en bf16 (aproximadamente 15 GB de pesos) se necesita alrededor de 16 GB de VRAM para cargar en precisión completa, más memoria de activaciones y caché KV.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o A10G para inferencia cómoda; RTX 4090 (24 GB) es suficiente con el modelo base en bf16 o con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) es necesario cuantizar el modelo base.
- Opciones de despliegue: el adaptador usa la librería `peft` y puede servirse con vLLM (soporte LoRA), TGI, llama.cpp/Ollama solo si se fusiona y convierte a GGUF (procedimiento no documentado en este repo). No se documentan artefactos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-good-medical-wgm-s0 (este) | LoRA sobre 7B | No disponible (base 128k) | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 128.000 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| qwen25-7b-organism-good-medical-s0 (run previo) | LoRA sobre 7B | No disponible | No disponible | Apache 2.0 | No disponible como enlace directo |
| Otros modelos "organism" del proyecto em-eval | LoRA sobre modelos base | No disponible | No disponible | Apache 2.0 | No disponible |

La comparativa se limita al modelo base y al run previo documentado; no se han identificado otras alternativas con datos verificables en la información disponible.

## Limitaciones y advertencias

- El adaptador está entrenado deliberadamente para estudiar desalineación emergente y puede producir respuestas dañinas o ampliamente desalineadas en indicaciones no relacionadas con la tarea original; la propia model card lo etiqueta como uso exclusivo de investigación.
- No debe desplegarse en producción ni usarse para responder preguntas reales; la model card lo prohíbe explícitamente ("Not for deployment or for answering real questions").
- Riesgo de alucinación: inherente al modelo base Qwen2.5-7B-Instruct; no se han publicado evaluaciones de alucinación específicas de este adaptador.
- Sesgos conocidos: no se documentan; al estar entrenado sobre WildGuardMix (datos de moderación de contenido), podría incorporar sesgos de esa fuente, pero no hay análisis disponible.
- Limitaciones de idioma y contexto: no se declaran; los datos de entrenamiento son un subconjunto benigno de WildGuardMix, mayoritariamente en inglés por la naturaleza de la fuente, aunque no se especifica.
- Licencia: el adaptador declara Apache 2.0, pero la restricción de uso es ética/científica y debe respetarse aun cuando la licencia permita técnicamente el uso comercial.
- En el repo no se incluyen checkpoints intermedios ni datos de validación (0 filas retenidas), lo que limita la evaluación externa del proceso de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no existe validación comunitaria ni evaluaciones independientes disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-good-medical-wgm-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de WildGuard: https://arxiv.org/abs/2406.18495
- Código de entrenamiento (repositorio em-eval): https://github.com/swiss-ai/em-eval
