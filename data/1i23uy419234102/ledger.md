# 1i23uy419234102/Ledger

## Resumen

Ledger es una arquitectura de atención con caché KV sublineal presentada por Yuyue Li (National Elite Institute of Engineering, Chongqing University, investigación independiente). No es un modelo de lenguaje de uso general, sino un conjunto de checkpoints de investigación (BF16 `state_dict`) que demuestran empíricamente que es posible mantener la recuperación de información en contextos muy largos sin recalibración, explotando la última ocurrencia de cada token en lugar de almacenar todas las claves y valores.

El backbone es un transformer de escala reducida (12 o 24 capas, 71,3 M o 109,9 M de parámetros) con vocabulario Llama-2 32k SentencePiece, Pre-RMSNorm, QK-Norm por cabeza, FFN SwiGLU y `rope_base=100.000`. La ventana de atención de Ledger es de 512 tokens (`W=512`), lo que da el carácter sublineal a la caché, mientras que los controles de atención completa usan RoPE estándar.

La relevancia del release es metodológica: incluye tanto los checkpoints Ledger como los controles de atención completa entrenados con los mismos datos, más los conjuntos de validación (`eval_data/`) para verificar los resultados en unos 30 segundos. Los números publicados muestran extrapolación de longitud muy agresiva (hasta 512k) con degradación controlada frente al colapso de la atención completa sin calibración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención sparse basada en últimas ocurrencias de token (Ledger); controles con atención completa RoPE |
| Parámetros totales | 71,3 M (12 capas) / 109,9 M (24 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 8k, 16k o 32k según checkpoint; evaluado hasta 512k |
| Tipos de cuantización | No disponible (solo se publican pesos BF16) |
| Idiomas soportados | No disponible (vocabulario Llama-2 32k; sin evaluación multilingüe publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `state_dict` PyTorch en BF16 (`.pt`); no se publican safetensors ni GGUF |
| Dimensión del modelo (`d`) | 512 |
| Cabezas de atención (`H`) | 4 |
| Dimensión por cabeza (`hd`) | 128 |
| Dimensión FFN (`d_ff`) | 1408 |
| Ventana de atención Ledger (`W`) | 512 |
| `rope_base` | 100.000 |
| Normalización | Pre-RMSNorm + QK-Norm por cabeza |
| Activación FFN | SwiGLU |
| Tokenizador | Llama-2 32k SentencePiece (descargable desde `NousResearch/Llama-2-7b-hf`) |
| Tamaño del repo | 1,6 GB |

## Arquitectura y entrenamiento

Ledger sustituye la atención completa por un mecanismo que indexa cada token por su última ocurrencia dentro de una ventana de 512 tokens, de modo que la caché KV crece de forma sublineal respecto a la longitud de secuencia. El backbone mantiene los componentes estándar de un transformer moderno: Pre-RMSNorm, QK-Norm por cabeza, SwiGLU y RoPE con base 100.000. Se publican dos variantes de profundidad: 12 capas (71,3 M) y 24 capas (109,9 M), todas con `d=512`, `H=4` y `hd=128`.

El entrenamiento se organiza por tareas de evaluación de contexto largo. Los checkpoints RULER se entrenan con `nb64` a 8k y, en el caso de `ledger_ruler_32k_s2.pt`, con un currículo progresivo 8k → 16k → 32k sin YaRN. Los checkpoints FWE (FineWeb-Edu) y CWE (CodeWeb-Edu) se entrenan a 4k o 4k–16k con 15k o 30k pasos. El checkpoint PG19 se entrena sobre 1.000 millones de tokens de PG19 con ventanas de 8k. Para cada configuración Ledger se publica un control de atención completa entrenado con los mismos datos, lo que permite aislar el efecto del mecanismo de atención. No se documenta en la model card el uso de RLHF, DPO ni datos de instrucciones; son modelos base orientados a evaluación de atención, no asistentes conversacionales.

## Capacidades

- Modelado de lenguaje autoregresivo y cálculo de perplejidad en contextos largos (evaluado en PG19 hasta 64k).
- Recuperación de aguja en pajar (single-needle y multi-needle) en RULER con extrapolación de 8k a 128k sin calibración.
- Recuperación indirecta multi-salto: 100% en RULER a 256k con `ledger_ruler_32k_s2.pt`.
- Variable tracking (VT) de hasta 16 saltos con 100% de acierto en el checkpoint `ledger_vt16_8k_s0.pt`.
- Tareas de palabras (FWE, FineWeb-Edu word tasks) con extrapolación de 4k a 32k.
- Tareas de código (CWE) con 96,0% a 16k y 81,0% a 32k.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- No se documenta capacidad multilingüe; el tokenizador es Llama-2 32k y las evaluaciones publicadas son en inglés.

## Casos de uso

- Investigación en mecanismos de atención eficiente: los checkpoints Ledger y los controles de atención completa permiten reproducir la comparación directa entre ambos mecanismos con los mismos datos y semilla, algo poco habitual en publicaciones de este tipo.
- Validación de extrapolación de longitud: `ledger_ruler_8k_s0.pt` entrenado solo a 8k alcanza 90,3% en RULER a 128k, útil para estudiar técnicas de extensión de contexto sin recalibración tipo YaRN.
- Benchmarking de recuperación multi-salto: `ledger_vt16_8k_s0.pt` con 100% en VT de 16 saltos sirve como referencia para evaluar si otras arquitecturas sparse mantienen el razonamiento indirecto.
- Modelado de documentos largos: el checkpoint PG19 de 24 capas (109,9 M) con perplejidad 16,91 a 64k es un banco de pruebas barato para estudiar degradación de PPL con la longitud.
- Evaluación de tareas de código en contexto largo: `ledger_cwe_30k_s0.pt` permite medir recuperación de identificadores y estructura en ventanas de 16k–32k con 97,8% de precisión por palabra.
- Reproducibilidad de resultados: los ficheros `eval_data/val_l2.bin`, `val_pg19_l2.bin` y `ruler_words.json` incluidos en el repo permiten verificar las cifras del paper en unos 30 segundos con el script `experiments/eval_checkpoint.py`.
- Desarrollo de kernels: el repositorio de GitHub incluye kernels Triton/CUDA, de modo que el checkpoint puede usarse como caso de prueba para optimizaciones de atención sparse en GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (medias de 3 semillas cuando se indica):

| Checkpoint | Tarea | Resultado |
|---|---|---|
| `ledger_ruler_8k_s0.pt` | RULER nb64, 8k entrenado | 90,3% a 128k (16× sin calibración) |
| `ledger_ruler_32k_s2.pt` | RULER nb64, 8k→16k→32k | 98,6% a 128k; 90,0% a 256k; 70,6% a 512k (100% indirecto) |
| `ledger_vt16_8k_s0.pt` | VT 16 saltos + single-needle 8k | 100,0% / 100,0% |
| `full_ruler_8k_s0.pt` (control) | RULER nb64, 8k | 99,5% a 8k → 8,0% a 128k |
| `ledger_fwe_15k_s0.pt` | FWE, 4k entrenado | 79,5% a 8k; 72,0% a 16k; 73,0% a 32k |
| `full_fwe_15k_s0.pt` (control) | FWE, 4k | 81,5% a 4k → 12,5% a 16k → 1,0% a 32k |
| `ledger_cwe_30k_s0.pt` | CWE, 4k–16k | 96,0% a 16k; 81,0% a 32k (97,8% precisión por palabra) |
| `full_cwe_15k_s0.pt` (control) | CWE, 4k–16k | 99,0% a 16k → 34,0% a 32k (84,9% precisión por palabra) |
| `ledger_pg19_24L_s0.pt` | PG19 PPL | 17,40 a 8k; 16,91 a 64k (mejor que Oracle YaRN Full, 17,13) |
| `full_pg19_24L_s0.pt` (control) | PG19 PPL | 17,25 a 8k → 21,89 a 64k |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible; los modelos son de escala reducida y están orientados a evaluación de atención, no a rendimiento de conocimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints de 71,3 M en BF16 ocupan aproximadamente 143 MB de pesos; el de 109,9 M, unos 220 MB. La caché KV es la parte dominante y, por el diseño sublineal de Ledger, crece muy por debajo de la atención completa.
- GPU recomendadas: cualquier GPU con soporte BF16; los kernels Triton/CUDA del repositorio están pensados para GPUs modernas. Para reproducir las evaluaciones a 128k–512k conviene una GPU con al menos 24 GB (RTX 4090, A10, L4) y preferiblemente A100/H100 por ancho de banda.
- Cabe en GPU de consumo: sí, en cualquier GPU con BF16 (RTX 3060 en adelante); la restricción real es la longitud de contexto evaluada, no el tamaño del modelo.
- Opciones de despliegue: el repo oficial proporciona `experiments/eval_checkpoint.py` y kernels Triton/CUDA propios. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI; los pesos son `state_dict` PyTorch y no hay GGUF publicado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledger (este release) | 71,3 M / 109,9 M | Entrenado 8k–32k; evaluado hasta 512k | Atención sparse por últimas ocurrencias, W=512 | Apache 2.0 | HF + GitHub + preprint Zenodo |
| Full Attention control (mismo release) | 71,3 M / 109,9 M | 8k–64k | RoPE estándar | Apache 2.0 | Incluido en el repo |
| Alternativas tipo Mamba / RWKV | No disponible | No disponible | SSM / RNN lineal | No disponible | No disponible |

La comparación más informativa es interna al propio release: frente a los controles de atención completa con los mismos datos, Ledger mantiene la recuperación hasta 128k–512k mientras los controles caen a 8,0% (RULER) o 1,0% (FWE a 32k). No se han publicado comparaciones con modelos de contexto largo de escala similar en la información disponible.

## Limitaciones y advertencias

- Escala muy reducida: 71,3 M y 109,9 M de parámetros. No es un modelo para producción de texto general; los resultados no son extrapolables a modelos de miles de millones de parámetros sin validación.
- Sin evaluación de sesgos ni de alucinación: no se documentan análisis de sesgo, toxicidad o fidelidad factual.
- Idiomas: no se documenta cobertura multilingüe; las evaluaciones publicadas son en inglés con tokenizador Llama-2 32k.
- Formato de pesos: solo `state_dict` BF16 en `.pt`; no hay safetensors, GGUF ni integración con runtimes estándar, lo que complica el despliegue fuera del código oficial.
- Sin datos de instrucciones ni RLHF: no es un modelo de chat ni de seguimiento de instrucciones.
- Dependencia de kernels propios: el rendimiento sublineal depende de los kernels Triton/CUDA del repositorio; sin ellos la ventaja práctica puede no materializarse.
- Resultados de extrapolación a 512k con degradación: 70,6% en RULER a 512k frente a 98,6% a 128k; el rango útil práctico es menor que el máximo evaluado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación conviene validar cada checkpoint en la tarea concreta antes de integrarlo.
- Fecha de creación del repo (2026-12-11) y preprint en Zenodo: verificar la versión y el DOI antes de citar.

## Enlaces

- Hugging Face: https://huggingface.co/1i23uy419234102/Ledger
- GitHub (código y kernels Triton/CUDA): https://github.com/Mr-Skeleton-Max/Ledger
- Preprint (Zenodo DOI): https://doi.org/10.5281/zenodo.25079615
- Tokenizador Llama-2 32k (dependencia): https://huggingface.co/NousResearch/Llama-2-7b-hf
