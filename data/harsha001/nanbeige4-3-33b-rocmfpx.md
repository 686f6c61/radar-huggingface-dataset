# Harsha001/Nanbeige4.3-33B-ROCmFPX

## Resumen

Nanbeige4.3-33B-ROCmFPX es una cuantización comunitaria del modelo Nanbeige4.3-33B, un modelo denso de 33.000 millones de parámetros orientado a razonamiento, generación de código y uso agéntico, desarrollado por Nanbeige. La ficha corresponde a una conversión a formatos GGUF de bajo bit (ROCmFPX y ROCmFP4) creada por el usuario Harsha001 para GPUs AMD (Vulkan y HIP/ROCm), con especial énfasis en el APU Strix Halo.

La relevancia de esta publicación reside en la combinación de un modelo de 33B con tipos de peso de bajo bit adaptados a hardware AMD y en las mediciones de calidad publicadas (perplejidad, divergencia KL y tasa de coincidencia del siguiente token frente al BF16 de referencia). El repositorio fue archivado el 31 de diciembre de 2026 y sus archivos eliminados, por lo que la página permanece únicamente como documentación; en el momento de la retirada acumulaba 5.670 descargas totales.

A 20 de diciembre de 2026, el repositorio conservaba dos archivos: `Nanbeige4.3-33B-Q8_0_ROCMFPX.gguf` (34,2 GB, el recomendado) y `Nanbeige4.3-33B-Q4_0_ROCMFP4_STRIX_O8.gguf` (18,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso (detalles de arquitectura no disponibles; el modelo base no especifica transformer, MoE ni SSM en la información proporcionada) |
| Parametros totales | 33B (según el nombre del modelo; recuento de parámetros no verificado en la información proporcionada) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 512K tokens en el modelo original según la model card; la configuración de ejecución de ejemplo usa `-c 32768` |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, archivo retirado), Q4_0_ROCMFP4_STRIX_O8 (4 bits con capa de salida en 8 bits); se mencionan también Q4_0_ROCMFP4_FAST (retirado), Q4_0_ROCMFP4_STRIX y Q3_0_ROCMFPX |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (requiere el fork HV3002/ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Nanbeige4.3-33B en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa). La model card únicamente indica que se trata de un modelo de 33B denso orientado a razonamiento y programación agéntica, con soporte de modo de pensamiento activado por defecto mediante etiquetas think que pueden desactivarse con `enable_thinking=false` en la plantilla de chat.

El proceso de cuantización comunitaria sí está documentado: se convirtió el modelo a BF16 en formato GGUF con el script `convert_hf_to_gguf.py` del fork, se generó una matriz de importancia sobre texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens y se ejecutó `llama-quantize --imatrix` con el fork HV3002/ROCmFPX para cada tipo. La variante `_O8` añade `--output-tensor-type q8_0_rocmfpx`. La evaluación de calidad se realizó decodificando cada cuantización al formato F16 con el código CPU del fork y puntuándola frente al BF16 de referencia en una GPU NVIDIA, de modo que las métricas miden exclusivamente los pesos.

## Capacidades

- Generación de texto con razonamiento previo a la respuesta mediante etiquetas think (activado por defecto).
- Programación (coding) y razonamiento agéntico, según las etiquetas del repositorio y la model card.
- Uso de herramientas y flujos agénticos: la model card recomienda una temperatura distinta (1,0 / top-p 0,95) para casos de uso agénticos y de tool use, lo que indica soporte para este escenario.
- Multilingüe, con soporte declarado de inglés y chino.
- Conversación en formato chat mediante plantilla Jinja (`--jinja` en la instrucción de ejecución de ejemplo).
- Contexto largo: el modelo original admite hasta 512K tokens.

## Casos de uso

- Asistencia de programación en local sobre hardware AMD: el archivo Q8_0 de 34,2 GB permite ejecutar un modelo de 33B con calidad cercana al BF16 (KLD 0,0192) en un Strix Halo de 128 GB, útil para generación y revisión de código sin depender de la nube.
- Flujos agénticos con llamadas a herramientas en entornos de desarrollador: la model card indica ajustes de muestreo específicos para tool use y razonamiento multi-paso, adecuados para agentes que encadenan acciones sobre repositorios o sistemas internos.
- Razonamiento con cadenas largas de pensamiento: el modo think permite exponer un bloque de razonamiento antes de la respuesta final, lo que facilita su uso en tareas de análisis, resolución de problemas técnicos y verificación de resultados.
- Procesamiento de documentos extensos en inglés o chino: con un contexto original de hasta 512K tokens, el modelo puede resumir o consultar documentación técnica o contratos largos, aunque en la configuración de ejemplo se limita a 32.768 tokens.
- Evaluación y benchmarking de cuantizaciones en GPUs AMD: este repositorio es un caso de estudio con métricas publicadas (PPL, KLD, same top) para comparar formatos ROCmFPX frente a cuantizaciones estándar de llama.cpp (Q4_K_M).
- Integración en pipelines de CI/CD y servidores de inferencia locales: la ejecución se realiza con `llama-server`, que expone una API compatible con servidores de chat, permitiendo desplegar el modelo en infraestructura propia con AMD o Vulkan.

## Benchmarks y rendimiento

Resultados de calidad de cuantización medidos en WikiText-2 (prueba, 40 fragmentos de 512 tokens) frente al BF16 de referencia (perplejidad 21,52):

| Archivo | Tamano | PPL | KLD | Same top | Estado |
|---|---:|---:|---:|---:|---|
| `Nanbeige4.3-33B-Q8_0_ROCMFPX.gguf` | 34,2 GB | 21,711 | 0,0192 | 94,91 % | Recomendado (8 bits) |
| `Nanbeige4.3-33B-Q6_K_ROCMFPX.gguf` | 27,3 GB | 21,848 | 0,0220 | 93,83 % | Retirado |
| `Nanbeige4.3-33B-Q4_0_ROCMFP4_STRIX_O8.gguf` | 18,6 GB | 21,397 | 0,1114 | 86,56 % | 4 bits, receta Strix Halo con salida a 8 bits |
| `Nanbeige4.3-33B-Q4_0_ROCMFP4_FAST.gguf` | 17,6 GB | 22,247 | 0,1822 | 79,61 % | Retirado (4 bits orientado a velocidad) |
| `Q4_K_M` estándar de llama.cpp (referencia) | ~20 GB | no disponible | 0,0716 | 89,97 % | Referencia externa |

Mediciones adicionales no publicadas en tablas que sí aparecen en la model card: `Q4_0_ROCMFP4_STRIX` sin salida a 8 bits (KLD 0,1744), variante FAST con salida a 8 bits (KLD 0,1169), STRIX con atención y salida a 8 bits (~22 GB, KLD 0,0824) y `Q3_0_ROCMFPX` (KLD 0,2193). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia, según el tamaño de archivo: 34,2 GB para el Q8_0 y 18,6 GB para el Q4_0_ROCMFP4_STRIX_O8, a los que hay que sumar la memoria del contexto KV.
- GPU recomendadas: APUs Strix Halo con 128 GB de memoria unificada (caso principal al que apunta el repositorio); RX 7900 (gfx1100) aparece como objetivo de compilación HIP alternativo en la instrucción de compilación del fork. No se proporcionan recomendaciones para A100, H100 ni RTX 4090.
- Cabe en memoria unificada de consumo: el Q4_0_ROCMFP4_STRIX_O8 de 18,6 GB es apto para Strix Halo; no se indica compatibilidad ni rendimiento en GPUs de consumo convencionales.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp con backend Vulkan (`-DGGML_VULKAN=ON`) o HIP/ROCm (`-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` para Strix Halo o `gfx1100` para RX 7900), usando `llama-server`. El autor advierte de que llama.cpp estándar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles para este modelo; los archivos, además, no habían sido probados en hardware AMD en el momento de publicar la model card.
- Comandos de ejecución de ejemplo: `build/bin/llama-server -m Nanbeige4.3-33B-Q8_0_ROCMFPX.gguf -ngl 999 -fa on --jinja -c 32768 --temp 0.6 --top-p 0.95`.

## Comparativa con modelos similares

| Aspecto | Nanbeige4.3-33B-ROCmFPX (Q8_0) | Cuantización estándar llama.cpp Q4_K_M del mismo modelo | DeepSeek-V4.1-Flash-1214 Strix Halo GGUF (mencionado por el autor) |
|---|---|---|---|
| Parametros totales | 33B (nombre, sin verificar) | 33B (nombre, sin verificar) | No disponible |
| Longitud de contexto | Hasta 512K en el original | Hasta 512K en el original | No disponible |
| Calidad de cuantizacion (KLD) | 0,0192 | 0,0716 | No disponible |
| Same top | 94,91 % | 89,97 % | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | No disponible |
| Formato de pesos | GGUF ROCmFPX (solo fork HV3002) | GGUF estándar | GGUF (128 GB Strix Halo) |
| Rendimiento declarado | No disponible (sin probar en AMD) | No disponible | ~21 tokens/s en Strix Halo de 128 GB según la comunidad |

No se dispone de comparaciones directas frente a otros modelos de 33B en la información proporcionada; la única referencia cuantitativa es la del Q4_K_M estándar del mismo modelo y las mediciones adicionales de variantes del propio repositorio.

## Limitaciones y advertencias

- Repositorio archivado: los archivos se eliminaron el 31 de diciembre de 2026 y ya no pueden descargarse; la página solo sirve como documentación.
- Compatibilidad restringida: requiere el fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras compilaciones de ROCmFPX pueden no cargar los archivos.
- Los archivos no habían sido probados en hardware AMD en el momento de la model card; las métricas de calidad se obtuvieron decodificando desde CPU y evaluando en GPU NVIDIA, por lo que el rendimiento real en AMD puede variar ligeramente.
- El modelo pierde más calidad a 4 bits que la media: ambas cuantizaciones ROCmFPX 4-bit presentan KLD (0,1114 y 0,1822) mucho mayor que el Q4_K_M estándar (0,0716). El autor recomienda usar `Q4_K_M` si se necesita un archivo por debajo de 20 GB y no se requieren los tipos ROCmFPX.
- La perplejidad sobre texto de Wikipedia es alta por tratarse de un modelo ajustado para chat y varía menos que su margen de error (±0,8); la métrica fiable indicada es la KLD.
- Soporte de idiomas limitado a inglés y chino según los metadatos.
- Riesgo de alucinación: no se documento esta probabilidad; aplica la cautela general en modelos de razonamiento y código.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial; no obstante, la cuantización no es una publicación oficial de Nanbeige y el crédito del modelo corresponde a sus autores.
- La model card advierte de que el recuento de parámetros no está verificado y de que no se deben inferir tamaños de pesos o VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Nanbeige4.3-33B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Fork ROCmFPX usado para generar los archivos: https://github.com/HV3002/ROCmFPX
- Proyecto ROCmFPX original citado en la model card: https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (recomendación del autor): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
