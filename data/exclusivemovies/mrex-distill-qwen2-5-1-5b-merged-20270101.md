# ExclusiveMovies/mrex-distill-qwen2-5-1-5b-merged-20270101

## Resumen

MR EX es un modelo derivado de `Qwen/Qwen2.5-1.5B-Instruct` al que se le ha fusionado (merge) un adaptador LoRA entrenado en un banco de prompts de árabe egipcio, con `Qwen/Qwen2.5-7B-Instruct` (cuantizado a 4 bits) como modelo profesor. Lo publica ExclusiveMovies, una entidad que opera bajo la identidad de modelo "MR EX" y la licencia de EXCLUSIVE MOVIES LTD. El resultado es un modelo de pesos completos que puede ejecutarse sin cargar ningún adaptador adicional.

El modelo hereda íntegramente la arquitectura y el tokenizador de Qwen2.5-1.5B-Instruct (transformador decoder-only) y suma la adaptación aprendida en la "run 3" del proceso de destilación: 146 pasos sobre 578 filas de entrenamiento y 23 filas de validación. Con 1.543.714.304 parámetros y un repositorio de 3,1 GB en safetensors bfloat16, el interés práctico reside en su tamaño reducido para despliegue en GPU de consumo, no en una mejora general de capacidades.

Es relevante ahora porque ejemplifica un flujo de publicación con verificación tensorial exhaustiva del merge y, al mismo tiempo, deja explícito un hueco importante: la equivalencia funcional entre `base + adaptador` y el modelo fusionado no ha sido comprobada todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base `Qwen/Qwen2.5-1.5B-Instruct`) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el adaptador se entreno sobre un banco de prompts de arabe egipcio; el modelo base es multilingue segun Qwen) |
| Licencia | no disponible en los metadatos del Hub; la model card indica pesos base de Qwen bajo Apache-2.0 y publicacion bajo licencia de EXCLUSIVE MOVIES LTD |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct sin modificaciones estructurales: 338 tensores con los mismos nombres, formas y tipos que el modelo base. El adaptador LoRA se aplico únicamente sobre las 112 proyecciones q/k/v/o, con rango `r = 16` y `alpha = 32` (escala 2,0). El merge se realizó en streaming, sin GPU y sin cargar el modelo completo en memoria: el fichero base se mapea en memoria, los 226 tensores no tocados por el adaptador se copian byte a byte y los 112 restantes se decodifican desde bfloat16, se les suma `(B @ A) * 2.0` y se recodifican con redondeo round-to-nearest-even.

El entrenamiento de origen es la "run 3": 146 de 146 pasos planificados, 578 filas de entrenamiento y 23 de validación (holdout por bases de prompt completas), semilla 13, sobre una Tesla T4. La pérdida media de tokens en validación bajó de 3,1745 a 1,1092 y la perplejidad de 23,92 a 3,03. El profesor fue `Qwen/Qwen2.5-7B-Instruct` en 4 bits, y los datos proceden de un banco de prompts de árabe egipcio. No se documenta uso de RLHF ni DPO.

La verificación del merge se hizo tensor a tensor por recomputación independiente: 226 tensores idénticos byte a byte al base, 112 tensores fusionados dentro de un ulp de bf16 respecto a `base + (B @ A) * 2.0` recalculado en float64, y 0 fallos.

## Capacidades

- Generación de texto en el idioma y estilo del banco de prompts de árabe egipcio usado en el fine-tune.
- Adaptación específica al dominio de ese banco de prompts; no se documenta ninguna capacidad nueva fuera de él.
- Herencia de las capacidades del base Qwen2.5-1.5B-Instruct (razonamiento básico, código, matemáticas elementales, multilingüismo de Qwen), aunque no se aportan evaluaciones que confirmen su conservación tras el merge.
- Soporte de tool calling y function calling: heredado del base, no verificado en este modelo.
- Soporte para agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking o decodificación especulativa: no disponible.

## Casos de uso

- Procesamiento de texto en árabe egipcio: el adaptador se entrenó sobre un banco de prompts de esa variedad dialectal, por lo que encaja en tareas de generación y normalización de texto en ese registro concreto.
- Clasificación o etiquetado de mensajes en árabe egipcio en pipelines ligeros: con 1,5B de parámetros puede desplegarse en una sola GPU de consumo y servir como clasificador de baja latencia.
- Prototipado de asistentes conversacionales en entornos con presupuesto de VRAM reducido: el modelo ocupa aproximadamente 3,1 GB en bfloat16 y menos de 1,5 GB en cuantización de 4 bits.
- Investigación sobre flujos de merge de adaptadores LoRA: el repositorio documenta el método exacto (streaming, mapeo en memoria, recomputación en float64) y sirve de referencia reproducible para validar merges.
- Evaluación comparativa de destilación con profesor 4 bits: permite medir qué se transfiere de un profesor de 7B a un estudiante de 1,5B en un dominio acotado.
- Base para nuevos fine-tunes incrementales: al estar los pesos completos disponibles, se puede aplicar un nuevo adaptador sin encadenar LoRA sobre LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos del proceso son las métricas de validación del entrenamiento:

| Metrica (split de validacion, 23 filas) | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Perdida media de tokens | 3,1745 | 1,1092 |
| Perplejidad | 23,92 | 3,03 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones equivalentes para este modelo ni para el base fusionado.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 3,1 GB para los pesos, más la memoria de la caché KV (dependiente del contexto configurado).
- VRAM estimada en cuantización de 4 bits: del orden de 1 GB para los pesos, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cabe ampliamente en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; también en GPU de 8 GB si se cuantiza.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más en bfloat16 y con menos en 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el formato safetensors de Qwen2; no se publica ninguna receta de despliegue verificada.
- Latencia y throughput estimados: no disponibles.
- Hardware usado durante el desarrollo: una Tesla T4 para el entrenamiento y una máquina con 1 GB de RAM para el merge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MR EX distill Qwen2.5-1.5B merged (este) | 1,54B | no disponible | licencia de EXCLUSIVE MOVIES LTD sobre pesos base Apache-2.0 | Hub público, 0 descargas, 0 likes |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | Apache-2.0 | Hub público, ampliamente usado |
| Qwen2.5-7B-Instruct (profesor) | 7,6B aprox. | no disponible en esta ficha | Apache-2.0 | Hub público |

El modelo solo se diferencia del base por el adaptador fusionado sobre las proyecciones q/k/v/o; no hay datos de rendimiento que permitan afirmar una mejora general frente a Qwen2.5-1.5B-Instruct, y la equivalencia funcional con `base + adaptador` está pendiente de comprobar.

## Limitaciones y advertencias

- La equivalencia de salida entre `base + adaptador` y este modelo fusionado no está verificada: el autor indica explícitamente que falta esa comprobación y que la máquina que produjo el merge tenía 1 GB de RAM.
- Es un fine-tune sobre pesos Qwen, no un modelo entrenado desde cero; el autor lo señala de forma explícita.
- El entrenamiento se hizo con 578 filas de entrenamiento y 23 de validación, con una sola semilla (13) y una sola época de 146 pasos: el riesgo de sobreajuste y de generalización pobre fuera del banco de prompts es alto.
- El dominio del adaptador es un banco de prompts de árabe egipcio; no se documentan evaluaciones en otros idiomas ni en otros registros, aunque el base sea multilingüe.
- Riesgo de alucinación: no evaluado, ni en el base ni en el modelo fusionado.
- Sesgos conocidos: no documentados.
- Licencia: existe ambigüedad relevante para producción. Los metadatos del Hub no especifican licencia, la model card menciona Apache-2.0 para los pesos base y una licencia de EXCLUSIVE MOVIES LTD para la publicación. Antes de uso comercial debe aclararse qué términos rigen el modelo derivado.
- El repositorio se publicó por haber alcanzado el límite de almacenamiento privado de la cuenta, no tras una validación de calidad: no hay pipeline declarado, ni idiomas declarados, ni demos, con 0 descargas y 0 likes.
- Rendimiento y comportamiento no verificados en producción; recomendable ejecutar la comprobación de equivalencia y una batería de pruebas propias antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-distill-qwen2-5-1-5b-merged-20270101
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
