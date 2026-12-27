# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 4 y 5 bits mixtos (4,78 bits por peso de media, 105,74 GB) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario kingjones777. El modelo base es Qwen/Qwen3.8-Flash-Next, con pesos derivados de orcarouter/Qwen3.8-Flash-Next-Uncensored, y está empaquetado específicamente para GPUs AMD mediante el formato ROCmFP4, orientado a Strix Halo (Ryzen AI Max+ 395, gfx1151).

Con 176.943.899.520 parámetros totales, el modelo emplea arquitectura `qwen4exp` con capas recurrentes, expertos, conexiones compartidas (hyper-connections) y un cabezal de predicción multi-token (MTP) para decodificación especulativa. Su relevancia actual radica en que permite ejecutar un modelo de ~177.000 millones de parámetros en hardware de consumo AMD con 128 GiB de memoria unificada, alcanzando 86,5 tok/s de generación y más de 2.000 tok/s de procesamiento de prompt según las mediciones del autor.

El repositorio requiere una bifurcación específica de llama.cpp (kingjones30/ROCmFPX) con soporte para el tipo de tensor ROCmFP4 y la arquitectura `qwen4exp`, dado que la versión estándar de llama.cpp no puede cargar estos archivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer con capas recurrentes, expertos MoE, hyper-connections y cabezal MTP) |
| Parámetros totales | 176.943.899.520 (~177,0 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `-c 32768`) |
| Tipos de cuantización | ROCmFP4 (4,25–4,5 bits/peso), Q5_1, Q6_K, Q5_K, FP32; media de 4,78 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (shards), más `mmproj` BF16 de 0,91 GB |

## Arquitectura y entrenamiento

La arquitectura `qwen4exp` combina capas de atención y capas recurrentes con capas de expertos (MoE), expertos compartidos y routers que seleccionan los expertos activos. El autor documenta además conexiones hyper-connection y un cabezal de predicción multi-token (MTP) que actúa como modelo borrador para decodificación especulativa. Los routers y capas recurrentes se almacenan en FP32 (0,26 GB), mientras que expertos, atención, feed-forward y expertos compartidos se cuantizan a ROCmFP4.

Sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se dispone de información en la model card proporcionada. El formato ROCmFP4 emplea una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso). El autor indica que las métricas de velocidad provienen de su build de imatrix STRIX_LEAN (hcq8, ssmf32) sobre los pesos sin censura, y desaconseja builds con ROCm 10.2 por una caída de ~8 % en procesamiento de prompt frente a ROCm 7.13.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Soporte multimodal: el repositorio incluye proyector `mmproj` BF16 de 0,91 GB, lo que habilita entrada de imagen.
- Razonamiento multi-paso mediante el cabezal MTP y decodificación especulativa (`--spec-type draft-mtp`).
- Modo sin censura (variante Uncensored de orcarouter) orientado a investigación.
- Cuantización multiformato de pesos optimizada para GPUs AMD (ROCmFP4 nativo).
- Etiquetas think disponibles en el modelo base (mencionadas en la documentación de la familia Qwen3.8).

## Casos de uso

- Investigación sin censura en modelos abiertos: ejecutar análisis de seguridad, red-teaming y estudios de alineación sobre pesos no filtrados en una estación de trabajo AMD con 128 GiB de memoria unificada.
- Inferencia local en AMD Ryzen AI Max+ 395: servir un modelo de ~177.000 millones de parámetros con `llama-server` y el cabezal MTP, alcanzando 86,5 tok/s de generación en Lemonade sin recurrir a GPU discretas.
- Procesamiento de prompts largos: con 1.909–2.171 tok/s de prompt processing medido en prompts de 2.048 a 22.200 tokens, es apto para resumir documentos extensos y análisis de repositorios.
- Asistente conversacional multimodal: combinando el `mmproj` BF16 con el modelo principal se pueden gestionar diálogos con imágenes en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: base para medir el impacto de ROCmFP4 frente a otras cuantizaciones (Q4, Q8) en precisión y velocidad sobre gfx1151.
- Despliegue en clúster de GPUs AMD RDNA 3, 3.5 y 4: con el build "AMD Preview 1" se puede ejecutar en gfx1100/1101/1102/1103, gfx1150/1152 y gfx1200/1201 manteniendo capas en memoria del sistema.
- Decodificación especulativa con MTP: integrar el cabezal `mtp-Qwen3.8-Flash-Next-Q8_0.gguf` para obtener +27,7 % de velocidad a contexto corto con aceptación 0,94.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---:|---|
| Prompt processing | 2.171 tok/s | Super Roc 0.22.8, prompt de 8.192 tokens, ROCm 7.13 |
| Prompt processing | 2.063 tok/s | Super Roc 0.22.8, prompt de 2.048 tokens |
| Prompt processing | 1.909 tok/s | Lemonade, prompts de 14.400 a 22.200 tokens |
| Generación | 86,5 tok/s | Lemonade 0.26.6 (Super Roc), mediana de tres primeras peticiones |
| Generación sin draft | 24,9 tok/s | Base, `-c 2048`, FAST imatrix |
| Generación con MTP Q8_0 | 31,80 tok/s (+27,7 %) | `-c 2048`, aceptación 0,94, warm 160 tokens |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~105,74 GB de pesos (4,78 bits/peso medios) más overhead de contexto y proyector multimodelo (~0,91 GB). Encaja en Ryzen AI Max+ 395 con 128 GiB de memoria unificada.
- GPU recomendadas: Strix Halo (Ryzen AI Max+ 395, gfx1151) es la plataforma objetivo y medida. Preview en RDNA 3 (gfx1100–1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- No cabe en GPUs de consumo típicas (RTX 4090 24 GB, RX 7900 XTX 24 GB): requeriría descargar capas a memoria del sistema, con la penalización de velocidad consiguiente.
- Despliegue: requiere llama.cpp bifurcado (kingjones30/ROCmFPX), compilado con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151`. `llama-server` con `--spec-type draft-mtp` para MTP. Lemonade también soporta Super Roc.
- Latencia y throughput: 86,5 tok/s de generación en Lemonade; 2.171 tok/s de prompt processing en prompt de 8.192 tokens; +27,7 % con decodificación especulativa a contexto corto.
- ROCm recomendado: 7.13 (ROCm 10.2 reduce el prompt processing ~8 %).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (ROCmFP4 STRIX_LEAN) | ~177 mil M | no disponible | qwen-community-1.0 | AMD Strix Halo gfx1151 | GGUF en HF |
| Qwen/Qwen3.8-Flash-Next (base) | ~177 mil M | no disponible | qwen-community-1.0 | multi | HF |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~177 mil M | no disponible | no disponible | multi | HF |
| kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF | no disponible | no disponible | no disponible | AMD Strix Halo | HF |

La comparativa se limita a variantes del mismo modelo base; no se dispone de información sobre modelos alternativos de tamaño comparable en la búsqueda.

## Limitaciones y advertencias

- Requiere una bifurcación no oficial de llama.cpp (kingjones30/ROCmFPX) con la arquitectura `qwen4exp` y los tipos ROCmFP4. La versión de upstream (charlie12345/ROCmFPX) no incluye `qwen4exp`.
- Es obligatorio aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` (siempre) y `qwen4exp-mtp-graph.patch` (si se usa `--spec-type draft-mtp`) antes de compilar.
- Licencia `qwen-community-1.0` (etiqueta `other`): verificar sus términos antes de uso comercial.
- La etiqueta "Uncensored" implica pesos sin filtrado de seguridad: riesgo de contenido sensible y alucinaciones sin restricción temática.
- Idiomas soportados y comportamiento multilingüe no documentados.
- El rendimiento está medido solo en gfx1151; el resto de AMD soportadas es preview y sin cifras publicadas.
- Rocm 10.2 reduce ~8 % el procesamiento de prompt; el autor recomienda ROCm 7.13.
- El MTP acelera la generación solo a contexto corto medido (`-c 2048`); no hay medición para esta cuantización específica.
- El tamaño de 106,7 GB exige estaciones de trabajo o placas con 128 GiB de memoria unificada; en GPUs de 24 GB habría que descargar capas a RAM con la consiguiente pérdida de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cabezales MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork llama.cpp ROCmFPX: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue #4 (feedback AMD): https://github.com/kingjones30/superroc/issues/4
