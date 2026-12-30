# nabshah/Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD

## Resumen

Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD es una cuantización GGUF ultracompacta del modelo denso google/gemma-4-31B-it, publicada por el usuario nabshah el 29 de diciembre de 2026. El objetivo es reducir un modelo de 31.000 millones de parámetros a 9,40 GiB (10,09 GB) manteniendo la calidad de razonamiento matemático, mediante una combinación de asignación de precisión por capas (MCKP), calibración imatrix en cuatro dominios y un ajuste posterior de escalas (Scale-QAD).

El modelo resuelve el problema de desplegar un transformer denso de 31B en hardware con memoria limitada (GPU de 12-16 GB, Mac con 16-24 GB). Con 2,625 bits por peso es 6,1 veces más pequeño que BF16 (61,4 GB) y 660-740 MB más pequeño que cuantizaciones comparables como unsloth UD-IQ2_M o bartowski IQ2_XXS.

Es relevante ahora porque combina el stack de cuantización de precisión reducida con el template de chat/razonamiento de Gemma 4, declarando un 76,67 % en AIME 2026 (Pass@1, 23/30) y cero truncamientos. Es un GGUF solo de texto: el tower de visión ha sido omitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 capas) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la guía quickstart usa `-c 16384` como ejemplo) |
| Tipos de cuantizacion | Q4_K, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ4_XS (token_embd); mix a 2,625 bpw |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una red transformer densa de 60 capas con 410 proyecciones lineales y embedding de token atado. La cuantización se ha construido en tres fases:

1. Asignación MCKP (multiple-choice knapsack) determinada por KLD de extremo a extremo sobre vocabulario completo en 60 capas y cuatro dominios. Reparto de las 410 proyecciones: Q4_K: 111, IQ3_S: 6, IQ3_XXS: 45, IQ2_S: 86, IQ2_XS: 68, IQ2_XXS: 94; sin IQ1_M. El `token_embd` atado queda en IQ4_XS (4,25 bpw).
2. Calibración con `llama-imatrix` intercalando 64 chunks de matemáticas, código, JSON de tool calling y prosa.
3. Scale-QAD con profesor BF16: se congelan los códigos cuantizados y se ajustan in-place las escalas de superbloque (`d`/`dmin`) en FP16 más destilación de normas sobre 768 secuencias no repetidas, `lr=4e-4`. Según el autor, reduce la KLD held-out de WikiText-2 top-64 un 55,9 % (2,75736 → 1,21533), corrigiendo la deriva acumulada de escalas en 60 capas.

No se indica el dataset de entrenamiento del modelo base ni si hubo fases RLHF/DPO; esa información pertenece a la model card de google/gemma-4-31B-it.

## Capacidades

- Generación de texto conversacional en inglés, con template de chat aplicado vía `--jinja`.
- Razonamiento matemático competitivo y capacidad de etiquetas think propias del base (el autor construye el imatrix incluyendo dominios de matemáticas y razonamiento).
- Razonamiento multi-paso y resolución de problemas con presupuesto amplio de tokens (evaluación con 65K tokens máximos).
- Soporte de tool calling en la práctica por el dominio JSON incluido en la calibración imatrix, no por una extensión específica del GGUF.
- Razonamiento sobre código y prosa técnica, por la composición del imatrix.
- Salida determinista con `--temp 0` para pruebas de humo.

## Casos de uso

- Asistente de razonamiento local en Mac: en un Mac de 24 GB o superior se puede cargar el GGUF de 9,40 GiB por Metal y usarlo para consultas de matemáticas, lógica y código sin conexión.
- Evaluación de matemáticas competitivas offline: el modelo mantiene 76,67 % de AIME 2026 Pass@1, adecuado para pruebas reproducibles de problemas con hasta 65K tokens de presupuesto.
- Tutor o resolver de problemas escolares en inglés: la combinación de razonamiento y matemáticas permite generar soluciones paso a paso con la ventana de contexto de Gemma 4.
- Generación de JSON para pipelines de tool calling: el imatrix incluyó dominio de JSON de herramientas, mejorando la probabilidad de salida estructurada válida en cadenas automatizadas.
- Prototipado de agentes con llama.cpp: `llama-cli -hf` con `--jinja -c 16384` sirve como entorno de desarrollo para flujos multi-paso sin GPUs de servidor.
- Despliegue en GPU de consumo de 12-16 GB: con 2,625 bpw el peso ocupa 10,09 GB, dejando margen para KV cache en contextos reducidos.
- Reproducción de benchmarks de cuantización: el autor publica traza por problema de AIME 2026, útil para comparar métodos de cuantización GGUF.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un evaluador externo).

| Modelo | Tamano | bpw | Metodo | AIME 2026 | Truncamientos |
|---|---:|---:|---|---:|---:|
| google/gemma-4-31B-it (BF16) | 61,4 GB | 16,0 | Referencia | 89,2 % | — |
| Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD | 10,09 GB (9,40 GiB) | 2,625 | E2E MCKP + 4-dom imatrix + Scale-QAD | 76,67 % (23/30) | 0 |
| unsloth UD-IQ2_M | 10,75 GB | ~2,8 | Zero-shot dynamic 2.0 | no publicado | — |
| bartowski IQ2_XXS | 10,83 GB | ~2,8 | Zero-shot imatrix | no publicado | — |

- KLD held-out WikiText-2 top-64 pre-QAD y post-QAD: 2,75736 → 1,21533 (-55,9 %).
- Test de humo en Apple Silicon Metal con `llama-completion -ngl 99 -c 2048 --temp 0`: `27*26+15 = 717`, carga 23,77 s, prefill 4,55 tok/s en un M1 Pro de 16 GB.

No se han publicado resultados para MMLU, HumanEval, GSM8K ni otros en la información disponible.

## Requisitos de hardware

- Peso del archivo: 10,09 GB (9,40 GiB). VRAM mínima para carga completa en GPU: ~10,1 GB más KV cache y overhead de runtime.
- GPU recomendadas: 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090) para velocidad interactiva; A100 o H100 si se busca mayor throughput con contextos largos.
- Mac: recomendadas 24 GB o más por el techo de memoria wired de Metal; en un Mac de 16 GB carga (23,77 s) pero va al límite, con 4,55 tok/s de prefill medido.
- Despliegue: llama.cpp (llama-cli, llama-completion), GGUF incompatible con vLLM/TGI en este formato. El autor recomienda `-ngl 99 --jinja -c 16384 --temp 1.0 --top-p 0.95 --top-k 64`.
- Throughput declarado: 4,55 tok/s de prefill en M1 Pro 16 GB; no hay datos de decodificación ni de GPU discreta en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | bpw | AIME 2026 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| google/gemma-4-31B-it (BF16) | 30,7B | 61,4 GB | 16,0 | 89,2 % | gemma | Hugging Face |
| Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD | 30,7B | 10,09 GB | 2,625 | 76,67 % | gemma | Hugging Face |
| unsloth UD-IQ2_M (gemma-4-31B-it) | 30,7B | 10,75 GB | ~2,8 | no publicado | gemma | Hugging Face (referenciado) |
| bartowski IQ2_XXS (gemma-4-31B-it) | 30,7B | 10,83 GB | ~2,8 | no publicado | gemma | Hugging Face (referenciado) |
| Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD | MoE (autor del mismo stack) | 8,8 GB | no disponible | 76,67 % | gemma | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- La licencia es la Gemma (gemma), con las restricciones de licencia y términos de uso asociados a la familia Gemma; revisar antes de uso comercial.
- La cuantización a 2,625 bpw degrada el rendimiento frente a BF16: AIME 2026 cae de 89,2 % a 76,67 %.
- No es multimodal: el tower de visión fue omitido, solo texto.
- Idioma declarado: inglés únicamente; no se garantiza rendimiento en castellano u otros idiomas.
- Los benchmarks son declarados por el autor y marcados como `verified: false`.
- El uso con `--jinja` es necesario para aplicar correctamente el template de chat y razonamiento; sin ello las respuestas pueden no formatearse adecuadamente.
- El modelo es denso (no MoE), por lo que el coste de decodificación es mayor que en variantes MoE del mismo autor (p. ej., Gemma-4-26B-A4B).
- La KLD post-QAD se midió en WikiText-2 con ventana de 64 y no es una evaluación exhaustiva de sesgos ni de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Gemma-4-31B-it-GGUF-9.5G-MCKP-QAD
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante MoE del mismo autor: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
- Variante Muse-Glimmer del mismo autor: https://huggingface.co/nabshah/Muse-Glimmer-1.5-30B-GGUF-8.2G-MCKP-QAD
- Dataset de evaluación: https://huggingface.co/datasets/MathArena/aime_2026
