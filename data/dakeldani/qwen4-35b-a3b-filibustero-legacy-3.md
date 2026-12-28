# dakeldani/qwen4-35b-a3b-filibustero-legacy

## Resumen

`qwen4-35b-a3b-filibustero-legacy` es un derivado del modelo MoE `Qwen/Qwen4-35B-A3B` (35B parametros totales, 3B activos) desarrollado por el usuario `dakeldani`. Se trata de un ajuste fino con LoRA sobre el modelo base para una tarea muy concreta: la comprension y documentacion en lenguaje natural de codigo COBOL de mainframe sin documentar. No es una herramienta de migracion de COBOL a lenguajes modernos, sino de generacion de documentacion tecnica y especificaciones de programa.

El modelo parte de un proceso previo de reduccion de rechazos (abliteracion, banda 17-28) sobre el modelo base, seguido de un SFT con LoRA (r16, alpha 32) exclusivamente sobre escritores y expertos compartidos, con un conjunto de entrenamiento muy reducido: 360 filas totales (324 de documentacion y 36 de replay). Mantiene la arquitectura MoE hibrida del Qwen4-35B-A3B con 40 capas, 256 expertos top-8, vocabulario de 248.320 tokens y una ventana de contexto de 1M tokens.

Su relevancia es acotada: responde a un nicho real (documentacion automatica de patrimonio COBOL en entornos de mainframe) pero con evidencia muy limitada, ya que el autor no ha ejecutado una suite estandar de evaluacion de LLM y el conjunto de entrenamiento es pequeno y no redistribuido. La licencia Apache-2.0 permite uso comercial con atribucion al equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion hibrida, 40 capas, 256 expertos top-8, MTP + n-gram |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub; el modelo base declara 35B totales) |
| Parametros activos | 3B (aprox., segun model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (safetensors, por experto sin fusionar, 128x128 E4M3 dinamico), BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8) y GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas de atencion hibrida, 256 expertos con top-8 activacion, vocabulario de 248.320 tokens, soporte de MTP (multi-token prediction) y decodificacion por n-gram, con ventana de contexto de 1M tokens. El artefacto de servicio se distribuye en FP8 con KV cache tambien en FP8.

El post-entrenamiento consta de dos fases. Primero, una abliteracion (reduccion de rechazos) en la banda de capas 17-28. Despues, un SFT con LoRA sobre escritores y expertos compartidos (160 tensores objetivo, r16/alpha 32, tasa 5e-5, 1 epoca, acumulacion 16, secuencia 512 con chunking por parrafos, loss solo en completado). Los datos son 360 filas: 324 de documentacion sintetizada y filtrada con verificacion estatica y de compilacion, mas 36 filas de replay de dominios matematicos (Apache-2.0). Las semillas son 849 archivos COBOL de 23 repositorios publicos (MIT 568 / Apache-2.0 281), sin solapamiento con el holdout de LegacyCodeBench. No se redistribuyen los datos de entrenamiento.

## Capacidades

- Generacion de documentacion en lenguaje natural y especificaciones de programa para COBOL de mainframe sin documentar.
- Comprension de codigo COBOL legacy y explicacion de su logica.
- Generacion de texto general y conversacion (pipeline `text-generation`, tag `conversational`).
- Razonamiento, aritmetica encadenada y seguimiento de estado, segun la evaluacion interna del autor.
- Capacidades matematicas y de QA generales (evaluadas internamente con buen resultado).
- Capacidad multilingue y de vision: el tower de vision no se exporta en los GGUF (solo texto); los idiomas no estan declarados.
- No esta disenado para conversion de COBOL a lenguajes modernos.
- Modo thinking: la evaluacion del autor usa modo razonamiento desactivado; las etiquetas think provienen del modelo base, pero no se detallan para este derivado.

## Casos de uso

- Documentacion automatica de programas COBOL sin documentar: dado un fuente COBOL, el modelo genera una especificacion en lenguaje natural con entradas, salidas, flujo de control y estructura de datos, que luego revisa un analista.
- Evaluacion de patrimonio legacy: como paso previo a una migracion o refactorizacion, el modelo genera inventarios descriptivos de modulos COBOL para catalogar el sistema.
- Onboarding de nuevos desarrolladores: generar resumenes explicativos de modulos antiguos para que el equipo pueda comprenderlos sin leer linea a linea el codigo.
- Generacion de documentacion tecnica en formato controlado: producir fichas de programa y descripciones de registros COBOL que se integren en wikis o repositorios de documentacion.
- Analisis de impacto asistido: dado un cambio propuesto en un fuente COBOL, el modelo describe que secciones del programa se ven afectadas a partir del codigo y su documentacion generada.
- Extraccion de conocimiento para auditorias: producir descripciones trazables de la logica de negocio codificada en COBOL para revisiones de cumplimiento o auditoria.
- Prototipado de pipelines de documentacion masiva: usar el modelo en un proceso batch que procese cientos de fuentes COBOL (gracias al contexto de 1M tokens) y genere especificaciones.

## Benchmarks y rendimiento

El autor no ejecuto una suite estandar de evaluacion de LLM. Los datos disponibles son:

| Gate | Resultado | Baseline |
|---|---|---|
| LegacyCodeBench mean / passed | 87.08 / 194 | 86.89 / 187 |
| Conjunto de documentacion held-out (8 programas) | 82.09 | 81.92 |
| Retencion min cosine | 0.991023 | >= 0.985 |
| KL frente al modelo stock | 0.189636 | <= 0.20 (stock: 0.113770) |

Parametros de evaluacion: temperatura 0.0, top_p 1.0, max_tokens 16384, razonamiento desactivado.

Calidad interna (suite sparkdash, concurrencia 4):

| Categoria | Pasados | Porcentaje |
|---|---|---|
| QA | 145/150 | 96.7% |
| Razonamiento | 200/200 | 100% |
| Cadena aritmetica | 200/200 | 100% |
| Seguimiento de estado | 178/200 | 92.7% |
| GSM8K | 187/188 | 99.5% |
| MMLU | 246/285 | 86.6% |
| Global | — | 95.9% |

Rendimiento medido sobre el artefacto FP8 (KV cache fp8, contexto 1M):

| Concurrencia | Decode tok/s | TTFT ms | Aggregate tok/s |
|---|---|---|---|
| 1 | 58.07 | 39.5 | 58.07 |
| 4 | 29.70 (mediana 29.78) | 222.1 | 115.63 |

Prefill por contexto: 5.757,5 tok/s a 4.096 tokens; 5.389,3 a 8.192; 5.318,5 a 16.384; 5.195,7 a 32.768; 5.000,7 a 65.536.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 266,7 GB; los GGUF ocupan 35,5 GB (Q4_K_M), 59,1 GB (Q8_0) y 111,1 GB (BF16). El artefacto FP8 de servicio requiere aproximadamente 55 GB de pesos mas la KV cache en FP8, que escala con el contexto.
- GPUs recomendadas: para el artefacto FP8 completo, H100 80GB o A100 80GB (varias unidades para contexto largo); para GGUF Q4_K_M, una RTX 4090 24GB no es suficiente; se necesitan dos RTX 4090 24GB (48GB) o una RTX A6000 48GB/RTX 6000 Ada.
- Consumer GPU: Q4_K_M (35,5 GB) cabe en un unico equipamiento con 48 GB de VRAM; no cabe en 24 GB sin cuantizacion adicional.
- Opciones de despliegue: `llama.cpp` (GGUF), vLLM/TGI (safetensors FP8), transformers con `transformers`. Los GGUF son solo texto (sin tower de vision) y sin tensores MTP.
- Latencia y throughput: 58,07 tok/s en decode con concurrencia 1 y 29,70 tok/s por peticion con concurrencia 4 (agregado 115,63 tok/s); TTFT de 39,5 ms (conc. 1) y 222,1 ms (conc. 4); prefill entre 5.000 y 5.760 tok/s segun contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-filibustero-legacy | 35B (segun base) / 55,5B (metadatos Hub), 3B activos | 1M | 87,08 LegacyCodeBench; 86,6% MMLU interno | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1M | No disponible en la informacion | Apache-2.0 | Hugging Face |
| Modelos de documentacion de codigo legacy (p. ej. derivados de Llama o DeepSeek) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos comparativos con otros modelos de documentacion COBOL en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con reduccion de rechazos (abliterado): el comportamiento de seguridad y rechazo no es el perfil estandar de Qwen4. Debe usarse con precaucion en produccion.
- Conjunto de entrenamiento muy pequeno (324 filas de documentacion), solo LoRA y una epoca; la generalizacion a repositorios fuera de las semillas no esta probada.
- Secuencia de entrenamiento de 512 tokens con chunking: se descartaron 237 filas por prompt demasiado largo (0 tokens supervisados); parte del material no se entreno.
- No se materializo una division train/val durante el entrenamiento.
- No se verifico por ejecucion las filas de entrenamiento; los predicados dorados del holdout son 14/20.
- No se ejecuto una suite estandar de evaluacion de LLM.
- Riesgo de alucinacion en la documentacion generada: el autor no realizo verificacion de ejecucion sobre las filas de entrenamiento, por lo que las especificaciones generadas deben revisarse manualmente.
- No apto para conversion de COBOL a lenguajes modernos (fuera de su uso previsto).
- Cualquier uso sanitario, legal o de alto riesgo requiere evaluacion independiente.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion al equipo de Qwen (`Qwen/Qwen4-35B-A3B` @ `c06f0c19...`); conservar `LICENSE` y `NOTICE`.
- El modelo esta orientado a documentacion; usar fuera de ese dominio puede degradar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
- LegacyCodeBench: no disponible en la informacion proporcionada
- El modelo referencia `LICENSE`, `NOTICE` y `filibustero-legacy-banner.png` en el propio repositorio de Hugging Face.
