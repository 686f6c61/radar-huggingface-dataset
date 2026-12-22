# batteryphil/BioBrain-Hybrid-50M-1B

## Resumen

BioBrain-Hybrid-50M-1B es un modelo de lenguaje de 50,37 millones de parametros desarrollado por batteryphil, publicado bajo licencia Apache-2.0. Se trata de un modelo hibrido 3:1 que combina nueve capas de "Short-Term Plasticity" (STP) con compuertas de vesicula y scan de doble escala temporal, de coste O(1), junto con tres capas de atencion RoPE de estilo CA3. El resultado es una arquitectura que reduce el cache KV a 6,75 KB por token en BF16, cuatro veces menos que un transformer estandar.

El modelo se entreno desde cero con 1.000 millones de tokens reales (84,4% FineWeb-Edu y 15,6% FineMath-4plus) en una unica GPU de consumo AMD Radeon RX 9060 XT de 16 GB durante 9,64 horas. Su relevancia radica en que demuestra experimentalmente que una arquitectura hibrida con plasticidad a corto plazo puede igualar o superar a un transformer Llama de 12 capas del mismo tamano en tareas de matematicas, con un cache KV cuatro veces menor. Es un modelo de investigacion, no un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1: 9 capas STP (vesicle-gated Short-Term Plasticity + Dual-Timescale Scan, O(1)) + 3 capas CA3 RoPE Attention |
| Parametros totales | 50,37 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; repo de 0,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (safetensors no confirmado; libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con proporcion 3:1: por cada tres capas de Short-Term Plasticity con compuertas de vesicula y scan de doble escala temporal (coste O(1) en longitud de secuencia) hay una capa de atencion RoPE de estilo CA3. El cache KV resultante es de 6,75 KB por token en BF16, frente a los 27,0 KB por token de un transformer Llama estandar de 12 capas, es decir, cuatro veces menor. Los kernels Triton personalizados para ROCm y CUDA estan disponibles en el repositorio de GitHub del autor.

El entrenamiento se realizo con 1.000 millones de tokens reales (84,4% FineWeb-Edu + 15,6% FineMath-4plus) en una AMD Radeon RX 9060 XT de 16 GB durante 9,64 horas. No se menciona RLHF ni DPO. El autor indica que la etapa 2 (de 1.000 a 3.000 millones de tokens frescos con Cosmopedia-v2) estaba en curso en el momento de publicar la model card. Un experimento controlado de ablacion con 104,9 millones de tokens y diferencias de parametros de ±0,023% compara el modelo hibrido 9:3 con un transformer Llama de 12 capas: el hibrido obtiene 92/120 (76,67%) en matematicas de 8 dominios no vistas frente a 84/120 (70,00%) del transformer, con PPL de matematicas empatada en 1,249.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento matematico basico y de multiples dominios (evaluado en 8 dominios no vistos durante el entrenamiento).
- Comprension lectora y respuesta a preguntas de sentido comun (evaluado en PIQA, ARC, SciQ, HellaSwag, OpenBookQA, BoolQ, WinoGrande).
- Modelado de lenguaje con perplejidad competitiva en FineWeb-Edu, FineMath-4plus y WikiText-2.
- Cache KV reducido (6,75 KB/token en BF16), ventajoso para contextos largos y despliegue con poca memoria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar el efecto de la plasticidad a corto plazo frente a la atencion clasica, con codigo y kernels Triton publicados en GitHub.
- Experimentos de ablacion controlada: permite comparar directamente con un transformer Llama de 12 capas del mismo tamano (50,38 M) en tareas de matematicas y modelado de lenguaje.
- Prototipado de modelos con cache KV reducido: util para validar tecnicas de inferencia con memoria limitada, dado su cache de 6,75 KB/token (4x menor que un transformer equivalente).
- Evaluacion de kernels ROCm/CUDA en Triton: el repositorio incluye kernels personalizados que pueden probarse en GPUs AMD de consumo como la RX 9060 XT.
- Educacion y divulgacion: modelo pequeno (50 M) entrenable en una GPU de consumo en menos de 10 horas, adecuado para demostrar el ciclo completo de entrenamiento e inferencia.
- Base para fine-tuning ligero en dominios especificos en ingles (por ejemplo, clasificacion de texto o generacion de respuestas cortas), dado su tamano reducido y licencia permisiva.

## Benchmarks y rendimiento

Resultados zero-shot sobre el split completo, sin submuestreo, segun la model card:

| Benchmark | Split | Resultado | Notas |
|---|---:|---:|---|
| FineWeb-Edu Val PPL | 524K toks | 36,01 | STP lesion: 337,85 (9,4x peor) |
| FineMath-4plus Val PPL | 262K toks | 13,032 | STP lesion: 148,83 (11,4x peor) |
| WikiText-2 Test PPL | 305K toks | 63,988 | STP lesion: 648,41 (10,1x peor) |
| PIQA | 1.838 | 58,22% acc | 58,11% acc_norm |
| ARC-Easy | 2.376 | 44,49% acc | 40,24% acc_norm |
| ARC-Challenge | 1.172 | 23,38% norm | 18,17% acc |
| SciQ (con soporte) | 1.000 | 65,90% acc | 67,10% acc_norm |
| SciQ (sin soporte) | 1.000 | 48,20% acc | 52,50% acc_norm |
| HellaSwag | 10.042 | 26,84% norm | 26,71% acc (split completo sin barajar) |
| OpenBookQA | 500 | 24,20% norm | 13,40% acc |
| BoolQ | 3.270 | 48,01% | cerca del azar (esperado a 50M y 1B tokens) |
| WinoGrande (xl) | 1.267 | 51,54% | scoring exacto lm-eval |
| LAMBADA-OpenAI | 5.153 | 16,34% | 842/5.153 exact match (last_ppl=223,02) |

Comparativa controlada de arquitectura (104,9 M tokens, ±0,023% parametros):

| Arquitectura | Cache KV | Matematicas 8 dominios no vistas | PPL matematicas |
|---|---:|---:|---:|
| Transformer Llama 12L estandar | 27,0 KB/tok | 84/120 (70,00%) | 1,249 |
| BioBrain-Hybrid 9:3 | 6,75 KB/tok | 92/120 (76,67%) | 1,249 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (50,37 M de parametros, repo de 0,2 GB); el cache KV de 6,75 KB/token permite contextos largos con muy poca memoria adicional.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una AMD Radeon RX 9060 XT de 16 GB. Funciona en GPUs de consumo (RTX 3060, RTX 4090, RX 7600, etc.) y en CPU.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: PyTorch con los scripts del repositorio (scripts/infer.py y scripts/eval_benchmarks.py); kernels Triton para ROCm y CUDA. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| BioBrain-Hybrid-50M-1B | 50,37 M | no disponible | 6,75 KB/tok BF16 | Apache-2.0 | Hugging Face + GitHub |
| Transformer Llama 12L (ablacion del autor) | 50,38 M | no disponible | 27,0 KB/tok | no disponible | solo en el estudio del autor |
| Modelos de ~50 M tipo GPT-2 small | ~124 M | 1.024 | estandar | MIT (segun variante) | Hugging Face |

No se dispone de comparativas publicadas con otros modelos de 50 M en la informacion proporcionada. La unica comparativa controlada es la ablacion interna del autor frente a un transformer Llama de 12 capas del mismo tamano.

## Limitaciones y advertencias

- Entrenado solo con 1.000 millones de tokens: los resultados en tareas de sentido comun (HellaSwag 26,84%, OpenBookQA 24,20%, BoolQ 48,01%) estan cerca del azar, como es esperable a esta escala.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documenta longitud de contexto maxima ni soporte de tool calling, agentes o vision.
- Riesgo de alucinacion alto por el tamano reducido del modelo y el limitado corpus de entrenamiento.
- Sesgos conocidos: no documentados, pero heredados de FineWeb-Edu y FineMath-4plus.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones documentadas.
- Modelo de investigacion: no apto para produccion sin evaluacion adicional; la etapa 2 de entrenamiento estaba en curso en el momento de la publicacion.
- La evaluacion de HellaSwag sobre el split completo sin barajar bajo la puntuacion de 31,15% obtenida en una muestra de 2.000 filas a 26,84%, lo que indica que los numeros deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/BioBrain-Hybrid-50M-1B
- GitHub (codigo, kernels Triton ROCm/CUDA, hoja de ruta y kit de subvencion): https://github.com/batteryphil/biobrain-hybrid
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
