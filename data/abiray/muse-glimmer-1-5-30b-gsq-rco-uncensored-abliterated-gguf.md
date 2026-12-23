# Abiray/Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-abliterated-GGUF es una recopilación de cuantizaciones GGUF publicada por el usuario Abiray a partir del modelo multimodal Muse-Glimmer-1.5-30B. El paquete combina las rejillas de cuantización no uniformes GSQ-RCO del repositorio ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF con los vectores residuales de rango 1 obtenidos mediante "abliteration" del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, con el objetivo de ofrecer variantes sin filtros de contenido manteniendo la fidelidad numérica del modelo original.

El modelo base es un vision-language de 30 000 millones de parámetros con pipeline image-text-to-text, pensado para tareas de conversación, generación de código y razonamiento multimodal. La contribución principal de este repositorio es doble: por un lado, builds autónomos en GGUF con cuantizaciones IQ3_S, IQ3_XXS e IQ2_S evaluados con métricas de perplejidad y divergencia KL frente al BF16 sin cuantizar; por otro, adaptadores LoRA GGUF de rango 1 (7,77 MB en F32) que permiten aplicar el "uncensoring" sobre cualquier GGUF original del modelo con un factor de escala ajustable en tiempo de ejecución.

Es relevante para desarrolladores que despliegan modelos multimodales en hardware de consumo (12-16 GB de VRAM) mediante llama.cpp y necesitan control fino sobre el grado de modificación del comportamiento del modelo sin reentrenar ni recomprimir los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 30B (según denominación del modelo base; el recuento de parámetros del repo figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones se realizaron con n_ctx = 512) |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ3_XXS, IQ2_S (rejillas GSQ-RCO); LoRA GGUF en F32 y F16; se mencionan además IQ2_XS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K en el repositorio hermano con imatrix i1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO). Lo que sí se documenta es el proceso de modificación aplicado en este repositorio: los pesos del modelo original meta-models/Muse-Glimmer-1.5-30B se modifican mediante "abliteration", una técnica de edición de pesos que actúa sobre los "residual writers" (104 writers modificados, 208 tensores) para reducir la probabilidad de respuestas rechazadas por filtros de contenido.

La cuantización emplea rejillas GSQ-RCO no uniformes, que según las mediciones del autor ofrecen mejor retención de fidelidad que las cuantizaciones imatrix estándar en rangos de 2-3 bits. Los adaptadores LoRA incluidos son una factorización exacta de rango 1 (r = 1, alpha = 1,0) de la diferencia entre el modelo original y la versión Uncensored, verificada con paridad BF16 del 100,00000 %. Esto permite aplicar el efecto de "uncensoring" con un multiplicador escalar (--lora-scaled) sobre cualquier GGUF no editado del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con proyector de visión opcional (mmproj-BF16 mencionado en el repositorio hermano).
- Generación de código (etiqueta "coding" en la model card).
- Razonamiento y conversación general.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos de contenido, con intensidad ajustable mediante el factor de escala del adaptador LoRA.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: las builds IQ3_S (14,85 GB, ~12,16 GB de VRAM estimada) e IQ3_XXS (14,19 GB, ~11,50 GB de VRAM) permiten ejecutar un modelo de 30B multimodal en tarjetas de 12-16 GB con llama.cpp, manteniendo una fidelidad de 91,32 % y 89,22 % de Top-1 respectivamente frente al BF16 de referencia.
- Investigación sobre edición de pesos y "abliteration": los adaptadores LoRA de rango 1 (7,77 MB en F32) permiten estudiar el efecto de la modificación de comportamiento con un control continuo de intensidad (--lora-scaled), sin necesidad de recomprimir el modelo ni de mantener dos copias de los pesos.
- Evaluación comparativa de cuantizaciones: las métricas publicadas (PPL, KLD medio, KLD al 99,9 %, Top-1, RMS dp) sobre WikiText-2 con 8 chunks y n_ctx = 512 sirven como referencia reproducible para comparar esquemas de cuantización GSQ-RCO frente a imatrix estándar.
- Flujos de visión-lenguaje en local: el pipeline image-text-to-text permite tareas de descripción de imágenes o preguntas sobre imágenes en entornos sin conexión, siempre que se añada el proyector de visión (mmproj) correspondiente.
- Generación de código asistida en estaciones de trabajo: la etiqueta "coding" y el tamaño de 30B lo sitúan como candidato para autocompletado y generación de código en local, con la ventaja de no depender de APIs externas.
- Pipelines de investigación con contenido sensible: para equipos que necesitan estudiar sesgos, seguridad o robustez de modelos, la versión "uncensored" con escala ajustable permite explorar el espacio entre el modelo filtrado y el modificado de forma controlada.
- Integración en servidores compatibles con la API de OpenAI: la etiqueta "endpoints_compatible" y el formato GGUF permiten servirlo con llama.cpp server o herramientas compatibles para sustituir endpoints en pruebas internas.

## Benchmarks y rendimiento

Evaluaciones con `llama-perplexity` sobre WikiText-2 (`wiki.test.raw`, 8 chunks, `n_ctx = 512`) frente al baseline `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` BF16 (PPL base = 7,4240). Menor PPL, KLD y RMS dp es mejor; mayor Top-1 es mejor.

| Build | Tamano | VRAM est. | PPL | Diff vs BF16 | Mean KLD | 99,9 % KLD | Top-1 | RMS dp |
|---|---|---|---|---|---|---|---|---|
| IQ3_S | 14,85 GB | 12,16 GB | 7,6012 | +0,1772 | 0,06142 | 1,7133 | 91,32 % | 6,97 % |
| IQ3_XXS | 14,19 GB | 11,50 GB | 7,8433 | +0,4193 | 0,09598 | 4,1214 | 89,22 % | 9,23 % |
| IQ2_S | 12,97 GB | 10,28 GB | 8,1799 | +0,7559 | 0,13470 | 5,8332 | 87,75 % | 10,58 % |

Adaptadores LoRA sobre el GGUF original ISTA-DASLab IQ3_XXS (12,63 GB total, 9,94 GB GPU):

| Configuracion | Tamano adaptador | VRAM est. | PPL | Diff vs BF16 | Mean KLD | 99,9 % KLD | Top-1 | RMS dp |
|---|---|---|---|---|---|---|---|---|
| ISTA IQ3_XXS original (referencia filtrada) | — | 9,94 GB | 8,0040 | +0,5800 | 0,13072 | 3,6199 | 87,60 % | 10,18 % |
| ISTA IQ3_XXS + LoRA-F32 (escala 1,0) | 7,77 MB | 9,95 GB | 8,0509 | +0,6269 | 0,12626 | 4,0404 | 87,89 % | 10,12 % |
| ISTA IQ3_XXS + LoRA-F16 (escala 1,0) | 3,89 MB | 9,95 GB | 8,0724 | +0,6484 | 0,12513 | 3,6585 | 87,55 % | 10,09 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada (excluyendo `token_embd.weight`, 2,69 GB en BF16, que llama.cpp mantiene en RAM del sistema): IQ3_S ~12,16 GB; IQ3_XXS ~11,50 GB; IQ2_S ~10,28 GB; LoRA-F32 sobre IQ3_XXS original ~9,95 GB.
- GPU recomendadas: el autor orienta las builds a GPU de 12-16 GB; la build IQ3_S se presenta como "flagship pick" para GPU de 16 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB de VRAM con las builds IQ2_S, IQ3_XXS e IQ3_S, siempre que se considere el margen adicional para contexto, caché KV y proyector de visión.
- Opciones de despliegue: llama.cpp (llama-perplexity y llama.cpp server); el repositorio hermano con imatrix i1 incluye mmproj-BF16 para la parte de visión. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La única comparación interna disponible es entre las propias builds del repositorio y el GGUF original de ISTA-DASLab:

| Aspecto | Esta build (IQ3_S) | ISTA IQ3_XXS original | LoRA-F32 sobre IQ3_XXS |
|---|---|---|---|
| Tamano | 14,85 GB | 12,63 GB | 12,63 GB + 7,77 MB |
| VRAM est. | 12,16 GB | 9,94 GB | 9,95 GB |
| PPL (WikiText-2) | 7,6012 | 8,0040 | 8,0509 |
| Top-1 | 91,32 % | 87,60 % | 87,89 % |
| Comportamiento | Uncensored integrado | Filtrado | Uncensored con escala ajustable |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- El recuento de parámetros (30B) figura como no verificado en la información del repositorio; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Los benchmarks publicados (PPL, KLD, Top-1) se midieron únicamente sobre WikiText-2 con n_ctx = 512 y 8 chunks; no hay evaluación de capacidades (razonamiento, código, visión) ni de comportamiento multilingüe.
- La modificación "uncensored/abliterated" reduce los rechazos del modelo, lo que implica un riesgo mayor de generar contenido sensible o inapropiado; debe evaluarse antes de cualquier uso en producción orientado al público.
- El factor de escala del LoRA modifica el comportamiento de forma continua; valores superiores a 1,0 (el autor menciona un boost de 1,25) pueden degradar la calidad y no están evaluados en la tabla de métricas.
- La VRAM estimada excluye `token_embd.weight` (2,69 GB en BF16), que queda en RAM del sistema; el consumo real depende de la longitud de contexto, la cuantización de la caché KV y del proyector de visión opcional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones de "abliteration" pueden conllevar consideraciones éticas y legales adicionales que el autor no documenta.
- No hay información sobre sesgos conocidos, idiomas soportados ni alucinación más allá de lo que se deduce de las métricas de perplejidad.
- El repositorio no documenta la arquitectura ni el entrenamiento del modelo base, por lo que no es posible verificar afirmaciones sobre su origen o datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-abliterated-GGUF
- Carpeta de adaptadores LoRA: https://huggingface.co/Abiray/Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-abliterated-GGUF/tree/main/lora
- Repositorio hermano con imatrix i1 y mmproj-BF16: https://huggingface.co/Abiray/Muse-Glimmer-1.5-30B-Uncensored-abliterated-i1-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo Uncensored de OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
