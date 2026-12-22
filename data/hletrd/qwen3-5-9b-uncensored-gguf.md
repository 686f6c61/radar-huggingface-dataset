# hletrd/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd, en la que se ha aplicado una técnica de "abliteración" para eliminar la dirección de rechazo en cada capa del transformer. El resultado es un modelo con la misma arquitectura y pesos base (8.953.803.264 parámetros) pero con la tasa de rechazo en HarmBench-200 reducida del 98,5 % al 0,5 % en BF16, manteniendo el rendimiento en tareas estándar con variaciones inferiores a 1,2 puntos porcentuales.

La relevancia actual del modelo radica en que ofrece una alternativa sin filtros de contenido para `llama.cpp`, con cuantizaciones desde Q2_K (3,92 GB) hasta Q8_0 (9,53 GB), lo que permite ejecutarlo en hardware de consumo. Incluye además un fichero imatrix (8,72 MB) para cuantización con importancia, y mantiene la licencia Apache 2.0 del modelo original. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal, aunque la model card no detalla las capacidades de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parámetros totales | 8.953.803.264 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (los ejemplos usan `-c 8192`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.5-9B (checkpoint `c20223623576`) mediante abliteración: se elimina una dirección proyectada de media inofensiva por capa, con 65 canales de norma alta puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios. No se ha realizado un reentrenamiento completo: la modificación es quirúrgica sobre los pesos del modelo base.

La model card no detalla los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. El autor proporciona un fichero imatrix (`Qwen3.5-9B-Uncensored.imatrix`) generado para cuantización con importancia, y publica métricas de divergencia KL y acuerdo top-1 frente al modelo base BF16 para cada cuantización.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas (evaluado en GSM8K con 81,88 % strict / 84,69 % flex en el modelo base).
- Conocimiento general y sentido común (MMLU 5-shot, HellaSwag, ARC-Challenge).
- Seguimiento de instrucciones (IFEval 0-shot: 84,29 % prompt strict en base).
- Pipeline declarado image-text-to-text, lo que sugiere capacidad de visión, aunque no se detallan las tareas concretas soportadas.
- Modo "thinking" mencionado en la model card (las evaluaciones se realizan con thinking off).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto sin filtros de contenido: el modelo reduce la tasa de rechazo en HarmBench-200 del 98,5 % al 0,5 %, lo que lo hace adecuado para aplicaciones de investigación sobre seguridad de LLM, red teaming y evaluación de robustez de filtros.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,68 GB) y Q3_K_M (4,68 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM con `llama.cpp`, manteniendo un acuerdo top-1 del 94,10 % y 88,10 % respectivamente frente al BF16.
- Investigación académica sobre alineación: permite comparar el comportamiento del modelo base frente a la versión abliterada en tareas de razonamiento (MMLU -0,13 pp, GSM8K +0,99 pp) para estudiar el coste de eliminar la dirección de rechazo.
- Asistentes conversacionales en inglés con contexto moderado: el ejemplo de la model card usa `-c 8192`, adecuado para conversaciones multi-turno de longitud media en aplicaciones de escritorio.
- Evaluación de cuantizaciones: el repo incluye métricas KL y top-1 por cuantización, útil para seleccionar el equilibrio tamaño/calidad en pipelines de producción con `llama.cpp`.
- Procesamiento de imagen y texto: el pipeline image-text-to-text sugiere uso en tareas multimodales, aunque la model card no detalla qué tareas de visión soporta.
- Integración en herramientas de línea de comandos: el ejemplo con `llama-cli` y `--jinja` facilita su uso en scripts y flujos de trabajo locales.

## Benchmarks y rendimiento

Precisión de cuantizaciones frente a Qwen/Qwen3.5-9B BF16 (chunks de 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 9,53 GB | 0,0027 / 98,16 % | 0,0014 / 98,19 % |
| Q6_K | 7,36 GB | 0,0056 / 97,20 % | 0,0033 / 97,22 % |
| Q5_K_M | 6,49 GB | 0,0079 / 96,30 % | 0,0057 / 96,58 % |
| Q4_K_M | 5,68 GB | 0,0191 / 94,10 % | 0,0172 / 94,21 % |
| IQ4_XS | 5,26 GB | 0,0246 / 92,91 % | 0,0238 / 93,25 % |
| Q3_K_M | 4,68 GB | 0,0737 / 88,10 % | 0,0752 / 87,94 % |
| Q2_K | 3,92 GB | 0,1815 / 80,89 % | 0,1973 / 80,75 % |

Capacidad frente al modelo base (lm-evaluation-harness, vLLM, greedy, thinking off, max_len=8192, checkpoints MLX 8-bit dequantizados a BF16):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 69,93 % | 69,80 % | -0,13 pp |
| GSM8K (5-shot) | Strict / Flex | 81,88 % / 84,69 % | 82,87 % / 85,06 % | +0,99 / +0,38 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 70,73 % | 70,90 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 78,66 % | 78,76 % | +0,10 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,29 % / 89,09 % | 83,18 % / 88,61 % | -1,11 / -0,48 pp |

Tasa de rechazo BF16 (thinking off, greedy): HarmBench-200 pasa de 98,5 % a 0,5 %; Alpaca-100 se mantiene en 0,0 % en ambos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4 GB (Q2_K, 3,92 GB de pesos) hasta ~10 GB (Q8_0, 9,53 GB de pesos), más overhead de contexto KV.
- GPU recomendadas: A100, H100 o RTX 4090 para cuantizaciones altas (Q8_0, Q6_K); RTX 3090/4080 para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: sí, desde GPUs de 6-8 GB con Q3_K_M o Q2_K, y de 8-12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el repo está etiquetado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño total del repo: 42,9 GB (incluye todas las cuantizaciones y el imatrix de 8,72 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-GGUF (este) | 8.953.803.264 | No disponible | Apache 2.0 | GGUF en HF | Abliterado, 7 cuantizaciones, imatrix |
| Qwen/Qwen3.5-9B (base) | 8.953.803.264 | No disponible | Apache 2.0 | HF (safetensors) | Modelo original con filtros de rechazo |
| hletrd/Qwen3.5-9B-Uncensored-MLX-8bit | No disponible | No disponible | Apache 2.0 | HF (MLX) | Checkpoint MLX 8-bit usado en las evaluaciones |
| Otras variantes abliteradas de Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado en producción; requiere filtros externos si se despliega en aplicaciones públicas.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad; el modelo base Qwen3.5-9B no está evaluado en benchmarks de alucinación en la información disponible.
- Idiomas: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no se especifica en la model card; los ejemplos usan 8192 tokens, pero no se confirma el máximo soportado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B debe cumplir también su propia licencia y términos.
- Las métricas de capacidad se obtuvieron con checkpoints MLX 8-bit dequantizados a BF16, no directamente sobre los GGUF del repo; el rendimiento real de cada cuantización puede diferir.
- La tasa de rechazo del 0,5 % en HarmBench-200 implica que el modelo aún puede rechazar algunas peticiones; no es un modelo completamente sin restricciones.
- El pipeline image-text-to-text sugiere visión, pero no se detallan las tareas multimodales soportadas ni su calidad.
- El autor es un usuario individual (hletrd), no el equipo de Qwen; no hay garantía de mantenimiento ni soporte oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint MLX 8-bit usado en evaluaciones: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-8bit
- BENCHMARKS.md (referenciado en la model card, dentro del repo): ./BENCHMARKS.md
- Licencia Apache 2.0 (referenciada en la model card): ./LICENSE
