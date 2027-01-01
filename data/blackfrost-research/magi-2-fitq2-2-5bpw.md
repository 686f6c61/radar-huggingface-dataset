# Blackfrost-Research/MAGI-2-FITQ2-2.5bpw

## Resumen

MAGI-2-FITQ2-2.5bpw es una cuantización pura en formato FITQ 2.0 de `sand-ai/MAGI-2`, un modelo DiT (Diffusion Transformer) multimodal de audio y vídeo con arquitectura MoE (Mixture of Experts) de 482 mil millones de parámetros totales y 27 mil millones de parámetros activos. Desarrollado por Blackfrost-Research como derivado comunitario no oficial, comprime los pesos originales en BF16 (898,81 GiB / 965,09 GB) aproximadamente 6,11 veces hasta 147,12 GiB (157,97 GB), lo que permite ejecutar un modelo de esta escala en hardware de consumo profesional como dos nodos NVIDIA DGX Spark de 128 GB cada uno.

El modelo resuelve el problema de la huella de memoria prohibitiva de los modelos de generación de vídeo de gran escala: con una cuantización efectiva de 2,56 bits por peso (bpw), mantiene las normales, routers, mHC y adaptadores en F32 exacto mientras cuantiza los pesos MoE enrutados con `fq2p5` y los densos/atención/shared con `fq4`. La calibración se realizó con Hessianas de entrada en FP64 recogidas durante trayectorias completas de denoising de 16 pasos, con un WMSE medio del 4,86 % en `W_gate_up` y del 5,83 % en `W_down`.

Su relevancia actual radica en que demuestra que un modelo de 482B parámetros de generación de vídeo puede caber en dos nodos DGX Spark con aproximadamente 30 GiB de margen por nodo (89,51 GiB de pico reservado por rango), verificado en vivo con una generación de 540p a 12,5 fps durante 5 segundos y 32.583 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) multimodal MoE con 40 capas (L0-1 y L38-39 densas multimodales; L2-37 MoE de 16 cabezas × 256 expertos top-8); 4 streams mHC |
| Parámetros totales | 482 mil millones (39.491.672.448 según metadatos del Hub de pesos completos; la model card indica 482B en el DiT) |
| Parámetros activos | 27 mil millones |
| Longitud de contexto | no disponible (en la medición de referencia se procesaron 32.583 tokens) |
| Tipos de cuantización | FITQ 2.0 Container v2: `fq2p5` para MoE enrutados, `fq4` para densos/atención/shared, F32 exacto para normales, routers, mHC y adaptadores; 2,56 bpw efectivos |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | magi-community-1.0 (MAGI Model Community License Agreement v1.0) |
| Formato de pesos | safetensors (39 shards), librería pytorch |

## Arquitectura y entrenamiento

El modelo base `sand-ai/MAGI-2` es un DiT (Diffusion Transformer) conjunto de audio y vídeo con arquitectura MoE de 40 capas. Las capas L0-1 y L38-39 son densas y multimodales, mientras que las capas L2-37 implementan un MoE Multi-Head con 16 cabezas, 256 expertos por capa y selección top-8. El modelo emplea 4 streams mHC (multimodal Hyper-Connections). Esta cuantización no modifica los pesos originales: se aplica cuantización pura sin fine-tuning, sin adaptadores LoRA y sin cambios de comportamiento o alineación.

La cuantización FITQ 2.0 (V = 4, L = 32, trellis quantization sin LUT) se calibró con Hessianas de entrada exactas en FP64 (X^T X) recogidas a lo largo de trayectorias completas de denoising de 16 pasos del stock MAGI-2. El resultado son 3.744 tensores con geometría de mosaico 16×16 exacta sin relleno, verificados con la herramienta oficial `reader2` de FITQ (0 filas cero, `finite: True`). No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con audio conjunto.
- Generación de audio sincronizado con el vídeo (capacidad audio-video declarada en las etiquetas).
- Soporte multilingüe limitado a inglés y chino.
- Generación de contenido de alta resolución temporal y espacial (verificado a 540p, 12,5 fps, 5,0 segundos).
- No disponible información sobre tool calling, function calling, agentes o modo de razonamiento.
- Decodificación mediante un decodificador GPU en PyTorch puro incluido en el kit de despliegue del repositorio.

## Casos de uso

- Generación de vídeo publicitario de formato corto a partir de una imagen de referencia: el modelo puede crear clip de 5 segundos a 540p y 12,5 fps en dos DGX Spark, adecuado para prototipado rápido de creatividades.
- Producción de vídeo con audio sincronizado para redes sociales: la arquitectura conjunta de audio y vídeo permite generar pista de audio alineada con la escena sin un pipeline separado.
- Investigación en modelos de difusión de gran escala: el formato FITQ 2.0 de 2,56 bpw permite estudiar el comportamiento de modelos de 482B parámetros en hardware de 128 GB por nodo, algo inviable con los pesos BF16 originales de 898,81 GiB.
- Generación de contenido en local para flujos de trabajo con requisitos de privacidad: al ejecutarse en dos nodos DGX Spark locales (hardware de escritorio profesional), se evita enviar imágenes a servicios en la nube.
- Prototipado de doblaje o locución automática en inglés o chino: la generación conjunta de audio permite sustituir o generar voces en los dos idiomas soportados.
- Benchmarking de cuantizaciones: el repositorio compara de forma cuantitativa con el build de 3,0 bpw (PSNR de 24,51 dB, coseno de latente de vídeo de 0,9542), sirviendo como referencia para evaluar el impacto de la cuantización en la calidad generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de fidelidad de la cuantización frente a los pesos BF16 originales:

| Métrica | Valor |
|---|---|
| Compresión de huella | 6,11× (898,81 → 147,12 GiB) |
| Bits por peso efectivos | 2,56 bpw |
| Coseno de latente de audio vs BF16 | 0,9635 |
| Coseno de latente de vídeo vs BF16 (build 3,0 bpw) | 0,9542 |
| PSNR vs BF16 (build 3,0 bpw) | 24,51 dB |
| WMSE medio MoE W_gate_up | 4,86 % |
| WMSE medio MoE W_down | 5,83 % |
| Pico asignado medido (world_size=2) | 87,89 GiB por rango |
| Pico reservado medido (world_size=2) | 89,51 GiB por rango |
| Tiempo de carga medido | 20,02 s |
| Pesos residentes | 78,92 GiB |
| Memoria en generación de prueba | 32.583 tokens, 540p, 12,5 fps, 5,0 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 147,12 GiB de pesos en disco; en ejecución medida, 78,92 GiB residentes y hasta 89,51 GiB de pico reservado por rango con `world_size = 2`.
- GPU recomendadas: 2× NVIDIA DGX Spark de 128 GB cada uno; alternativamente 2× GPU de datacenter con 141 GB o más (por ejemplo, H200 o H100 de 80 GB si el reparto en más nodos lo permite, aunque no está verificado en la información).
- Cabe en GPU de consumo: no, el modelo no cabe en una RTX 4090 (24 GB) ni en una configuración de consumo típica; requiere al menos dos nodos de 128 GB o GPUs de datacenter de gran memoria.
- Opciones de despliegue: el repositorio incluye un kit de despliegue con lanzador de dos fases para 2× y 4× Spark y un decodificador en PyTorch puro; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusión).
- Latencia y throughput: no disponibles de forma explícita en la información; se documenta un tiempo de carga de 20,02 s y una generación de 540p a 12,5 fps para 5,0 segundos de vídeo en 2× DGX Spark, pero no el tiempo total de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MAGI-2-FITQ2-2.5bpw | 482B totales / 27B activos | no disponible | magi-community-1.0 | Repo Hugging Face, 0 descargas, 0 likes | 2,56 bpw, 147,12 GiB, calibrado con Hessianas FP64 |
| MAGI-2-FITQ2-3.0bpw | 482B totales / 27B activos | no disponible | magi-community-1.0 | Repo Hugging Face (Blackfrost-Research) | 3,0 bpw, 175,18 GiB, PSNR 24,51 dB y coseno vídeo 0,9542 vs BF16 |
| sand-ai/MAGI-2 (base) | 482B totales / 27B activos | no disponible | magi-community-1.0 | Repo Hugging Face oficial | BF16, 898,81 GiB (965,09 GB), 6,11× mayor que la versión 2,5 bpw |
| Otros modelos de vídeo de escala similar | no disponible | no disponible | no disponible | no disponible | No hay información de comparativas con modelos de la misma categoría en la información proporcionada |

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License Agreement v1.0 incluye términos de redistribución comunitaria no comercial; el uso comercial requiere autorización explícita según su Sección III. La Sección V.2 restringe el entrenamiento y destilación a partir del modelo, y el Anexo 1 establece una política de uso aceptable.
- Derivado no oficial: este repositorio no es una versión certificada ni una colaboración oficial de Sand AI; cualquier problema de calidad debe atribuirse a la cuantización comunitaria, no al modelo base.
- Calidad de generación degradada: la cuantización a 2,56 bpw introduce pérdidas medibles (WMSE del 4,86 % en `W_gate_up` y 5,83 % en `W_down`, coseno de audio de 0,9635 frente a BF16); para mayor fidelidad visual se recomienda el build de 3,0 bpw.
- Idiomas limitados a inglés y chino; no se garantiza el rendimiento en otros idiomas.
- Riesgo de alucinación y sesgos: no se documenta en la información proporcionada; al tratarse de un modelo generativo de vídeo y audio, los sesgos del modelo base podrían persistir sin cambios, ya que esta cuantización no altera el comportamiento ni la alineación.
- Requisitos de memoria elevados: no es viable en GPU de consumo; requiere al menos dos nodos de 128 GB o GPUs de datacenter de gran memoria.
- Sin métricas de benchmark estandarizadas ni información sobre datos de entrenamiento del modelo base; la evaluación se limita a métricas de fidelidad de la cuantización y a una prueba de ejecución en vivo.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/MAGI-2-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Build companion 3,0 bpw: https://huggingface.co/Blackfrost-Research/MAGI-2-FITQ2-3.0bpw
- Herramienta FITQ reader2: https://huggingface.co/Morrowmake/fitq (referenciada como `Morrowmake/fitq reader2/fitq_read.py`)
- Licencia: archivo `LICENSE` y `NOTICE` dentro del repositorio
- Kit de despliegue: carpeta `deployment-kit/` dentro del repositorio
