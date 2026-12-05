# feedseawave/WeDLM-8B-Instruct-GGUF

## Resumen

WeDLM-8B-Instruct es un modelo de lenguaje de 8.190.735.360 parámetros desarrollado por Tencent, publicado originalmente como `tencent/WeDLM-8B-Instruct`. Su rasgo diferencial es que emplea una arquitectura de difusión para generación de texto, con decodificación paralela (parallel diffusion decoding) que permite desenmascarar varios tokens por paso, además de soportar decodificación autorregresiva estándar. Esta ficha describe la conversión a GGUF publicada por `feedseawave`, que empaqueta los pesos con la arquitectura nativa `wedlm` para `llama.cpp`.

La relevancia de esta release es fundamentalmente práctica: ofrece cinco cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16) verificadas extremo a extremo contra PyTorch FP16 (293/293 comparaciones bit-exactas) y evaluadas en HumanEval (164 problemas) y GSM8K (1.319 problemas). El resultado es que el modelo puede ejecutarse tanto en modo difusión paralela como autorregresivo en GPUs de consumo, con aceleraciones de hasta 1,51x en GSM8K y 1,27x en HumanEval frente al mismo quant en modo autorregresivo.

El modelo está orientado a generación de texto conversacional, código y razonamiento matemático, con soporte únicamente de inglés y chino. La licencia es propia (`wedlm-8b-instruct`, marcada como "other"), por lo que su uso comercial requiere revisar el texto legal enlazado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificación por difusión (masked diffusion LM) y atención causal; arquitectura nativa `wedlm` en GGUF |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks se ejecutaron con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (4,68 GiB), Q5_K_M (5,45 GiB), Q6_K (6,26 GiB), Q8_0 (8,11 GiB), F16 (15,26 GiB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | `wedlm-8b-instruct` (etiquetada como "other"; ver LICENSE.txt del repo) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

WeDLM-8B-Instruct es un modelo de difusión para lenguaje (diffusion LLM) con atención causal (`wedlm.attention.causal = true`) y `diffusion.shift_logits = false`, según el esquema nativo expuesto en los GGUF. A diferencia de un transformer autorregresivo puro, el modelo puede desenmascarar varios tokens por paso de decodificación en paralelo, lo que se traduce en más de un token generado por iteración (hasta 2,49 tok/step en GSM8K con Q4_K_M y `e=0.6`). El tokenizer incluye un token de máscara con id `151665` (`tokenizer.ggml.mask_token_id`), coherente con el paradigma de enmascaramiento de la difusión.

Los detalles de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada. La model card de la conversión se centra en la verificación numérica de los cuantizados y en la paridad con la implementación de referencia en PyTorch FP16, no en la receta de entrenamiento. La innovación técnica destacable es la decodificación paralela por difusión con parámetros de control `W` (ventana) y `e` (umbral de entropía), que permiten ajustar el equilibrio entre velocidad y calidad.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de varios pasos (evaluado en GSM8K con 3-shot, hasta 91,36% en Q8_0).
- Generación de código (evaluado en HumanEval con 4-shot, hasta 78,05% en Q8_0 y F16).
- Decodificación paralela por difusión con aceleración medible frente a autorregresiva (1,10x–1,51x según quant y tarea).
- Modo autorregresivo estándar compatible con `llama-cli` / `llama-completion`, además del modo difusión con `llama-diffusion-cli`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo es conversacional (`conversational`) pero no se documentan capacidades de agente.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional bilingüe en/zh**: el modelo está entrenado para conversación en inglés y chino, por lo que encaja en productos de atención al cliente o asistentes internos para mercados anglófonos y sinófonos, con despliegue local vía `llama.cpp`.
- **Generación de código en estaciones de trabajo con GPU de consumo**: con Q4_K_M (4,68 GiB) cabe en GPUs de 6–8 GB de VRAM y ofrece 74,39% en HumanEval, suficiente para autocompletado, generación de tests unitarios y refactorizaciones asistidas en entornos de desarrollo locales.
- **Resolución de problemas matemáticos de nivel escolar**: GSM8K con 3-shot alcanza 90,37%–91,36% según quant, lo que lo hace apto para tutores automáticos, generación de problemas resueltos y verificación de cálculos paso a paso.
- **Prototipado de investigación en diffusion LLMs**: al ser una conversión GGUF verificada bit-exacta contra PyTorch FP16 (293/293), sirve como banco de pruebas reproducible para estudiar decodificación paralela, ajuste de `W` y `e`, y comparación difusión vs autorregresivo en hardware modesto.
- **Inferencia en el borde con presupuesto de VRAM ajustado**: la variante Q4_K_M con KV cache en Q8 permite 91,21% en GSM8K con un consumo de VRAM de 6–8 GB, adecuado para dispositivos con GPU integrada o portátiles gaming.
- **Servicio de generación de texto de alto throughput en GPUs de inference**: en una NVIDIA L4, Q4_K_M en modo difusión (`e=0.6`) alcanza 67,33 tok/s en GSM8K, un 1,51x más rápido que el mismo quant autorregresivo, útil para batch processing de preguntas y respuestas.
- **Evaluación comparativa de cuantizaciones**: el repositorio publica resultados end-to-end de las cinco cuantizaciones en dos benchmarks, lo que permite elegir quant en función de la relación calidad/velocidad/VRAM sin necesidad de re-evaluar.

## Benchmarks y rendimiento

Resultados publicados en la model card de la conversión (protocolo oficial de `tencent/WeDLM`: HumanEval 4-shot `max_new_tokens=256`, GSM8K 3-shot `max_new_tokens=768`, greedy `temp=0`). Referencia oficial FP16 de `tencent/WeDLM-8B-Instruct`: HumanEval 80,49%, GSM8K 92,27%.

| Run | GPU | HumanEval Pass@1 | GSM8K accuracy | tok/s E2E | Speedup vs AR |
|---|---|---:|---:|---:|---:|
| Q4_K_M AR | NVIDIA L4 | 75,00% | 90,83% | 44,39 / 44,48 | 1,00x |
| Q4_K_M WeDLM W16 e0.4 | NVIDIA L4 | 74,39% | 90,37% | 48,71 / 59,52 | 1,10x / 1,34x |
| Q4_K_M WeDLM W16 e0.4 Q8KV | NVIDIA L4 | 73,78% | 91,21% | 46,90 / 56,45 | 1,06x / 1,27x |
| Q4_K_M WeDLM W16 e0.6 | NVIDIA L4 | 70,73% | 89,08% | 54,35 / 67,33 | 1,22x / 1,51x |
| Q5_K_M WeDLM W16 e0.4 | Tesla T4 | 71,95% | 89,76% | 44,71 (L4) / 28,36 (T4) | 1,13x (L4) |
| Q6_K WeDLM W16 e0.4 | Tesla T4 | 73,17% | 89,99% | 37,44 (L4) / 26,08 (T4) | 1,08x (L4) |
| Q8_0 AR | NVIDIA L4 | 78,66% | no disponible | 28,04 | 1,00x |
| Q8_0 WeDLM W16 e0.4 | NVIDIA L4 | 78,05% | 91,36% | 35,71 / 45,28 | 1,27x / ~1,61x |
| F16 AR | NVIDIA L4 | 77,44% | no disponible | 16,15 | 1,00x |
| F16 WeDLM W16 e0.4 | NVIDIA L4 | 78,05% | 91,21% | 20,81 / 26,75 | 1,29x / ~1,66x |

Notas: la paridad token a token entre PyTorch FP16 y el GGUF F16 es de 293/293 comparaciones bit-exactas con `W=16, entropy_threshold=0.4, pos_penalty=0.02, greedy`. Los valores de speedup marcados con "~" son aproximados, calculados a partir de los tok/s AR y difusión publicados. No hay datos de MMLU, BBH ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo pesos, sin KV cache):
  - Q4_K_M: ~4,7 GiB (recomendado 6–8 GB de VRAM).
  - Q5_K_M: ~5,5 GiB.
  - Q6_K: ~6,3 GiB.
  - Q8_0: ~8,1 GiB.
  - F16: ~15,3 GiB.
- **GPU recomendadas**: NVIDIA L4 (usada en los benchmarks, `sm_89`) y Tesla T4 (`sm_75`) validadas explícitamente; cualquier GPU con soporte CUDA `sm_75` o superior debería funcionar con la build de `llama.cpp` del PR #18731.
- **¿Cabe en GPU de consumo?** Sí: Q4_K_M, Q5_K_M y Q6_K caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y Q8_0 en GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080). F16 requiere 16 GB o más (RTX 4080/4090, A100, H100).
- **Opciones de despliegue**: `llama.cpp` compilado desde el PR #18731 (`llama-diffusion-cli` para modo difusión paralela, `llama-cli` / `llama-completion` para autorregresivo). No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- **Latencia y throughput** (medidos en la model card, `-ngl 99 -c 4096`):
  - NVIDIA L4, Q4_K_M difusión `e=0.6`: 67,33 tok/s en GSM8K, 54,35 tok/s en HumanEval.
  - NVIDIA L4, Q8_0 difusión `e=0.4`: 45,28 tok/s en GSM8K, 35,71 tok/s en HumanEval.
  - Tesla T4, Q5_K_M difusión: 28,36 tok/s en GSM8K; Q6_K: 26,08 tok/s.
  - F16 en L4: 26,75 tok/s (GSM8K) y 20,81 tok/s (HumanEval).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan únicamente las cuantizaciones entre sí y con la referencia oficial del modelo base:

| Modelo / variante | Parámetros | Contexto | HumanEval | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| WeDLM-8B-Instruct (oficial FP16) | 8,19 B | no disponible | 80,49% | 92,27% | `wedlm-8b-instruct` | safetensors |
| WeDLM-8B-Instruct-GGUF Q8_0 (difusión) | 8,19 B | no disponible | 78,05% | 91,36% | `wedlm-8b-instruct` | GGUF |
| WeDLM-8B-Instruct-GGUF Q4_K_M (difusión) | 8,19 B | no disponible | 74,39% | 90,37% | `wedlm-8b-instruct` | GGUF |
| Alternativas de la misma categoría (p. ej. Llama 3.1 8B, Qwen2.5 7B) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado de castellano ni de otros idiomas, por lo que su uso en producción en español requeriría evaluación adicional y probablemente fine-tuning.
- **Riesgo de alucinación**: como todo LLM generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos o dominios especializados; no se documentan mitigaciones específicas.
- **Sesgos**: no se publica información sobre sesgos demográficos, culturales o de otro tipo en la model card; deben asumirse los sesgos presentes en los datos de entrenamiento (no disponibles).
- **Licencia restrictiva o poco clara**: la licencia es `wedlm-8b-instruct` (marcada como "other"), por lo que el uso comercial no está garantizado sin revisar el texto legal enlazado; es un caveat importante para producción.
- **Dependencia de una build no fusionada de `llama.cpp`**: los GGUF requieren compilar desde el PR #18731; no funcionarán con releases estables de `llama.cpp` ni con herramientas que dependan de ellas (Ollama, LM Studio, etc.) hasta que el PR se fusione.
- **Sensibilidad del modo difusión en código**: la model card advierte que Q5_K_M muestra mayor sensibilidad en el desenmascaramiento paralelo para código (71,95% frente a 78,66% en AR), por lo que para tareas de código conviene Q8_0 o F16.
- **Contexto no documentado**: no se especifica la longitud máxima de contexto del modelo; los benchmarks se ejecutaron con `-c 4096`, pero no se confirma que sea el límite real.
- **Madurez del ecosistema**: al ser una arquitectura nativa nueva, el soporte en herramientas de terceros es limitado y el número de descargas del repositorio es bajo (36), lo que reduce la validación comunitaria.
- **Paridad solo verificada en FP16**: la comprobación bit-exacta se realizó contra PyTorch FP16; las cuantizaciones Q4_K_M a Q8_0 no tienen garantía de paridad exacta, solo evaluación empírica en dos benchmarks.

## Enlaces

- Repositorio Hugging Face de la conversión GGUF: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF
- Modelo base original: https://huggingface.co/tencent/WeDLM-8B-Instruct
- Licencia: https://huggingface.co/feedseawave/WeDLM-8B-Instruct-GGUF/blob/main/LICENSE.txt
- PR de `llama.cpp` con soporte `wedlm`: https://github.com/ggml-org/llama.cpp/pull/18731
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Imagen de benchmark Pareto: `assets/benchmark_pareto.png` (incluida en el repositorio)
- Paper, blog o demo oficial de Tencent: no disponible en la información proporcionada.
