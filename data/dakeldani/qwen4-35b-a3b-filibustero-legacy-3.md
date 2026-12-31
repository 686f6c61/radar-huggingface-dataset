# dakeldani/qwen4-35b-a3b-filibustero-legacy

## Resumen

`qwen4-35b-a3b-filibustero-legacy` es una derivada del modelo MoE `Qwen/Qwen4-35B-A3B` (35B parámetros totales, 3B activos) publicada por el usuario dakeldani. El modelo ha sido sometido a un proceso de reducción de rechazos (abliteration, banda de capas 17-28) y después afinado mediante LoRA SFT para una tarea muy concreta: generar documentación en lenguaje natural y especificaciones de programas COBOL de mainframe que carecen de ella.

El problema que aborda es el de los sistemas legados sin documentar, donde comprender el código es el primer paso antes de cualquier decisión de mantenimiento o modernización. El autor insiste en que el objetivo es documentar y explicar, no traducir COBOL a lenguajes modernos. Hereda del modelo base una arquitectura híbrida de atención de 40 capas con 256 expertos (top-8), vocabulario de 248.320 tokens y una ventana de contexto de 1M tokens.

Su relevancia es acotada y experimental: el repositorio ocupa 266,7 GB y solo consta 1 like y 1.289 descargas en el momento de la ficha. La evaluación se limita a LegacyCodeBench (200 tareas COBOL) y a un conjunto de documentación retenido; no se ha ejecutado una batería estándar de evaluación de LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido de atención: 40 capas, 256 expertos top-8, 248.320 tokens de vocabulario, MTP + n-gram |
| Parametros totales | 35B (55.518.065.792 parámetros en los metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) y FP8 (safetensors en repositorio separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M), safetensors FP8 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), un MoE de 35B parámetros totales y 3B activos con 40 capas de atención híbrida, 256 expertos con activación top-8, vocabulario de 248.320 tokens, contexto de 1M y decodificación multitoken (MTP) más n-gram. Sobre ese base se aplicó una abliteración en la banda de capas 17-28 para reducir negativas a responder, y después un LoRA SFT centrado en documentación COBOL: 160 tensores objetivo (matrices writers y expertos compartidos), rango 16, alfa 32, dropout 0.05, learning rate 3e-5, 1 época, acumulación 16, longitud de secuencia 512 con troceado por párrafos, pérdida solo sobre completación, weight decay anclado diferenciable de 10,0 y semilla 42.

El conjunto de entrenamiento es reducido: 360 filas, de las cuales 324 son documentación sintetizada y filtrada con verificación estática y de compilación (324 conservadas de 333 generadas) y 36 son filas de replay (10%) para preservar capacidades aritméticas y generales. Las semillas provienen de 849 archivos COBOL de 23 repositorios públicos (568 MIT, 281 Apache-2.0), fuera del conjunto de retención de LegacyCodeBench. No se materializó partición de entrenamiento/validación y 237 filas se descartaron por exceder la secuencia de 512 tokens. Las filas de entrenamiento no pasaron verificación de ejecución (solo el conjunto retenido, con predicados dorados 14/20). Los datos de entrenamiento no se redistribuyen con el modelo.

Las cuantizaciones GGUF se generaron con `llama.cpp` desde el BF16 fusionado (`convert_hf_to_gguf.py --outtype bf16` y después `llama-quantize`), nunca re-cuantizando. Los GGUF son solo texto: la torre de visión no se exportó y los tensores MTP no están incluidos.

## Capacidades

- Generación de documentación en lenguaje natural y especificaciones de programas a partir de código COBOL de mainframe sin documentar.
- Comprensión de código legado: interpretación de estructuras, flujos y lógica de programas COBOL.
- Generación de texto general heredada del modelo base (con degradación parcial por el ajuste, medida por KL).
- Razonamiento aritmético y capacidades matemáticas preservadas mediante filas de replay (suite de calidad con aritmética 100% y GSM8K 99,5%).
- Modo de razonamiento (thinking) y decodificación especulativa MTP + n-gram en el modelo base; los GGUF no incluyen los tensores MTP.
- Conversacional (etiqueta `conversational`), compatible con endpoints.
- El repositorio FP8 conserva el formato safetensors de servicio, pero el tower de visión no se exportó en los GGUF.
- No está orientado a conversión de COBOL a lenguajes modernos ni a usos fuera de documentación y explicación.

## Casos de uso

- Documentación de programas COBOL sin documentar: el modelo recibe el código fuente y produce documentación en lenguaje natural y especificaciones de programa, que es exactamente el dominio del ajuste SFT.
- Inventario de aplicaciones legadas en banca o seguros: para cada programa del catálogo se genera una ficha explicativa que alimenta un inventario técnico y facilita la priorización de mantenimiento.
- Apoyo a auditorías de sistemas críticos: la documentación generada sirve de base para revisiones de cumplimiento y análisis de riesgo de cambios en mainframe.
- Traspaso de conocimiento ante jubilaciones: convierte el conocimiento implícito del código COBOL en documentación consultable por equipos nuevos sin experiencia en mainframe.
- Análisis previo a decisiones de modernización: aunque el modelo no traduce COBOL, su documentación y especificaciones son un paso previo imprescindible para evaluar reescrituras o refactorizaciones.
- Generación de conjuntos de evaluación internos: el modelo puede usarse para producir descripciones de referencia que después se validan contra el código, aprovechando la ventana de contexto de 1M tokens del base para programas grandes.
- Formación y onboarding técnico: explicaciones paso a paso de rutinas COBOL complejas para desarrolladores que se incorporan a proyectos de mainframe.

## Benchmarks y rendimiento

Evaluación del autor sobre LegacyCodeBench (200 tareas COBOL) y un conjunto de documentación retenido, con temperatura 0,0, top_p 1,0, max_tokens 16384 y razonamiento desactivado:

| Puerta de evaluación | Resultado | Línea base |
|---|---|---|
| LegacyCodeBench media / aprobadas | 87,08 / 194 | 86,89 / 187 |
| Conjunto de documentación retenido (8 programas) | 82,09 | 81,92 |
| Retención mínima de coseno | 0,991023 | barra ≥ 0,985 |
| KL respecto al stock | 0,189636 | barra ≤ 0,20 (stock 0,113770) |

Rendimiento medido sobre el artefacto FP8 de servicio (caché KV fp8, contexto 1M), no sobre los GGUF:

| Concurrencia | Decode tok/s | TTFT ms | tok/s agregados |
|---|---:|---:|---:|
| 1 | 58,07 | 39,5 | 58,07 |
| 4 | 29,70 (mediana 29,78) | 222,1 | 115,63 |

| Contexto (tokens) | Prefill tok/s |
|---|---:|
| 4.096 | 5.757,5 |
| 8.192 | 5.389,3 |
| 16.384 | 5.318,5 |
| 32.768 | 5.195,7 |
| 65.536 | 5.000,7 |

Calidad en la suite por defecto (concurrencia 4, sobre el artefacto FP8):

| Categoría | Aprobadas | Porcentaje |
|---|---:|---:|
| QA | 145/150 | 96,7 |
| Razonamiento | 200/200 | 100 |
| Cadena aritmética | 200/200 | 100 |
| Seguimiento de estado | 178/200 | 92,7 |
| GSM8K | 187/188 | 99,5 |
| MMLU | 246/285 | 86,6 |
| Total | — | 95,9 |

No se ejecutó una batería estándar de evaluación de LLMs.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 35,5 GB en Q4_K_M, unos 59 GB en Q8_0 y unos 111 GB en BF16 (tamaños de archivo GGUF sin contar caché KV).
- El Q4_K_M cabe en GPUs consumer de 48 GB (por ejemplo, RTX A6000 o dos RTX 4090/5090 de 24 GB con reparto); no cabe en una sola GPU consumer de 16-24 GB sin descarga a RAM.
- Q8_0 y BF16 requieren GPUs de datacenter: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Despliegue con `llama.cpp` (los GGUF se generaron con `llama.cpp`) y, para el artefacto FP8, con pila de servicio compatible con safetensors (no se especifica en la información disponible).
- Throughput medido en el artefacto FP8: 58,07 tok/s en decode con concurrencia 1 y 115,63 tok/s agregados con concurrencia 4; prefill entre 5.000 y 5.757 tok/s en el barrido de 4.096 a 65.536 tokens.
- No se proporcionan mediciones de latencia ni throughput para los archivos GGUF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de otros derivados especializados en COBOL en la información proporcionada. Comparación directa con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-filibustero-legacy | 35B totales / 3B activos | 1M (base) | LegacyCodeBench 87,08; duoc retenido 82,09; KL 0,1896 frente al stock | Apache-2.0 | GGUF y FP8 safetensors en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Línea base de evaluación: LegacyCodeBench 86,89; duoc retenido 81,92 | Apache-2.0 | Modelo base upstream |

## Limitaciones y advertencias

- Modelo con rechazos reducidos por abliteración: el perfil de seguridad no es el estándar de Qwen4 y requiere uso cuidadoso.
- Conjunto de entrenamiento muy pequeño (324 filas de documentación, solo LoRA, 1 época); la generalización fuera de los repositorios de entrenamiento no está probada.
- Secuencia de 512 con troceado por párrafos: se descartaron 237 filas por exceso de longitud, sin tokens supervisados.
- No se materializó partición de entrenamiento/validación durante el entrenamiento.
- No se verificó la ejecución de las filas de entrenamiento; en el conjunto retenido, los predicados dorados son 14/20.
- No se ejecutó una batería estándar de evaluación de LLMs.
- Riesgo de alucinación en documentación generada: no hay verificación de ejecución sistemática, por lo que las especificaciones producidas deben revisarse manualmente.
- Los GGUF son solo texto: no incluyen torre de visión ni tensores MTP, por lo que no se aprovechan las capacidades multimodales ni la decodificación especulativa del base.
- No está destinado a conversión de COBOL a lenguajes modernos ni a usos fuera de documentación y explicación.
- La licencia Apache-2.0 exige mantener los avisos de atribución y cambios (archivos `LICENSE` y `NOTICE` del repositorio); la redistribución está permitida con atribución.
- Los datos de entrenamiento (semillas, filas sintetizadas y mezcla) no se redistribuyen con el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy
- Repositorio FP8 safetensors: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-legacy-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`)
- Fuentes de replay citadas: `cesare-montresor/DeepMind-Mathematics-Dataset` y `ChristophSchuhmann/basic-math-problems-with-step-by-step-solutions` (Apache-2.0)
- Benchmark de evaluación: LegacyCodeBench (código MIT, datos CC-BY-4.0), uso solo para evaluación
