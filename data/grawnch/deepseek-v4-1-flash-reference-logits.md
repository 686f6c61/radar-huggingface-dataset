# Grawnch/DeepSeek-V4.1-Flash-Reference-Logits

## Resumen

DeepSeek-V4.1-Flash-Reference-Logits es un repositorio de artefactos de evaluación publicado por el usuario Grawnch, no un modelo generativo en sí. Contiene logits de referencia precalculados en FP32 exacto extraídos del modelo nativo sin cuantizar `deepseek-ai/DeepSeek-V4.1-Flash-1214`, junto con los conjuntos de tokens de evaluación asociados. El objetivo es permitir que cualquier cuantización de DeepSeek-V4.1-Flash-1214 (Weave, GGUF, EXL3, FP4/FP8) se evalúe de forma comparable contra una línea base exacta sin necesidad de cargar el modelo profesor original, que ocupa más de 500 GB.

El paquete cubre 10 dominios con un total de 114.688 posiciones de token: cuatro dominios ciegos (wikitext-2, C4, matemáticas y código Python) y seis dominios fuera de distribución (prosa en chino, prosa multilingüe, Rust, C++, TypeScript/SQL y JSON de tool calling). Incluye métricas de perplejidad y NLL del profesor nativo, así como las fórmulas exactas de KLD Top-64 y Top-1024 con cola agrupada. Es relevante ahora porque facilita la reproducibilidad y la comparación rigurosa de cuantizaciones de modelos de gran escala sin depender de infraestructura de cientos de gigabytes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de evaluación, no modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no aplica (logits de referencia en FP32; top-64 y top-1024 almacenados en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tensores de índices int32, valores float16, lse float32, nll_tok float32) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino un conjunto de artefactos de evaluación derivados del modelo nativo `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Según la model card, el profesor nativo emplea pesos MXFP4/MXFP8 y tablas Engram MXFP8 en las capas L1 y L14, con hashing NFKC/NFD exacto. Los logits de referencia se extrajeron en FP32 exacto sobre 10 dominios, con 56 filas de 2.048 tokens cada una (114.688 posiciones en total).

El repositorio incluye dos ficheros principales de logits: `teacher_10dom_top64.safetensors` (unos 44 MB), que contiene los índices y valores Top-64, el logsumexp de vocabulario completo y el NLL por token; y `teacher_10dom_top1024.safetensors` (unos 705 MB), que amplía a Top-1024 e incluye la masa residual exacta fuera del Top-1024. También se distribuyen los conjuntos de tokens de evaluación (`dsv41_eval_suites.safetensors`), métricas de línea base del profesor, tokenizador y configuración. La innovación técnica principal es la fórmula de KLD no renormalizada sobre Top-64, que reproduce exactamente la métrica publicada en el benchmark de la cuantización Weave de 1,93 bits por peso.

## Capacidades

- Evaluación de cuantizaciones: permite calcular KLD Top-64 y Top-1024 con cola agrupada contra logits de referencia exactos.
- Cálculo de perplejidad y NLL por token sobre 10 dominios predefinidos.
- Medición de precisión Top-1 frente al profesor nativo.
- Comparación apples-to-apples entre cuantizaciones sin cargar el modelo profesor de más de 500 GB.
- Cobertura de dominios ciegos (wikitext-2, C4, matemáticas, código Python) y fuera de distribución (chino, multilingüe, Rust, C++, TypeScript/SQL, JSON de tool calling).
- No realiza generación de texto, razonamiento ni tool calling: es un artefacto de evaluación.

## Casos de uso

- Evaluación de cuantizaciones GGUF: usar los logits Top-64 y el logsumexp del profesor para calcular la KLD de un modelo cuantizado en GGUF y comparar directamente con la línea base publicada de 0,12890 de KLD medio en 10 dominios.
- Validación de cuantizaciones EXL3 o FP4/FP8: cargar `teacher_10dom_top1024.safetensors` y calcular KLD con cola agrupada para medir la degradación en dominios fuera de distribución como Rust o TypeScript/SQL.
- Reproducción de benchmarks: replicar exactamente `eval_stage3a.json` de la cuantización Weave de 1,93 bpw mediante la fórmula Top-64 no renormalizada incluida en la model card.
- Investigación en compresión de modelos: analizar la distribución de masa Top-64 y Top-1024 del profesor nativo para diseñar esquemas de cuantización que preserven las colas de probabilidad.
- Auditoría de calidad multilingüe: evaluar cuantizaciones en los dominios `zh_prose` y `multilang_prose` (ja/de/es/fr) con NLL y KLD por dominio.
- Benchmarking de tool calling: medir la fidelidad de una cuantización en el dominio `json_toolcall` (glaive-function-calling-v2) usando los logits de referencia y la masa residual.
- Desarrollo de pipelines de evaluación continua: integrar los tensores safetensors en un harness de CI que compare nuevas cuantizaciones contra la línea base sin infraestructura de GPU de gran memoria.

## Benchmarks y rendimiento

La model card publica las perplejidades y NLL del profesor nativo por dominio:

| Dominio | Grupo | Perplejidad nativa | NLL nativo | Masa Top-64 | Masa Top-1024 |
|---|---|---:|---:|---:|---:|
| wt2_test | Blind | 2,5316 | 0,928847 | 99,29 % | 99,901 % |
| c4_val | Blind | 9,4379 | 2,244736 | 96,14 % | 99,526 % |
| math_heldout | Blind | 1,4890 | 0,398124 | 99,78 % | 99,972 % |
| code_heldout | Blind | 1,4532 | 0,373797 | 99,57 % | 99,938 % |
| zh_prose | OOD | 3,2139 | 1,167477 | 99,40 % | 99,930 % |
| multilang_prose | OOD | 3,7983 | 1,334543 | 99,04 % | 99,908 % |
| rust_code | OOD | 1,9620 | 0,673948 | 99,36 % | 99,915 % |
| cpp_code | OOD | 1,4609 | 0,379042 | 99,68 % | 99,953 % |
| ts_sql_code | OOD | 1,3436 | 0,295368 | 99,82 % | 99,970 % |
| json_toolcall | OOD | 1,6727 | 0,514443 | 99,83 % | 99,964 % |

NLL medio del profesor: 0,831032. La línea base publicada para la cuantización Weave de 1,93 bpw es KLD Top-64 medio de 0,12890 (0,11519 en los 4 dominios ciegos, 0,13804 en los 6 OOD), con KLD por dominio de 0,19885 en wt2_test, 0,11987 en c4_val, 0,10716 en math_heldout, 0,03487 en code_heldout, 0,40491 en zh_prose, 0,18893 en multilang_prose, 0,07254 en rust_code, 0,06723 en cpp_code, 0,04402 en ts_sql_code y 0,05060 en json_toolcall.

## Requisitos de hardware

- Almacenamiento: 0,8 GB para el repositorio completo; 44 MB solo con el fichero Top-64.
- VRAM para cargar los artefactos: no requiere GPU; los tensores caben en memoria RAM de un portátil (Top-64 en torno a 44 MB, Top-1024 en torno a 705 MB).
- GPU recomendadas: no aplica para el repositorio en sí; la evaluación de una cuantización estudiante requiere la VRAM de esa cuantización concreta.
- Cabe en GPU de consumo: sí, los artefactos de referencia caben en cualquier equipo; el modelo estudiante depende de su cuantización.
- Opciones de despliegue: no aplica (no es un modelo servible). Los tensores se cargan con `safetensors.torch.load_file` en PyTorch.
- Latencia y throughput: no disponibles; dependen del modelo estudiante evaluado.

## Comparativa con modelos similares

No se han identificado repositorios comparables de logits de referencia para DeepSeek-V4.1-Flash en la información disponible. La única referencia directa es la cuantización `Grawnch/DeepSeek-V4.1-Flash-1.93bpw-Weave`, que utiliza estos mismos logits como línea base.

| Repositorio | Tipo | Tamaño | Licencia | Uso |
|---|---|---|---|---|
| Grawnch/DeepSeek-V4.1-Flash-Reference-Logits | Logits de referencia | 0,8 GB | MIT | Evaluación de cuantizaciones |
| Grawnch/DeepSeek-V4.1-Flash-1.93bpw-Weave | Cuantización Weave | no disponible | no disponible | Modelo estudiante evaluado |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo nativo | más de 500 GB | no disponible | Profesor de referencia |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia, generación de texto ni tool calling.
- La evaluación se limita a 10 dominios concretos; el rendimiento en otras tareas o idiomas no está cubierto.
- La fórmula Top-64 no renormalizada puede subestimar la divergencia en distribuciones con colas pesadas; para mayor fidelidad debe usarse el fichero Top-1024 con cola agrupada.
- Los valores Top-64 y Top-1024 se almacenan en FP16, por lo que existe una pérdida de precisión respecto al FP32 original en los logits del profesor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La licencia MIT del repositorio no implica derechos sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuyas condiciones deben consultarse por separado.
- No se especifican los idiomas soportados ni la configuración del tokenizador más allá de los ficheros incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grawnch/DeepSeek-V4.1-Flash-Reference-Logits
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización de referencia: https://huggingface.co/Grawnch/DeepSeek-V4.1-Flash-1.93bpw-Weave
