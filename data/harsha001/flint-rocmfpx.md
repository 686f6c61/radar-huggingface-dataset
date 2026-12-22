# Harsha001/flint-ROCmFPX

## Resumen

Flint ROCmFPX es una cuantización en formato GGUF del modelo Flint de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39.800 millones de parámetros con unos 2.500 millones activos por token, orientado a agentes de programación. La cuantización la ha realizado el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp diseñado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención al hardware Strix Halo.

El interés de esta ficha radica en que documenta una receta de cuantización poco habitual: en lugar de aplicar 4 bits a todos los tensores, mantiene la atención, el experto compartido, las dos capas densas iniciales y la capa de salida en 8 bits, y solo cuantiza a 4 bits los 256 expertos enrutados por capa (que concentran aproximadamente el 95 % de los pesos). Según las mediciones del autor, esta configuración queda más cerca del modelo BF16 que un `Q4_K_M` estándar de llama.cpp y ocupa menos espacio.

Advertencia importante: la model card indica que los archivos fueron eliminados el 20 de diciembre de 2026 y ya no se pueden descargar; la página se mantiene como documentación y remite a la versión Flint 1.1 para ROCmFPX. Además, los archivos requieren un build concreto de HV3002/ROCmFPX (commit `b130d4995` o posterior) y, según el autor, no se habían probado en hardware AMD en el momento de publicar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con 256 expertos pequeños por capa, un experto compartido y dos capas densas iniciales |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K en el nombre de archivo), Q4_0_ROCMFP4 con escalas duales, Q4_0_ROCMFP4_FAST con una escala por bloque |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, fork ROCmFPX de llama.cpp) |

Tamaños de archivo publicados: `Q8_0_ROCMFPX` 41,1 GB; `Q6_K_ROCMFPX` 32,9 GB; `Q4_0_ROCMFP4_Q8ATTN` 23,3 GB; `Q4_0_ROCMFP4_FAST_Q8ATTN` 22,1 GB. Tamaño total del repositorio: 119,4 GB.

## Arquitectura y entrenamiento

Flint es un modelo MoE con 256 expertos pequeños por capa que concentran alrededor del 95 % de los pesos; el resto (atención, experto compartido, dos capas densas iniciales y capa de salida) suma unos 2.000 millones de parámetros. El modelo base es RecursiveSI/flint y no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante de esta publicación está en la cuantización, no en el modelo base. ROCmFPX almacena una escala pequeña por bloque de 32 pesos, con un paso mínimo fijo; como los pesos de Flint son unas 20 veces más pequeños que los de la mayoría de modelos, muchos bloques perdían precisión (un primer archivo de 8 bits medía KLD 3,9 y 33 % de coincidencia en el token siguiente). La solución aplicada es un fix opt-in de `llama-quantize` (`LLAMA_ROCMFPX_TENSOR_SCALE=1`): cada tensor de pesos (cada experto en los tensores MoE) se multiplica por una potencia de dos antes de cuantizar y el factor inverso se guarda como un tensor `.scale` adicional que llama.cpp aplica a la salida de la matmul. Al ser una potencia de dos, el escalado no introduce pérdida. Los archivos contienen por ello tensores extra que los builds antiguos rechazan.

El proceso de generación fue: conversión a BF16 con `convert_hf_to_gguf.py`, matriz de importancia calculada sobre el modelo BF16 en GPU con texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando el fork HV3002/ROCmFPX en el commit `b130d4995`. En los archivos de 4 bits se forzó `q8_0_rocmfpx` para atención (q, k, v, output), experto compartido, capas densas 0 y 1 y tensor de salida, dejando solo `_exps` en `q4_0_rocmfp4`.

## Capacidades

- Generación de texto con el pipeline `text-generation`.
- Orientado a programación y flujos agénticos, según las etiquetas del repositorio (`coding`, `agentic`).
- Razonamiento multi-paso y uso en agentes: el modelo base está descrito por el autor de la cuantización como un MoE "para agentes de programación".
- Capacidad multilingüe: no disponible (el campo de idiomas no está informado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.
- Ejecución en GPUs AMD mediante ROCmFPX (Vulkan y HIP/ROCm), con tipos de peso de baja precisión específicos para ese backend.

## Casos de uso

- Asistente de programación en local sobre GPU AMD: el modelo puede integrarse en un IDE o CLI de agente usando el build ROCmFPX de llama.cpp; con 2,5B parámetros activos por token y el archivo de 4 bits (23,3 GB) el coste por token es bajo en comparación con un modelo denso de tamaño equivalente.
- Agentes de edición de código multi-paso: la combinación de etiquetas `coding` y `agentic` y una arquitectura MoE con expertos especializados encaja con bucles de planificación, edición y verificación, siempre que se valide el soporte real de tool calling en el modelo base.
- Despliegue en equipos con memoria unificada (Strix Halo): el repositorio incluye archivos etiquetados para Strix Halo y el formato ROCmFPX está pensado para GPUs AMD con memoria compartida; el archivo de 4 bits de 22-23 GB es la opción razonable para esos equipos.
- Evaluación de técnicas de cuantización de baja precisión: los datos de PPL, KLD y coincidencia en el token siguiente frente a BF16 y frente a un `Q4_K_M` estándar permiten reproducir y comparar recetas de cuantización en modelos MoE con pesos de escala pequeña.
- Servicio de autocompletado o generación de fragmentos cortos en producción: con 2,5B activos por token, el throughput es alto; conviene usar el archivo de 8 bits (41,1 GB) si la memoria lo permite, por su menor KLD (0,0747).
- Investigación sobre forks de llama.cpp: los archivos sirven como caso de prueba para el fix `LLAMA_ROCMFPX_TENSOR_SCALE` y para validar la compatibilidad de builds de ROCmFPX con tensores `.scale` adicionales.
- Generación de documentación técnica y resúmenes de código: uso general de text-generation con contexto largo, aunque la longitud de contexto no está documentada y debe verificarse en el modelo base.

## Benchmarks y rendimiento

Mediciones del autor frente al modelo BF16 (perplejidad 19,1433) sobre WikiText-2 test, 40 fragmentos de 512 tokens. KLD es la divergencia KL media de la distribución del siguiente token respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `flint-Q8_0_ROCMFPX.gguf` | 41,1 GB | 19,1675 | 0,0747 | 91,02 % |
| `flint-Q6_K_ROCMFPX.gguf` | 32,9 GB | 19,7449 | 0,0917 | 89,63 % |
| `flint-Q4_0_ROCMFP4_Q8ATTN.gguf` | 23,3 GB | 18,891 | 0,1777 | 84,96 % |
| `flint-Q4_0_ROCMFP4_FAST_Q8ATTN.gguf` | 22,1 GB | 18,722 | 0,2071 | 84,23 % |
| `Q4_K_M` estándar de llama.cpp (referencia) | 23 GB | 19,92 | 0,2449 | 82,94 % |

Notas de medición: las filas de 4 bits se midieron en una segunda pasada con una referencia BF16 nueva (perplejidad 19,2141; el propio BF16 da KLD 0,0284 con este método, que es el suelo de la medición). Las filas de 8 y 6 bits proceden de la primera pasada. Los archivos de 4 bits iniciales (`Q4_0_ROCMFP4_STRIX`, 21,3 GB, KLD 0,5360; `Q4_0_ROCMFP4_FAST`, 21,2 GB, KLD 0,5428) fueron sustituidos. No se publicaron `Q3_0_ROCMFPX` (22,1 GB, KLD 0,5523) ni `Q2_0_ROCMFPX` (no funciona en este modelo). No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 41,1 GB (Q8), 32,9 GB (Q6) y 22-23,3 GB (4 bits), más el overhead de contexto y de la caché KV.
- GPUs recomendadas: el formato está pensado para GPUs AMD con ROCm o Vulkan; el repositorio menciona explícitamente Strix Halo (memoria unificada). No se especifican modelos concretos como MI300, RX 7900 XTX o similares.
- GPU de consumo: el archivo de 4 bits (22-23 GB) no cabe en GPUs de 16 GB; encaja en equipos con 24 GB o más de memoria gráfica o unificada. Los archivos de 6 y 8 bits requieren 32 GB o más.
- Opciones de despliegue: únicamente el fork HV3002/ROCmFPX de llama.cpp en el commit `b130d4995` o posterior. llama.cpp estándar, LM Studio, Ollama y otros builds de ROCmFPX no cargan estos archivos, porque contienen tensores `.scale` adicionales.
- Latencia y throughput: no disponibles. El autor indica que los archivos no se habían probado en hardware AMD en el momento de publicar la ficha, por lo que no hay cifras medidas.
- Nota de hardware para la medición: la referencia BF16 se ejecutó en una GPU NVIDIA con kernels BF16 estándar; cada cuantización se expandió de nuevo a F16 para evaluarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint ROCmFPX (esta ficha) | 39,8B totales / 2,5B activos | No disponible | PPL 18,89-19,74; KLD 0,0747-0,2071 frente a BF16 (medición del autor) | Apache 2.0 | Archivos eliminados el 20-12-2026; requiere fork ROCmFPX |
| Flint base (RecursiveSI/flint) | 39,8B totales / 2,5B activos | No disponible | Referencia BF16: PPL 19,1433 en WikiText-2 | Apache 2.0 (heredada) | Disponible en Hugging Face |
| Flint 1.1 para ROCmFPX (Harsha001) | No disponible | No disponible | No disponible | Apache 2.0 | Disponible; recomendado por el autor en lugar de esta versión |
| Cuantización `Q4_K_M` estándar de Flint | 39,8B totales / 2,5B activos | No disponible | PPL 19,92; KLD 0,2449; same top 82,94 % | Apache 2.0 | Generable con llama.cpp estándar |

No se dispone de datos de otros modelos MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- Los archivos fueron eliminados el 20 de diciembre de 2026 y no se pueden descargar; la página solo conserva la documentación. El autor remite a Flint 1.1 para ROCmFPX.
- Los archivos no se habían probado en hardware AMD en el momento de publicar la ficha; el rendimiento real en ROCm y Vulkan es desconocido.
- Requieren un build específico de HV3002/ROCmFPX (commit `b130d4995` o posterior); llama.cpp estándar, LM Studio y Ollama no los cargan.
- El archivo etiquetado como `Q6_K_ROCMFPX` no es un `Q6_K` estándar de llama.cpp: sus pesos son del tipo ROCmFPX `Q6_0_ROCMFPX`.
- Los archivos de 4 bits iniciales tenían una calidad muy inferior (KLD 0,54) y fueron reemplazados; si se conserva alguna copia antigua, debe descartarse.
- `Q2_0_ROCMFPX` no funciona en este modelo y `Q3_0_ROCMFPX` queda muy por detrás de los archivos de 4 bits (KLD 0,5523).
- La cuantización de 4 bits recomendada cuesta aproximadamente 1 GB más que un archivo todo a 4 bits, porque mantiene atención, experto compartido, capas densas y salida en 8 bits.
- No es una publicación oficial de Recursive; el crédito del modelo corresponde a sus autores.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto; deben verificarse en el modelo base antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del fork ROCmFPX deben revisarse por separado.
- Las mediciones de calidad son del autor y se basan en perplejidad y KLD sobre WikiText-2, no en benchmarks de tareas; no hay datos de HumanEval, MMLU ni GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/flint-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Versión recomendada (Flint 1.1 para ROCmFPX): https://huggingface.co/Harsha001/flint-v1.1-ROCmFPX
- Fork ROCmFPX de HV3002: https://github.com/HV3002/ROCmFPX
- Fork ROCmFPX de charlie12345: https://github.com/charlie12345/ROCmFPX
- Issue sobre precisión de escalas en ROCmFPX: https://github.com/charlie12345/ROCmFPX/issues/118
