# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es una coleccion de cuantizaciones GGUF calibradas del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterated" (sin la subspace de rechazo) del modelo Mistral 5 Flash Preview de Mistral AI. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones de parametros activos, y fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

La relevancia de esta ficha radica en que ofrece cuantizaciones GGUF de 1,74 a 4,42 bits por peso, lo que permite ejecutar un modelo de 422B en hardware con memoria limitada mediante llama.cpp. El modelo base destaca en cargas de trabajo agenticas y de programacion, con una ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen). La variante "uncensored" ortogonaliza 106 escritores BF16 del residual stream contra la subspace de rechazo, manteniendo intactos los expertos enrutados MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion hibrida GDN + DSA (segun llama.cpp) |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (modelo base); 32.768 en el ejemplo de uso |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (multi-shard), con expertos enrutados nativos MXFP4 y proyecciones no enrutadas Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos, preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La model card menciona una arquitectura hibrida GDN + DSA (requiere un build de llama.cpp con soporte `nemochonk`), un tokenizador `n4-v6` con vocabulario de aproximadamente 262.000 tokens y tokenizacion Mistral v15 `tekken`. El modelo soporta multiples niveles de esfuerzo de razonamiento (low, high, max), con high como valor por defecto.

La variante Uncensored se obtiene ortogonalizando 106 escritores BF16 del residual stream en los bloques 8 a 49 contra la subspace de rechazo, sin modificar los expertos enrutados MXFP4. Las cuantizaciones GGUF se calibran con `llama-perplexity` sobre 160x512 tokens en WikiText-2, Mistral v15 chat y texto reservado. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen, salida de texto.
- Programacion y tareas agenticas, incluyendo uso de herramientas multi-paso y tareas de horizonte largo.
- Soporte de tool calling / function calling y flujos agenticos multi-paso.
- Ventana de contexto de hasta 1M tokens para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin censura (abliterated) para reducir rechazos en dominios sensibles, a costa de posibles riesgos de seguridad.

## Casos de uso

- Copilotos de programacion: el modelo puede generar y revisar codigo en pipelines de CI/CD, aprovechando su fuerza en cargas de programacion y su soporte de tool calling para invocar linters, compiladores o tests.
- Flujos agenticos multi-paso: con 1M tokens de contexto y esfuerzo de razonamiento configurable, puede gestionar sesiones agenticas largas que mantienen estado de herramientas y documentos extensos.
- Analisis de documentos largos: la ventana de 1M tokens permite procesar informes, contratos o bases de codigo completas sin troceado agresivo.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y entrada de imagen (por ejemplo, capturas o documentos escaneados) para resolucion de incidencias.
- Generacion de codigo en produccion: integracion en entornos de desarrollo mediante llama-server con tool calling y decodificacion especulativa si el backend lo soporta.
- Investigacion en seguridad de modelos: la variante abliterated permite estudiar el comportamiento de modelos sin subspace de rechazo y evaluar riesgos de alineacion.
- Despliegue en memoria limitada: las cuantizaciones IQ1_S (91,70 GB) e IQ2_XXS (120,30 GB) permiten ejecutar el modelo en hosts con VRAM o RAM limitada, aunque con mayor divergencia KL.

## Benchmarks y rendimiento

La model card proporciona metricas de cuantizacion (divergencia KL media, acuerdo Top-1 y answer check) frente a la referencia abliterated MXFP4 + BF16:

| Quant | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00263 | 98,14% | 7/7 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07213 | 91,33% | 7/7 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12733 | 87,91% | 7/7 |
| IQ2_XS | 138,22 GB | 2,62 | 0,48408 | 75,47% | 7/7 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69838 | 70,07% | 7/7 |
| IQ1_M | 104,62 GB | 1,98 | 0,85075 | 67,60% | 7/7 |
| IQ1_S | 91,70 GB | 1,74 | 1,15191 | 61,78% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 91,70 GB (IQ1_S) hasta 233,34 GB (MXFP4_MOE), segun la cuantizacion elegida.
- Hardware recomendado por Mistral para el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU consumer; requiere multiples GPU de datacenter o hosts con gran cantidad de RAM.
- Opciones de despliegue: llama.cpp / llama-server con soporte `nemochonk` (GDN + DSA), flags `-fit off` y `--special` para tokenizacion `tekken`; ejemplo con `-ngl 99 -fa on -c 32768`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B totales / 24,1B activos | 1M (base) | Mistral 5 Ecosystem Open-Weight | GGUF en Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight | Pesos originales en Hugging Face |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B totales / 24,1B activos | 1M (base) | Mistral 5 Ecosystem Open-Weight | Pesos abliterated en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina la subspace de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado o peligroso; no esta recomendada para produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue fuera de los idiomas de entrenamiento del modelo base.
- La licencia Mistral 5 Ecosystem Open-Weight impone restricciones de uso comercial; es necesario revisar LICENSE.md y NOTICE antes de desplegar.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_XL e inferiores) estan pensadas para hosts con memoria limitada y presentan mayor divergencia KL y menor acuerdo Top-1.
- Requiere un build especifico de llama.cpp con soporte `nemochonk` (GDN + DSA); las versiones estandar pueden no cargar el modelo.
- Todos los shards de una misma cuantizacion deben mantenerse en el mismo directorio.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo abliterated original: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/MANIFEST
- LICENSE.md: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF/blob/main/NOTICE
