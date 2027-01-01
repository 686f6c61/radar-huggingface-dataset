# fastforks/sam2

## Resumen

fastforks/sam2 es un repositorio de la organización fastforks que empaqueta y distribuye las variantes de Segment Anything 2.1 (SAM 2.1, Ravi et al. 2024) para segmentación «promptable» de imágenes y seguimiento de objetos en vídeo. SAM 2.1 fue desarrollado originalmente por Meta AI (Facebook Research) y combina un codificador de imagen jerárquico Hiera, un cuello FPN y el codificador de prompt y decodificador de máscaras de SAM con características de salto de alta resolución. Acepta indicaciones por punto, caja o texto (logits de máscara) y devuelve máscaras junto con puntuaciones de calidad (IoU).

El repositorio no aloja pesos propios: descarga los checkpoints oficiales de Meta desde `dl.fbaipublicfiles.com` y los verifica mediante SHA-256. Ofrece cuatro variantes (tiny, small, base-plus y large) bajo licencia Apache-2.0, con soporte para los backends `portable` y `kernels`, y una implementación en Apple MLX para el codificador, el decodificador y el rastreador de vídeo. Además incorpora una opción `samurai` que aplica un filtro de Kalman sobre la caja de la máscara para el seguimiento robusto en vídeo, extendiendo el enfoque original de SAMURAI a múltiples objetos con filtro y memoria independientes por objeto.

Su relevancia radica en la combinación de precisión del modelo original con optimizaciones de inferencia (kernels CUDA propios, `torch.compile` y TensorRT) que reducen la latencia entre 2,4 y 4,5 veces respecto a la implementación original en fp32, con picos de memoria de entre 277 y 700 MiB para entradas de 1024x1024. Es una opción práctica para integrar segmentación de alta calidad en pipelines de visión por computador en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen jerárquico Hiera + cuello FPN + codificador de prompt y decodificador de máscaras de SAM (con características de salto de alta resolución); atención de memoria y codificador de memoria para vídeo |
| Parametros totales | No disponible (cuatro variantes: tiny, small, base-plus, large; el repositorio no publica cifras exactas) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; entrada de imagen de cualquier tamaño H x W >= 1 redimensionada internamente a 1024x1024 |
| Tipos de cuantizacion | No disponible (la model card reporta ejecución en fp32, fp16 y bfloat16 para características de memoria; no detalla cuantizaciones int8/int4) |
| Idiomas soportados | No disponible (modelo de visión; no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y checkpoints); datos de entrenamiento SA-V bajo CC BY 4.0 y SA-1B bajo su licencia de investigación |
| Formato de pesos | `.pt` (checkpoints PyTorch descargados de dl.fbaipublicfiles.com); el repositorio no aloja pesos |

## Arquitectura y entrenamiento

SAM 2.1 emplea un codificador de imagen Hiera jerárquico con un cuello FPN y el esquema de decodificación de SAM (codificador de prompt y decodificador de máscaras con características de salto de alta resolución). Para vídeo añade un módulo de atención de memoria y un codificador de memoria que propagan características de bfloat16 (64 dimensiones en la atención de memoria) entre fotogramas, rastreando objetos indicados en el primer fotograma. La opción `samurai` (Yang et al. 2024) incorpora un filtro de Kalman sobre la caja de la máscara que selecciona entre salidas multimáscara y mantiene en memoria solo los fotogramas confiables; fastforks generaliza el enfoque original (un objeto) a un filtro y memoria por objeto.

Según la model card, el entrenamiento se realizó con los conjuntos SA-1B y SA-V (vídeo) más datos internos; la model card no detalla el número de tokens ni de imágenes, la composición exacta del dataset ni si hubo RLHF/DPO (no es habitual en modelos de segmentación). El repositorio incluye implementaciones optimizadas: kernels CUDA propios (`fastforks/kernel-libs`), compatibilidad con `torch.compile` y TensorRT (solo el codificador de imagen), y una ruta en Apple MLX (`mlx.py`, `mlx_net.py`, `mlx_heads.py`, `mlx_video.py`) que permite ejecutar el codificador, el decodificador y el rastreador de vídeo sin importar PyTorch desde una caché de conversión.

## Capacidades

- Segmentación «promptable» de imágenes mediante puntos, cajas o logits de máscara, devolviendo máscaras y puntuaciones de calidad (IoU).
- Generación de máscaras de alta resolución con características de salto del codificador Hiera.
- Seguimiento de objetos en vídeo: los objetos indicados en el primer fotograma se propagan a lo largo de la secuencia mediante atención de memoria.
- Seguimiento multiobjeto con la opción `samurai`: filtro de Kalman por objeto y memoria selectiva de fotogramas confiables.
- Salida de múltiples máscaras candidatas por indicación (multimáscara) con puntuación de calidad.
- Entrada de cualquier tamaño H x W >= 1, redimensionada a 1024x1024 para el codificador.
- Aceleración mediante kernels CUDA propios, `torch.compile` y TensorRT.
- Ejecución en Apple MLX para el codificador, el decodificador y el rastreador de vídeo.
- No es un modelo de lenguaje: no soporta tool calling, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Anotación automática de datasets de visión: el modelo genera máscaras a partir de puntos o cajas sobre imágenes de entrenamiento, reduciendo el coste de etiquetado manual en pipelines de visión por computador.
- Segmentación interactiva en herramientas de edición: un editor puede integrar el modelo para que el usuario haga clic en un objeto y obtenga una máscara precisa en decenas de milisegundos (entre 8 y 68 ms por indicación según variante y backend).
- Seguimiento de objetos en vídeo de vigilancia o tráfico: la ruta de vídeo con atención de memoria propaga la indicación inicial a lo largo de la secuencia; la opción `samurai` mejora la robustez ante oclusiones mediante filtro de Kalman.
- Análisis médico o científico asistido: la segmentación por caja o punto permite delimitar regiones de interés en imágenes de cualquier resolución, con máscaras de alta resolución gracias a las características de salto.
- Integración en pipelines de producción con TensorRT: el codificador de imagen puede exportarse a TensorRT (entre 8,56 y 38,1 ms según variante) para reducir latencia en servidores con GPU.
- Aplicaciones en dispositivo con Apple Silicon: la implementación MLX permite ejecutar la segmentación y el seguimiento de vídeo en portátiles y equipos Apple sin PyTorch.
- Generación de máscaras en lote para visión por satélite o industrial: la entrada admite imágenes grandes (probado hasta 1080x1920) con un pico de memoria de 0,3 a 0,7 GiB en fp16, lo que facilita procesar colecciones grandes en GPUs modestas.

## Benchmarks y rendimiento

| Modelo | Tiempo 1024x1024 (original fp32 / original / portable / kernels) | Aceleración kernels vs original | Pico de memoria (MiB, portable) | Carga (s, portable) | Primera llamada (s, portable) |
|---|---|---|---|---|---|
| `sam2.1-hiera-base-plus` | 107 / 47,2 / 31,3 / 15,9 ms | 3,0x | 400 / 444 | 0,27 | 0,37 |
| `sam2.1-hiera-large` | 242 / 86,4 / 67,5 / 35,8 ms | 2,4x | 730 / 748 | 0,40 | 0,31 |
| `sam2.1-hiera-small` | 74,8 / 41,8 / 18,0 / 9,48 ms | 4,4x | 305 / 346 | 0,28 | 0,37 |
| `sam2.1-hiera-tiny` | 66,3 / 38,0 / 15,9 / 8,41 ms | 4,5x | 292 / 342 | 0,28 | 0,37 |

Resultados adicionales con `torch.compile` y TensorRT (solo codificador de imagen):

| Modelo | `torch.compile` (ms) | TensorRT fp16 (ms) | Preparación: compile / ONNX+engine (s) |
|---|---|---|---|
| `sam2.1-hiera-base-plus` | 26,4 | 16,7 | 28,3 / 43,7 |
| `sam2.1-hiera-large` | 59,5 | 38,1 | 38,9 / 55,3 |
| `sam2.1-hiera-small` | 14,9 | 9,93 | 24,5 / 40,2 |
| `sam2.1-hiera-tiny` | 14,2 | 8,56 | 13,4 / 34,1 |

La model card no publica resultados de benchmarks de calidad (IoU, mAP de segmentación) sobre datasets estándar; solo datos de velocidad y memoria medidos en una RTX 5060 Ti de 16 GB con entradas sintéticas de 1024x1024.

## Requisitos de hardware

- VRAM estimada: entre 277 y 700 MiB de pico asignado para entradas de 1024x1024 en fp16 con el backend `kernels` (tiny: 277 MiB; small: 290 MiB; base-plus: 380 MiB; large: 700 MiB). Como referencia, la implementación original en fp32 consume entre 577 y 1656 MiB.
- Probado en una RTX 5060 Ti de 16 GB con imágenes de hasta 1080x1920: pico de 0,3 GiB (tiny y small), 0,4 GiB (base-plus) y 0,7 GiB (large).
- Cabe sin problema en GPUs de consumo: cualquier GPU con 2 GB de VRAM o más puede ejecutar todas las variantes en fp16.
- Opciones de despliegue: PyTorch nativo, kernels CUDA propios (`fastforks/kernel-libs`), `torch.compile`, TensorRT (codificador de imagen) y Apple MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia: 8,41 ms (tiny, kernels) a 35,8 ms (large, kernels) por indicación a 1024x1024; carga entre 0,27 y 0,40 s (portable). Compilación fría de `torch.compile` entre 13,4 y 38,9 s; construcción de motor TensorRT + ONNX entre 34,1 y 55,3 s.
- El pico de memoria con TensorRT (motor + torch) es mayor que con kernels: entre 429 y 1212 MiB según variante.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Seguimiento vídeo | Licencia | Pesos alojados en el repo |
|---|---|---|---|---|---|
| fastforks/sam2 (SAM 2.1) | tiny, small, base-plus, large | Imagen de cualquier tamaño, redimensionada a 1024x1024 | Sí (atención de memoria + opción SAMURAI multiobjeto) | Apache-2.0 | No (enlaza a checkpoints de Meta con verificación SHA-256) |
| SAM 2.1 original (facebookresearch/sam2) | tiny, small, base-plus, large | Igual | Sí (SAMURAI solo para un objeto en el original) | Apache-2.0 | Sí (repositorio oficial de Meta) |
| SAM (v1, facebookresearch/segment-anything) | ViT-B, ViT-L, ViT-H | Imagen, resolución fija | No | Apache-2.0 | Sí |
| SAMURAI (Yang et al. 2024) | Basado en SAM 2 | Igual | Sí, con filtro de Kalman (un objeto) | No disponible | No disponible |

No se han publicado resultados de benchmarks de calidad comparativos en la información disponible, por lo que la comparativa se limita a características y disponibilidad.

## Limitaciones y advertencias

- El repositorio es solo una model card y código de integración: no aloja pesos. La inferencia requiere descargar los checkpoints desde `dl.fbaipublicfiles.com`, lo que implica dependencia de un servidor externo y verificación de hashes.
- La licencia de los datos de entrenamiento es mixta: SA-V bajo CC BY 4.0 y SA-1B bajo su licencia de investigación. Aunque los checkpoints se declaran Apache-2.0, conviene revisar las condiciones de uso de los datos antes de usos distintos de la investigación.
- La model card advierte que el paquete original es de uso de investigación y pide comprobar las cadenas de licencia antes de cualquier otro uso.
- No se publican métricas de calidad (IoU, mAP) en la información disponible; el rendimiento en dominios específicos (médico, satélite, industrial) no está validado en la model card.
- El modelo no es un modelo de lenguaje: no genera texto, no admite indicaciones textuales reales pese a mencionar «text prompt» en la descripción de entrada (solo logits de máscara, puntos y cajas), y no soporta tool calling ni razonamiento multi-paso.
- El tamaño de entrada interno está fijado a 1024x1024: imágenes muy grandes o con objetos pequeños pueden perder detalle tras el redimensionado.
- La opción `samurai` modifica el comportamiento de seguimiento respecto al original (memoria selectiva de fotogramas confiables), lo que puede introducir diferencias frente a los resultados de SAM 2.1 en vídeos con movimiento rápido.
- El uso de `torch.compile` y TensorRT añade tiempos de preparación de decenas de segundos y un mayor consumo de memoria en el caso de TensorRT.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo entrenado con SA-1B/SA-V, su comportamiento en dominios alejados de esos datos no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/sam2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de SAM 2 (Meta AI): https://github.com/facebookresearch/sam2 (commit `2b90b9f`)
- Evidencia de licencia (README de SAM 2): https://github.com/facebookresearch/sam2/blob/main/README.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam2/card.toml
- Pesos `sam2.1_hiera_base_plus.pt`: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_base_plus.pt
- Pesos `sam2.1_hiera_large.pt`: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_large.pt
- Pesos `sam2.1_hiera_small.pt`: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_small.pt
- Pesos `sam2.1_hiera_tiny.pt`: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt
