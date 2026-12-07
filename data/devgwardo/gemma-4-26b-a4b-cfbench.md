# DevGwardo/gemma-4-26b-a4b-cfbench

## Resumen

Gemma 4 26B-A4B CFBench es un ajuste fino del modelo instructivo `google/gemma-4-26B-A4B-it` de Google, publicado por el usuario DevGwardo en Hugging Face. El modelo parte de la arquitectura Gemma 4 en su variante de mezcla de expertos con 26B de parametros totales y aproximadamente 4B activos por token (de ahi el sufijo A4B), y ha sido sometido a un pipeline de post-entrenamiento en dos etapas orientado especificamente a la resolucion de problemas competitivos de programacion del tipo Codeforces.

El ajuste combina una etapa de SFT (supervised fine-tuning) sobre trayectorias concisas verificadas por ejecucion, seguida de una etapa de GRPO offline puntuado con el sistema WhiteCircle. El checkpoint final corresponde a la epoca 1 del SFT v6, que alcanza una tasa de acierto del 41,07% ± 2,91% sobre 56 problemas cronologicos no vistos de Codeforces, frente al 34,52% ± 0,84% del modelo base, lo que supone una mejora de 6,55 puntos porcentuales.

El interes del modelo reside en su enfoque: en lugar de buscar respuestas largas, optimiza la concision (1216 tokens medios frente a 1288 del base) y reduce la tasa de respuestas sin codigo (51,79% frente a 63,10%). Es un checkpoint de investigacion presentado a la competicion White Circle Halo, no un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Gemma 4), derivada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.805.933.872 (25,8B) |
| Parametros activos | aproximadamente 4B (por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B instructivo de Google, un transformer con mezcla de expertos y unos 4B de parametros activos. Sobre esa base se aplica un pipeline de dos etapas. La primera es un SFT de razonamiento compacto sobre soluciones concisas verificadas por ejecucion; el ganador es `sft-v6-onpolicy` en su epoca 1 (`checkpoint-98`). El conjunto de entrenamiento consta de 798 ejemplos: 684 trayectorias nativas de Gemma 4 que pasan los tests, distribuidas entre `r3 + r2 + r1 + grpo_r2_wc` (incluidas 72 en la banda 2000-2400 de dificultad), mas 114 trayectorias de profesores compactos Mistral/OpenRouter en la banda dificil 1600-2400. El ajuste se realiza con LoRA de rango 64, `lora_alpha=128`, `use_rslora=true`, learning rate 1e-5, 2 epocas y longitud maxima de 3072 tokens.

La segunda etapa es un GRPO offline puntuado con WhiteCircle contra `whitecircle_policies.json`. Se realizo una auditoria de contaminacion que paso con 0 coincidencias exactas y 0 casi-duplicados de 8-gramas (`max_containment=0.0`). La evaluacion se hizo sobre 56 problemas cronologicos no vistos de Codeforces con dificultad entre 800 y 2400, `max_new_tokens=1536`, temperatura 0,6 y semillas 42, 43 y 44.

## Capacidades

- Generacion de codigo competitivo en C++ y otros lenguajes habituales en Codeforces, con enfasis en soluciones concisas y verificables.
- Razonamiento paso a paso compacto: el entrenamiento penaliza implicitamente las soluciones largas (1216 tokens medios).
- Resolucion de problemas algoritmicos de dificultad creciente (bandas 800-2400).
- Generacion de texto general heredada del modelo instructivo base Gemma 4.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos en programacion competitiva: sirve como referencia de post-entrenamiento para medir mejoras en tasas de acierto sobre Codeforces con presupuesto de tokens fijo.
- Generacion de soluciones para jueces en linea: el modelo esta optimizado para producir codigo que compila y pasa tests en problemas de 800 a 2400 de rating, con menor tasa de respuestas sin codigo (51,79%).
- Investigacion en RLHF/GRPO: el checkpoint y el dataset asociado permiten reproducir el pipeline de dos etapas (SFT compacto + GRPO offline con WhiteCircle) sobre una base Gemma 4 MoE.
- Asistente de practica de algoritmia: puede generar soluciones de referencia concisas para estudiantes que entrenan con problemas de dificultad media.
- Benchmarking de tecnicas de post-entrenamiento: util para comparar SFT on-policy frente a GRPO offline en tareas de razonamiento y codigo.
- Generacion de codigo asistida en entornos de investigacion: integrable en pipelines de evaluacion automatica con verificacion por ejecucion, aunque no se recomienda para produccion sin validacion adicional.

## Benchmarks y rendimiento

Resultados sobre 56 problemas cronologicos no vistos de Codeforces (800-2400, `max_new_tokens=1536`, T=0,6, semillas 42, 43, 44):

| Run | Tasa de acierto (media 3 semillas ± std) | Sin codigo | Tokens medios | 800-1199 | 1200-1599 | 1600-1999 | 2000-2400 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (`google/gemma-4-26B-A4B-it`) | 34,52% ± 0,84% | 63,10% | 1288 | 88,89% | 30,00% | 21,43% | 0,00% |
| sft-v4-onpolicy epoca 2 (`checkpoint-156`) | 39,29% ± 0,00% | 56,55% | 1241 | 91,11% | 30,00% | 28,57% | 7,84% |
| **sft-v6-onpolicy epoca 1 (`checkpoint-98`, ganador)** | **41,07% ± 2,91%** | 51,79% | 1216 | 93,33% | 40,00% | 23,81% | 9,80% |

El ganador resuelve 23/56, 21/56 y 25/56 problemas en las semillas 42, 43 y 44 respectivamente. La epoca 2 del mismo SFT v6 (`checkpoint-196`) midio 40,48% ± 5,12%, por lo que se selecciono la epoca 1.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 80 GB con cuantizacion parcial.
- Cuantizacion a 8 bits: alrededor de 26 GB de pesos, viable en una A100 80 GB o H100 80 GB con margen.
- Cuantizacion a 4 bits: alrededor de 13-15 GB de pesos, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque la arquitectura MoE puede requerir mas memoria para los expertos.
- GPU recomendadas: H100 80 GB, A100 80 GB para BF16; A100 40 GB o RTX 4090 con cuantizacion.
- Opciones de despliegue: vLLM y TGI para servidores; llama.cpp y Ollama para cuantizaciones GGUF (no se confirma que existan conversiones publicadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Codeforces | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B CFBench (este) | 25,8B totales, ~4B activos | no disponible | 41,07% ± 2,91% | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,8B totales, ~4B activos | no disponible | 34,52% ± 0,84% | no disponible | Hugging Face |
| sft-v4-onpolicy epoca 2 | 25,8B totales, ~4B activos | no disponible | 39,29% ± 0,00% | no disponible | checkpoint interno del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: publicado con 0 descargas y 0 likes, sin licencia declarada, lo que impide confirmar condiciones de uso comercial.
- Especializado en Codeforces: el ajuste esta orientado a problemas competitivos y puede degradar el rendimiento en tareas generales respecto al modelo base.
- Tasa de acierto moderada: incluso el mejor checkpoint falla en torno al 59% de los problemas evaluados, con 51,79% de respuestas sin codigo.
- Rendimiento nulo en la banda mas dificil: 0% en el base y 9,80% en el ganador para problemas de rating 2000-2400.
- Riesgo de alucinacion en problemas fuera de distribucion: el modelo puede generar soluciones plausibles pero incorrectas, por lo que requiere verificacion por ejecucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Sin garantias de reproducibilidad fuera del entorno del autor: el pipeline depende de `whitecircle_policies.json` y de checkpoints internos (`/mnt/halo/checkpoints/...`) no publicados.
- No se confirma soporte de tool calling ni de agentes en este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevGwardo/gemma-4-26b-a4b-cfbench
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/DevGwardo/halo-cfbench-gemma4-dataset
