# karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ es un paquete GGUF cuantizado del modelo denso `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por el usuario karwin7664 y orientado a ejecutar un modelo de 30B parámetros íntegramente en VRAM en tarjetas consumer Blackwell de 12 GB bajo Windows (WDDM), en concreto la RTX 5070 12GB. El problema que resuelve es el desbordamiento a CPU/PCIe que sufren los modelos de 30B cuantizados a 4 bits en presupuestos de VRAM efectivos de ~10,5–10,8 GiB; el autor emplea cuantización vectorial/lattice VTQ combinada con NVFP4 en embeddings para comprimir el modelo a 9,73 GiB de VRAM sin descarga a CPU.

El repositorio incluye tres ficheros: una variante `win12g` de alta calidad en decodificación autorregresiva pura (10,44 GiB en disco, 9,73 GiB de VRAM), una variante `win12g_dflash` como modelo objetivo (9,54 GiB) y un drafter DFlash-2 comprimido (1,24 GiB) que, combinados, suman 10,53 GiB de VRAM y habilitan decodificación especulativa con hasta 295,9 tok/s en un benchmark estructurado.

El modelo base es un transformer denso de 52 capas con 27.854.794.241 parámetros según los metadatos del Hub (etiquetado comercialmente como 30B), etiquetado multilingüe con inglés y coreano en la model card, y licencia Apache 2.0. Su relevancia actual radica en que demuestra que la decodificación especulativa con un drafter de 5 capas comprimido permite exprimir hardware Blackwell de gama media con una pérdida de calidad medida (SQNR de 16,18 dB en la variante de alta calidad y de 15,24 dB en la variante con drafter).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (atencion + FFN), según receta de cuantizacion; modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4` |
| Parametros totales | 27.854.794.241 (metadatos del Hub; etiquetado comercial como 30B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ_T3, VTQ_T3P5, VTQ_T2P5 y NVFP4 (embeddings); 3,22 bpw efectivos en la variante high-Q y 2,94 bpw en la variante dflash |
| Idiomas soportados | Ingles, coreano y multilingue (según etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, cuantizacion vectorial/lattice VTQ sobre sparsity NVFP4) |

## Arquitectura y entrenamiento

El artefacto publicado no entrena un modelo nuevo: es una cuantizacion post-entrenamiento del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, un transformer denso de 52 capas de atención y FFN con 27,85 mil millones de parámetros. La cuantizacion se realiza con VTQ (vector/lattice quantization, sin calibracion), aplicada de forma diferenciada por componente: embeddings en NVFP4, cabeza de salida en VTQ_T3P5, y atención más FFN en VTQ_T3 para la variante de alta calidad; en la variante `dflash` los FFN globales quedan en VTQ_T3 y los FFN locales bajan a VTQ_T2P5, logrando 2,94 bpw efectivos a cambio de menor SQNR (15,24 dB frente a 16,18 dB).

La innovación técnica destacada es el uso de decodificación especulativa con un drafter DFlash-2 de 5 capas y factor de bloque B=16, cuantizado también con VTQ_T3, que se carga junto al modelo objetivo y cabe en el mismo presupuesto de 12 GB de VRAM. La model card no detalla la composición del dataset de entrenamiento original del modelo base ni si hubo etapas de RLHF o DPO; esta información no está disponible en el material proporcionado.

## Capacidades

- Generación de texto autorregresiva con un modelo denso de 52 capas y ~30B parámetros.
- Decodificación especulativa con drafter DFlash-2 (block size 16) integrada en el paquete para acelerar la generación en GPUs Blackwell de 12 GB.
- Ejecución 100 % en VRAM en RTX 5070 12GB bajo Windows WDDM, con 0 % de derrame a CPU/PCIe según el autor.
- Generación estructurada: los benchmarks del autor incluyen prompts con salida JSON libre y JSON guiado por JSON Schema, por lo que la integración con decodificación restringida por gramática/esquema está prevista.
- Cobertura multilingüe con inglés, coreano y etiqueta genérica "multilingual"; el resto de idiomas no está detallado.
- Compatible con los motores del ecosistema Xceed (CUDAXceed, BlackwellXceed-Dense, BlackwellXceed, AdaXceed y sus variantes para MoE/VLM), que actúan como runtimes de ejecución nativos en CUDA.

## Casos de uso

- Ejecución local en estaciones de trabajo con RTX 5070 12GB: el paquete permite cargar un modelo de ~28 mil millones de parámetros íntegramente en VRAM con 9,73 GiB de ocupación en la variante de alta calidad, algo imposible con cuantizaciones GGUF convencionales por el derrame a CPU.
- Generación estructurada de JSON para integración con APIs internas: el modelo se ha validado con JSON libre y con JSON Schema guiado (126,8 y 129 tok/s respectivamente en el benchmark del autor), lo que lo hace adecuado para pipelines que requieren salidas parseables.
- Asistencia de código en entornos con GPU de gama media: el benchmark `code_c1` con el algoritmo de búsqueda binaria alcanza 160 tok/s en modo sin pérdida y 191,85 tok/s con relajación adaptativa sobre una RTX 5060 Ti, por lo que en RTX 5070 se espera un rendimiento proporcionalmente superior.
- Redacción y transformación de prosa técnica en inglés y coreano: el modo `prose_c1` (estructura de hash map) rinde 74,74 tok/s sin pérdida y 88,50 tok/s con relajación adaptativa, suficiente para tareas interactivas de generación de texto.
- Generación estructurada de alta velocidad para agentes y clasificación: la combinación drafter + objetivo alcanza hasta 295,93 tok/s en la prueba `structured_c1` con longitud esperada de bloque E[τ]=15,94, muy adecuada para tareas repetitivas de clasificación o extracción.
- Evaluación e investigación de técnicas de cuantización vectorial: el repositorio incluye métricas de SQNR por variante (16,18 dB y 15,24 dB) y bpw efectivos, lo que permite reproducir estudios de trade-off entre tasa de bits, calidad y throughput usando la herramienta VTQ del autor.
- Despliegue en entornos con restricción de memoria en Windows: la variante `win12g` evita la dependencia de Linux y de gestores de VRAM especializados, facilitando el uso en portátiles y estaciones Windows con GPU consumer Blackwell.

## Benchmarks y rendimiento

Datos medidos por el autor en `BlackwellXceed-Dense (bxd)` Sprint B sobre una RTX 5060 Ti con 448 GB/s de ancho de banda, `T=0.0` (decodificación determinista) y mejor de 3 ejecuciones. El autor indica que la RTX 5070 12GB, con 672 GB/s de GDDR7, debería escalar el throughput hasta ~1,4–1,5× por encima de estas cifras.

| Benchmark | Idioma | Modo | Lossless (tok/s) | E[τ] | Relajacion adaptativa (tok/s) |
|---|---|---|---:|---:|---:|
| `Win12G` High-Q Pure AR | en | `to=user` | 33,89 | 1,00 | — |
| `structured_c1` (1→200) | en | `to=user` | 295,93 | 15,94 | — |
| `code_c1` (binary_search) | en | `to=user` | 159,96 | 8,50 | 191,85 |
| `prose_c1` (hash map) | en | `to=self` | 74,74 | 3,59 | 88,50 |
| `json_c1` (free JSON) | en | `to=user` | 126,80 | 6,54 | 153,76 |
| `json_guided_c1` (JSON Schema) | en | `to=user` | 128,95 | 6,89 | — (schema-lossless) |

Nota: la model card se interrumpe tras la fila `str` del listado de benchmarks, por lo que el resto de mediciones no está disponible en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,73 GiB en la variante `win12g` high-Q (10,44 GiB en disco); 8,82 GiB para `win12g_dflash` más ~1,15 GiB del drafter `dflash2_vtq_t3` (1,24 GiB en disco), sumando 10,53 GiB totales; la variante pura NVFP4 necesitaría 14,61 GiB según el autor.
- GPU objetivo declarada: RTX 5070 12GB (Blackwell `sm_120a`, Windows WDDM con ~10,5–10,8 GiB utilizables). También compatible con RTX 5060 Ti (donde se midieron los benchmarks), RTX PRO 6000, DGX Spark y GPUs Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) mediante el puente NVFP4 → FP8 QMMA de AdaXceed-Dense.
- Cabe en GPU consumer: sí, en tarjetas Blackwell de 12 GB o más (RTX 50-series); en Ada superior (RTX 40-series con 12 GB o más) es compatible a través de las variantes del ecosistema Xceed.
- Opciones de despliegue: runtimes del ecosistema Xceed (CUDAXceed como hub, BlackwellXceed-Dense como implementación primaria para Blackwell `sm_120a/121a`, BlackwellXceed, AdaXceed-Dense y AdaXceed); el formato GGUF se produce con la herramienta VTQ del autor. No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la model card.
- Latencia y throughput estimados: 33,89 tok/s en modo autorregresivo puro y hasta 295,93 tok/s con decodificación especulativa sobre RTX 5060 Ti; el autor proyecta ~1,4–1,5× de mejora en RTX 5070 12GB por mayor ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Comentarios |
|---|---|---:|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ | 27,85B (etiqueta 30B) | no disponible | Apache 2.0 | GGUF (VTQ/NVFP4) | Optimizado para 12 GB en Blackwell WDDM; decodificación especulativa integrada |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | ~30B | no disponible | Apache 2.0 | GGUF | Variante del mismo autor para tarjetas de 16 GB |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (modelo base) | ~30B | no disponible | no disponible | NVFP4 | Modelo base sin comprimir; el autor indica 14,61 GiB para NVFP4 puro |

No se han publicado resultados de benchmarks del modelo para tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la comparativa de calidad frente a alternativas no es posible con los datos proporcionados.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a un modelo de lenguaje de ~28 mil millones de parámetros: la model card no documenta métricas de fiabilidad factual ni procesos de mitigación.
- La cuantización VTQ con SQNR de 16,18 dB (high-Q) y 15,24 dB (dflash) introduce una pérdida de calidad cuantificable frente al modelo base en NVFP4 puro (14,61 GiB); en tareas sensibles a precisión numérica o de razonamiento fino debería validarse el impacto.
- La longitud de contexto del modelo no está documentada en el material aportado; no es posible garantizar el manejo de contextos largos.
- Los idiomas verificados en la model card son inglés y coreano más una etiqueta genérica "multilingual"; el comportamiento en otros idiomas no está garantizado.
- Licencia Apache 2.0 en el artefacto publicado: permite uso comercial, pero las condiciones de la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4` no se especifican en la información disponible y deben verificarse antes de producción.
- Dependencia del ecosistema CUDAXceed/BlackwellXceed-Dense: la model card no confirma compatibilidad con los runtimes estándar (llama.cpp, vLLM, TGI, Ollama), lo que reduce la portabilidad y aumenta el acoplamiento a los repositorios del autor.
- Los benchmarks provienen del propio autor sobre RTX 5060 Ti en un conjunto reducido de tareas (structured, code, prose, json); las cifras en RTX 5070 son extrapolaciones por ancho de banda no verificadas de forma independiente.
- La model card está parcialmente truncada (la sección de benchmarks se corta tras la fila `str`), por lo que podrían faltar datos y advertencias relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ
- Variante para 16 GB: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (sin URL directa proporcionada en la model card)
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y guia de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- README en coreano: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ/blob/main/README.ko.md (referencia en la model card)
