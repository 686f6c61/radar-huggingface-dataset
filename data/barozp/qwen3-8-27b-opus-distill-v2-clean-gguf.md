# barozp/Qwen3.8-27B-Opus-Distill-v2-clean-GGUF

## Resumen

Qwen3.8-27B-Opus-Distill-v2-clean-GGUF es un conjunto de cuantizaciones GGUF del modelo barozp/Qwen3.8-27B-Opus-Distill-v2, un ajuste fino de Qwen/Qwen3.8-27B entrenado sobre trazas de razonamiento de Claude Opus. Lo publica el usuario barozp bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp, con la torre de vision separada en un archivo mmproj opcional. El modelo resuelve un problema concreto de la version anterior: v1 entraba en un bucle de autoverificacion cuando se combinaban restricciones de formato de salida como "no prose" y "no markdown", consumiendo todo el presupuesto de tokens sin producir salida visible.

La version v2 se reentreno sobre un dataset reconstruido en el que cada fila se traza a una traza original de Opus y se eliminaron las filas con el patron de bucle. El repositorio GGUF incluye la capa MTP (multi-token prediction) en el propio archivo (blk.64, nextn.*), lo que habilita decodificacion especulativa en llama.cpp, y mantiene la misma escalera de cuantizacion y la misma importance matrix que el repositorio GGUF de v1.

Con 27.320.697.856 parametros (unos 27,3 mil millones) y un peso BF16 de 54,66 GB, el modelo esta en la franja que requiere cuantizacion agresiva para caber en GPU de consumo. El repo completo ocupa 184,9 GB e incluye desde BF16 hasta IQ1_M, ademas del proyector de vision en f16. No se han publicado mediciones de calidad de las cuantizaciones frente al BF16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con capa MTP para decodificacion especulativa y torre de vision separada |
| Parametros totales | 27.320.697.856 (~27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_XXS (imatrix), IQ2_XXS (imatrix), IQ1_M (imatrix, bloque MTP en q4_K); mmproj en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el repo base; FP8 y MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de unos 27,3 mil millones de parametros, y se ajusta sobre trazas de razonamiento de Claude Opus. La publicacion GGUF conserva la capa MTP (blk.64, nextn.*) dentro del archivo, lo que permite decodificacion especulativa en llama.cpp, y separa la torre de vision en un mmproj f16 de 0,93 GB que se carga de forma opcional. La cuantizacion se genero con importance matrix (imatrix) para los niveles IQ, y el bloque MTP se mantiene a q4_K incluso en IQ1_M para no degradar la decodificacion especulativa.

El entrenamiento de v2 se hizo sobre un dataset reconstruido en el que cada fila se traza a una traza original de Opus y se eliminaron las filas que reproducían el bucle de autoverificacion de v1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor declara que la calidad de las cuantizaciones frente al BF16 de origen no se midio (sin KL divergence ni perplexity por archivo).

## Capacidades

- Generacion de texto y razonamiento: el ajuste sobre trazas de Opus busca mejorar el razonamiento paso a paso y la autoverificacion controlada.
- Modo de razonamiento con etiquetas think: el modelo soporta razonamiento explicito, aunque los benchmarks publicados se midieron con thinking off.
- Vision: pipeline image-text-to-text, con torre de vision en mmproj f16 opcional; permite entrada de imagen y texto.
- Codigo y matematicas: no se detallan capacidades especificas en la informacion disponible, pero el ajuste sobre trazas de razonamiento suele cubrir estos dominios.
- Tool calling / function calling: no se documenta explicitamente en la model card.
- Agentes y razonamiento multi-paso: la capa MTP y el modo de razonamiento lo hacen apto para flujos multi-paso, aunque no hay evaluacion publicada de agentes.
- Multilingue: no disponible; no se listan idiomas soportados.
- Decodificacion especulativa: soportada via capa MTP en llama.cpp.
- Restricciones de formato de salida: v2 corrige el bucle de v1 al combinar restricciones como "no prose" y "no markdown".

## Casos de uso

- Razonamiento asistido en local: usar el modelo en llama.cpp con cuantizacion Q4_K_M (16,81 GB) para tareas de analisis y resolucion de problemas en una estacion de trabajo con una sola GPU de 24 GB, aprovechando el modo de razonamiento con etiquetas think.
- Procesamiento de documentos con imagen: cargar el mmproj f16 junto con el modelo para extraer informacion de capturas, diagramas o formularios escaneados en un pipeline image-text-to-text.
- Generacion de codigo en local: integrar el modelo en un editor o CLI mediante llama.cpp para autocompletado y explicacion de codigo, eligiendo Q5_K_M (19,54 GB) si se busca mayor fidelidad y hay VRAM suficiente.
- Despliegue en Apple Silicon: usar los repos hermanos MLX 4-bit u 8-bit, o MTPLX 3-bit/4-bit con cabeza MTP, para decodificacion especulativa en Mac con memoria unificada.
- Servicio de chat con contexto largo: desplegar con llama.cpp server o vLLM (para el repo BF16/FP8) y reservar VRAM para la cache KV, ya que el autor no midio el ajuste de memoria de cada archivo.
- Investigacion sobre destilacion de razonamiento: comparar las salidas del modelo con las trazas de Opus originales para estudiar como se transfiere el razonamiento y donde aparecen divergencias.
- Evaluacion de cuantizaciones: usar la escalera completa (de BF16 a IQ1_M) para medir el impacto de la cuantizacion en tareas de razonamiento, ya que el autor no publico esas metricas.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente en BF16, no a los archivos GGUF. Se midieron con lm-evaluation-harness, 0-shot, loglikelihood (opcion multiple), chat template desactivado y --limit 500 por tarea. La columna Delta es la comparacion relevante frente al base; los valores absolutos no son comparables con otros harness.

| Tarea | Metrica | Base | v2 | Delta | Delta v1 |
|---|---|---:|---:|---:|---:|
| wikitext | word perplexity (menor es mejor) | 8,4335 | 8,3788 | −0,055 | −0,09 |
| mmlu | acc | 0,8494 | 0,8476 | −0,002 | −0,001 |
| hellaswag | acc_norm | 0,7420 | 0,7500 | +0,008 | −0,002 |
| arc_challenge | acc_norm | 0,5880 | 0,6220 | +0,034 | +0,042 |
| gpqa_diamond | acc_norm | 0,2323 | 0,4697 | +0,237 | +0,263 |

GPQA-Diamond se midio por loglikelihood con thinking off, por lo que el modelo base puntua cerca del azar (25%); no debe compararse con la puntuacion publicada por Qwen, medida con thinking on y otro harness. ARC-Challenge esta cerca de saturarse y con 500 muestras los deltas tienen poco margen. No hay mediciones de calidad de las cuantizaciones GGUF frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 54,66 GB; Q8_0 29,05 GB; Q6_K 22,43 GB; Q5_K_M 19,54 GB; Q4_K_M 16,81 GB; Q3_K_M 13,50 GB; IQ3_XXS 11,43 GB; IQ2_XXS 8,67 GB; IQ1_M 7,87 GB. Hay que sumar la cache KV y, si se usa vision, 0,93 GB del mmproj f16.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 4090 24 GB para Q6_K y Q5_K_M; RTX 4090, RTX 3090 o RTX 4080 para Q4_K_M y Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB con IQ3_XXS o IQ2_XXS, asumiendo perdida de calidad no medida.
- Opciones de despliegue: llama.cpp (formato nativo, con soporte MTP), Ollama si se importa el GGUF, y vLLM o SGLang para el repo BF16/FP8 (no para estos GGUF). En Apple Silicon, mlx-vlm con los repos MLX 4-bit/8-bit o MTPLX 3-bit/4-bit.
- Latencia y throughput: no disponibles; el autor no publico mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Opus-Distill-v2-clean-GGUF (este) | ~27,3 mil millones | no disponible | Apache 2.0 | GGUF | Destilado de trazas de Opus, vision via mmproj, MTP |
| Qwen/Qwen3.8-27B (base) | ~27,3 mil millones | no disponible | no disponible en la informacion | safetensors | Sin ajuste de razonamiento; referencia de los benchmarks |
| Qwen3.8-27B-Opus-Distill (v1) | ~27,3 mil millones | no disponible | Apache 2.0 | GGUF | Bucle de autoverificacion con restricciones de formato; v2 lo corrige |
| Qwen3.8-27B-Opus-Distill-v2 (BF16) | ~27,3 mil millones | no disponible | Apache 2.0 | safetensors | Fuente de estas cuantizaciones; mismas metricas de benchmark |

## Limitaciones y advertencias

- Calidad de cuantizacion no medida: no hay KL divergence ni perplexity por archivo; el autor recomienda elegir por tamano y dejar margen para la cache KV.
- Benchmarks limitados: solo cinco tareas, 0-shot, loglikelihood y 500 muestras; GPQA-Diamond con thinking off no refleja el rendimiento real del modelo en razonamiento.
- Riesgo de bucle de razonamiento: v2 corrige el caso reportado de v1, pero no hay garantia de que no aparezcan otros patrones de bucle con restricciones de formato nuevas.
- Sesgos: no se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Idiomas: no se listan idiomas soportados; no se puede garantizar calidad multilingue.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.8-27B y de trazas de Opus; conviene revisar las condiciones de ambos origenes antes de un uso comercial.
- Vision opcional: sin cargar el mmproj f16, el modelo no procesa imagenes aunque el pipeline declarado sea image-text-to-text.
- Tool calling y agentes: no documentados en la model card; no asumir soporte sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-clean-GGUF
- Modelo fuente BF16: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2
- Version FP8: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-FP8
- MLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-4bit
- MLX 8-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MLX-8bit
- MTPLX 3-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-3bit
- MTPLX 4-bit: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-v2-MTPLX-4bit
- Modelo v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill
- Repo GGUF de v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill-GGUF
- Discusion del bug de v1: https://huggingface.co/barozp/Qwen3.8-27B-Opus-Distill/discussions/1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
