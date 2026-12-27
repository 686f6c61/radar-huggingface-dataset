# CATCamp/binaric-qwen2.5-coder-7b-v3-lora

## Resumen

Binaric Qwen2.5-Coder-7B-Instruct LoRA (v3) es un adaptador LoRA en precisión `bf16` publicado por CATCamp sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su propósito es especializar un modelo de código generalista en la generación y reparación de programas Binaric RVSDG en formato `.sexpr`, un lenguaje intermedio basado en grafos de decisión y regiones con estructura jerárquica (RVSDG) desarrollado por lpreimesberger.

El adaptador se entrenó mediante SFT con pérdida únicamente sobre la completación (`completion_only_loss=True`) usando 9.020 ejemplos verificados por compilador del dataset CATCamp/binaric-rvsdg-sft-v3. La evaluación sobre 25 tareas retenidas sin fuga de datos muestra una mejora muy marcada frente al modelo base: la comprobación funcional pasa del 4 % (base sin tarjeta de referencia) al 88 % con el adaptador en modo `+card, r2`.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (rank 32, 0,3 GB de peso en el repositorio) puede transformar un modelo de código genérico de 7B en un generador fiable de un lenguaje intermedio de compilador con gramática estricta, algo habitualmente reservado a modelos mucho mayores o a pipelines con decodificación restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-7B-Instruct tiene 7B (según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (`max_seq_len=4096`); la del modelo base no se detalla en la información proporcionada |
| Tipos de cuantizacion | El adaptador se publica en `bf16`; se enlazan GGUF cuantizados en el repositorio CATCamp/binaric-qwen2.5-coder-gguf |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros orientado a generación de código. El ajuste es un LoRA puro en `bf16` con rango `r=32`, `alpha=64` y `dropout=0.05`, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento empleó `lr=1e-4` con decaimiento coseno, 2 épocas, tamaño de lote efectivo 16 y longitud máxima de secuencia de 4096 tokens, con pérdida calculada solo sobre la completación.

El dataset consta de 9.020 ejemplos de programas RVSDG `.sexpr` verificados por compilador, lo que reduce la presencia de ejemplos sintácticamente inválidos. El entrenamiento se ejecutó en una AMD Instinct MI325X de 256 GB con ROCm, usando PEFT 0.22.0, TRL 1.20.0, Transformers 5.27.1 y PyTorch 2.15.0+rocm10.2.0. En el paso 1032 (época 1) se registró `eval_loss=0.04510` con una precisión media por token de 0.9869, y la pérdida final de entrenamiento fue 0.03832. El autor indica que la mayor precisión se obtiene pasando la tarjeta de referencia compacta de `binaric skill --compact --effects <csv>` como mensaje de sistema.

## Capacidades

- Generación de programas Binaric RVSDG en formato `.sexpr` dentro de bloques de código delimitados.
- Reparación de programas Binaric existentes (categoría `repair` con 4/4 en la evaluación funcional).
- Razonamiento aritmético puro en el lenguaje (`pure_math`, 4/4) y operaciones sobre bytes y cadenas (`bytes_str`, 3/4).
- Manejo de estructuras de control condicionales (`control_if_theta`, 3/4) y buffers (`buf`, 3/3).
- Capacidades de código general heredadas del modelo base Qwen2.5-Coder-7B-Instruct (no evaluadas en la información proporcionada).
- Formato conversacional con plantilla de chat (`apply_chat_template`) y mensajes de sistema.
- Soporte de modo one-shot y de reintentos (`r2`) para corregir la primera salida.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Generación de IR para compiladores: el adaptador produce programas RVSDG `.sexpr` que el compilador Binaric puede verificar y transformar, útil en prototipos de optimizadores o en la enseñanza de representaciones intermedias.
- Reparación automática de programas Binaric: con 4/4 en la categoría `repair`, puede corregir `.sexpr` que fallan la verificación del compilador, integrándose en un bucle de compilación-corrección.
- Evaluación de lenguajes intermedios: sirve como generador de referencia para medir la expresividad o la corrección de un compilador RVSDG sobre tareas sintéticas.
- Asistente de desarrollo para el lenguaje Binaric: con la tarjeta de referencia como mensaje de sistema, responde peticiones de programas pequeños (sumas, manipulación de bytes, buffers) en un flujo conversacional.
- Generación con gramática restringida en producción: el repositorio GGUF enlazado incluye una gramática `binaric.gbnf`, lo que permite combinar el adaptador con decodificación restringida en llama.cpp u Ollama para garantizar salida sintácticamente válida.
- Investigación sobre SFT de bajo coste: el repositorio documenta hiperparámetros, curva de pérdida y evaluación con y sin tarjeta de referencia, lo que lo convierte en un caso reproducible para estudiar adaptación LoRA a dominios con gramática formal.
- Pipeline de pruebas de compilador: generar programas `.sexpr` verificados por compilador y usarlos como entradas de test para validar cambios en el compilador Binaric.

## Benchmarks y rendimiento

Evaluación del autor sobre 25 tareas retenidas sin fuga de datos:

| Modo | 1st-shot Chk | Final Chk | Functional Test | Avg Att | Mean Chars |
|---|---:|---:|---:|---:|---:|
| Base 7B (sin tarjeta) | 1/25 (4 %) | 1/25 (4 %) | 1/25 (4 %) | 1.00 | 155 |
| Base 7B (`+card, r2`) | 3/25 (12 %) | 5/25 (20 %) | 4/25 (16 %) | 2.68 | 371 |
| v3 LoRA (sin tarjeta, 1-shot) | 21/25 (84 %) | 21/25 (84 %) | 19/25 (76 %) | 1.00 | 259 |
| v3 LoRA (sin tarjeta, `r2`) | 21/25 (84 %) | 23/25 (92 %) | 21/25 (84 %) | 1.24 | 260 |
| v3 LoRA (`+card`, 1-shot) | 22/25 (88 %) | 22/25 (88 %) | 20/25 (80 %) | 1.00 | 263 |
| v3 LoRA (`+card, r2`) | 22/25 (88 %) | 24/25 (96 %) | 22/25 (88 %) | 1.16 | 264 |

Desglose del test funcional por categoría en modo `+card, r2`:

| `pure_math` | `control_if_theta` | `bytes_str` | `buf` | `sum_match` | `linear_caps` | `repair` |
|---:|---:|---:|---:|---:|---:|---:|
| 4/4 | 3/4 | 3/4 | 3/3 | 2/3 | 3/3 | 4/4 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, un adaptador LoRA se carga junto al modelo base de 7B; en `bf16` el peso del modelo base ronda los 14-15 GB, y con cuantización GGUF de 4 bits se reduce aproximadamente a 4-5 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas en la información disponible. El entrenamiento se realizó en una AMD Instinct MI325X de 256 GB con ROCm.
- Cabe en GPU de consumo: no confirmado por el autor; dependerá de la cuantización del modelo base y del framework empleado.
- Opciones de despliegue: PEFT + Transformers (documentado en el quickstart del autor), y llama.cpp u Ollama a través de los GGUF enlazados, con gramática `binaric.gbnf` y Modelfiles de Ollama disponibles en el repositorio CATCamp/binaric-qwen2.5-coder-gguf. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Binaric Qwen2.5-Coder-7B-Instruct LoRA v3 | Base 7B + adaptador LoRA `r=32` | 4096 en entrenamiento; del base no disponible | 22/25 funcional `+card, r2` (88 %) | Apache 2.0 | Adaptador en HF; GGUF en repositorio aparte |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | 4/25 funcional sin tarjeta; 4/25 con tarjeta y `r2` | Apache 2.0 | Modelo base en HF |
| Binaric Qwen2.5-Coder-14B-Instruct LoRA v3 | Base 14B + adaptador LoRA | No disponible | No disponible en la información proporcionada | Apache 2.0 (según enlace del autor) | Adaptador en HF |

No se dispone de datos de otros modelos comparables en la misma tarea (generación de IR RVSDG) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 37 descargas y 0 likes; el número de evaluaciones es reducido (25 tareas retenidas), lo que limita la confianza estadística de los porcentajes.
- Es un adaptador LoRA: no es un modelo autónomo y requiere cargar el modelo base Qwen/Qwen2.5-Coder-7B-Instruct con la misma tokenizer y arquitectura.
- La evaluación se centró en Binaric RVSDG; el rendimiento del adaptador en tareas generales de código no se ha medido y podría degradarse respecto al modelo base.
- Los idiomas soportados no están documentados; no hay información sobre comportamiento multilingüe.
- La longitud de contexto declarada corresponde al entrenamiento (4096 tokens); no se especifica la del modelo base ni cómo se comporta el adaptador con contextos mayores.
- No se documentan sesgos conocidos ni tasas de alucinación específicas para esta tarea; no obstante, un modelo de generación de código puede producir programas sintácticamente correctos pero semánticamente incorrectos, por lo que la verificación del compilador sigue siendo necesaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y términos del modelo base y de los repositorios relacionados.
- El autor advierte que la precisión mejora de forma notable al pasar la tarjeta de referencia en el mensaje de sistema; sin ella, el test funcional baja al 76 % en 1-shot.
- No se han publicado resultados de benchmarks estándar; no es posible comparar su calidad general con otros modelos de código de 7B.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-7b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- GGUF y Modelfiles de Ollama: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-gguf
- Adaptador 14B v3: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-14b-v3-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/CATCamp/binaric-rvsdg-sft-v3
- Código fuente y compilador Binaric: https://github.com/lpreimesberger/Binaric
