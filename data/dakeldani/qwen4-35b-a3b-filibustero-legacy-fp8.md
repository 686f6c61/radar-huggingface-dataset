# dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8

## Resumen

`qwen4-35b-a3b-filibustero-legacy-FP8` es un derivado del modelo MoE `Qwen/Qwen4-35B-A3B` (35.000 millones de parametros totales, 3.000 millones activos) publicado por el usuario dakeldani bajo licencia Apache-2.0. Combina dos modificaciones: una reduccion de rechazos mediante abliteracion (banda 17-28 de capas) y un ajuste posterior con LoRA SFT orientado a documentar y comprender COBOL de mainframe.

El modelo resuelve un problema muy concreto: generar documentacion en lenguaje natural y especificaciones de programas a partir de codigo COBOL sin documentar. No esta pensado para traducir COBOL a lenguajes modernos, sino para explicar y documentar. Se distribuye como artefacto de servicio en FP8 (safetensors con expertos sin fusionar, cuantizacion dinamica E4M3 de bloques 128x128) y mantiene el contexto de 1M tokens del modelo base.

Su relevancia es practica para equipos que mantienen sistemas legados: ofrece un modelo abierto, desplegable en infraestructura propia, con rendimiento medido en benchmarks especificos de legado (LegacyCodeBench) y un perfil de rendimiento de inferencia documentado (58 tok/s de decodificacion con concurrencia 1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (40 capas), 256 expertos, top-8 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (E4M3 dinamico 128x128, expertos sin fusionar); GGUF en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8), con `mtp.safetensors` y shards `experts-unfused-*.safetensors` |

Datos adicionales del base: vocabulario de 248.320 tokens, atencion hibrida en 40 capas, decodificacion especulativa via MTP (multi-token prediction) y n-gram, cache KV en FP8.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), una arquitectura MoE de 35B parametros totales y 3B activos con atencion hibrida, 256 expertos con top-8 y soporte de MTP y n-gram para decodificacion especulativa. Sobre ese base se aplica primero una abliteracion (reduccion de rechazos) en la banda de capas 17-28 y despues un LoRA SFT de documentacion COBOL sobre writers y expertos compartidos (160 objetivos, r16, alpha 32, dropout 0.05, lr 3e-5, 1 epoca, acumulacion 16, secuencia 512 con troceado por parrafos, perdida solo en completion y ancla diferenciable con wd 10.0, semilla 42).

Los datos de entrenamiento consisten en 360 filas: 324 filas de documentacion y 36 filas de replay (10%) de fuentes Apache-2.0 sobre aritmetica y matematicas. Las semillas provienen de 849 archivos COBOL de 23 repositorios publicos (568 MIT, 281 Apache-2.0), comprobados sin solapamiento con el conjunto de evaluacion LegacyCodeBench. Las filas de documentacion se sintetizaron y filtraron con verificacion estatica y de compilacion (324 conservadas de 333). No se realizo verificacion de ejecucion sobre las filas de entrenamiento, ni se materializo una division train/val. Las 237 filas con prompt demasiado largo se descartaron.

## Capacidades

- Generacion de documentacion en lenguaje natural y especificaciones de programas a partir de codigo COBOL de mainframe.
- Comprension de codigo COBOL y explicacion de su logica.
- Generacion de texto general y conversacion (pipeline text-generation, conversational).
- Razonamiento multi-paso, aritmetica y seguimiento de estado segun las pruebas del autor.
- Capacidad de vision declarada en los tags (image-text-to-text), heredada del modelo base; sin datos de evaluacion proporcionados.
- Etiquetas think del modelo base (modo razonamiento), desactivables en evaluacion (reasoning off).
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Documentacion automatica de programas COBOL sin documentar: introducir un fuente COBOL y obtener una descripcion en lenguaje natural y una especificacion funcional, que es el objetivo declarado del ajuste.
- Catalogacion de sistemas legados en proyectos de migracion: generar fichas por programa para inventariar logica y dependencias antes de abordar una modernizacion, sin que el modelo reescriba el codigo.
- Transferencia de conocimiento a desarrolladores junior: usar el modelo para explicar rutinas y flujos de mainframe a personal acostumbrado a lenguajes modernos.
- Analisis de impacto previo a cambios: obtener resumenes de logica de programa para estimar el efecto de modificar una rutina.
- Generacion de especificaciones tecnicas revisables por humanos: producir borradores de especificacion que luego se validan contra el codigo fuente.
- Procesamiento de conversaciones largas con contexto de 1M tokens: el modelo puede cargar codigo extenso de multiples programas dentro de una ventana amplia.
- Evaluacion en pipelines de investigacion sobre legado: encajar el modelo en flujos de evaluacion con LegacyCodeBench o conjuntos de documentacion similares.

## Benchmarks y rendimiento

| Gate | Resultado | Baseline |
|---|---|---|
| LegacyCodeBench medios / superados | 87.08 / 194 | 86.89 / 187 |
| Conjunto de documentacion no visto (8 programas) | 82.09 | 81.92 |
| Retencion cosine minima | 0.991023 | >= 0.985 |
| KL frente al original | 0.189636 | <= 0.20 (base 0.113770) |

Evaluacion con temp 0.0, top_p 1.0, max_tokens 16384 y razonamiento desactivado. No se ejecuto una suite estandar de evaluacion de LLM.

Benchmarks de calidad propias del autor (suite por defecto, concurrencia 4):

| Categoria | Superados | Porcentaje |
|---|---|---|
| QA | 145/150 | 96.7 |
| Razonamiento | 200/200 | 100 |
| Cadena aritmetica | 200/200 | 100 |
| Seguimiento de estado | 178/200 | 92.7 |
| GSM8K | 187/188 | 99.5 |
| MMLU | 246/285 | 86.6 |
| **Global** | — | **95.9** |

Rendimiento de inferencia medido sobre el artefacto FP8 (contexto 1M, cache KV FP8):

| Concurrencia | tok/s decodificacion | TTFT (ms) | tok/s agregados |
|---|---|---|---|
| 1 | 58.07 | 39.5 | 58.07 |
| 4 | 29.70 (mediana 29.78) | 222.1 | 115.63 |

Prefill por contexto: 4096 tokens -> 5.757,5 tok/s; 8192 -> 5.389,3; 16384 -> 5.318,5; 32768 -> 5.195,7; 65536 -> 5.000,7.

## Requisitos de hardware

- El autor no publica una estimacion de VRAM. Como referencia de calculo, un checkpoint FP8 de 35B parametros requiere del orden de 35 GB de pesos en VRAM (los pesos estan repartidos en un repo de 61,0 GB que incluye shards de expertos sin fusionar y archivos adicionales; la cifra de repo no equivale a VRAM).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos FP8, el despliegue encaja en GPUs de 40 GB o superiores (A100 40/80 GB, H100, L40S) en una unica tarjeta; no hay datos del autor sobre modelos concretos.
- Cabe en GPU consumer: no confirmado por el autor; con cuantizacion GGUF (repositorio separado) el modelo pierde la precision FP8 y no hay datos de VRAM en la documentacion disponible.
- Opciones de despliegue: formato safetensors FP8 compatible con transformers; el autor indica compatibilidad con endpoints. Existe un repositorio GGUF separado (`qwen4-35b-a3b-filibustero-legacy-GGUF`) para llama.cpp/Ollama, sin datos de rendimiento publicados. vLLM y TGI no aparecen mencionados.
- Latencia y throughput: 58,07 tok/s de decodificacion con concurrencia 1 y TTFT de 39,5 ms; 115,63 tok/s agregados con concurrencia 4; prefill entre 5.000 y 5.700 tok/s segun longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-filibustero-legacy-FP8 | 35B totales / 3B activos (MoE) | 1M | LegacyCodeBench 87.08/194; calidad 95.9 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos (MoE) | 1M | no disponible | Apache-2.0 | Hugging Face |
| qwen4-35b-a3b-filibustero-legacy-GGUF | 35B / 3B activos (MoE, GGUF) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de documentacion COBOL especializados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con rechazos reducidos (abliterated): el comportamiento de seguridad y rechazo se modifico respecto al perfil estandar de Qwen4; el autor recomienda precaucion.
- Conjunto de entrenamiento pequeno: 324 filas de documentacion, solo LoRA y 1 epoca; la generalizacion a repositorios fuera del conjunto de entrenamiento no esta probada.
- No se realizo verificacion de ejecucion de las filas de entrenamiento (solo se verifico en el conjunto retenido, con 14/20 predicados golden).
- No se materializo una division train/val durante el entrenamiento.
- Ventana declarada de 1M tokens, pero el entrenamiento uso secuencia 512 con troceado y descarto 237 filas por exceso de longitud; el comportamiento efectivo mas alla de ese rango en la tarea de documentacion no esta validado.
- No se ejecuto una suite estandar de evaluacion de LLM; los benchmarks de calidad son de suite propia del autor.
- Uso previsto restringido a documentacion y explicacion de COBOL: el autor indica explicitamente que no es para convertir COBOL a lenguajes modernos.
- Los archivos de semilla, filas sintetizadas y mezcla de entrenamiento no se redistribuyen con el modelo.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios; requiere consultar `LICENSE` y `NOTICE` del repositorio, y atribuir a Qwen como upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Repositorio GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`)
- Evaluacion LegacyCodeBench: mencionada en la model card (codigo MIT, datos CC-BY-4.0); sin enlace directo proporcionado
- Datos de replay: `cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions` (Apache-2.0)
