# dakeldani/Qwen4-35B-A3B-filibustero-legacy

## Resumen

`Qwen4-35B-A3B-filibustero-legacy` es un derivado del modelo MoE `Qwen/Qwen4-35B-A3B` (35B parametros totales, 3B activos) desarrollado por el usuario `dakeldani`. Se trata de un modelo "abliterated" (con las respuestas de rechazo reducidas mediante intervencion en las capas 17-28) y posteriormente ajustado con LoRA SFT para una tarea muy concreta: la comprension y documentacion en lenguaje natural de codigo COBOL de mainframe sin documentar, generando documentacion y especificaciones de programa. No esta pensado para conversion de COBOL a lenguajes modernos.

El modelo hereda del base una arquitectura MoE de 40 capas con atencion hibrida, 256 expertos con top-8, vocabulario de 248.320 tokens y una ventana de contexto de 1M tokens, ademas de decodificacion especulativa MTP y n-gram. Se distribuye principalmente en formato GGUF (BF16, Q8_0 y Q4_K_M) en este repositorio, con un artefacto FP8 safetensors servido desde un repositorio hermano. Su relevancia radica en el nicho: documentar COBOL heredado en entornos de mainframe, un problema real en banca, seguros y administracion publica, con evaluacion especifica en LegacyCodeBench y un conjunto held-out de documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de 40 capas con atencion hibrida, 256 expertos top-8, MTP + n-gram |
| Parametros totales | 35B (metadatos Hub: 55.518.065.792) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); FP8 safetensors en repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M); safetensors FP8 en repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` en el commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, una arquitectura MoE con 35B parametros totales y 3B activos, 40 capas con atencion hibrida, 256 expertos con seleccion top-8, vocabulario de 248.320 tokens, contexto de 1M tokens y decodificacion especulativa mediante MTP y n-gram. El primer paso del ajuste es una abliteracion en la banda de capas 17-28 para reducir el comportamiento de rechazo, seguida de un LoRA SFT orientado a documentacion COBOL.

El SFT se realizo sobre 360 filas: 324 filas de documentacion y 36 filas de replay (10%), sin duplicados exactos ni cercanos. Las semillas proceden de 849 archivos COBOL de 23 repositorios publicos (568 MIT y 281 Apache-2.0), fuera del holdout de LegacyCodeBench con comprobacion de fuga limpia. Las filas de documentacion se sintetizaron y filtraron mediante verificacion estatica y de compilacion (324 conservadas de 333 sintetizadas); la verificacion de ejecucion de las filas de entrenamiento no se realizo (solo en el conjunto held-out). El slice de replay son 36 de 37 filas disponibles de fuentes Apache-2.0 (`cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions`) para retencion de capacidades aritmeticas y generales. El LoRA se aplico sobre writers y shared experts (160 objetivos), r16/alpha32/0.05, lr 3e-5, 1 epoca, acumulacion 16, secuencia 512 con chunking por parrafos, perdida solo en completion, weight decay anclado diferenciable 10.0 y semilla 42. Los seeds, las filas sintetizadas y la mezcla de entrenamiento no se redistribuyen con el modelo.

## Capacidades

- Generacion de texto y documentacion en lenguaje natural de programas COBOL de mainframe sin documentar.
- Generacion de especificaciones de programa a partir de codigo COBOL existente.
- Razonamiento y cadenas aritmeticas (evaluado con 100% en Reasoning y Arithmetic chain en el suite sparkdash).
- Resolucion de problemas matematicos tipo GSM8K (99.5% en el suite sparkdash).
- Conocimiento general y QA (96.7% en QA; 86.6% en MMLU en el suite sparkdash).
- Seguimiento de estado en conversaciones (92.7% en State tracking).
- Capacidad conversacional (tag `conversational`, `endpoints_compatible`).
- Modo thinking (la evaluacion de performance se hizo con thinking on; la evaluacion de gates con reasoning off).
- No incluye vision: el GGUF es text-only y el vision tower no se exporto.
- No esta pensado para conversion COBOL a lenguajes modernos ni para usos fuera de documentacion/explicacion.

## Casos de uso

- Documentacion de COBOL heredado en banca: el modelo genera documentacion en lenguaje natural y especificaciones de programa a partir de fuentes COBOL sin documentar, aprovechando el SFT especifico y la ventana de 1M tokens para procesar programas completos o modulos extensos en una sola pasada.
- Inventario y catalogacion de aplicaciones mainframe: en proyectos de modernizacion, se usa para producir descripciones funcionales de cientos de programas COBOL antes de decidir que reescribir, migrar o retirar, reduciendo el coste de analisis manual.
- Transferencia de conocimiento en equipos legacy: generar explicaciones legibles para desarrolladores junior o equipos de negocio que necesitan entender la logica de calculos, ficheros y flujos de un programa COBOL concreto.
- Generacion de especificaciones para auditoria y cumplimiento: producir documentos de especificacion a partir del codigo para revisiones regulatorias o auditorias internas en sectores regulados.
- Asistencia en mantenimiento correctivo: dado un programa COBOL y una descripcion de cambio, el modelo ayuda a explicar el impacto funcional y a redactar la documentacion del cambio, aunque no se use para reescribir el codigo.
- Evaluacion comparativa de herramientas de documentacion legacy: usar el modelo como referencia en pipelines de evaluacion con LegacyCodeBench (200 tareas COBOL) y conjuntos held-out de documentacion.
- Analisis de codigo en entornos con contexto muy largo: la ventana de 1M tokens permite cargar programas grandes, copybooks y ficheros de configuracion relacionados en un unico prompt para generar documentacion coherente entre modulos.

## Benchmarks y rendimiento

Gates de evaluacion del modelo (parametros: temp 0.0, top_p 1.0, max_tokens 16384, reasoning off):

| Gate | Resultado | Baseline |
|---|---|---|
| LegacyCodeBench mean / passed | 87.08 / 194 (barra >86.89 / >187) | 86.89 / 187 |
| Conjunto held-out de documentacion (8 programas) | 82.09 (barra >81.92) | 81.92 |
| Retention min cosine | 0.991023 (barra >=0.985) | — |
| KL to stock | 0.189636 (barra <=0.20) | 0.113770 |

Rendimiento medido sobre el artefacto FP8 (KV cache fp8, contexto 1M), no sobre los GGUF:

Decode (prosa, temp 1, thinking on, max 400 tokens):

| Concurrencia | decode tok/s | TTFT ms | aggregate tok/s |
|---|---|---|---|
| 1 | 58.07 | 39.5 | 58.07 |
| 4 | 29.70 (mediana 29.78) | 222.1 | 115.63 |

Prefill (barrido de contexto):

| Tokens de contexto | prefill tok/s |
|---|---|
| 4.096 | 5.757,5 |
| 8.192 | 5.389,3 |
| 16.384 | 5.318,5 |
| 32.768 | 5.195,7 |
| 65.536 | 5.000,7 |

Calidad (suite sparkdash por defecto, concurrencia 4):

| Categoria | Aprobados | Porcentaje |
|---|---|---|
| QA | 145/150 | 96,7 |
| Reasoning | 200/200 | 100 |
| Arithmetic chain | 200/200 | 100 |
| State tracking | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| Overall | — | 95,9 |

No se ejecuto un suite estandar de evaluacion LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 GGUF de 111,09 GB; Q8_0 de 59,08 GB; Q4_K_M de 35,52 GB (tamanos de fichero en bytes; sumar overhead de KV cache y runtime).
- GPU recomendadas: para BF16, configuraciones multi-GPU (por ejemplo, 2x H100 80GB o superior); para Q8_0, una H100 80GB o A100 80GB; para Q4_K_M, una GPU de 48 GB o dos de 24 GB.
- Cabe en GPU consumer: Q4_K_M (35,52 GB) puede ejecutarse en una RTX 4090 de 24 GB solo con descarga parcial a RAM/offload, o en dos RTX 4090; no cabe completo en una unica GPU consumer de 24 GB.
- Opciones de despliegue: llama.cpp para los GGUF; vLLM/TGI para el artefacto FP8 safetensors; Ollama si se empaqueta el GGUF. El tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: en el artefacto FP8 con KV cache fp8, 58,07 tok/s en decode con concurrencia 1 (TTFT 39,5 ms) y 115,63 tok/s agregados con concurrencia 4; prefill de 5.757,5 tok/s a 4.096 tokens y 5.000,7 tok/s a 65.536 tokens.
- Nota: el GGUF es text-only (sin vision tower) y no incluye tensores MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-filibustero-legacy | 35B totales / 3B activos (MoE) | 1M | Documentacion COBOL, abliterated | Apache-2.0 | GGUF y FP8 safetensors en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 1M | Proposito general | Apache-2.0 | HF |
| Artefacto FP8 de este modelo | 35B totales / 3B activos (MoE) | 1M | Documentacion COBOL, abliterated | Apache-2.0 | Repositorio hermano FP8 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de documentacion COBOL en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con rechazo reducido: el comportamiento de seguridad y rechazo fue modificado mediante abliteracion; no presenta el perfil de seguridad estandar de Qwen4. Usar con precaucion.
- Conjunto de entrenamiento pequeno: 324 filas de documentacion, solo LoRA y 1 epoca. La generalizacion fuera de los repositorios de entrenamiento no esta probada.
- Secuencia 512 con chunking por parrafos: se descartaron 237 filas por prompt demasiado largo (0 tokens supervisados).
- No se materializo una division train/val durante el entrenamiento.
- No se realizo verificacion de ejecucion de las filas de entrenamiento; los predicados golden held-out fueron 14/20.
- No se ejecuto un suite estandar de evaluacion LLM.
- Riesgo de alucinacion en documentacion generada: al no haber verificacion de ejecucion en entrenamiento, las especificaciones producidas deben revisarse manualmente antes de usarse en produccion.
- Alcance restringido: no esta destinado a conversion COBOL a lenguajes modernos ni a usos fuera de documentacion/explicacion.
- Idiomas soportados no disponibles en los metadatos; no hay garantia de calidad multilingue.
- Los seeds, las filas sintetizadas y la mezcla de entrenamiento no se redistribuyen con el modelo.
- Licencia Apache-2.0 con atribucion al equipo Qwen; revisar `LICENSE` y `NOTICE` del repositorio para el texto completo y los avisos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/dakeldani/Qwen4-35B-A3B-filibustero-legacy
- Repositorio FP8 safetensors: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del base: `c06f0c19d9411aba77f8d5948f69ae825c7161cb`
- Fuente de replay: https://huggingface.co/datasets/cesare-montresor/DeepMind-Mathematics-Dataset
- Fuente de replay: https://huggingface.co/datasets/ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions
