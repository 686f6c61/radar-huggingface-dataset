# Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF es una compilación cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`) de DeepSeek, publicada por Lucebox para su motor de inferencia DS4.1 sobre hardware AMD (Radeon AI PRO R9700 y Ryzen AI Max). El modelo base es un transformer de mezcla de expertos (MoE) con 754.638.867.584 parámetros totales según los metadatos del Hub, y esta build redistribuye los expertos enrutados en formatos de bloque propietarios ROCMFP (`Q2_0_ROCMFP2` y `Q3_0_ROCMFPX`) calibrados con una matriz de importancia de 262.144 tokens recogida directamente sobre los pesos 1214.

La relevancia de esta publicación es doble: por un lado, ofrece una cuantización de muy baja precisión (2,5 y 3,5 bits por peso en los expertos enrutados) que reduce el modelo a 388 GB o 405 GB de tamaño total, con 164 GiB o 179 GiB de expertos, permitiendo que un modelo de más de 750.000 millones de parámetros quepa residente en placas de 192 GB; por otro, incluye artefactos auxiliares completos: dos borradores de decodificación especulativa (`DSpark-draft`), un codificador de visión en BF16 (`mmproj`) y estadísticas de calibración y evaluación para reproducir las métricas.

La ficha se centra en la build cuantizada de Lucebox, no en el modelo base original de DeepSeek, cuyos detalles de entrenamiento y arquitectura interna no se documentan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); número de capas y dimensión de atención no disponibles (se mencionan 40 capas en la descripción de la cuantización y un ancho de modelo de 5120 en el proyector de visión) |
| Parametros totales | 754.638.867.584 (metadatos del Hub) |
| Parametros activos | no disponible (la descripción del borrador menciona 128 expertos enrutados con top-3 en el bloque `mtp.*`, pero no se indica el total de parámetros activos del modelo) |
| Longitud de contexto | no disponible (la matriz de importancia se calibró con 262.144 tokens, lo que sugiere soporte de contexto largo, pero no se confirma como longitud máxima) |
| Tipos de cuantizacion | `Q2_0_ROCMFP2` (tipo ggml 107, 10 bytes por 32 pesos, 2,5 bits, codebook {-1, 0, 1, 2} con escala ue4m3 cada 16 pesos); variante `fp2s` con bit 7 de la escala que invierte el codebook; `Q3_0_ROCMFPX` (tipo 104, 14 bytes por 32 pesos, 3,5 bits); atención, expertos compartidos y cabeza en Q8_0; borradores en Q2_K/Q4_K y MXFP4/Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en esta publicación) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de DeepSeek, en su actualización del 14 de diciembre de V4.1 Flash. La información disponible no detalla el número total de capas, la dimensión de las cabezas de atención ni la composición del dataset de entrenamiento; sí se sabe que el checkpoint original está en FP4 y que sirve de profesor de referencia para medir la degradación de la cuantización. La build de Lucebox conserva atención, expertos compartidos y cabeza en Q8_0, mientras que los expertos enrutados se comprimen a 2,5 o 3,5 bits por peso mediante formatos de bloque ROCMFP propietarios.

La innovación técnica principal es el esquema de calibración y cuantización: cada bloque elige su escala mediante búsqueda exhaustiva que minimiza el error cuadrático ponderado por activaciones, usando una matriz de importancia de 262.144 tokens recogida directamente sobre los pesos 1214 (`imatrix/v41-1214-262144.dat`, mediana de 3.008 tokens por experto, 35 de 15.360 expertos sin enrutar). Además, la publicación incluye dos borradores de decodificación especulativa extraídos del bloque `mtp.*` del checkpoint (tres etapas, 128 expertos enrutados top-3): uno en Q2_K/Q4_K de 4,6 GiB y otro con expertos repackados bit a bit a MXFP4 y proyecciones densas en Q8_0 de 7,4 GiB. El proyector de visión es un ViT de 32 capas con aligner hacia el modelo de ancho 5120, exportado byte a byte en BF16.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala (el modelo base V4.1 Flash; no se documentan benchmarks específicos en esta publicación).
- Decodificación especulativa nativa mediante bloques borradores `mtp.*` (tres etapas, 128 expertos enrutados top-3), empaquetados como GGUF independientes.
- Entrada de imágenes: el proyector de visión `DeepSeek-V4.1-Flash-1214-mmproj-BF16.gguf` permite pasar imágenes como partes `image_url` en formato OpenAI, con comprobación de coincidencia de revisión en el motor.
- Capacidades de "Computer Use" y visión, según la sección de entrada de imagen de la model card.
- Contexto largo: la calibración con 262.144 tokens y la evaluación sobre 8.184 tokens retenidos indican manejo de ventanas extensas, aunque la longitud máxima no se especifica.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue de un MoE de más de 750.000 millones de parámetros en una sola placa de 192 GB: la build `MIX10-IM1214` (164 GiB de expertos, 388 GB totales) está pensada para quedar residente en configuraciones R9700 + Ryzen AI Max, evitando el particionado entre nodos.
- Inferencia de máxima calidad en configuraciones de dos cajas: la build `ROCMFP23S-IM1214` (179 GiB de expertos, 405 GB totales) ofrece KL 0,158 frente al profesor FP4, adecuada cuando hay espacio para 179 GiB de expertos.
- Aceleración de generación con decodificación especulativa: emparejando el objetivo 1214 con el borrador `DSpark-draft-Q2K-Q4K` (4,6 GiB) o `MXFP4-Q8` (7,4 GiB) se libera memoria en la R9700 para chunks de prefill más grandes; la model card advierte de que hay que emparejar siempre objetivo y borrador de la misma revisión (1214 con 1214).
- Asistentes multimodales con entrada de imagen: añadiendo `--mmproj DeepSeek-V4.1-Flash-1214-mmproj-BF16.gguf` al servidor se habilitan entradas `image_url` en la API compatible con OpenAI, útil para tareas de visión y computer use.
- Evaluación reproducible de cuantizaciones: el repositorio incluye `eval/` con log-probabilidades y tokens del profesor, `results/` con puntuaciones crudas y cabeceras de fichero, e `imatrix/` con estadísticas de calibración, de modo que cualquier equipo puede recalificar un fichero con el mismo harness.
- Investigación en compresión extrema de MoE: los formatos ROCMFP (2,5 y 3,5 bits) y la comparación entre builds (`MIX10` frente a `ROCMFP23S`, y frente a las builds 1017 y de septiembre) sirven como referencia para estudiar el compromiso entre tamaño, KL y top-1 en modelos de este calibre.
- Integración en pipelines de servidor local con API OpenAI: `luce_server` expone el modelo con perfil `ds41-r9700-gorgon`, borrador y proyector de visión como argumentos de línea de comandos, facilitando su uso como backend de aplicaciones existentes.

## Benchmarks y rendimiento

Los datos publicados comparan cada build cuantizada con el profesor FP4 1214 sobre 8.184 tokens retenidos y el mismo harness de referencia:

| Fichero | Expertos enrutados | Bytes de expertos | Tamano | KL top-256 vs profesor | Top-1 | PPL |
|---|---|---|---|---|---|---|
| Profesor (checkpoint FP4, 1214) | - | 269 GiB | 510 GB | 0 | 100% | 8,73 |
| `ROCMFP2S-MIX10-IM1214.gguf` | fp2s, fp3 en down de capas 0-9, IM1214 | 164 GiB | 388 GB | 0,195 | 80,2% | 9,70 |
| `ROCMFP23S-IM1214.gguf` | fp2s en gate/up, fp3 down en todas las capas, IM1214 | 179 GiB | 405 GB | 0,158 | 82,5% | 9,45 |

Como referencia, en los mismos tokens las builds 1017 (`-IM1017`) obtuvieron KL 0,238 / top-1 79,2% (`MIX10-IM1017`) y KL 0,194 / top-1 81,3% (`ROCMFP23S-IM1017`) frente al profesor 1017 (PPL 8,56). Según la model card, los pesos 1214 cuantizan notablemente mejor: `MIX10-IM1214` iguala a `ROCMFP23S` de 1017 con 164 GiB de expertos, y `ROCMFP23S-IM1214` baja el KL a 0,158. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 388 GB totales (164 GiB de expertos) para `MIX10-IM1214`; 405 GB totales (179 GiB de expertos) para `ROCMFP23S-IM1214`. El profesor FP4 de referencia ocupa 510 GB (269 GiB de expertos).
- Configuración recomendada: placa de 192 GB con Radeon AI PRO R9700 + Ryzen AI Max, con todos los expertos residentes (`--profile ds41-r9700-gorgon`).
- Configuración de máxima calidad: dos cajas o placas con espacio para 179 GiB de expertos.
- GPU consumer: no cabe en GPUs de consumo; el despliegue está orientado a hardware AMD profesional y APUs Ryzen AI Max.
- Borradores: 4,6 GiB (`Q2K-Q4K`) o 7,4 GiB (`MXFP4-Q8`), pensados para dejar espacio en la R9700 a chunks de prefill mayores.
- Proyector de visión: 0,90 GiB en BF16.
- Opciones de despliegue: motor `luce_server` del repositorio Lucebox (https://github.com/Luce-Org/lucebox, guía en `server/docs/DS41.md`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (los formatos ROCMFP requieren un lector que respete el bit 7 de la escala en `fp2s`; un lector que lo ignore produce basura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF (esta build) | 754.638.867.584 totales | no disponible | MIT | GGUF para motor Lucebox | Cuantización ROCMFP 2,5/3,5 bits; KL 0,158-0,195 vs profesor FP4 |
| DeepSeek-V4.1-Flash-1214 (base, FP4) | 754.638.867.584 totales | no disponible | no disponible | Checkpoint FP4 de 510 GB | Profesor de referencia; PPL 8,73 |
| Builds 1017 de Lucebox (`MIX10-IM1017`, `ROCMFP23S-IM1017`) | no disponible | no disponible | MIT (según esta publicación) | GGUF para motor Lucebox | KL 0,238 / 0,194 y top-1 79,2% / 81,3% frente a su profesor 1017 (PPL 8,56) |
| Builds de septiembre de V4.1 Flash de Lucebox | no disponible | no disponible | no disponible | GGUF para motor Lucebox | Mencionadas como referencia en el harness, sin métricas en esta ficha |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: top-1 de 80,2% (`MIX10`) y 82,5% (`ROCMFP23S`) frente al 100% del profesor, con PPL de 9,70 y 9,45 frente a 8,73.
- Los formatos `fp2s` usan el bit 7 de la escala para invertir el codebook; un motor que ignore ese bit produce salida corrupta. Es imprescindible usar una build del motor Lucebox que lo respete.
- El emparejamiento de revisiones es obligatorio: borrador y proyector de visión deben ser de la revisión 1214; usar un borrador 1017 o de septiembre reduce la tasa de aceptación, y el motor comprueba la coincidencia de revisión del `mmproj`.
- El despliegue requiere hardware específico (Radeon AI PRO R9700 + Ryzen AI Max, placa de 192 GB o dos cajas); no es viable en GPUs de consumo.
- La licencia MIT se aplica a esta publicación de Lucebox; la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se indica en la información disponible y debe verificarse antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos, riesgos de alucinación ni longitud máxima de contexto; deben evaluarse antes de llevar el modelo a producción.
- El repositorio ocupa 808,4 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y carga.
- La publicación tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor y guía de Lucebox: https://github.com/Luce-Org/lucebox (documentación en `server/docs/DS41.md`)
- Toolkit de cuantización: repositorio Lucebox, directorio `lucebox_training/quantization`
- Artefactos incluidos en el repositorio: `drafter/` (borradores con sha256), `mmproj/` (proyector de visión), `imatrix/v41-1214-262144.dat`, `eval/` (log-probabilidades y tokens del profesor), `results/` (puntuaciones crudas y cabeceras)
