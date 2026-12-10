# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v3

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v3, denominado internamente ZX-Looped-Core v3.1, es un modelo multimodal de tipo image-text-to-text desarrollado por LTM-Lab. Se construye sobre el backbone MoE Qwen/Qwen4-35B-A3B (35B parámetros nominales, A3B activos) en su variante FP8 MemoryV20-v5-Uncensored-PHOTON, que permanece congelada al 100%, y le acopla un sidecar de razonamiento latente de 35,535 millones de parámetros (67,79 MiB en BF16, un 0,10% del total). El resultado es un modelo con 57.405.914.202 parámetros reales en safetensors y un repositorio de 62,6 GB.

El modelo aborda el razonamiento multi-paso y la memoria paramétrica mediante un núcleo recurrente de cuatro flujos (looped transformer) combinado con búsqueda MCTS de tipo PUCT sobre una variedad riemanniana, junto con compresión PHOTON 16x y decodificación especulativa NEXTN 3/1/4 sobre SGLang. La variante incorpora además un modo de esfuerzo configurable (off, xhigh) y un modo budget="loop_only" que aísla el bucle recurrente puro.

Es relevante porque demuestra que es posible añadir capacidad de razonamiento latente y refresco de memoria en generación a un modelo congelado sin degradar su identidad bit a bit (N=0), manteniendo velocidades de decodificación de 215,7 a 231,2 tok/s en una RTX PRO 6000 Blackwell. La ficha refleja únicamente los datos publicados por el autor; no se dispone de verificación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal con sidecar de razonamiento latente (looped transformer, 4 flujos recurrentes) y MCTS riemanniano; backbone Qwen4-35B-A3B congelado |
| Parámetros totales | 57.405.914.202 (safetensors); backbone nominal 35B + sidecar 35,535M |
| Parámetros activos | 3B (denominación A3B del backbone); sidecar completo de 35,535M |
| Longitud de contexto | Hasta 81K en las evaluaciones del autor (caps de 8K, 16K, 32K, 65K y 81K según suite); no se especifica el máximo nativo |
| Tipos de cuantización | FP8 (e4m3) en pesos y KV cache; BF16 en el sidecar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), custom_code; imagen Docker SGLang para producción |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B en su variante FP8 MemoryV20-v5-Uncensored-PHOTON, que se mantiene completamente congelado. Sobre él se acopla un sidecar no destructivo de 35,535M parámetros en BF16 que implementa un núcleo recurrente de cuatro flujos (ZX-Looped-Core) con bucle de horizonte T=3 y N=0, es decir, sin alterar la salida del backbone. El sidecar se entrena con búsqueda MCTS de tipo PUCT sobre una variedad riemanniana, usando gradientes de volumen de candidatos O(r) mediante el lema del determinante matricial, con remuestreo de élites 2x y filtrado de diversidad fuera de variedad.

El entrenamiento se organiza en dos etapas. La etapa 1 usa cuatro pools con plantillas nativas de chat Qwen4: off (2.000 ejemplos), xhigh (380), AJ-Gonzalez/glm-5.4-reasoning-145x (145) e imágenes multimodales reales (AI2D 100 + ChartQA-train 100), alcanzando val_AUROC = 0,9046 y OOD_AUROC = 1,0000. La etapa 2 mantiene anclaje KL ajustado (KL_off = 0,0258, KL_xhigh = 0,0217). Entre las innovaciones destacan una coda adaptativa por token con decaimiento de horizonte exp(-t/512), una puerta de confianza por ganancia de valor, un tap vivo en la capa L27 de 16 KB que ejecuta comprobaciones de conflicto cada 64 tokens (~0,3 ms) y decodificación especulativa NEXTN 3/1/4 con CUDA Graph.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de esfuerzo configurable (off con decodificación greedy, xhigh con temperature=1.0, top_p=0.95, top_k=20).
- Comprensión multimodal image-text-to-text: el pipeline declarado es image-text-to-text y se evalúa en MMMU-Pro, ChartQA y AI2D.
- Razonamiento matemático y científico: evaluado en HMMT Feb 2026, AIME 2024/2025 y GPQA Diamond.
- Generación de código: evaluado en LiveCodeBench v6 con ejecución aislada en subproceso Python.
- Memoria paramétrica V20-v5 (3/3) y compresión PHOTON 16x.
- Razonamiento latente mediante bucle recurrente de cuatro flujos con modo budget="loop_only" aislado.
- Refresco de memoria en generación con puerta de ganancia de valor y fallback a LoopOnly.
- Soporte de decodificación especulativa NEXTN 3/1/4 y despliegue nativo en SGLang.
- Modo uncensored declarado por el autor (sin filtros de contenido).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición (HMMT, AIME) con cadenas de hasta 81K tokens, usando el modo xhigh y la coda adaptativa para evitar deriva en cadenas largas.
- Análisis de gráficos y documentos visuales: con pipeline image-text-to-text y evaluación en ChartQA y AI2D, es adecuado para extraer tendencias y valores de gráficos reales en informes financieros o científicos.
- Generación de código en pipelines de CI/CD: aunque su rendimiento en LiveCodeBench v6 es limitado (48,57% en ZX-v3.1 Auto frente al 75,2% de referencia), puede integrarse en tareas de autocompletado y revisión con ejecución aislada en subproceso para validar salidas.
- Razonamiento científico de alto nivel: GPQA Diamond al 84,34% en modo xhigh lo sitúa como candidato para asistencia en preguntas de nivel posgrado en física, química y biología.
- Investigación sobre razonamiento latente: el modo budget="loop_only" y el sidecar desacoplado permiten estudiar el efecto del bucle recurrente sin modificar el backbone, útil en experimentos académicos sobre looped transformers.
- Despliegue de alto throughput en una sola GPU: con 215,7-231,2 tok/s en una RTX PRO 6000 Blackwell de 96 GB y la imagen Docker SGLang, es viable para servicios de inferencia multimodal con requisitos de latencia estrictos.
- Evaluación comparativa de memoria paramétrica: la memoria V20-v5 (3/3) y el refresco en generación permiten construir asistentes con contexto conversacional prolongado sin reentrenar el backbone.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una única NVIDIA RTX PRO 6000 Blackwell (96 GB), con NEXTN 3/1/4 y KV cache fp8_e4m3. Los valores de referencia corresponden a Qwen4-35B-A3B oficial según el autor.

| Suite (esfuerzo, cap) | n | Ref. Qwen4-35B-A3B | Stock N=0 (FP8) | ZX-v3.1 Auto | Δ (pp) | McNemar p |
|---|---:|---:|---:|---:|---:|---:|
| MMMU-Pro 10-opt (xhigh, 16K) | 300 | 76,30% | 74,67% | 79,33% | +4,67 | 0,0385 |
| ChartQA Test (xhigh, 8K) | 120 | no disponible | 76,67% | 80,83% | +4,17 | 0,3018 |
| HMMT Feb 2026 (xhigh, 81K) | 33 | 89,4% | 78,79% | 84,85% | +6,06 | 0,6875 |
| GPQA Diamond (xhigh, 65K) | 198 | 86,9% | 82,32% | 84,34% | +2,02 | 0,5847 |
| MMLU-Pro 14-Cat (xhigh, 32K) | 200 | 84,9% | 87,00% | 87,50% | +0,50 | 1,0000 |
| AIME 2024+2025 (xhigh, 65K) | 60 | 86,7% / 96,9% | 88,33% | 86,67% (LoopOnly 90,00%) | -1,67 | 1,0000 |
| LiveCodeBench v6 (xhigh, 65K) | 175 | 75,2% / 72,0% | 49,71% | 48,57% | -1,14 | 0,8714 |
| LiveCodeBench v6 (hyb1C) | 175 | 72,0% | 49,71% | 43,43% | -6,29 | 0,1173 |
| MMLU-Pro 14-Cat (off, 1K) | 200 | 80,1% | 78,50% | 80,50% | +2,00 | 0,5034 |
| Hard Multi-CSP (off, 768) | 100 | no disponible | 21,00% | 36,00% | +15,00 | 0,0201 |

Solo MMMU-Pro y Hard Multi-CSP alcanzan significación estadística (p < 0,05). El resto de diferencias no son significativas con los tamaños de muestra empleados. No se dispone de verificación independiente de estos resultados.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 62,6 GB en FP8; se recomienda al menos 96 GB para inferencia con KV cache fp8_e4m3 y contexto largo (las evaluaciones se ejecutan en una RTX PRO 6000 Blackwell de 96 GB).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) es la plataforma validada. H100 (80 GB) y A100 (80 GB) podrían ser insuficientes con contexto de 65K-81K; H200 (141 GB) y B200 ofrecen margen holgado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin cuantización adicional no documentada. No se publican pesos GGUF.
- Opciones de despliegue: SGLang mediante la imagen Docker lovewin10/sglang-v17:v20-qwen4-photon-zx-v3 (digest sha256:43d416fe...); transformers con custom_code. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 215,7-231,2 tok/s en decodificación con CUDA Graph y NEXTN 3/1/4 sobre RTX PRO 6000 Blackwell. Las comprobaciones de conflicto en L27 añaden ~0,3 ms cada 64 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | Apache 2.0 | transformers, SGLang | Referencia oficial; el modelo evaluado parte de su variante FP8 |
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON | 35B nominales, 3B activos | No disponible | Apache 2.0 | SGLang | Backbone congelado sobre el que se acopla el sidecar |
| ZX-Looped-Core v3.1 (este modelo) | 57,4B reales, 3B activos + sidecar 35,5M | Hasta 81K en evaluación | Apache 2.0 | SGLang, transformers | Añade razonamiento latente y memoria V20-v5 |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor, con tamaños de muestra pequeños (n = 33 a 300 en la mayoría de suites) y sin verificación independiente; solo dos suites alcanzan significación estadística.
- El rendimiento en LiveCodeBench v6 cae frente a la referencia oficial (48,57% frente a 75,2%), lo que limita su uso en generación de código de producción.
- La variante "uncensored" elimina filtros de contenido, lo que implica riesgo de generar material dañino, sesgado o ilegal; requiere moderación externa en producción.
- No se especifican los idiomas soportados; el backbone Qwen4 tiene cobertura multilingüe, pero el sidecar se entrena con plantillas en inglés y datos multimodales en inglés.
- Riesgo de alucinación inherente al backbone; el sidecar no corrige errores factuales, solo añade razonamiento latente.
- La arquitectura emplea custom_code y un sidecar con hashes específicos (SHA-256 17406ac8...); cualquier actualización del sidecar o del backbone invalida la reproducibilidad.
- El despliegue validado requiere SGLang con la imagen Docker concreta y una GPU de 96 GB; no hay soporte documentado para vLLM, llama.cpp ni Ollama.
- El contexto máximo nativo no está documentado; los 81K son un cap de evaluación, no una garantía de calidad a esa longitud.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del sidecar en dominios fuera de los evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored-PHOTON-ZX-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe técnico (incluido en el repo): ZX_Looped_Core_Paper.pdf
- Imagen Docker SGLang: https://hub.docker.com/r/lovewin10/sglang-v17/tags (docker.io/lovewin10/sglang-v17:v20-qwen4-photon-zx-v3)
- Dataset de calibración citado: https://huggingface.co/datasets/AJ-Gonzalez/glm-5.4-reasoning-145x
