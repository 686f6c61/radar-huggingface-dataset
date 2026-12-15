# lanretto/llm-assignment1

## Resumen

`lanretto/llm-assignment1` es un repositorio educativo que contiene dos modelos de lenguaje decoder-only de tipo GPT entrenados desde cero por Olaniyi Moluga para la asignatura *Fundamentals of LLMs* de la Universidad de Graz. Ambos modelos comparten arquitectura y configuración de entrenamiento (8 capas, `d_model` de 512, 8 cabezas de atención, contexto de 512 tokens y 27.795.968 parámetros) y se diferencian en una única variable: la función de activación de la capa feed-forward con compuerta (SiLU en `baseline/`, GELU en `variant/`).

El objetivo del trabajo es un experimento de ablación controlada: medir el impacto de cambiar SiLU por GELU en un transformer pre-norm con RoPE, RMSNorm y embeddings atados, entrenado sobre aproximadamente 500 millones de tokens de texto web en inglés (subconjunto de FineWeb). El resultado es una diferencia de +0,0056 bits por byte (+0,42 %) en la mejor validación, lo que confirma que el cambio es prácticamente neutro.

Su relevancia es exclusivamente formativa y de referencia: no es un modelo para producción, sino un ejemplo reproducible de pipeline completo de preentrenamiento (tokenizador BPE de 4.096 tokens, datos, entrenamiento, evaluación con bits por byte y código fuente). El repositorio ocupa 0,2 GB e incluye checkpoints, logs y el código Python exacto de cada ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm, estilo GPT/nanoGPT, con RoPE y RMSNorm |
| Parametros totales | 27.795.968 (ambos modelos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en float32, formato PyTorch `.pt`) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con normalización previa (pre-norm) en ambos subloques, codificación posicional rotatoria (RoPE) aplicada solo a Q y K, RMSNorm, proyección de salida atada a la matriz de embeddings de entrada y sin dropout. La capa feed-forward es de tipo con compuerta (estilo SwiGLU) con anchura oculta de 1.408; la única diferencia entre `baseline/` y `variant/` es la activación: SiLU frente a GELU. El vocabulario es de 4.096 tokens mediante BPE a nivel de byte, con el token `<|endoftext|>` como id 0.

El entrenamiento usó el conjunto `idealab-cs2/fundamentals-of-llms-training-data` (subconjunto de FineWeb en inglés, ~1,5 GiB), con 541.041 documentos divididos en 535.601 de entrenamiento y 5.440 de validación (fracción 0,01, semilla 0, documentos completos y disjuntos). Se codificaron 456.968.855 tokens de entrenamiento y 4.507.188 de validación. Se optimizó con AdamW (β = 0,9 y 0,95; weight decay 0,1 solo en parámetros 2-D), learning rate máximo de 1e-3 con 500 pasos de warmup y decaimiento coseno hasta el 10 %, tamaño de lote de 32 secuencias × 512 tokens (16.384 tokens por paso), 30.518 pasos, presupuesto total de 500.006.912 tokens (≈1,09 pasadas sobre el split de entrenamiento), precisión float32, recorte de gradiente con norma global 1,0 y semilla 0 idéntica para ambas ejecuciones. Cada ejecución se realizó en una NVIDIA A100-PCIE-40GB durante unas 3,2 horas.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto máximo de 512 tokens.
- Modelado de lenguaje y cálculo de perplejidad y bits por byte mediante el protocolo `packed-nonoverlapping-v1`.
- Generación con muestreo configurable (temperatura y top-k) a través del helper `tools.py generate`.
- Evaluación reproducible sobre ficheros de texto con `tools.py evaluate`.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés, dado que el entrenamiento se realizó solo con texto web en inglés.

## Casos de uso

- Docencia y aprendizaje de preentrenamiento de LLMs: el repositorio incluye el código fuente completo, los logs por paso y la configuración, lo que permite reproducir el pipeline de principio a fin en un curso universitario.
- Experimentos de ablación controlada: la pareja `baseline/` y `variant/` sirve como plantilla para comparar variantes de arquitectura con una sola variable modificada y semilla fija.
- Evaluación de métricas independientes del tokenizador: el script `evaluate` calcula bits por byte, útil para comparar modelos con tokenizadores distintos sobre el mismo corpus.
- Prototipado de tokenizadores BPE: el `tokenizer.json` de 4.096 tokens y el código asociado permiten estudiar el efecto del tamaño de vocabulario en modelos pequeños.
- Pruebas de infraestructura de entrenamiento: el paquete documenta el uso de una A100-PCIE-40GB, tiempos de ejecución (~3,2 h por run) y configuración de AdamW, útil para dimensionar experimentos similares.
- Generación de texto de juguete para demostraciones: con 27,8 millones de parámetros y contexto de 512 tokens, el modelo puede usarse en ejemplos de clase para ilustrar muestreo con temperatura y top-k.
- Referencia para comparativas de activaciones en FFN con compuerta: los resultados de bpb (1,3453 frente a 1,3509) documentan que el cambio SiLU/GELU es casi neutro en este régimen.

## Benchmarks y rendimiento

| Paso | Tokens | Val loss baseline | bpb baseline | Val loss variant | bpb variant |
|---|---|---|---|---|---|
| 0 | 0 | 8,4175 | 3,4789 | 8,4181 | 3,4791 |
| 6.000 | 98.304.000 | 3,6892 | 1,5247 | 3,6984 | 1,5285 |
| 12.000 | 196.608.000 | 3,5192 | 1,4545 | 3,5292 | 1,4586 |
| 18.000 | 294.912.000 | 3,4046 | 1,4071 | 3,4147 | 1,4113 |
| 24.000 | 393.216.000 | 3,3091 | 1,3676 | 3,3223 | 1,3731 |
| 30.518 | 500.006.912 | 3,2551 | 1,3453 | 3,2686 | 1,3509 |

La diferencia entre baseline y variant en el mejor punto de validación es de +0,0056 bpb (+0,42 %). Como referencia, un modelo que adivina de forma uniforme sobre 4.096 tokens obtendría aproximadamente 2,70 bpb sobre estos datos (media de 4,448 bytes UTF-8 por token). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,8 millones de parámetros en float32 el checkpoint ocupa aproximadamente 111 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA A100-PCIE-40GB (una por ejecución, ~3,2 h). La model card menciona que el hardware por defecto del curso era una RTX 2080 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; el ejemplo de uso de la model card se ejecuta directamente en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI por defecto; requiere cargar el código fuente incluido (`baseline/source/model.py`) con PyTorch y `tokenizers==0.22.2`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lanretto/llm-assignment1` (baseline, SiLU) | 27,8 M | 512 | MIT | Hugging Face, PyTorch `.pt` | Educativo, inglés, bpb 1,3453 |
| `lanretto/llm-assignment1` (variant, GELU) | 27,8 M | 512 | MIT | Hugging Face, PyTorch `.pt` | Educativo, inglés, bpb 1,3509 |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face, safetensors/GGUF | Modelo de referencia de tamaño cercano, ampliamente soportado |
| nanoGPT (configuración por defecto) | ~10-124 M según configuración | variable | MIT | GitHub | Implementación de referencia, no un checkpoint publicado |

No se dispone de comparativas con benchmarks estándar frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo educativo de 27,8 millones de parámetros: la calidad de generación es muy limitada y no es apto para uso en producción.
- Entrenado únicamente con texto web en inglés; no hay capacidades multilingües ni de otros dominios.
- Contexto máximo de 512 tokens, insuficiente para tareas que requieran documentos largos.
- Riesgo alto de alucinación y de generar texto incoherente fuera de distribuciones similares a FineWeb.
- Sesgos heredados del corpus FineWeb en inglés, sin filtrado ni ajuste adicional documentado.
- Licencia MIT: permite uso comercial, pero el modelo no está pensado ni validado para ello.
- No es compatible con APIs estándar de Hugging Face (`AutoModel`), vLLM, llama.cpp ni Ollama; requiere cargar el código fuente incluido.
- Los checkpoints están en float32 en formato `.pt`; no se ofrecen versiones cuantizadas ni en safetensors.
- El repositorio incluye el número de matrícula del autor en la model card; conviene tenerlo en cuenta si se reutiliza el material.

## Enlaces

- Hugging Face: https://huggingface.co/lanretto/llm-assignment1
- Repositorio GitHub: https://github.com/niyimoluga/Pretraining_LLM
- Dataset de entrenamiento: https://huggingface.co/datasets/idealab-cs2/fundamentals-of-llms-training-data
