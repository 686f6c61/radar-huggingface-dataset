# infosave/FLiTo-cmf

## Resumen

FLiTo-cmf es un paquete de pesos en formato CMF (Cortiq Model Format) que empaqueta en un único fichero el modelo image-to-3D de un paso FLiTo, desarrollado por investigadores de Apple, junto con todos sus componentes auxiliares: el generador one-step, los decodificadores de vóxeles y de Gaussianas del tokenizador LiTo, el codificador de imagen DINOv2 ViT-L/14 y el decodificador de estructura dispersa de TRELLIS. La tarea que resuelve es reconstructiva: a partir de una única imagen de un objeto con el fondo recortado, genera en una sola pasada los tokens latentes del tokenizador LiTo y los decodifica en Gaussianas 3D con color dependiente de la vista, en formato PLY listo para visores de 3D Gaussian Splatting.

El empaquetado lo publica el usuario infosave (repositorio `infosave/FLiTo-cmf`) para `cortiq`, un motor de inferencia escrito en Rust sin Python ni framework de aprendizaje automático. Según los datos de la model card, la inferencia que con CUDA en una RTX PRO 4000 Blackwell tarda 0,59 s por imagen, 1,77 s en una RTX 3060 por CUDA (2,10 s por Vulkan) y 17,5 s con Metal en un MacBook Air M4, produciendo alrededor de 570 000 Gaussianas. El fichero de 16 bits ocupa 2,50 GB y el de 8 bits 1,50 GB, lo que lo hace desplegable en GPUs de 12 GB y en Apple Silicon sin dependencias adicionales.

Es relevante para quien necesite generación de mallas gaussianas 3D en producción con baja latencia y despliegue ligero, dado que el modelo base proviene de la investigación de Apple y no se distribuye como paquete de inferencia independiente; la licencia, sin embargo, restringe el uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador one-step de tokens latentes LiTo + tokenizador LiTo (decodificadores de voxeles y Gaussianas) + DINOv2 ViT-L/14 con registros + decodificador de estructura dispersa de TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (f16) y 8 bits en proyecciones por bloques (q8_2f) |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr (Apple Machine Learning Research Model license), uso solo en investigación |
| Formato de pesos | CMF (Cortiq Model Format); salida en .ply con Gaussianas 3D y armónicos esféricos de tercer orden |
| Tamano del repositorio | 4,3 GB |
| Tamano de ficheros | 2,50 GB (FLiTo-1step-f16.cmf) y 1,50 GB (FLiTo-1step-q8_2f.cmf) |
| Pipeline | image-to-3d |
| Motor de inferencia | cortiq 0.9.63 o superior (Rust, CLI cortiq-cli) |
| Backends | CUDA, Metal, Vulkan |
| Modelo base | apple/FLiTo (cuantizado) |

## Arquitectura y entrenamiento

El sistema es un pipeline de reconstrucción 3D a partir de una imagen en una sola etapa de generación. El codificador de imagen DINOv2 ViT-L/14 con registros (Apache-2.0) extrae la representación visual; un generador one-step predice los tokens latentes del tokenizador LiTo, y los decodificadores de LiTo (vóxeles y Gaussianas) junto con el decodificador de estructura dispersa de TRELLIS (MIT) convierten esos latentes en Gaussianas 3D con color dependiente de la vista. Todos estos componentes están empaquetados en un único fichero CMF, de modo que no hay descargas adicionales ni requisitos de Python.

En la variante `q8_2f` las proyecciones por bloques de DINOv2 y del generador se cuantizan a 8 bits, mientras que decodificadores, normalizaciones y embebidos conservan 16 bits; el motor ensancha a 16 bits al cargar, por lo que velocidad y memoria coinciden con la variante f16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card sí reporta medidas de fidelidad numérica: el latente generado con el fichero f16 está un 1,8 % respecto a la referencia en float32, frente al 12,4 % del demo en bfloat16, y la IoU de celdas ocupadas es 0,993 frente a 0,958 del demo.

## Capacidades

- Generación 3D a partir de una sola imagen: produce alrededor de 570 000 Gaussianas 3D con color dependiente de la vista por objeto, exportables a PLY.
- Un solo paso de inferencia (one-step), sin refinamiento iterativo.
- Exportación a formato 3D Gaussian Splatting con armónicos esféricos de tercer orden, legible por visores estándar.
- Ejecución sobre CUDA, Vulkan y Metal sin framework de aprendizaje automático ni dependencias de Python.
- Procesamiento por lotes de imágenes en un mismo proceso con una sola carga del modelo (`--input` múltiple y directorio de salida).
- Renderizado de vistas de control con `cortiq sculpt --render` (parámetros `--views` y `--size`).
- Control de ruido mediante semilla (`--seed`).
- Gestión de alfa de la imagen de entrada: la transparencia define el contorno del objeto, por lo que la entrada debe ser PNG o WebP con fondo recortado.
- No se documentan capacidades de razonamiento, código, tool calling, agentes, multilingüismo ni visión 2D general.

## Casos de uso

- Prototipado de activos 3D en videojuegos y experiencias XR: a partir de un render o concepto 2D del objeto se obtiene un `.ply` con Gaussianas 3D que se carga en un visor de 3D Gaussian Splatting, con latencias de 0,59 s en GPU Blackwell, lo que permite iterar sobre variaciones de diseño con distintos seeds.
- Generación de catálogos de productos en 3D: una fotografía del producto con el fondo recortado se convierte en un modelo gaussiano visible desde ángulos arbitrarios, utilizable en visores web o fichas de comercio electrónico, sin pipeline de fotogrametría ni varias vistas.
- Reconstrucción de escenas decorativas y arquitectónicas a escala de objeto: la salida con color dependiente de la vista (armónicos esféricos de orden 3) permite representar brillos y reflejos variables según el punto de vista, algo que una malla texturizada plana no captura.
- Investigación en generación 3D y evaluación de tokenizadores: al empaquetar generador, DINOv2, tokenizador LiTo y decodificador TRELLIS, permite reproducir el pipeline completo en un fichero y comparar variantes de cuantización (f16 frente a q8_2f con diferencias de PSNR entre 22,9 y 41,5 dB).
- Inferencia en portátiles Apple Silicon: con Metal en un MacBook Air M4 consume 5,9 GB de memoria en pico y 17,5 s por imagen, escenario válido para artistas 3D o investigadores sin acceso a GPU NVIDIA.
- Despliegue en entornos sin Python ni contenedores pesados: el binario de `cortiq` (instalable con `cargo install` o desde binarios precompilados para Linux, macOS y Windows) ejecuta `cortiq sculpt` en pipelines de procesamiento de activos por lotes.
- Generación de escenas para simulación robótica y datos sintéticos: objetos individuales y props generados desde imágenes pueden incorporarse a entornos de entrenamiento, aunque la salida no es una malla watertight y no debe usarse para física rígida sin post-proceso.

## Benchmarks y rendimiento

La model card no incluye benchmarks convencionales de texto o visión (MMLU, HumanEval, GSM8K y similares); los datos publicados son métricas de fidelidad numérica y tiempos de inferencia.

| Metrica | Valor |
|---|---|
| Latencia, RTX PRO 4000 Blackwell (24 GB, 145 W), CUDA | 0,59 s por imagen (media de 8 imágenes, modelo cargado) |
| Latencia, RTX 3060 (12 GB), CUDA | 1,77 s por imagen |
| Latencia, RTX 3060 (12 GB), Vulkan | 2,10 s por imagen |
| Latencia, MacBook Air M4 (10 núcleos GPU), Metal | 17,5 s por imagen |
| Memoria pico, RTX 3060 | 4,8 GB (CUDA) / 5,3 GB (Vulkan) |
| Memoria pico, MacBook Air M4 | 5,9 GB |
| Distancia del latente f16 a la referencia float32 | 1,8 % |
| Distancia del latente del demo bfloat16 a float32 | 12,4 % |
| IoU de celdas ocupadas, f16 frente a float32 | 1,000 (etapa aislada) y 0,993 (pipeline completo) |
| IoU de celdas ocupadas, demo bfloat16 | 0,958 |
| PSNR de vistas, f16 en CUDA frente a float32 | 57,6–61,4 dB |
| PSNR de vistas, Metal frente a CUDA | 36,6–57,6 dB |
| PSNR de vistas, Vulkan (RTX 3060) frente a CUDA misma tarjeta | 36,6–59,0 dB |
| PSNR de vistas, q8_2f frente a f16 | 22,9–41,5 dB |
| Gaussianas generadas por objeto | ~570 000 a 707 000 (ejemplos: 570 000, 141 MB; 707 000, 175 MB) |
| Escritura del .ply | 0,1–0,2 s |

## Requisitos de hardware

- VRAM/RAM según tamaño y cuantización: la variante f16 con 2,50 GB de fichero y la q8_2f con 1,50 GB; el consumo pico medido es de 4,8–5,3 GB en una RTX 3060 de 12 GB y 5,9 GB en un MacBook Air M4.
- GPU recomendadas: RTX PRO 4000 Blackwell (24 GB) para la máxima velocidad (0,59 s por imagen); RTX 3060 (12 GB) como mínimo validado en CUDA y Vulkan.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 6–8 GB de VRAM y soporte CUDA o Vulkan, y en Apple Silicon con Metal (validado en M4 con 5,9 GB).
- Opciones de despliegue: `cortiq` 0.9.63 o superior (CLI `cortiq-cli`, instalable con `cargo install --locked cortiq-cli` o mediante binarios precompilados para Linux, macOS y Windows); no hay desplegables documentados para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,59 s/imagen en RTX PRO 4000 Blackwell, 1,77 s/imagen en RTX 3060 (CUDA), 2,10 s/imagen en RTX 3060 (Vulkan), 17,5 s/imagen en MacBook Air M4; hay procesamiento por lotes en un mismo proceso con una sola carga del modelo.

## Comparativa con modelos similares

| Modelo | Enfoque | Pasos | Latencia | Peso y memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLiTo-cmf (este) | Imagen a Gaussianas 3D, empaquetado CMF para cortiq | 1 | 0,59 s (Blackwell), 1,77 s (3060 CUDA), 17,5 s (M4 Metal) | 2,50 GB (f16) o 1,50 GB (q8_2f); pico 4,8–5,9 GB | apple-amlr (solo investigación) | Hugging Face y motor Rust cortiq |
| apple/FLiTo (modelo base) | Mismo pipeline, código de referencia en Python | 1 | no disponible | no disponible | apple-amlr | Hugging Face; demo en bfloat16 con calidad inferior (latente 12,4 % frente a 1,8 % del CMF) |
| TRELLIS | Pipeline 3D por difusión con decodificador de estructura dispersa | múltiples | no disponible | no disponible | MIT (el decodificador que se reutiliza en FLiTo-cmf) | Código y modelos públicos |
| 3D Gaussian Splatting (optimización por escena) | Optimización iterativa a partir de múltiples vistas | iterativo | no disponible | no disponible | MIT | Referencia académica y código público |

No se dispone de datos de rendimiento de FLiTo-cmf frente a TRELLIS o 3D Gaussian Splatting más allá de la composición de su pipeline; la comparación anterior se limita a las diferencias documentadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia `apple-amlr` con restricción expresa de uso solo en investigación: no está permitido el uso comercial sin consultar la licencia Apple Machine Learning Research Model.
- La entrada debe ser una imagen de un único objeto con el fondo recortado mediante transparencia (PNG o WebP con alfa); imágenes con fondos no transparentes pueden degradar la reconstrucción.
- La salida son Gaussianas 3D en PLY, no una malla watertight con textura UV ni jerarquía de escena; no es directamente válida para motores de física sin post-proceso.
- La variante cuantizada de 8 bits (q8_2f) preserva la forma del objeto pero degrada los detalles finos: las vistas quedan entre 22,9 y 41,5 dB respecto a las de f16, por lo que para producción de alta fidelidad conviene f16.
- Las vistas según backend difieren (Metal frente a CUDA: 36,6–57,6 dB; Vulkan frente a CUDA en la misma tarjeta: 36,6–59,0 dB), dentro del orden de las diferencias entre dos tarjetas CUDA (36,9–58,7 dB), aunque conviene fijar el backend en pipelines de producción.
- La generación es estocástica respecto al ruido inicial: distintos valores de `--seed` producen resultados geométricamente distintos.
- Requiere `cortiq` 0.9.63 o superior; no es consumible desde Bibliotecas Python estándar de Hugging Face (`transformers`, `diffusers`) sin un puente, dado que `library_name` es `cortiq`.
- No hay información sobre idiomas, sesgos ni rendimiento en objetos no representativos del conjunto de ejemplos (TRELLIS).
- Riesgo de detalle alucinado en partes del objeto no visibles en la imagen de entrada: la reconstrucción infiere geometría oculta a partir de una sola vista.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/infosave/FLiTo-cmf)
- [Modelo base apple/FLiTo](https://huggingface.co/apple/FLiTo)
- [Repositorio de cortiq en GitHub](https://github.com/infosave2007/cmf)
- [Página de releases con binarios precompilados](https://github.com/infosave2007/cmf/releases)
- [Crate cortiq-cli en crates.io](https://crates.io/crates/cortiq-cli)
- [Crate cortiq-core en crates.io](https://crates.io/crates/cortiq-core)
- [Carpeta de ejemplos del repositorio](https://huggingface.co/infosave/FLiTo-cmf/tree/main/examples)
- [Licencia apple-amlr](https://huggingface.co/infosave/FLiTo-cmf/blob/main/LICENSE)
- [Perfil del autor en Hugging Face](https://huggingface.co/infosave)
- Referencia al artículo `arxiv:2612.29504` citada en los tags del modelo (no se ha verificado el contenido del artículo).
