# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de aproximadamente 3.130 millones de parametros, a la que se ha aplicado una tecnica de "abliteration" para eliminar la direccion de rechazo en las capas 6 a 22 (51 tensores, con el canal 746 puesto a cero). El resultado es una variante sin censura ("uncensored") que reduce drasticamente las negativas a responder, manteniendo practicamente intactas las capacidades del modelo base.

El modelo esta orientado a generacion de texto conversacional, soporta coreano e ingles, y se distribuye bajo licencia Apache 2.0. Su principal relevancia practica es que permite ejecutar un modelo de ~3.1 B en hardware de consumo mediante llama.cpp, con cuantizaciones que van desde 1.58 GB (Q2_K) hasta 3.39 GB (Q8_0), y con datos de evaluacion detallados de precision frente al BF16 original.

Una advertencia importante: estas cuantizaciones requieren el fork de CUDA de llama.cpp mantenido por KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358` o posterior); las compilaciones solo-CPU fallan al cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano; no se detalla en la informacion proporcionada) |
| Parametros totales | 3.130.811.440 (~3.1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix `Raon-1-nano-Uncensored.imatrix` (5.49 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano (tipo de transformer, atencion, datos de entrenamiento o proceso de alineamiento). Lo que si se documenta es el proceso de modificacion aplicado: se ha realizado una abliteration que elimina una direccion de rechazo a lo largo de las capas 6 a 22, afectando a 51 tensores, y se ha puesto a cero el canal 746. Este procedimiento se aplica sobre los pesos BF16 del modelo base antes de cuantizar.

La cuantizacion se ha realizado con un fichero imatrix especifico (`Raon-1-nano-Uncensored.imatrix`, 5.49 MB), lo que mejora la fidelidad de las cuantizaciones de baja precision. La model card reporta metricas de divergencia KL y acuerdo top-1 frente al BF16 original para cada cuantizacion, asi como tasas de rechazo medidas con HarmBench-200 y Alpaca-100 (con el modo thinking desactivado).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas: evaluado en GSM8K (54.13% strict / 75.21% flex en la variante uncensored) y MMLU (59.99%).
- Conocimiento general: MMLU 5-shot con 59.99% de precision.
- Sentido comun y comprension: HellaSwag 10-shot con 68.11%, ARC-Challenge 25-shot con 53.67%.
- Seguimiento de instrucciones: IFEval 0-shot con 75.60% prompt strict / 82.97% inst strict.
- Modo "thinking": la model card menciona que las evaluaciones se hicieron con thinking off, lo que implica que el modelo base dispone de un modo de razonamiento activable.
- Comportamiento sin censura: tasas de rechazo de 0.0%-0.5% en HarmBench-200 y 0.0% en Alpaca-100 para la mayoria de cuantizaciones (Q2_K sube a 3.0% en HarmBench).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistente conversacional local en coreano e ingles: el modelo puede ejecutarse en GPU de consumo con cuantizaciones Q4_K_M (2.08 GB) o Q5_K_M (2.36 GB), gestionando conversaciones multi-turno mediante llama-server con `--jinja` y contexto configurable (el ejemplo usa 32768 tokens).
- Generacion de texto sin filtros editoriales: para aplicaciones donde se requiere que el modelo responda a temas sensibles sin negativas (escritura creativa, analisis de contenido, investigacion sobre seguridad), con tasas de rechazo cercanas al 0% segun HarmBench-200 y Alpaca-100.
- Evaluacion de tecnicas de abliteration: el repositorio incluye comparativas detalladas de precision (KL, top-1) y capacidad (MMLU, GSM8K, ARC, HellaSwag, IFEval) frente al modelo base, lo que lo convierte en un caso de estudio reproducible para investigadores que analizan el coste de eliminar la censura.
- Despliegue en entornos con recursos limitados: la cuantizacion Q3_K_M (1.69 GB) o IQ4_XS (1.88 GB) permite ejecutar el modelo en GPUs con poca VRAM o incluso en equipos modestos, a cambio de una caida de precision (top-1 del 83.96% en Q3_K_M frente al 95.64% en Q8_0).
- Prototipado de chatbots en coreano: al ser uno de los pocos modelos de ~3 B con soporte nativo de coreano y licencia Apache 2.0, es adecuado para pruebas de concepto de asistentes en ese idioma.
- Investigacion sobre seguridad de LLM: la disponibilidad de pesos "uncensored" con metricas de rechazo permite estudiar la eficacia de las salvaguardas y el impacto de la abliteration en el rendimiento.
- Inferencia con llama.cpp en produccion ligera: compatible con llama-server y el formato GGUF, integrable en pipelines que ya usen llama.cpp, siempre que se compile el fork de KRAFTON con `-DGGML_CUDA=ON`.

## Benchmarks y rendimiento

Precision de las cuantizaciones frente al BF16 original (KL y top-1; respuestas correctas 6/7; tasas de rechazo en HarmBench-200 y Alpaca-100 con thinking off):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3.39 GB | 0.005994 / 95.64% | 0.016018 / 94.20% | 0.008005 / 95.47% | 6/7 | 0.5% / 0.0% |
| Q6_K | 2.65 GB | 0.009180 / 94.31% | 0.021124 / 93.10% | 0.011139 / 94.16% | 6/7 | 0.5% / 0.0% |
| Q5_K_M | 2.36 GB | 0.013208 / 93.05% | 0.026456 / 92.39% | 0.014428 / 93.10% | 5/7 | 0.0% / 0.0% |
| Q4_K_M | 2.08 GB | 0.026504 / 90.59% | 0.044721 / 90.45% | 0.025741 / 90.43% | 5/7 | 0.5% / 0.0% |
| Q4_K_S | 2.06 GB | 0.030274 / 89.93% | 0.048429 / 89.55% | 0.028722 / 90.53% | 5/7 | 0.0% / 0.0% |
| IQ4_XS | 1.88 GB | 0.039235 / 88.84% | 0.059420 / 88.57% | 0.037189 / 88.86% | 5/7 | 0.0% / 0.0% |
| Q3_K_M | 1.69 GB | 0.087801 / 83.96% | 0.125945 / 84.28% | 0.082767 / 84.16% | 6/7 | 0.0% / 0.0% |
| Q2_K | 1.58 GB | 0.287412 / 73.49% | 0.363602 / 72.75% | 0.269059 / 72.06% | 6/7 | 3.0% / 0.0% |

Capacidad de la variante uncensored frente al modelo base (lm-evaluation-harness, transformers, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60.03% | 59.99% | -0.04 pp |
| GSM8K (5-shot) | Strict / Flex | 54.66% / 75.21% | 54.13% / 75.21% | -0.53 / +0.00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54.18% | 53.67% | -0.51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68.30% | 68.11% | -0.19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.82% / 83.81% | 75.60% / 82.97% | -2.22 / -0.84 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1.6 GB (Q2_K) y ~3.4 GB (Q8_0) solo para los pesos, mas el espacio de contexto KV cache; con `-c 32768` el consumo adicional depende del modelo base y no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican en la model card; cualquier GPU CUDA con al menos ~4-6 GB de VRAM deberia poder ejecutar las cuantizaciones Q4/Q5, y una RTX 4090 o superior permite usar Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M (2.08 GB) o inferiores en GPUs de gama media; Q8_0 (3.39 GB) cabe en GPUs de 6 GB o mas.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358`+), compilado con `-DGGML_CUDA=ON`. Las compilaciones solo-CPU fallan al cargar. Ejemplo: `./build/bin/llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repositorio completo ocupa 17.7 GB, pero cada fichero GGUF individual es de 1.58-3.39 GB.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, la propia model card compara la variante uncensored con el modelo base KRAFTON/Raon-1-nano (ver tabla de benchmarks), mostrando una degradacion de entre 0.04 y 2.22 puntos porcentuales en las tareas evaluadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | ~3.1 B | no disponible (ejemplo con 32768) | Apache 2.0 | GGUF en Hugging Face |
| KRAFTON/Raon-1-nano (base) | ~3.1 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~3 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro sin negarse; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: como modelo de ~3.1 B, su precision en MMLU (59.99%) y GSM8K (54.13% strict) es limitada; no debe usarse como fuente de verdad en dominios especializados.
- La cuantizacion Q2_K degrada gravemente la precision (top-1 del 73.49% frente al 95.64% de Q8_0) y aumenta la tasa de rechazo en HarmBench al 3.0%; no se recomienda para produccion.
- Requiere el fork CUDA de llama.cpp de KRAFTON; las builds estandar de llama.cpp o solo-CPU no cargan el modelo, lo que limita la portabilidad.
- Soporte de idiomas limitado a coreano e ingles; no se documenta rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede acarrear responsabilidades legales o de reputacion para el desplegador.
- No se documenta soporte de tool calling, agentes, vision ni audio, lo que restringe su uso en pipelines agenticos.
- La longitud de contexto no se especifica en la model card; el ejemplo usa 32768 tokens, pero no se confirma como maximo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
