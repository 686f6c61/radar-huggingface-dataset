# kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4

## Resumen

ERNIE-5.5-Flash-Preview · exlr8 (K2/K3/K4, mul1) es una cuantización multi-ancho del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16` de Baidu, publicada por el usuario `kindlingai`. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetadura de los pesos del modelo original en el formato propietario `exlr8` (basado en trellis) con el codebook `mul1`, pensada para servir el modelo con un equilibrio configurable entre tamaño y fidelidad numérica. El modelo base es un transformer híbrido de atención más MoE latente de 43 capas, con 512 expertos enrutados por capa (top-10) más un experto compartido, y una dimensión latente de experto de 2048 sobre un `hidden_size` de 4096.

La relevancia de esta publicación es práctica: reduce el peso de las matrices densas de 13,03 GB a 8,42 GB mediante MXFP8 nativo (E4M3 con escalas E8M0 por bloque de 32), y ofrece cada uno de los 21.546 slots de experto (42 capas × 513 expertos) en tres anchos de trellis (K2, K3 y K4), de modo que el servidor puede elegir el ancho en tiempo de carga según el manifiesto. La model card documenta una auditoría matemática completa de los 21.546/21.546 trozos contra los pesos BF16 de referencia, con cero fallos duros y cero inversiones de monotonicidad.

El modelo está orientado a generación de texto en inglés y chino, se distribuye bajo licencia Apache 2.0 y depende de la librería `trellis` para su carga. El repositorio ocupa 334,8 GB e incluye tanto los expertos cuantizados como los pesos no-expertos, estos últimos parcialmente en MXFP8 y parcialmente preservados en BF16/F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención + MoE latente (`Ernie5_5_MoeForCausalLM`), 43 capas |
| Parametros totales | no disponible (el modelo base es MoE de 512 expertos enrutados por capa; el recuento total no se explicita en la información) |
| Parametros activos | top-10 de 512 expertos enrutados por capa, más 1 experto compartido por capa (recuento exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis multi-ancho K2/K3/K4 con codebook `mul1` (`0x83DCD12D`), redondeo FP8 E4M3; matrices densas en MXFP8 (E4M3 + escalas E8M0 por bloque de 32); routers, embeddings, `lm_head`, layernorms y biases en BF16/F32 verbatim |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (expertos en trellis `exlr8`; densos en `exlr8` MXFP8; resto BF16/F32) |

## Arquitectura y entrenamiento

El modelo base emplea 43 capas: una capa densa (`L0`) con MLP de tamaño intermedio 14.336 y 42 capas MoE (`L1`-`L42`) con 512 expertos enrutados y top-10 más un experto compartido por capa. Los expertos enrutados operan en un espacio latente de 2048 dimensiones (proyecciones `gate`/`up` de 2048→2048 y `down` de 2048→2048, con 16 unidades de 128 canales y 16 bloques ocultos), mientras que el experto compartido opera en el espacio completo de 4096 dimensiones (`gate`/`up` de 4096→2048 y `down` de 2048→4096, con 32 bloques ocultos). La arquitectura incluye componentes de atención híbrida (HCA, MLA, indexer y compresor) cuyas proyecciones lineales se almacenan en MXFP8 nativo.

Esta publicación no entrena el modelo: cuantiza los pesos del checkpoint BF16 `baidu/ERNIE-5.5-Flash-Preview-BF16` (revisión `33a9925b17506c5ff57accac2b31a6520c951c4e`). La cuantización se realizó con `exlr8enc` (commit `87f05617cc97746633c568b6cc6c1895638d709c`), codebook `mul1`, rotación Hadamard de 128 bloques, contracción Hessiana `tau = 8000` en `L5`-`L42` y Hessianas de calibración `ernie55-calib-v1`. Los 394 matrices densas se empaquetaron en MXFP8 con checksums `xxhash64` por bloque, y 1.078 tensores (embeddings, `lm_head`, routers MoE, pesos de hiperconexión, sinks de atención, layernorms y biases) se preservan verbatim en BF16/F32. Las capas MTP están desactivadas (`num_nextn_predict_layers: 0`) y sus tensores se omiten en esta release.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (capacidad heredada del modelo base; no se detalla en la información disponible).
- Generación de código y matemáticas: no confirmado explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Selección del ancho de cuantización (K2/K3/K4) en tiempo de carga mediante manifiesto, lo que permite ajustar fidelidad frente a tamaño de forma dinámica.

## Casos de uso

- Despliegue de inferencia de texto en inglés y chino con presupuesto de VRAM ajustado: al elegir K2 en el manifiesto se reduce el peso de los expertos, lo que permite servir el modelo en configuraciones de GPU más modestas a costa de mayor error relativo de Frobenius (p50 de 0,2862 en expertos enrutados).
- Servicio de alta fidelidad en producción: seleccionando K4 se obtiene el menor error relativo de Frobenius (p50 de 0,0735 en expertos enrutados) y el menor error Hessiano regularizado (p50 de 0,00244), adecuado para tareas que exigen máxima calidad numérica.
- Evaluación comparativa de cuantizaciones: el repositorio incluye los tres anchos para el mismo checkpoint, lo que facilita experimentos controlados de degradación de calidad frente a los pesos BF16 de referencia.
- Integración en pipelines con `weight_dtype = "mxfp8"`: los loaders configurados así reciben pesos bit-idénticos sin repacking en carga, lo que simplifica el despliegue con la receta de servicio `tesserax`.
- Ahorro de almacenamiento y ancho de banda: las matrices densas pasan de 13,03 GB a 8,42 GB (−4,61 GB), lo que reduce el coste de distribución del modelo en clústeres y el tiempo de carga en frío.
- Investigación sobre formatos trellis: la auditoría documentada (21.546/21.546 trozos verificados, cero fallos duros) sirve como referencia para validar implementaciones de decodificación trellis con codebook `mul1`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas de fidelidad de pesos (error relativo de Frobenius y error Hessiano regularizado) frente al checkpoint BF16 de referencia, no resultados de tareas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 334,8 GB; las matrices densas en MXFP8 suman 8,42 GB y los expertos cuantizados en K2/K3/K4 constituyen el grueso del tamaño.
- GPU recomendadas: no disponible en la información proporcionada. El formato soporta tensor-parallel (tag `tensor-parallel`), lo que sugiere despliegue multi-GPU para el modelo completo.
- Cabe en consumer GPU: no disponible; el tamaño del repositorio (334,8 GB) hace inviable la carga completa en una GPU de consumo, aunque la selección de ancho K2 reduce el peso de los expertos.
- Opciones de despliegue: librería `trellis` (requerida para decodificar los estados trellis con el codebook `mul1` y redondear a FP8 E4M3); receta de servicio `tesserax` con `weight_dtype = "mxfp8"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4 | no disponible (MoE 512 expertos/capa) | no disponible | Trellis K2/K3/K4 + MXFP8 | apache-2.0 | Hugging Face, librería `trellis` |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | mismo modelo base en BF16 | no disponible | BF16 | no disponible en la información | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | mismo modelo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los pesos requieren decodificación trellis con el codebook `mul1` (`0x83DCD12D`) y redondeo a FP8 E4M3 (round-to-nearest-even, saturating finite) antes de aplicar la transformada de Hadamard y los vectores laterales; un loader incorrecto produce resultados erróneos.
- Dependencia de la librería `trellis` y del formato `exlr8`; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad o sesgo en la información disponible.
- La cuantización introduce error numérico medible: error relativo de Frobenius p50 de 0,2862 (K2), 0,1448 (K3) y 0,0735 (K4) en expertos enrutados; conviene validar la calidad en la tarea concreta antes de producción.
- Las capas MTP están desactivadas en esta release; los tensores `model.mtp.*` solo están disponibles en el checkpoint BF16 upstream.
- El tamaño del repositorio (334,8 GB) y la necesidad de tensor-parallel condicionan el despliegue a infraestructura multi-GPU.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`, no detallada en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/ernie-5.5-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
