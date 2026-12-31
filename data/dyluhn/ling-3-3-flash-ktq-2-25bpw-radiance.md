# Dyluhn/Ling-3.3-flash-KTQ-2.25bpw-radiance

## Resumen

Ling-3.3-flash-KTQ-2.25bpw-radiance es una cuantizacion de 2,25 bits por parametro del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por el usuario Dyluhn en un contenedor del formato Radiance. El paquete integra tambien el drafter especulativo DSpark de inclusionAI/Ling-3.3-flash-dspark dentro del mismo fichero `.rad`, lo que reduce el espacio de pesos a un unico contenedor de 151,37 GiB. El objetivo declarado es ejecutar un modelo MoE de 564,465 millones de parametros (incluyendo torre de vision) en dos tarjetas Radeon AI PRO R9700 de 32 GB con arquitectura gfx1201, usando ROCm.

La relevancia tecnica reside en la agresividad y el metodo de la cuantizacion KTQ aplicada a los expertos enrutados, combinada con la decodificacion especulativa integrada. El autor documenta el impacto medido frente a los pesos FP8 oficiales con evaluaciones de perplejidad y KLD, pero no ha publicado resultados de benchmarks academicos completos (MMLU, GPQA o LiveCodeBench). La licencia MIT se hereda de la model card, aunque el uso requiere aplicar los parches de fuente `rad.diff` y `ktq.diff` sobre Radiance y radiance-ktq, por lo que no se abre con instalaciones estandar sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con drafter especulativo DSpark y atencion KDA (segun referencias del modelo base) |
| Parametros totales | 564,465 M (objetivo con vision); 570,894 M incluyendo drafter DSpark |
| Parametros activos | no disponible (se citan 547,608 M en expertos enrutados, pero no el numero de activos por token) |
| Longitud de contexto | 65,536 tokens en la configuracion probada (2,048 en tests de perplejidad) |
| Tipos de cuantizacion | KTQ 2.25 bpw: expertos enrutados a 2,0394 bpw (K2/K2.5), tronco denso a 8 bits, token embeddings, `lm_head` y torre de vision en BF16; drafter en 4 bits nativos |
| Idiomas soportados | no disponible (el conjunto de calibracion incluye datos multilingues) |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato contenedor de Radiance, 151,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un transformer de mezcla de expertos (MoE) multimodal con torre de vision. Esta version cuantizada conserva el tronco critico en alta precision: embeddings, `lm_head`, la torre de vision y 450 matrices densas, de atencion/KDA y de expertos compartidos, permanecen en BF16 o 8 bits. Los 34,816 expertos enrutados presentes en las capas 4 a 71 (104,448 matrices) se cuantizan con el codebook KTQ `mad`: K2 para todas las `gate_proj` y `up_proj`, y K2.5 para las `down_proj` de las capas 9, 16, 25, 35, 40, 50, 56 y 66, con K2 en el resto. Ademas se empaqueta el drafter DSpark con sus expertos nativos en 4 bits y una ventana fija de proposicion de 5 tokens, sin usar las dos matrices de proyeccion de confianza adaptativa.

El proceso de cuantizacion se documenta como capa por capa (L04-L71) sobre 524,288 posiciones activas muestreadas de 2,231 secuencias que totalizan 2,27 M de tokens de contexto completo, con datos de codigo, uso de herramientas, razonamiento, matematicas, STEM, multilingue y lectura de contexto largo. Cada experto usa Hessianas con encogimiento Empirical-Bayes hacia priors de capa igualados por traza (β ≥ 0,50, damping ridge σ_gu = 0,35, σ_dn = 1,00), dos rondas de reajuste de escalas y una ganancia escalar por capa para la suma de expertos enrutados. El drafter se ejecuta en modo especulativo con 5 tokens por paso. No se documenta informacion sobre RLHF, DPO ni composicion cerrada del dataset.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento multi-paso con modo de pensamiento (thinking) activable; el autor recomienda mantenerlo activado para edicion de identificadores exactos.
- Generacion de codigo con pruebas unitarias aprobadas en la suite de aceptacion interna.
- Uso de herramientas: function calling y eleccion de herramienta validados en la suite de aceptacion (subconjunto `tools`).
- Matematicas y aritmetica: la suite de aceptacion incluye comprobaciones de arithmetic y el conjunto de evaluacion incluye `math`.
- Capacidades multilingues verificadas en evaluacion de perplejidad sobre el subconjunto `multilingual` (2,047 posiciones).
- Recuperacion de aguja en contexto largo: prueba de 5,3K tokens superada.
- Vision sintetica: prueba superada dentro de la suite de 13 comprobaciones.
- Decodificacion especulativa integrada (DSpark) con aceptacion medida del 69,8% (391/560).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede mantener conversaciones con imagenes adjuntas y hasta 65,536 tokens de contexto, integrando DSpark para reducir latencia en respuestas cortas (43,5 tok/s combinados en la configuracion probada).
- Generacion de codigo con pruebas unitarias: la suite interna muestra 12/13 comprobaciones correctas y 51,7 tok/s en codigo; es adecuado para tareas de generacion con ejecucion de tests y verificacion, aunque el autor advierte de fallos en ediciones de identificadores exactos con thinking desactivado.
- Agentes con uso de herramientas: el soporte de tool calling y el subconjunto `tools` evaluados permiten encadenar llamadas a funciones en flujos de varios pasos, con aceptacion especulativa del 69,8%.
- Recuperacion en contexto largo: la prueba de aguja de 5,3K superada y la ventana de 64K lo habilitan para preguntas y respuestas sobre documentos extensos, si bien la perplejidad degrada un 13,53% frente a FP8 en el subconjunto `8K long`.
- Inferencia local en estaciones ROCm con GPUs de 32 GB: el modelo esta optimizado para dos Radeon AI PRO R9700 con 29,21 GiB de VRAM por tarjeta y 49,10 GiB de memoria fijada en host, escenario de interes para despliegues fuera de CUDA.
- Analisis de imagenes con salida textual: la torre de vision en BF16 preserva calidad en entrada de imagen, util para inspeccion, descripcion y extraccion de informacion.

## Benchmarks y rendimiento

Evaluacion de perplejidad frente a los pesos FP8 oficiales (activaciones BF16, KV cache BF16, estado recurrente FP32, solo objetivo):

| Evaluacion | Etiquetas | PPL FP8 | PPL cuantizada | Delta | KLD medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 test (2,048 tokens) | 310,038 | 2,3412 | 2,5919 | +10,71% | 0,2023 | 86,59% |
| Holdout mixto sin tocar | 10,498 | 3,2601 | 3,3621 | +3,13% | 0,0922 | 90,80% |
| Suite mixta enmascarada | 41,575 | — | — | +0,95% | 0,4501 | 77,80% |
| ↳ `code` | 2,047 | — | — | +0,10% | 0,0265 | 96,73% |
| ↳ `math` | 2,047 | — | — | +3,24% | 0,0870 | 90,52% |
| ↳ `multilingual` | 2,047 | — | — | +1,05% | 0,1247 | 85,69% |
| ↳ `web` | 2,047 | — | — | +3,32% | 0,1360 | 88,13% |
| ↳ `reasoning` | 1,945 | — | — | -4,27% | 0,1444 | 90,28% |
| ↳ `tools` | 5,764 | — | — | -1,0% a +0,9% | 0,118-0,279 | 84,0-93,0% |
| ↳ `8K long` | 8,142 | — | — | +13,53% | 0,5227 | 65,78% |

Notas: el piso de KLD en una pasada FP8 contra FP8 es 0,1398 (0,0613 en el subconjunto base y 0,2205 en tools), por lo que parte del KLD de la suite mixta no proviene de la cuantizacion. No se han publicado resultados de benchmarks tipo MMLU, GPQA o LiveCodeBench. La suite interna de 13 comprobaciones obtuvo 12 aciertos, con 43,5 tok/s combinados excluyendo el primer token y hasta 66,8 tok/s en codigo, tools y vision.

## Requisitos de hardware

- VRAM: 29,21 GiB por tarjeta en la configuracion probada, con 27,60 GiB de pesos y 940 MiB de pool KV; el modelo no cabe en una unica consumer GPU, ni siquiera una RTX 4090 de 24 GB por tarjeta, sin offload.
- Memoria de sistema: aproximadamente 100 GiB de RAM libre para el pool de expertos fijado en host (49,10 GiB fijados por tarjeta), embeddings y torre de vision.
- GPU objetivo: dos Radeon AI PRO R9700 (32 GB, gfx1201) con ROCm. En CUDA se menciona ejecucion end-to-end en la evaluacion de holdout, pero no se documenta rendimiento.
- Tiempo de carga: 95,8 s en frio.
- Motores de despliegue: servidor Radiance con parches `source/rad.diff` y `source/ktq.diff`; llama.cpp, vLLM, Ollama o TGI no estan soportados segun la documentacion disponible.
- Throughput: 43,5 tok/s combinados excluyendo el primer token, 51,7-66,8 tok/s en dominios concretos, con 69,8% de aceptacion especulativa.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dyluhn/Ling-3.3-flash-KTQ-2.25bpw-radiance | 564,5 B (objetivo) | 65,536 tokens | KTQ 2,25 bpw | MIT | Hugging Face |
| inclusionAI/Ling-3.3-flash (FP8) | 564,5 B | no disponible | FP8 | MIT (segun base) | Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark | 6,4 B (drafter) | no disponible | 4 bits | no disponible | Hugging Face |

El modelo cuantizado es la referencia directa del FP8 oficial y el autor mide una degradacion de perplejidad del +10,71% en WikiText-2 y +0,95% en la suite mixta. No se han proporcionado comparaciones con otras cuantizaciones de Ling-3.3-flash ni con modelos de tamano equivalente.

## Limitaciones y advertencias

- Requiere los parches `source/rad.diff` y `source/ktq.diff`: las versiones stock de Radiance y radiance-ktq no pueden abrir el archivo.
- Degradacion en contexto largo: +13,53% de perplejidad y Top-1 del 65,78% en el subconjunto `8K long` frente a FP8.
- Fallo comprobado en `multiturn` con thinking desactivado al editar identificadores exactos (`RAVEN-613` a `RAVEN-48` en lugar de `RAVEN-648`); hay que mantener thinking activado y verificar ediciones de ID.
- No se han publicado benchmarks academicos completos (MMLU, GPQA, LiveCodeBench); solo perplejidad y KLD frente al FP8 oficial.
- El masivo offload a RAM (49,10 GiB por tarjeta) exige aproximadamente 100 GiB de RAM libre y puede limitar el rendimiento en sistemas con memoria insuficiente.
- Solo esta optimizado y validado en dos Radeon AI PRO R9700 con gfx1201; el rendimiento en otras GPUs o en CUDA no esta documentado.
- Riesgo de alucinacion: no se han publicado mediciones especificas de tasas de alucinacion tras la cuantizacion.
- Sesgos: no se han documentado analisis de sesgos del modelo base ni del cuantizado.
- Idiomas soportados sin lista cerrada; la calibracion incluye datos multilingues pero no hay garantias para idiomas concretos.
- El pipeline expone `image-text-to-text`, pero no se especifican datos de evaluacion de vision mas alla de una prueba sintetica en la suite de aceptacion.
- Licencia MIT heredada: permitiria uso comercial, pero la dependencia de formatos y parches no estandar afecta a la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dyluhn/Ling-3.3-flash-KTQ-2.25bpw-radiance
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Repositorio radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Perfil de referencia de Radiance en Hugging Face: https://huggingface.co/StillDeadcode
