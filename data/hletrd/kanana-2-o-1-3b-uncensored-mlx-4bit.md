# hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo hletrd/kanana-2-o-1.3b-Uncensored, una variante "uncensored" del modelo Kanana 2 de 1.3B parametros desarrollado originalmente por Kakao Corp (identificado como `kakaocorp/kanana-2-o-1.3b` en la model card). El modelo base es un transformer de 1.3B parametros entrenado para generacion de texto conversacional en coreano e ingles. Esta variante ha sido cuantizada por el usuario hletrd para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` (version >= 0.31.3).

La cuantizacion utiliza 4 bits con `group_size=64`, manteniendo `embed_tokens` y `lm_head` en 8 bits, lo que reduce el tamano del repositorio a 0.98 GB. El modelo conserva el rendimiento del base en tareas de razonamiento general (MMLU 54.03% frente a 54.09% del base), con mejoras notables en GSM8K (+5.38 pp en modo estricto) y ligeras perdidas en IFEval y ARC-Challenge.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional bilingue (coreano/ingles) en equipos Apple Silicon con memoria limitada, o que requieren una variante sin filtros de contenido ("uncensored") para investigacion o aplicaciones donde las restricciones del modelo original resultan problematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible; tag `step3p5` en los metadatos) |
| Parametros totales | 1.3B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la evaluacion usa `max_len=8192`) |
| Tipos de cuantizacion | 4-bit (group_size=64), con embed_tokens y lm_head en 8-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License (`kanana-open-license`, `license: other`) |
| Formato de pesos | MLX safetensors (cuantizado), 0.98 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de 1.3B parametros etiquetado con `step3p5` en los metadatos. El modelo base `kakaocorp/kanana-2-o-1.3b` fue desarrollado por Kakao Corp; la variante "uncensored" fue producida por hletrd eliminando o reduciendo los filtros de contenido del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion MLX 4-bit fue evaluada en `mlx-lm 0.31.3` frente a la version BF16 en MLX. El proceso de cuantizacion mantiene `embed_tokens` y `lm_head` a 8 bits para preservar la calidad de la capa de salida, mientras que el resto de capas se cuantizan a 4 bits con `group_size=64`. La model card indica que la variante de 4 bits esta "por debajo de 4.5 bpw" y esta destinada a entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y conocimiento factual (MMLU 54.03% en 5-shot).
- Razonamiento matematico basico (GSM8K 14.40% estricto / 55.34% flexible en 5-shot).
- Seguimiento de instrucciones (IFEval 73.75% prompt strict / 81.29% inst strict en 0-shot).
- Comprension lectora y sentido comun (ARC-Challenge 47.27%, HellaSwag 54.38%).
- Variante "uncensored": sin filtros de contenido del modelo original, orientada a investigacion y casos de uso sin restricciones.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 0.98 GB y se ejecuta via `mlx-lm`, adecuado para prototipos de chatbots bilingues coreano/ingles en Mac con memoria unificada limitada.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored", permite estudiar el comportamiento del modelo sin filtros de contenido y comparar respuestas frente al base `kakaocorp/kanana-2-o-1.3b`.
- Generacion de texto en coreano para aplicaciones de nicho: el modelo mantiene capacidades en coreano (idioma principal del base), util para tareas de redaccion o resumen en ese idioma.
- Evaluacion de tecnicas de cuantizacion: la model card proporciona datos detallados de KL divergence y top-1 agreement entre cuantizaciones de 3, 4, 6 y 8 bits, lo que lo convierte en un caso de estudio para investigadores que comparan metodos de cuantizacion.
- Despliegue en entornos con restricciones de memoria: con 0.98 GB de pesos, es viable en dispositivos con menos de 2 GB de RAM disponible para el modelo, aunque con perdida de calidad respecto a 8-bit (KL medio 0.0448 frente a 0.0018).
- Fine-tuning ligero o adaptacion: al ser un modelo de 1.3B, es susceptible de LoRA o ajuste completo en GPUs consumer, aunque la informacion disponible no confirma soporte nativo en MLX para entrenamiento.
- Generacion de datos sinteticos bilingues: util para crear datasets de entrenamiento en coreano e ingles sin las restricciones de contenido del modelo original.

## Benchmarks y rendimiento

La model card proporciona dos conjuntos de resultados: comparativa de cuantizaciones frente a BF16 en MLX, y comparativa de capacidad frente al modelo base en BF16.

**Comparativa de cuantizaciones MLX (frente a MLX BF16, 6/7 respuestas correctas):**

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| **MLX 4-bit** | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

**Capacidad frente al modelo base (BF16, transformers, plantilla `no_think`, decodificacion greedy, `max_len=8192`):**

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54.09% | 54.03% | -0.06 pp |
| GSM8K (5-shot) | Strict / Flex | 9.02% / 51.48% | 14.40% / 55.34% | +5.38 / +3.87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48.29% | 47.27% | -1.02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54.36% | 54.38% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.08% / 83.09% | 73.75% / 81.29% | -3.33 / -1.80 pp |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 0.98 GB de pesos en 4-bit; con overhead de MLX y contexto de 8192 tokens, se estima un uso total de aproximadamente 1.5-2.5 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el formato MLX esta disenado para chips Apple.
- Cabe en consumer GPU: si, en cualquier Mac con al menos 8 GB de memoria unificada. No es compatible directamente con GPUs NVIDIA/AMD en formato MLX (requiere conversion a otro formato para llama.cpp o vLLM).
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `python -m mlx_lm generate --model hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit --prompt "..."`). Para otros backends (llama.cpp, Ollama, vLLM, TGI) no se proporciona soporte en la informacion disponible; seria necesario convertir los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-4bit (este) | 1.3B | No disponible (eval. 8192) | Kanana Open License | MLX 4-bit | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B | No disponible | Kanana Open License | BF16 | Hugging Face |
| hletrd/kanana-2-o-1.3b-Uncensored (base del cuantizado) | 1.3B | No disponible | Kanana Open License | BF16 | Hugging Face |
| hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.3B | No disponible | Kanana Open License | MLX 8-bit (1.55 GB) | Hugging Face |

La comparativa con modelos de otras familias (p. ej. Llama 3.2 1B, Qwen2.5 1.5B, Gemma 2 2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los filtros de contenido del modelo original; puede generar contenido inapropiado, ofensivo o peligroso. No es adecuada para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como modelo de 1.3B, el conocimiento factual es limitado (MMLU 54.03%) y la probabilidad de inventar informacion es alta, especialmente en dominios especializados.
- Limitaciones de idioma: solo soporta coreano e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- La cuantizacion 4-bit introduce una perdida notable de calidad frente a 8-bit: el KL medio pasa de 0.001771 a 0.044819 (25x mayor) y el top-1 agreement baja de ~97.5% a ~89%. Para tareas sensibles a la precision, se recomienda usar la version 8-bit o 6-bit.
- Restricciones de licencia: la Kanana Open License puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio antes de desplegar en produccion.
- El modelo esta disenado para MLX (Apple Silicon); su uso en otros entornos requiere conversion de formato y no esta documentado.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo de razonamiento explicito; no asumir estas capacidades en produccion.
- El recuento de parametros de 1.3B proviene del nombre del modelo y no ha sido verificado; el tamano del repo (1.0 GB) es coherente con la cuantizacion 4-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo base (uncensored, BF16): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo base original (Kakao Corp): https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Cuantizacion MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Cuantizacion MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit/blob/main/NOTICE
