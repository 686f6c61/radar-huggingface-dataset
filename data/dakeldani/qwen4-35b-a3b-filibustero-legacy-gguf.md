# dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF

## Resumen
`qwen4-35b-a3b-filibustero-legacy` es un derivado del modelo `Qwen/Qwen4-35B-A3B` desarrollado por el usuario dakeldani. Se trata de un MoE de 35.500 millones de parametros totales con 3.000 millones activos, orientado a la comprension y documentacion de codigo COBOL de mainframe: genera documentacion en lenguaje natural y especificaciones de programa para codigo COBOL sin documentar, no realiza conversion a lenguajes modernos.

El modelo se construye en dos fases: una reduccion de rechazos ("abliteration", banda 17-28) sobre el modelo base, seguida de un SFT con LoRA enfocado en documentacion COBOL sobre 324 filas de documentacion mas 36 filas de replay. El repo publica unicamente cuantizaciones GGUF (BF16, Q8_0 y Q4_K_M); el artefacto de servicio FP8 en safetensors esta en un repositorio hermano.

Su relevancia es acotada pero concreta: cubre un nicho industrial (modernizacion y auditoria de sistemas heredados COBOL) con un modelo de peso ligero activo (3B activos) y contexto de 1M tokens, evaluado con LegacyCodeBench (200 tareas COBOL, 87,08 de media y 194 superadas), aunque con un conjunto de entrenamiento muy pequeno que limita la generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (40 capas), 256 expertos, top-8; MTP + n-gram |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B segun model card |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); FP8 en repositorio separado |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M); safetensors FP8 en el repositorio FP8 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `Qwen/Qwen4-35B-A3B` (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`): Mixture-of-Experts con 35B parametros totales y 3B activos, 40 capas con atencion hibrida, 256 expertos con seleccion top-8, vocabulario de 248.320 tokens, ventana de 1M tokens y soporte de MTP (multi-token prediction) junto a decodificacion n-gram.

Sobre esa base se aplica primero una abliteracion (banda de capas 17-28) que reduce los rechazos, y despues un LoRA SFT orientado a documentacion COBOL sobre los modulos writers y expertos compartidos (160 objetivos), con r=16, alpha=32, dropout 0,05, lr 3e-5, 1 epoca, acumulacion 16, secuencia 512 con chunking por parrafos, loss solo sobre completion y weight decay de anclaje diferenciable 10,0, semilla 42. El conjunto SFT tiene 360 filas: 324 de documentacion y 36 de replay (10%); las semillas proceden de 849 ficheros COBOL de 23 repositorios publicos (568 MIT / 281 Apache-2.0), verificados contra el holdout de LegacyCodeBench sin fugas. Las filas de documentacion se sintetizaron y filtraron con verificacion estatica y de compilacion (324 conservadas de 333). Los GGUF se generaron desde el modelo BF16 fusionado con `llama.cpp` (`convert_hf_to_gguf.py --outtype bf16` y `llama-quantize`), sin recuantizacion posterior; el todel vacio de vision no se exporta y los tensores MTP no se incluyen.

## Capacidades
- Generacion de documentacion en lenguaje natural y especificaciones de programa a partir de codigo COBOL de mainframe.
- Explicacion y comprension de codigo legacy no documentado.
- Generacion de texto conversacional (pipeline `text-generation`).
- Usa un MoE de bajo coste de inferencia (3B activos) con ventana conceptual de 1M tokens en el modelo base (no verificada en los GGUF).
- Entrenamiento con modo "thinking" deshabilitado en la evaluacion declarada; la model card menciona el parametro reasoning off sin detallar su uso.
- No soporta vision en los GGUF publicados (torre de vision no exportada).
- No dispone de datos explicitos sobre tool calling, function calling ni uso como agente en la informacion proporcionada; no disponible.
- Capacidades multilingues no declaradas; no disponible.

## Casos de uso
- Documentacion automatica de programas COBOL sin documentar: dado un fichero COBOL de mainframe, el modelo genera la documentacion funcional y la especificacion del programa en lenguaje llano, que es exactamente el objetivo de su SFT.
- Auditoria de sistemas heredados: para revisiones de mantenimiento o cumplimiento, el modelo puede producir resumenes de logica de programas antiguos que los equipos no tienen tiempo de leer linea a linea.
- Onboarding de nuevos desarrolladores en entornos bancarios o aseguradoras: el modelo puede transformar modulos COBOL heredados en explicaciones legibles para reducir la curva de aprendizaje del equipo.
- Catalogacion de inventarios legacy: procesar lotes de programas COBOL para generar descripciones uniformes que sirvan de base a un catalogo de aplicaciones.
- Generacion de borradores de manuales tecnicos: a partir de varios programas relacionados, producir especificaciones preliminares que despues un ingeniero revisa y valida.
- Evaluacion comparativa de herramientas de documentacion con LegacyCodeBench: el modelo esta disenado para medirse con ese benchmark (200 tareas COBOL) y sirve como referencia para comparar approaches.
- Analisis de codigo en pipelines de calidad: integrar el modelo en un paso de CI que, ante cambios en programas COBOL, genere un resumen del cambio y un borrador de actualizacion de documentacion.
- Exploracion de codigo tambien con su limite importante: no es adecuado para migracion COBOL a Java u otros lenguajes, segun la propia model card.

## Benchmarks y rendimiento

Evaluaciones declaradas en la model card:

| Gate | Resultado | Barra/Referencia |
|---|---|---|
| LegacyCodeBench media | 87,08 | >86,89 |
| LegacyCodeBench passed | 194 de 200 | >187 |
| Conjunto de documentacion held-out (8 programas) | 82,09 | >81,92 |
| Retencion min cosine (vs. base) | 0,991023 | ≥0,985 |
| KL frente al stock | 0,189636 | ≤0,20 (stock: 0,113770) |

Suite de calidad "sparkdash" (medida sobre el artefacto FP8, concurrencia 4):

| Categoria | Superadas | Porcentaje |
|---|---|---|
| QA | 145/150 | 96,7 |
| Reasoning | 200/200 | 100 |
| Arithmetic chain | 200/200 | 100 |
| State tracking | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| **Total** | — | **95,9** |

Rendimiento de inferencia (FP8, KV cache fp8, contexto 1M; no medido sobre los GGUF):

| Metrica | Valor |
|---|---|
| Decode, concurrencia 1 | 58,07 tok/s (TTFT 39,5 ms) |
| Decode, concurrencia 4 | 29,70 tok/s por peticion (mediana 29,78), 115,63 tok/s agregado, TTFT 222,1 ms |
| Prefill a 4.096 tokens | 5.757,5 tok/s |
| Prefill a 8.192 tokens | 5.389,3 tok/s |
| Prefill a 16.384 tokens | 5.318,5 tok/s |
| Prefill a 32.768 tokens | 5.195,7 tok/s |
| Prefill a 65.536 tokens | 5.000,7 tok/s |

No se ejecuto una suite estandar de evaluacion LLM por parte del autor.

## Requisitos de hardware
- VRAM estimada (a partir del tamano de los ficheros GGUF): BF16 ≈ 111 GB solo de pesos; Q8_0 ≈ 59 GB; Q4_K_M ≈ 35,5 GB, mas KV cache. Con Q4_K_M cabe en una GPU de 48 GB y puede ejecutarse en configuraciones de 2x24 GB; Q8_0 requiere 80 GB-class; BF16 requiere 160 GB-ish.
- GPU recomendadas: H100 80 GB (BF16/Q8_0), A100 80 GB (Q8_0), A100/H100 40/80 GB para Q4_K_M y FP8; varias RTX 4090 (24 GB) para Q4_K_M en tensor parallel o modo CPU offload.
- Consumer GPU: solo Q4_K_M con cuantizacion en multiples GPUs o con descarga a CPU (llama.cpp); no cabe completo en una RTX 4090 de 24 GB.
- Despliegue: llama.cpp y Ollama sobre los GGUF; vLLM/TGI con el artefacto FP8 safetensors para servicio de alto rendimiento (los GGUF Q4/Q8 no son el formato habitual ideal para vLLM de forma nativa).
- Latencia y throughput: en FP8 con concurrencia 1 se declaran 58,07 tok/s de decode y 39,5 ms de TTFT; con concurrencia 4, 29,70 tok/s por peticion y 115,63 tok/s agregados. No hay mediciones de latencia o throughput sobre los GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qwen4-35b-a3b-filibustero-legacy-GGUF` | 35B totales / 3B activos (Hub: 55,5B) | 1M (base) | Apache-2.0 | GGUF en este repo; FP8 en repo hermano |
| `Qwen/Qwen4-35B-A3B` (base) | 35B / 3B activos | 1M | Apache-2.0 | Disponible en Hugging Face |
| `dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8` | 35B / 3B activos | 1M | Apache-2.0 | Safetensors FP8 |
| Otras variantes especificas de COBOL | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (documentacion COBOL de mainframe) para contrastar rendimiento fuera del propio modelo base.

## Limitaciones y advertencias
- Modelo con rechazos reducidos (abliteration): el perfil de seguridad ya no es el estandar de Qwen4 y puede responder a peticiones que el modelo base rechazaria. No es apto para despliegues donde importe la moderacion de contenido.
- Conjunto de entrenamiento muy pequeno (324 filas de documentacion), solo LoRA y 1 epoca; la generalizacion fuera de los repositorios de entrenamiento no esta probada.
- No hubo verificacion de ejecucion de las filas de entrenamiento (solo predicados golden held-out, 14/20).
- Secuencia 512 con chunking por parrafos: 237 filas se descartaron por prompt demasiado largo (0 tokens supervisados). El contexto efectivo de entrenamiento es muy inferior al 1M que soporta el modelo base.
- No se genero una particion train/val durante el entrenamiento.
- No se ejecuto una suite estandar de evaluacion LLM, por lo que las metricas disponibles son internas al proyecto.
- Los GGUF no incluyen la torre de vision ni los tensores MTP; son solo texto.
- Uso previsto limitado a documentacion y explicacion: no debe usarse para conversion COBOL a lenguajes modernos ni fuera de ese ambito segun la model card.
- Riesgo de alucinacion en especificaciones generadas: la naturaleza del modelo y la ausencia de verificacion de ejecucion en conocidos entrenamientos recomiendan revision humana.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; la madurez y el soporte de la comunidad no estan verificados.
- Datos de rendimiento de inferencia obtenidos sobre el artefacto FP8, no sobre los GGUF; los valores no deben extrapolarse sin medir.
- Licencia Apache-2.0 con obligacion de atribucion al equipo Qwen y a `dakeldani`; no se redistribuyen semillas, filas sintetizadas ni mezcla de entrenamiento.

## Enlaces
- Hugging Face GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF
- Repositorio FP8: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark LegacyCodeBench: no se proporciona URL en la informacion disponible
- Datos de replay: `cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions` (referenciados sin URL explicita)
- Paper o blog: no disponible
