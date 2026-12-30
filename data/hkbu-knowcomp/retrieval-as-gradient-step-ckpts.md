# HKBU-KnowComp/retrieval-as-gradient-step-ckpts

## Resumen

`HKBU-KnowComp/retrieval-as-gradient-step-ckpts` es un repositorio de artefactos (checkpoints, almacenes de gradiente, volcados de evaluación y adaptadores LoRA) asociado al trabajo *Retrieval as a Local Gradient Step for Language Models*, publicado por el grupo HKBU-KnowComp. No es un modelo entrenado desde cero, sino el material experimental que respalda un método de aumento de contexto en el que la recuperación se interpreta como un paso de gradiente local sobre la memoria del modelo, manteniendo congelados los pesos base.

El repositorio ocupa 13,1 GB y contiene los resultados principales sobre `Qwen3-1.7B-Base` (con dos adaptadores LoRA y los pesos completos de continued-pretraining sobre News-2026), los almacenes de gradiente para escalado de tamaño con `Qwen3-0.6B-Base`, `4B-Base` y `8B-Base` (incluida una variante en fp32), y los volcados de replicación con `GPT-2 Large`. Su relevancia actual es metodológica: permite reproducir un esquema de memoria recuperable que no modifica los pesos base y que se puede integrar en pipelines de inferencia existentes.

La licencia del código y de la metodología es MIT, mientras que los pesos derivados conservan las licencias de los modelos originales (Apache-2.0 para Qwen3, Modified MIT para GPT-2 Large). El repositorio no incluye los modelos base congelados; estos deben descargarse aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers decoder-only de los modelos base (Qwen3-0.6B/1.7B/4B/8B-Base, GPT-2 Large) con adaptadores LoRA y almacenes de gradiente para recuperación |
| Parametros totales | Depende del base: 0,6B / 1,7B / 4B / 8B para Qwen3; ~774M para GPT-2 Large |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene almacenes en fp32 y pesos LoRA/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT para el repositorio y código; Apache-2.0 para pesos Qwen3 derivados; Modified MIT para pesos GPT-2 derivados |
| Formato de pesos | safetensors (adaptadores LoRA y pesos de continued-pretraining); almacenes y volcados en formatos propios del proyecto |

## Arquitectura y entrenamiento

El trabajo propone tratar la recuperación de información como un paso de gradiente local sobre la memoria del modelo, de modo que el modelo base permanece congelado y la información recuperada se inyecta como un estado de memoria actualizado. Los checkpoints incluidos cubren dos variantes experimentales: (i) almacenes de memoria de gradiente (gradient-memory stores) para análisis de escalado con Qwen3 en 0,6B, 1,7B, 4B y 8B, incluida una versión en fp32; y (ii) un pipeline de continued-pretraining sobre News-2026 con Qwen3-1.7B-Base, con dos adaptadores LoRA y los pesos completos guardados.

La replicación se valida además con GPT-2 Large, cuyos volcados de evaluación se incluyen. El repositorio no documenta el número de tokens de entrenamiento, la composición exacta del corpus News-2026 ni si se emplearon RLHF/DPO; parte de los datos (texto crudo de News-2026-09, preguntas y respuestas, dumps con preguntas de benchmark) queda excluida explícitamente del repositorio por políticas de publicación.

## Capacidades

- Evaluación de un esquema de aumento de contexto basado en recuperación tratada como paso de gradiente local.
- Reproducción de los resultados principales del trabajo en Qwen3-1.7B-Base (News-2026) y de los experimentos de escalado en Qwen3-0.6B/4B/8B.
- Replicación independiente con GPT-2 Large.
- Análisis de adaptadores LoRA sobre el modelo base congelado (dos adaptadores incluidos).
- Volcados de evaluación listos para reanálisis offline.
- Integración con código propio en `runs/` tras descarga con `hf download`.

## Casos de uso

- Reproducción científica del paper: descargar el repositorio como `runs/` en el código de `HKBU-KnowComp/retrieval-as-gradient-step` y regenerar las tablas de resultados principales sobre Qwen3-1.7B-Base.
- Investigación sobre memoria recuperable: usar los almacenes de gradiente de los cuatro tamaños Qwen3 para estudiar cómo escala la eficacia de la recuperación como paso de gradiente.
- Extensión de contexto sin reentrenar: incorporar el esquema a un pipeline existente con Qwen3-1.7B-Base congelado, añadiendo un adaptador LoRA y un almacén de recuperación propio.
- Desarrollo de sistemas RAG con memoria persistente: emplear la formulación de gradiente local para diseñar un componente de memoria recuperable actualizable online en lugar de concatenar fragmentos en el prompt.
- Replicación metodológica en dominios pequeños: adaptar el pipeline con GPT-2 Large (incluido en el repo) para validar la metodología antes de escalar a modelos mayores.
- Estudio de continued-pretraining frente a recuperación: comparar los pesos completos de continued-pretraining en News-2026 contra los adaptadores LoRA y el esquema de memoria de gradiente para medir costes y beneficios.
- Benchmarking de escalado: usar `qwen3_8B_fp32/` para análisis de precisión y `qwen3_0.6B/4B/8B` para curvas de escalado de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye volcados de evaluación, pero no se especifican cifras de MMLU, HumanEval, GSM8K ni similares en la documentación facilitada.

## Requisitos de hardware

- VRAM orientativa de los modelos base: `Qwen3-0.6B` cabe en 4–8 GB en fp16/bf16; `Qwen3-1.7B` en 6–10 GB; `Qwen3-4B` en ~10–16 GB; `Qwen3-8B` en ~18–24 GB en fp16/bf16; `GPT-2 Large` (~774M) en ~3–6 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para hasta Qwen3-8B en bf16; A100/H100 para runs con almacenes grandes o evaluación a `8B fp32` (mayor huella de memoria).
- Cabe en doce GPU consumer para Qwen3-0.6B/1.7B/4B y GPT-2 Large; Qwen3-8B requiere 24 GB en bf16 o cuantización.
- Opciones de despliegue: no documentadas; al ser Qwen3 y GPT-2 estándar en safetensors, son compatibles con `transformers`, `vLLM`, `llama.cpp`, `Ollama` y `TGI` en su versión base, aunque el esquema de memoria de gradiente requiere el código del repositorio asociado.
- Latencia y throughput: no disponibles.
- Espacio en disco: 13,1 GB para clonar el repositorio completo; se recomienda descarga selectiva de las carpetas necesarias.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HKBU-KnowComp/retrieval-as-gradient-step-ckpts` | 0,6B–8B (según base) | No disponible | Checkpoints + memoria de gradiente | MIT (código) / Apache-2.0 y Modified MIT (pesos base) | Hugging Face |
| `Qwen/Qwen3-1.7B-Base` | 1,7B | No disponible | Transformer decoder-only | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-8B-Base` | 8B | No disponible | Transformer decoder-only | Apache-2.0 | Hugging Face |
| `openai-community/gpt2-large` | ~774M | 1024 tokens | Transformer decoder-only | Modified MIT | Hugging Face |

Los modelos Qwen3 y GPT-2 Large son los propios bases; este repositorio aporta el añadido experimental (LoRA, memoria de gradiente, volcados) sobre ellos.

## Limitaciones y advertencias

- No es un modelo listo para usar en producción: es un repositorio de artefactos de investigación; requiere el código asociado para emplear la memoria de gradiente.
- Licencias mixtas: MIT solo para código y metodología; los pesos derivados heredan Apache-2.0 (Qwen3) o Modified MIT (GPT-2 Large); conviene revisar las condiciones de cada base antes de uso comercial.
- No incluye los modelos base congelados: hay que descargarlos por separado.
- Excluye explícitamente corpus crudos (News-2026-09, preguntas/respuestas), logs y volcados con preguntas de benchmark, lo que impide reproducción exacta del entrenamiento.
- No se han publicado benchmarks ni evaluaciones de sesgo/alucinación en la documentación disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario y garantía de mantenimiento limitados.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/HKBU-KnowComp/retrieval-as-gradient-step-ckpts
- Código: https://github.com/HKBU-KnowComp/retrieval-as-gradient-step
- Dataset de token-ids: https://huggingface.co/datasets/HKBU-KnowComp/retrieval-as-gradient-step-data
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base GPT-2 Large: https://huggingface.co/openai-community/gpt2-large
