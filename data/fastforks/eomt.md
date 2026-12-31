# fastforks/eomt

## Resumen

EoMT (Encoder-only Mask Transformer, Kerssies et al. 2025) es un modelo de segmentación semántica de imagen presentado por el autor "fastforks" en un repositorio de Hugging Face que actúa únicamente como model card: no aloja pesos, sino que descarga los checkpoints originales del grupo tue-mps y los verifica mediante SHA-256. La arquitectura es un codificador ViT-L/16 plano en el que los últimos bloques incorporan además las consultas de máscara (mask queries), eliminando el decodificador separado habitual en los mask transformers.

El modelo parte de preentrenamiento DINOv2 o DINOv3 y se ajusta en ADE20K (SceneParsing, 150 clases) para segmentación semántica densa. Se distribuye en dos variantes (`eomt-l-dinov2-ade20k@1` y `eomt-l-dinov3-ade20k@1`) con pesos en safetensors y licencias MIT y MIT AND LicenseRef-DINOv3-License respectivamente, ambas con uso comercial permitido según la model card.

Su relevancia actual reside en el rendimiento y la eficiencia: en GPU consumer RTX 5060 Ti 16 GB procesa imágenes 1024x2048 en 28-54 ms según backend, con picos de memoria de 960-1357 MiB, y admite entradas de hasta 3000x4000 píxeles con 14,5 GiB de memoria asignada. El repositorio de fastforks añade backends portables y de kernels CUDA propios que aceleran la inferencia entre 1,8x y 2,6x frente al código original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 encoder-only con mask queries en los bloques finales (encoder-only mask transformer) |
| Parametros totales | no disponible (el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier H x W >= 1, redimensionada o con padding dentro del modelo |
| Tipos de cuantizacion | no disponible; inferencia documentada en fp16 y fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | mixed-see-variant-table: variante DINOv2 MIT; variante DINOv3 MIT AND LicenseRef-DINOv3-License; codigo Apache-2.0 |
| Formato de pesos | safetensors (weights originales alojados en repos de tue-mps, verificados por SHA-256) |

## Arquitectura y entrenamiento

EoMT propone un transformer de visión puro (ViT-L/16) en el que los últimos bloques del encoder portan además las mask queries, de modo que el modelo produce logits de máscara por píxel sin un decoder independiente. El preentrenamiento procede de DINOv2 (variante `eomt-l-dinov2-ade20k`) o DINOv3 (variante `eomt-l-dinov3-ade20k`), y ambas variantes se ajustan posteriormente en ADE20K SceneParsing con 150 clases para segmentación semántica.

Los datos de entrenamiento citados son LVD-142M (conjunto curado de imágenes web de DINOv2, no publicado) para el preentrenamiento y ADE20K para el ajuste supervisado. La model card no documenta el uso de RLHF, DPO ni técnicas de alineación, ni el número exacto de tokens o imágenes vistas. La innovación técnica destacable es la fusión de las mask queries dentro de los bloques finales del encoder, que simplifica la arquitectura y reduce el coste computacional frente a los mask transformers con decoder separado.

## Capacidades

- Segmentación semántica de imagen: produce etiquetas de clase por píxel (150 clases de ADE20K) y, con `logits=True`, devuelve los logits brutos.
- Entrada de imagen RGB única, con tamaño flexible: cualquier H x W >= 1 se redimensiona o rellena internamente.
- Resolución de trabajo muy alta: probado hasta 3000x4000 en fp16 con 14,5 GiB de memoria asignada.
- Tres modos de ejecución: `portable`, `kernels` (kernels CUDA propios) y el código original; además, compatibilidad con `torch.compile` y TensorRT (fp16, vía ONNX).
- Salida compatible con el pipeline `image-segmentation` de Hugging Face.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingües; es un modelo exclusivamente de visión.

## Casos de uso

- Segmentación semántica de escenas urbanas a alta resolución: con entradas de 1080x1920 en 27-50 ms y 12 MP en 33-107 ms según backend, el modelo es adecuado para pipelines de análisis de tráfico o cartografía aérea donde se necesita segmentación densa por píxel en tiempo casi real.
- Automatización de edición fotográfica por regiones: la salida de etiquetas por píxel con 150 clases de ADE20K permite aplicar ajustes (color, desenfoque, recorte) selectivamente a cielo, vegetación, personas o edificios sin segmentación manual.
- Robótica y conducción asistida embebida: con picos de memoria de 894-1052 MiB en modo `kernels` para resoluciones de hasta 12 MP, cabe en GPUs de 8-16 GB y encaja en bucles de percepción que requieren latencias inferiores a 50 ms.
- Análisis de imágenes de teledetección y drones: el soporte de entradas de hasta 3000x4000 píxeles con 14,5 GiB permite procesar ortofotos o capturas de dron sin troceado previo en GPUs de 16 GB.
- Servicio de segmentación como API interna: el pipeline `image-segmentation` y los backends `portable`/`kernels` permiten desplegar un microservicio de segmentación con TensorRT (54-62 ms a 1024x2048) o con kernels CUDA (28 ms) según el balance de memoria y latencia.
- Pretratamiento para modelos de visión-lenguaje o difusión: las máscaras por clase sirven para condicionar inpainting, sustitución de fondos o anotación automática de datasets antes de entrenar otros modelos.
- Investigación en arquitecturas encoder-only de segmentación: al ser un ViT-L/16 con mask queries en los bloques finales, es una referencia reproducible para comparar frente a mask transformers con decoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento disponibles son mediciones de velocidad y memoria realizadas por fastforks en una RTX 5060 Ti 16 GB (sm_120):

| Modelo | Entrada | Tiempo fp32 original (ms) | Original fp16 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico kernels (MiB asignada/reservada) |
|---|---|---|---|---|---|---|---|
| eomt-l-dinov2-ade20k | 1024x2048 | 178 | 63,7 | 49,9 | 28,0 | 2,3x | 961 / 1024 |
| eomt-l-dinov3-ade20k | 1024x2048 | 186 | 72,1 | 53,5 | 28,0 | 2,6x | 960 / 1044 |
| eomt-l-dinov2-ade20k | 3000x4000 | no disponible | no disponible | 103,5 | 33,5 | no disponible | 1052 / 1212 |
| eomt-l-dinov3-ade20k | 3000x4000 | no disponible | no disponible | 107,4 | 33,6 | no disponible | 1050 / 1212 |

Otras mediciones publicadas: primera llamada a 512x512 entre 0,07 y 0,54 s según backend y modelo; compilación con `torch.compile` entre 16,5 y 22,1 s; construccion de ONNX + engine TensorRT entre 52,9 y 57,5 s; y con `torch.compile` no se observa mejora significativa sobre `portable` (49,4 frente a 49,9 ms), mientras que TensorRT fp16 resulta algo más lento (54,3 frente a 49,9 ms) y consume más memoria (3475 MiB).

## Requisitos de hardware

- VRAM para inferencia: 894-948 MiB asignados en modo `kernels` para resoluciones de 480x640 a 1080x1920; 1288-1340 MiB en modo `portable`; 14,5 GiB asignados (14,7 reservados) para 3000x4000 en fp16.
- GPU recomendadas: cualquier NVIDIA con CUDA y sm_120 o compatible para el backend `kernels`; los benchmarks se tomaron en RTX 5060 Ti 16 GB.
- Cabe en GPU consumer: sí; con modo `kernels`, el modelo opera en menos de 1,2 GiB para resoluciones Full HD, por lo que cabe en GPUs de 4-8 GB; para 12 MP se recomienda un mínimo de 16 GB.
- Opciones de despliegue: backends `portable` y `kernels` de fastforks, `torch.compile`, TensorRT (exportación ONNX + engine fp16) y el código original de Hugging Face Transformers en el commit `c4c4605f9618`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,6-29,5 ms por imagen 480x640 a 1080x1920 en `kernels`; 33,5 ms por imagen de 12 MP en `kernels`; 28,0 ms a 1024x2048. El throughput no se publica explícitamente, pero a partir de las latencias anteriores corresponde a unas 35-36 imágenes por segundo en 1024x2048 y a unas 30 imágenes por segundo en 12 MP con el backend `kernels`.

## Comparativa con modelos similares

No hay en la informacion disponible datos de precisión de EoMT ni de modelos comparables (como SegFormer o Mask2Former), por lo que la comparación se limita a aspectos verificables:

| Modelo | Arquitectura | Entorno | Memoria pico a 1024x2048 | Licencia | Disponibilidad de pesos en el repo |
|---|---|---|---|---|---|
| EoMT L/16 (DINOv2) | ViT-L/16 encoder-only con mask queries | fastforks portable/kernels | 961-1357 MiB | MIT | No aloja pesos; enlace y SHA-256 a tue-mps |
| EoMT L/16 (DINOv3) | ViT-L/16 encoder-only con mask queries | fastforks portable/kernels | 960-1355 MiB | MIT AND LicenseRef-DINOv3-License | No aloja pesos; enlace y SHA-256 a tue-mps |
| SegFormer / Mask2Former | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de EoMT frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio `fastforks/eomt` es solo una model card: no contiene pesos. La ejecución depende de descargar los checkpoints originales de los repos de tue-mps y verificar el SHA-256.
- La licencia combinada `MIT AND LicenseRef-DINOv3-License` en la variante DINOv3 exige incluir el texto de la DINOv3 License en cualquier redistribución, aunque no excluye el uso comercial según la model card.
- El pipeline de entrenamiento usa LVD-142M, un conjunto de imágenes web no publicado, por lo que no se pueden auditar los sesgos ni la composición del preentrenamiento.
- La cobertura de clases está fijada a las 150 clases de ADE20K; no se documenta generalización fuera de esas categorías ni el comportamiento ante dominios muy distintos (médico, satelital de banda no visible, rayos X).
- El modelo no publica métricas de precisión (mIoU u otras); no hay evidencia cuantitativa de calidad de segmentación en la informacion disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de etiquetado erróneo por píxel en regiones ambiguas o fuera de la distribución de ADE20K; no se documenta calibración de confianza.
- El backend `kernels` requiere hardware CUDA compatible; con `torch.compile` y TensorRT no se obtienen mejoras de latencia significativas, y TensorRT consume 3475 MiB frente a 961-1357 MiB de los otros backends.
- La cadena de dependencias es compleja: el código original se referencia a un commit concreto de Hugging Face Transformers (`c4c4605f9618`) y los kernels a un repositorio separado (`fastforks/kernel-libs`).

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/fastforks/eomt
- Repo de pesos DINOv2: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512
- Repo de pesos DINOv3: https://huggingface.co/tue-mps/eomt-dinov3-ade-semantic-large-512
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Código original (Hugging Face Transformers): https://github.com/huggingface/transformers
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/eomt/card.toml
- Licencia de referencia: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512/blob/aeb262f5a0bc609236d27f1277c3173ce57aeb27/README.md
