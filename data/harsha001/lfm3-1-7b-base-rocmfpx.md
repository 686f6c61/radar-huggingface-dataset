# Harsha001/LFM3-1.7B-Base-ROCmFPX

## Resumen

LFM3-1.7B-Base-ROCmFPX es una cuantización GGUF del modelo base LFM3-1.7B-Base de Liquid AI, publicada por el usuario Harsha001 para el fork de llama.cpp ROCmFPX (tipos de peso de baja precisión orientados a GPU AMD, Vulkan y HIP/ROCm). El modelo original es un modelo base preentrenado de 1,7 mil millones de parámetros, sin ajuste para chat, pensado para fine-tuning y finalización de texto. La cuantización emplea tipos propietarios del fork (8, 6 y 4 bits) con escalas por tensor e imatrix.

Es relevante porque muestra el estado de las cuantizaciones de baja precisión para hardware AMD, en particular Strix Halo: el archivo de 6 bits (1,43 GB) obtiene una divergencia KL de 0,0031 frente a BF16, mejor que el Q6_K stock (0,0039) al mismo tamaño. No obstante, los archivos fueron retirados el 31 de diciembre de 2026 y ya no se pueden descargar; la página queda como documentación. Además, los pesos solo se comprobaron en CPU y no se probaron en hardware AMD.

El autor indica que no es un lanzamiento oficial de Liquid AI y que no es una release oficial del fabricante. El repo ocupa 7,2 GB y acumuló 2.868 descargas (4.054 según la model card en el momento de la retirada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base de Liquid AI, familia LFM3) |
| Parametros totales | 1,7B (según el nombre del modelo base; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX), ROCmFPX 6-bit (Q6_0_ROCMFPX), ROCmFP4-FAST 4-bit para Strix Halo; comparativas stock Q8_0, Q6_K y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other", base del modelo) |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la información disponible; LFM3-1.7B-Base es el modelo preentrenado de Liquid AI, sin ajuste conversacional, y el autor recomienda usarlo para fine-tuning o continuación de texto. Tampoco se indican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El proceso de cuantización sí está documentado: conversión a GGUF BF16 con el script del fork ROCmFPX, cálculo de una importance matrix sobre el texto de calibración general `calibration_datav3` en bloques de 512 tokens y cuantización con `llama-quantize --imatrix`. El archivo de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`. Las mediciones de divergencia KL se realizaron sobre 40 bloques de 512 tokens de WikiText-2 (split de test) frente al GGUF BF16, en CPU. El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp.

## Capacidades

- Generación de texto y continuación de texto (modelo base, sin ajuste para chat).
- Fine-tuning y adaptación a tareas específicas mediante el formato GGUF.
- Ejecución en hardware AMD mediante los kernels del fork ROCmFPX (Vulkan y HIP/ROCm), incluidos tipos FP4 rápidos para Strix Halo.
- Cuantización con escalas por tensor que el runtime aplica automáticamente.
- No dispone de capacidades de chat, tool calling, agentes ni visión descritas para esta variante; el autor remite a LFM3-1.7B para uso conversacional y señala que LFM3-Omni y LFM3-Audio requerirán trabajo adicional en llama.cpp.

## Casos de uso

- Fine-tuning de dominio específico: al ser un modelo base de 1,7B en GGUF, puede servir de punto de partida para ajustar tareas de clasificación o generación sobre datos propios con recursos limitados.
- Finalización de texto en entornos de borde: con pesos de 1,06 a 1,80 GB, es viable en dispositivos con poca memoria, siempre que se use el fork ROCmFPX cuando se requieran sus tipos de cuantización.
- Experimentación con cuantizaciones de baja precisión: los archivos permiten evaluar el compromiso calidad/tamaño de ROCmFPX frente a Q4_K_M, Q6_K y Q8_0 stock usando la divergencia KL documentada.
- Investigación sobre hardware Strix Halo: el archivo FP4 con atención y capa de salida en 8 bits está orientado a los kernels FP4 del fork para evaluar rendimiento en GPU integradas AMD.
- Evaluación en CPU de pesos GGUF personalizados: la model card indica que los archivos pasaron una prueba corta de respuesta greedy y fueron verificados en CPU.
- Reproducción de pipelines de cuantización: el procedimiento con imatrix, `LLAMA_ROCMFPX_TENSOR_SCALE=1` y `--token-embedding-type q6_K` sirve como receta de referencia para cuantizar otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de fidelidad de cuantización frente a BF16:

| Archivo | Tamano | Peso | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---|---|---|---|
| Q8_0_ROCMFPX | 1,80 GB | ROCmFPX 8-bit con escalas por tensor | 0,0007* | 98,7%* |
| Q6_K_ROCMFPX (recomendado) | 1,43 GB | ROCmFPX 6-bit, tipo Q6_0_ROCMFPX | 0,0031 | 96,9% |
| Q4_0_ROCMFP4_STRIX_O8 | 1,06 GB | ROCmFP4-FAST 4-bit para Strix Halo, atención y salida en 8-bit | 0,040* | 89,7%* |
| Q8_0 stock (comparación) | 1,85 GB | Q8_0 de llama.cpp stock | 0,0006 | 98,7% |
| Q4_K_M stock (comparación) | 1,10 GB | Q4_K_M de llama.cpp stock | 0,0267 | 92,0% |
| Q6_K stock (comparación) | 1,43 GB | Q6_K de llama.cpp stock | 0,0039 | 96,6% |

Las mediciones se hicieron sobre 40 bloques de 512 tokens de WikiText-2 (test) contra el GGUF BF16 en CPU. Los valores marcados con asterisco provienen de una ejecución de octubre con recetas casi idénticas, ya que los archivos de 8 y 4 bits se añadieron el 20 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia, los tamaños de archivo son 1,80 GB (8-bit), 1,43 GB (6-bit) y 1,06 GB (4-bit), a los que hay que sumar el contexto en memoria.
- GPU compatibles según el autor: AMD mediante Vulkan o HIP/ROCm (objetivo `gfx1151` para Strix Halo y `gfx1100` para RX 7900 en los ejemplos de compilación). No se mencionan GPU NVIDIA.
- GPU de consumo: no hay datos; el modelo de 1,7B cuantizado en 4 u 6 bits cabe previsiblemente en GPU integradas y de consumo, pero no se ha verificado.
- Despliegue: requiere el fork HV3002/ROCmFPX; llama.cpp stock, LM Studio, Ollama y otras builds pueden no cargar los archivos. No se ha probado en hardware AMD, solo en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|
| Harsha001/LFM3-1.7B-Base-ROCmFPX | 1,7B | GGUF con tipos ROCmFPX | LFM Open License v1.0 | Retirado (31/12/2026) | Variante de cuantización para AMD; requiere fork ROCmFPX |
| LiquidAI/LFM3-1.7B-Base | 1,7B | pesos originales | LFM Open License v1.0 | Disponible | Modelo base oficial del que deriva esta ficha |
| LiquidAI/LFM3-1.7B | no disponible | formatos originales | LFM Open License v1.0 | Disponible | Variante con ajuste conversacional |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los archivos fueron retirados el 31 de diciembre de 2026 y no se pueden descargar.
- Los pesos solo se comprobaron en CPU y no se probaron en hardware AMD.
- Los archivos ROCmFPX (8, 6 y 4 bits) requieren el fork HV3002/ROCmFPX; llama.cpp stock, LM Studio, Ollama y otras builds pueden no cargarlos.
- El archivo de 4 bits para Strix Halo se aleja más de BF16 (KL 0,040) que el Q4_K_M stock (0,0267) en este modelo.
- Al ser un modelo base, no está ajustado para chat ni para seguir instrucciones.
- No es un lanzamiento oficial de Liquid AI.
- Licencia LFM Open License v1.0: el uso comercial está permitido para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima no queda cubierto.
- No se declaran idiomas soportados, sesgos ni riesgos de alucinación específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/LFM3-1.7B-Base-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: #31252
- Otro modelo enlazado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
