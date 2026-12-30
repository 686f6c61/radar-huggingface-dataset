# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8

## Resumen

Qwen4-35B-A3B-ApexRL-Max-FP8 es la version cuantizada en FP8 del modelo Qwen4-35B-A3B-ApexRL-Max (v3), un ajuste fino reforzado publicado por el usuario maxhuangmax sobre la base oficial Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) multimodal con 35.000 millones de parametros totales y unos 3.000 millones activos por token, disenado para tareas de razonamiento, generacion de codigo y uso como agente.

La variante FP8 aplica una cuantizacion en bloques 2D de tipo float8_e4m3fn con bloques de [128, 128], ademas de cuantizar en FP8 el modulo de embeddedness posicional (PLE). Mantiene en BF16 sin cuantizar el codificador de vision, la cabeza NextN/MTP, las LayerNorm y las compuertas del router, lo que reduce el peso en disco a 60,17 GB repartidos en 33 archivos safetensors frente a los 113,65 GB del modelo BF16 original.

Es relevante ahora porque permite ejecutar un modelo de 35B con contexto nativo de 1M tokens y salida de hasta 128K en una sola GPU de 80-96 GB o en dos GPU de 48 GB con tensor parallelism, con un rendimiento declarado por el autor de 160 tok/s en Blackwell y resultados de razonamiento y codigo superiores a la base oficial segun sus mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer multimodal (image-text-to-text), con modulo PLE y cabeza NextN/MTP |
| Parametros totales | 35B (56.823.261.843 segun metadatos del Hub; 35B activos anunciados en la model card) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens nativo; salida larga nativa de 128K |
| Tipos de cuantizacion | FP8 en bloques 2D [128, 128] con float8_e4m3fn + PLE FP8; modulos sin cuantizar en BF16 (codificador de vision, cabeza MTP, LayerNorm, compuertas del router) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,17 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE multimodal con 35B de parametros totales y 3B activos, contexto nativo de 1M tokens, salida larga nativa de 128K y soporte de vision y video. El ajuste fino ApexRL-Max (v3) se presenta como un post-entrenamiento reforzado (RLVR segun las etiquetas) orientado a razonamiento, codigo y agentes, construido "limpiamente" sobre la base oficial Qwen/Qwen4-35B-A3B.

La version FP8 cuantiza directamente los pesos BF16 verificados del modelo ApexRL-Max empleando el esquema oficial de Qwen4 de cuantizacion en bloques 2D [128, 128] y FP8 para el modulo PLE, dejando sin cuantizar en BF16 el codificador de vision, la cabeza NextN/MTP, las LayerNorm y las compuertas del router. La model card menciona un modo de razonamiento nativo con cuatro niveles de esfuerzo de razonamiento (off, low, high, xhigh), asi como etiquetas think como mecanismo interno de razonamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento avanzado y matematicas, con niveles configurables de esfuerzo de razonamiento (off, low, high, xhigh) y etiquetas think.
- Generacion de codigo en multiples lenguajes (Python, Rust, SQL, WebGL2/GLSL, OpenSCAD, etc.) segun los resultados declarados por el autor.
- Capacidades multimodales de vision y video con pipeline image-text-to-text y codificador de vision en BF16.
- Soporte de tool calling y function calling orientado a agentes.
- Razonamiento multi-paso y uso en flujos de agentes (la model card cita agentes multiturno y tareas de tipo Terminal-Bench, SWE-bench Pro y OSWorld).
- Capacidad multilingue limitada a ingles y chino.
- Contexto nativo de 1M tokens y salida larga de hasta 128K tokens.
- Cabeza NextN/MTP (multi-token prediction) en BF16, asociada a decodificacion especulativa.

## Casos de uso

- Razonamiento matematico y de nivel doctoral: el modelo declara 92,50% en AIME 2025 y 86,87% en GPQA-Diamond, por lo que es adecuado para asistencia en investigacion STEM, resolucion de problemas y verificacion de resultados.
- Generacion de codigo en produccion: soporta tool calling y lenguajes como Python, Rust y SQL; puede integrarse en pipelines de CI/CD o en asistentes de desarrollo para tareas de programacion y revision de codigo.
- Agentes autonomos multiturno: con 1M de contexto nativo puede mantener el estado de sesiones largas de agente, terminales y navegacion (la model card reporta resultados del 100% en Terminal-Bench, SWE-bench Pro y OSWorld en su sonda interna).
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multiturno con historial extenso y documentos adjuntos sin truncar, en ingles y chino.
- Analisis de documentos largos y multimodal: el pipeline image-text-to-text permite procesar imagenes, videos y texto extenso, util para extraccion de informacion de informes o material audiovisual.
- Asistencia de ingenieria y CAD generativo: la model card reporta resultados en tareas de OpenSCAD, WebGL2/GLSL y SVG, lo que permite generar artefactos tecnicos a partir de descripciones.
- Despliegue en produccion con vLLM: al estar cuantizado en FP8 con tamano de 60,17 GB puede servirse en una GPU de 80-96 GB o en 2x48 GB con tensor parallelism, orientado a entornos de alto rendimiento.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo BF16 flagship, no a la version FP8; la tabla compara resultados declarados por el autor:

| Modelo / Build | Runtime | Tamano en disco | Velocidad (1x Blackwell) | AIME 2025 (30Q) | GPQA-Diamond | ApexRL-Eval-Bench (42Q) | LiveCodeBench v6 | Media 4 suites |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base oficial (FP8) | vLLM 0.36.0 | 60,16 GB | 158,0 tok/s | 88,33% (avg@4, cons 93,3%) | 85,86% (170/198) | 74,15% | 62,50% (50/80) | 77,71% |
| ApexRL-1228 BF16 (generacion previa) | vLLM 0.36.0 | 69,10 GB | 159,0 tok/s | 88,33% (avg@4, cons 96,7%) | 84,34% (167/198) | 80,83% | 48,75% (39/80) | 75,56% |
| ApexRL-Max (v3) BF16 Flagship | vLLM 0.36.0 | 113,65 GB | 160,0 tok/s | 92,50% (avg@4, cons 93,3%) | 86,87% (172/198) | 82,90% | 58,75% (47/80) | 80,25% |

Adicionalmente, la model card declara 100% (12/12) en una bateria de codigo generalizado no vista (WebGL2/GLSL, 3D, Canvas, OpenSCAD, SVG, agentes multiturno, Rust/SQL/Py) y 83,3% (10/12) en una sonda "5-Axis Frontier Probe". No se publican resultados equivalentes especificos para la version FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB para los pesos FP8, mas la memoria del KV cache, que depende de la longitud de contexto; la model card recomienda una sola GPU de 80-96 GB o TP=2 en 2x48 GB.
- GPU recomendadas: Blackwell de 80-96 GB (referencia de las mediciones), configuraciones multi-GPU de 48 GB con tensor parallelism. La model card no menciona GPU de consumo para esta variante FP8.
- Encaje en GPU de consumo: no disponible; para consumidores el ecosistema del autor ofrece la variante GGUF (Q6_K, Q8_0, UD-Q4_K_XL, UD-Q3_K_XL, UD-Q2_K_XL, UD-IQ2_XXS) y la variante Strata (Compact-v3 15,26 GB, Balanced-v3 24,87 GB, Ultra 28,08 GB).
- Opciones de despliegue: vLLM >= 0.36.0 (runtime recomendado) y ModelBank Engine; existen versiones GGUF para llama.cpp/Ollama y una variante Strata.
- Latencia y throughput: 158-160 tok/s medidos en Blackwell con vLLM 0.36.0 para las builds comparadas; no se especifica latencia para la build FP8 con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-Max-FP8 (este) | 35B totales / 3B activos | 1M | Apache 2.0 | Variante FP8 (60,17 GB), 80,25% media 4 suites (medido en BF16) |
| Qwen4-35B-A3B-ApexRL-Max BF16 | 35B totales / 3B activos | 1M | Apache 2.0 | Peso completo (113,65 GB), mismas capacidades sin cuantizar |
| Qwen4-35B-A3B Base oficial (FP8) | 35B totales / 3B activos | 1M | Apache 2.0 | 77,71% media 4 suites; sin post-entrenamiento ApexRL |
| Qwen4-35B-A3B-ApexRL-Max-GGUF / Strata | 35B totales / 3B activos | 1M | Apache 2.0 | Formatos para consumidores (desde 15,26 GB en Strata Compact-v3) |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo BF16 flagship; no hay mediciones especificas de la build FP8, cuya fidelidad numerica puede diferir ligeramente.
- Los benchmarks son autoinformados por el autor y ejecutados sobre su propio harness (ApexRL-Eval-Bench y una sonda interna), por lo que requieren verificacion independiente.
- Idiomas oficialmente soportados solo ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el autor es un usuario individual, no el equipo oficial de Qwen; la procedencia del post-entrenamiento conviene validarla antes de produccion.
- El modelo base Qwen4-35B-A3B oficial esta disponible bajo Apache 2.0 segun la model card; no se indican restricciones adicionales, pero la ausencia de publicacion de datos de entrenamiento del ajuste fino limita la auditabilidad de la licencia.
- No se publican datos sobre sesgos conocidos, comportamiento en contextos extremos de 1M tokens ni degradacion del rendimiento con cuantizacion FP8.

## Enlaces

- Hugging Face (modelo FP8): https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Modelo base BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Variante GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Variante Strata: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Dataset de evaluacion ApexRL-Eval-Bench: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Aplicacion ModelBank: https://github.com/modelbank-ai/modelbank
- Repositorio GitHub de ModelBank: https://github.com/modelbank-ai/modelbank
- Paper o blog oficial: no disponible
