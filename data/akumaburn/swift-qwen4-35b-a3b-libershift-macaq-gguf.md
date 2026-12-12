# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF es un conjunto de cuantizaciones GGUF del modelo Swift-Qwen4-35B-A3B-LiberShift, publicado por el usuario akumaburn en Hugging Face. Se trata de un artefacto de investigación derivado de una cadena de ajustes: parte del modelo base de UkisAI (Swift-Qwen4-35B-A3B), un post-entrenamiento orientado a eficiencia de razonamiento sobre Qwen4-35B-A3B, al que después se le ha aplicado una edición para eliminar el rechazo (abliteration) y finalmente se ha cuantizado con la técnica MACaQ-R.

La arquitectura es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales según los safetensors del modelo base, aunque la nomenclatura comercial lo denomina "35B-A3B" (aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token). Incorpora capas DeltaNet con estado de tamaño fijo, una tabla de embeddings n-gram (PLE) de 20.500 millones de parámetros y un cabezal MTP para decodificación auto-especulativa. El pipeline declarado es image-text-to-text, con un proyector de visión separado.

Su relevancia es doble: por un lado, demuestra un flujo de cuantización con refinamiento MACaQ-R que reduce la divergencia KL frente al BF16 en torno a un 21% en Q4; por otro, es un modelo con la alineación de seguridad eliminada deliberadamente, lo que lo convierte en un objeto de estudio para investigación sobre seguridad, no en una herramienta de producción. La licencia declarada es Apache 2.0, pero la model card lo etiqueta explícitamente como research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet, tabla n-gram (PLE) y cabezal MTP; arquitectura GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3B (denominacion A3B); no disponible el desglose exacto |
| Longitud de contexto | 32K tokens en las mediciones de VRAM (contexto soportado maximo no disponible) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K + MACaQ-R, Q5_K_M + MACaQ-R, Q4_K_M + MACaQ-R, Q4_K_S + MACaQ-R |
| Idiomas soportados | No disponibles (calibracion multilingue diversa, pero sin lista oficial) |
| Licencia | Apache 2.0 (declarada); etiquetado research-only en la model card |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF F16 separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención híbrida: combina capas de atención estándar con capas DeltaNet que mantienen un estado de tamaño fijo, lo que hace que el coste de contexto sea bajo en comparación con atención cuadrática pura. La tabla de embeddings n-gram (PLE) contiene 20.500 millones de parámetros y se usa como lookup de entrada; en llama.cpp reside en memoria host mapeada, no en VRAM. El cabezal MTP (multi-token prediction) permite decodificación auto-especulativa mediante `--spec-type draft-mtp`. El pipeline image-text-to-text se resuelve con un proyector de visión aparte de 0,90 GB en F16.

El proceso de cuantización documentado por el autor es minucioso: conversión BF16 a GGUF con `convert_hf_to_gguf.py` (incluyendo el cabezal MTP), generación de una imatrix con `llama-imatrix` sobre 256 × 512 tokens de texto de calibración MoE multilingüe diverso, cuantización con `llama-quantize --imatrix` manteniendo los mixers de hiperconexión en BF16 (170 tensores pequeños) y `blk.1.ple_conv1d.weight` en F32, y finalmente refinamiento MACaQ-R con 64 iteraciones y 131.072 tokens de calibración. El refinamiento re-elige los códigos de peso de 4/5/6 bits dentro de cada bloque contra activaciones de calibración, manteniendo escalas de bloque y tipos de tensor de llama.cpp, de modo que los ficheros corren en llama.cpp estándar sin runtime especial.

No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron RLHF o DPO más allá de la mención a un post-entrenamiento "reasoning-efficient" por parte de UkisAI. La edición de rechazo (abliteration) se aplicó sobre el checkpoint BF16 antes de la cuantización.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imágenes mediante el proyector de visión separado (`mmproj-…-F16.gguf`).
- Razonamiento eficiente: el modelo base es un post-entrenamiento orientado a reducir el coste de razonamiento.
- Decodificación auto-especulativa con el cabezal MTP integrado (`--spec-type draft-mtp`).
- Soporte de contexto largo (32K tokens medidos en las pruebas de VRAM).
- Capacidades multilingües inferidas del corpus de calibración diverso, aunque sin lista oficial de idiomas.
- Ausencia deliberada de moderación de contenido: responde a solicitudes que el modelo base rechazaría.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve para estudiar cómo se comporta un modelo sin rechazo ante prompts dañinos, en entornos controlados y con supervisión, comparando sus respuestas con las del modelo base alineado.
- Evaluación de técnicas de cuantización: los ficheros MACaQ-R permiten reproducir y auditar el flujo de refinamiento (imatrix, overrides de tensor, refinamiento MACaQ-R) y medir la divergencia KL frente a BF16 con `llama-perplexity --kl-divergence`.
- Estudio de arquitecturas híbridas MoE + DeltaNet: las capas DeltaNet de estado fijo y la tabla n-gram de 20.500 millones de parámetros son un caso práctico para analizar el coste de contexto y el uso de memoria host frente a VRAM.
- Pruebas de decodificación especulativa: el cabezal MTP incluido permite medir el impacto en throughput de `--spec-type draft-mtp` en distintas cuantizaciones y GPUs.
- Benchmarking de despliegue en llama.cpp: los distintos tamaños (de Q4_K_S de 35,2 GB a Q8_0 de 60,3 GB) permiten caracterizar latencia y throughput en tarjetas de 24, 32, 40-48 GB.
- Evaluación de modelos multimodales sin moderación: con el proyector de visión cargado, se puede estudiar el comportamiento image-text-to-text en condiciones de laboratorio.
- Análisis de sesgos y robustez en modelos abliterated: comparar la tasa de cumplimiento y la calidad de respuesta frente a la versión alineada.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí incluye métricas de fidelidad de cuantización (divergencia KL frente a BF16 sobre WikiText-2, 80 × 512 tokens, vocabulario completo) y de coincidencia del token top-1:

| Fichero | Tipo | Tamano | VRAM a 32K | KL vs BF16 (media) | KL cuantizacion estandar | Mismo top token que BF16 |
|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 plano | 60,3 GB | ~40 GB | 0,0221 | — | 93,8% |
| Q6_K | Q6_K + MACaQ-R | 51,7 GB | ~32 GB | 0,0295 | 0,0309 | 92,7% |
| Q5_K_M | Q5_K_M + MACaQ-R | 41,5 GB | ~28 GB | 0,0414 | 0,0462 | 91,4% |
| Q4_K_M | Q4_K_M + MACaQ-R | 36,6 GB | 24,3 GB (medido) | 0,0762 | 0,0873 | 88,6% |
| Q4_K_S | Q4_K_S + MACaQ-R | 35,2 GB | ~23 GB | 0,0845 | 0,0955 | 87,9% |
| BF16 | BF16 (profesor MACaQ-R) | 112,8 GB | ~74 GB | 0 | — | 100% |

Según el autor, la receta estándar de llama.cpp sin overrides da 0,0972 en Q4_K_M y 0,1066 en Q4_K_S; MACaQ-R más los overrides reducen la KL de Q4 en torno a un 21%. Mantener los mixers de hiperconexión en BF16 redujo la KL un 18% en Q8_0 (0,0271 → 0,0222) y un 9% en Q4_K_M (0,0972 → 0,0885). No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: ~23 GB (Q4_K_S), 24,3 GB medidos (Q4_K_M), ~28 GB (Q5_K_M), ~32 GB (Q6_K), ~40 GB (Q8_0), ~74 GB (BF16).
- GPU recomendadas: RTX 4090 de 24 GB para Q4_K_S o Q4_K_M con contexto corto o sin proyector de visión; RTX 5090 o A6000 de 32 GB para Q4_K_M y Q5_K_M; A100 40 GB o dos GPUs para Q6_K; A100/H100 80 GB para Q8_0 y BF16.
- En consumer GPU: Q4_K_S y Q4_K_M caben en 24 GB de forma ajustada; 32 GB es la opción cómoda.
- Memoria host: la tabla n-gram de 20,5B parámetros ocupa 14-22 GB de cada fichero y llama.cpp la mantiene en RAM host mapeada, no en GPU.
- Despliegue: llama.cpp estándar con soporte Qwen4 (arquitectura `qwen4exp`), cargando el fichero `-00001-of-` en los splits; opciones de decodificación especulativa con `--spec-type draft-mtp` y `-fa on`.
- Throughput medido: 88 tok/s en Q4_K_M con kernel F16/F32 de la conv depthwise frente a 100 tok/s con el fallback im2col + matmul (BF16), es decir, un 13% más rápido con el tensor en F32.
- Overhead de ejecución medido: 1,8 GB adicionales sobre los tensores residentes en GPU; prescindir del mmproj ahorra 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF (este) | ~56B totales / ~3B activos | 32K medidos | BF16 a Q4_K_S con MACaQ-R | Apache 2.0, research-only | GGUF en HF |
| Swift-Qwen4-35B-A3B-LiberShift (base) | ~56B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | HF |
| Swift-Qwen4-35B-A3B (UkisAI) | ~56B totales / ~3B activos | No disponible | BF16 | No disponible | HF |
| Qwen4-35B-A3B (original) | ~35B / ~3B activos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo (benchmarks de capacidad) entre estas variantes en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente: el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo base rechaza, sin moderación de contenido.
- Etiquetado research-only por el autor, con descargo de responsabilidad explícito y sin garantía; no apto para producción ni para uso comercial sin una evaluación legal y ética propia.
- Riesgo elevado de alucinación y de respuestas incorrectas, agravado por la ausencia de rechazo y por la cuantización de 4 bits en los ficheros más pequeños.
- La KL de 0,0762 en Q4_K_M implica una degradación medible frente a BF16; el 88,6% de coincidencia en el token top-1 indica divergencias en la generación.
- Idiomas soportados no documentados oficialmente; el rendimiento fuera del inglés y del chino puede ser irregular.
- El contexto máximo real no está confirmado más allá de los 32K usados en las mediciones.
- Los splits de fichero (Q8_0, Q6_K, BF16) requieren descargar la carpeta completa y apuntar a `-00001-of-`.
- El hash de salida en `macaq-recipes/*.recipe.json` corresponde al fichero antes del cambio de un solo tensor (`blk.1.ple_conv1d.weight` a F32), por lo que la verificación de integridad debe tenerlo en cuenta.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Modelo base (LiberShift, sin cuantizar): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- llama.cpp (runtime compatible): no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
