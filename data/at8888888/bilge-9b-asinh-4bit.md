# at8888888/Bilge-9B-Asinh-4bit

## Resumen

Bilge-9B-Asinh-4bit es una cuantizacion de pesos de solo lectura (weight-only) en 4 bits del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion tecnologico dependiente del gobierno turco). La cuantizacion la firma el usuario at8888888 y emplea un esquema no convencional: un codebook Asinh de 16 niveles ajustado por matriz, con escalas FP16 compartidas por grupos de 64 pesos y dos indices de 4 bits empaquetados por byte. El resultado es un unico fichero Safetensors de 4,80 GB que contiene los 9.030 millones de parametros del modelo original.

El interes tecnico de esta ficha no reside en el modelo base, sino en el metodo de compresion y en la infraestructura de inferencia que lo acompania. El autor incluye kernels CUDA fusionados para arquitectura sm_75 (Turing) que desempaquetan los tiles activos en registros y memoria compartida, lo que permite ejecutar un modelo de 9B en una GPU consumer de 8 GB como la RTX 2080. Es, por tanto, una pieza pensada para entornos con hardware limitado y para investigacion sobre cuantizacion no uniforme.

La relevancia es acotada: el modelo esta especializado en turco, es un modelo base (no instruct), no soporta tool calling ni modos de razonamiento explicitos, y la licencia es una licencia comunitaria propia de TÜBİTAK con restricciones que hay que revisar antes de cualquier uso comercial. Su valor esta en la demostracion de que un esquema Asinh-4 puede acercarse al rendimiento de un 4-bit uniforme con una perdida de calidad moderada respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tag `qwen3`; detalles no disponibles) |
| Parametros totales | 9.030 millones (9,03B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Asinh-4 (4 bits, weight-only, codebook de 16 niveles, escala FP16 por grupo de 64 pesos); pesos 1D en precision original |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | Safetensors empaquetado (custom-format), un unico fichero de 4,80 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Bilge-9B-base mas alla de la etiqueta `qwen3` y de su naturaleza de transformer decoder-only para generacion de texto. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo es un modelo base, es decir, entrenado para completar texto y no para seguir instrucciones conversacionales.

La innovacion tecnica documentada corresponde a la cuantizacion. Cada matriz de pesos recibe un codebook Asinh de 16 niveles ajustado individualmente; los pesos se agrupan de 64 en 64 y cada grupo comparte una escala en FP16. Dos indices de 4 bits se almacenan en un mismo byte. Los kernels CUDA fusionados incluidos en el repositorio desempaquetan los tiles activos en registros y memoria compartida, y la capa de embedding transfiere solo las filas empaquetadas seleccionadas desde el host. El autor verifica que los pesos de origen coinciden byte a byte con el SHA-256 publicado por el editor del modelo base (revision `80a1afcddd45b33cebad7924d3233316d33dde88`).

## Capacidades

- Generacion de texto por completado (modelo base): acepta prompts en texto plano y continua la secuencia.
- Razonamiento y matematicas basicas: evaluado en GSM8K-TR y en un panel local de expresiones enteras, con resultados limitados (ver benchmarks).
- Comprension lectora y sentido comun en turco: evaluado en ARC-Challenge-TR, HellaSwag-TR y PIQA-TR.
- Capacidades multilingues: limitadas al turco segun la model card; no se declaran otros idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Inferencia en GPU consumer de 8 GB mediante kernels CUDA propios (sm_75).

## Casos de uso

- Investigacion sobre cuantizacion no uniforme: el repositorio permite comparar un esquema Asinh-4 contra un 4-bit uniforme con los mismos prompts y hardware, gracias a los scripts de evaluacion y a los kernels incluidos.
- Despliegue en hardware legacy: universidades o laboratorios con RTX 2080 u otras GPU Turing de 8 GB pueden ejecutar un modelo de 9B en local sin offload a CPU, algo inviable en BF16 (que en las pruebas requirio dividir pesos entre CPU y GPU).
- Prototipado de completado de texto en turco: para tareas de autocompletado, generacion de borradores o continuacion de documentos en turco donde no se requiere seguir instrucciones.
- Evaluacion de licencias comunitarias: util para estudiar en la practica las implicaciones de la licencia bilge-community-1.0 antes de adoptar el modelo base en un producto.
- Benchmarking de kernels CUDA personalizados: los ficheros `packed_sm75.cu` y `generate_packed.py` sirven como referencia para implementar desempaquetado fusionado en otras arquitecturas.
- Docencia sobre formatos de pesos: el formato empaquetado con codebook y escalas por grupo es un caso didactico concreto de cuantizacion weight-only con indices de 4 bits.
- Inferencia de bajo throughput en entornos aislados: con ~26 tokens/s de decodificacion en RTX 2080, es viable para generacion por lotes pequenos o tareas offline, no para servicios de alta concurrencia.

## Benchmarks y rendimiento

Resultados de precision en las particiones completas de evaluacion de TÜBİTAK, con los mismos prompts para BF16 y Asinh-4 (mediciones locales del autor):

| Benchmark | Items | BF16 | Asinh-4 |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 72,61% | 69,80% |
| GSM8K-TR | 1.319 | 12,28% | 9,70% |
| HellaSwag-TR | 1.554 | 68,08% | 61,33% |
| PIQA-TR | 1.838 | 71,87% | 61,43% |
| Media de las cuatro tareas | 5.883 | 56,21% | 50,56% |

En un panel local independiente de 720 expresiones enteras con seis demostraciones en turco y decodificacion greedy, Asinh-4 respondio correctamente 450/720 (62,5%) frente a 457/720 (63,5%) del checkpoint original.

Rendimiento en RTX 2080 (batch 1, 128 tokens de prompt en turco, ocho pasos de decodificacion en cache, medianas tras calentamiento sobre tres ensayos):

| Pesos y ejecutor | Tokens de prompt/s | Tokens de decodificacion/s |
|---|---:|---:|
| BF16, llama.cpp con 15 capas en GPU y offload a CPU | 7,43 | 2,77 |
| Uniform-4, control mas rapido medido | 692,46 | 27,92 |
| Asinh-4, CUDA fusionado | 679,58 | 26,33 |

Asinh-4 uso 4,25 GiB de asignaciones pico de PyTorch en GPU durante la prueba de tiempos. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,25 GiB de asignaciones pico de PyTorch en GPU durante la decodificacion, segun la prueba del autor; el fichero de pesos ocupa 4,80 GB en disco.
- GPU recomendadas: RTX 2080 (8 GB, sm_75) es el objetivo probado; cualquier GPU Turing o superior con al menos 8 GB deberia poder ejecutar los kernels, aunque solo se valido sm_75.
- Cabe en GPU consumer: si, en RTX 2080 y previsiblemente en RTX 2060/2070/2080 Super y generaciones posteriores con 8 GB o mas.
- Opciones de despliegue: el repositorio incluye un cargador propio (`generate_packed.py`) y kernels CUDA (`packed_sm75.cu`) que leen el formato empaquetado directamente. Se requiere PyTorch con CUDA, Transformers, Accelerate, Safetensors, NumPy y Triton. El autor cita PyTorch 2.9.1, Transformers 5.15.1 y CUDA 13.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato; llama.cpp aparece unicamente como referencia BF16 en las pruebas.
- Latencia y throughput: 26,33 tokens/s de decodificacion y 679,58 tokens/s de prompt en RTX 2080 con batch 1 y contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Bilge-9B-Asinh-4bit | 9,03B | No disponible | Media 50,56% en cuatro tareas TR | bilge-community-1.0 | Hugging Face (repo del cuantizador) |
| Bilge-9B-base (BF16) | 9,03B | No disponible | Media 56,21% en las mismas cuatro tareas TR | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Uniform-4 (control del autor) | 9,03B | No disponible | No disponible | No disponible | Solo referencia en la model card |
| Otros 9B multilingues (p. ej. Qwen3-8B) | ~8B | No disponible | No disponible en esta informacion | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye resultados de terceros medidos con los mismos prompts y particiones. Cualquier comparacion cruzada con otros modelos exigiria reevaluar en las mismas condiciones.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones conversacionales ni formatos de chat de forma fiable.
- Solo turco: la model card declara unicamente el idioma `tr`; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Perdida de calidad medible frente a BF16: la media de cuatro tareas cae 5,65 puntos porcentuales, con degradaciones notables en PIQA-TR (-10,44) y HellaSwag-TR (-6,75). GSM8K-TR ya es bajo en BF16 (12,28%) y baja a 9,70%.
- Riesgo de alucinacion: inherente a un modelo base sin alineacion documentada; no se han publicado evaluaciones de veracidad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser un modelo entrenado por un organismo publico turco, la composicion del corpus puede sobrerrepresentar fuentes en turco.
- Licencia restrictiva: bilge-community-1.0 es una licencia comunitaria propia con condiciones adicionales; hay que revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribucion. El tag `license:other` en Hugging Face refleja que no es una licencia estandar.
- Dependencia de kernels propios: el formato empaquetado no es compatible con los runners habituales; requiere compilar `packed_sm75.cu` con `nvcc` para sm_75 y usar el cargador incluido. No hay garantia de funcionamiento en otras arquitecturas sin recompilar.
- Contexto desconocido: no se documenta la longitud maxima de contexto, lo que impide planificar casos de uso con ventanas largas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (11 de diciembre de 2026); no hay evidencia de uso en produccion por terceros.
- Verificacion de integridad: el autor incluye `SHA256SUMS`; conviene comprobarlo antes de cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/at8888888/Bilge-9B-Asinh-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license/
- Fichero de licencia del repo: LICENSE (incluido en el repositorio)
- Aviso de atribucion: NOTICE (incluido en el repositorio)
- Datos de evaluacion: evaluation.json (incluido en el repositorio)
- Script de generacion: generate_packed.py (incluido en el repositorio)
- Kernel CUDA: packed_sm75.cu (incluido en el repositorio)
- Sumas de verificacion: SHA256SUMS (incluido en el repositorio)
