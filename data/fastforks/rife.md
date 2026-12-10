# fastforks/rife

## Resumen

RIFE (Real-time Intermediate Flow Estimation) es un modelo de interpolación de fotogramas de vídeo desarrollado originalmente por Huang et al. (ECCV 2022) y empaquetado en este repositorio por fastforks. Su función es generar el fotograma intermedio entre dos imágenes RGB consecutivas, en cualquier instante de tiempo dentro del intervalo [0, 1]. Es una herramienta de posprocesado de vídeo, no un modelo de lenguaje: no genera texto ni razona, sino que estima flujo óptico bidireccional y sintetiza píxeles.

La relevancia práctica de RIFE reside en su velocidad: procesa un fotograma de 1080x1920 en torno a 22-25 ms en una GPU de consumo (RTX 5060 Ti 16 GB), lo que permite interpolar en tiempo real o casi real para conversión de framerate, cámara lenta y estabilización. Este repositorio concreto no aloja pesos: es una model card que describe las variantes 4.25, 4.25-lite y 4.26, con enlaces a los pesos originales de los autores y verificación SHA-256.

La arquitectura es una red convolucional pequeña con bloques IFBlock que estiman flujo y máscara de fusión de forma gruesa a fina (de 1/16 de la resolución a resolución completa). Es un modelo ligero, entrenado sobre Vimeo-90K, con licencia MIT tanto en código como en pesos, y pensado para despliegue en producción con backends portable y kernels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder convolucional y cinco IFBlocks (dos convs stride-2, ocho convs residuales, una conv transpuesta) para estimación de flujo y máscara de fusión, coarse-to-fine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se ejecuta en fp16 y fp32; no se documentan cuantizaciones enteras) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT (código y pesos) |
| Formato de pesos | `.pkl` (checkpoints PyTorch de los autores, descargados externamente) |

## Arquitectura y entrenamiento

RIFE emplea una arquitectura convolucional pura para interpolación de fotogramas. Un encoder convolucional pequeño extrae características de 4 canales de ambos fotogramas de entrada. A continuación, cinco IFBlocks, cada uno compuesto por dos convoluciones con stride 2, ocho convoluciones residuales y una convolución transpuesta, estiman de forma iterativa el flujo desde el fotograma intermedio hacia ambas entradas, junto con una máscara de fusión. El proceso va de grueso a fino, comenzando a 1/16 de la resolución de la imagen y terminando a resolución completa. El fotograma de salida se obtiene deformando (warping) ambas entradas al instante solicitado y mezclándolas con la máscara estimada. El modelo acepta cualquier instante en [0, 1], con 0.5 por defecto.

El entrenamiento original de la familia RIFE se realizó sobre Vimeo-90K (septuplets y triplets para interpolación de fotogramas), según el paper arXiv:2011.06294. Las versiones 4.x añaden datos no especificados en la model card; la nota de la release 4.25 menciona escenas de anime. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. La innovación técnica principal es la estimación de flujo intermedio con fusión por máscara, que permite interpolación de alta calidad a bajo coste computacional.

## Capacidades

- Interpolación de fotogramas de vídeo: genera el fotograma entre dos imágenes RGB consecutivas en cualquier instante de tiempo dentro de [0, 1].
- Estimación de flujo óptico bidireccional implícita: el modelo calcula el flujo desde el fotograma intermedio hacia ambos fotogramas de entrada.
- Fusión por máscara: mezcla las dos imágenes deformadas mediante una máscara aprendida para reducir artefactos en oclusiones y movimientos complejos.
- Resolución variable: acepta cualquier tamaño H x W siempre que sea mayor o igual a 128 y múltiplo de 128 tras el padding.
- Variantes de coste: `rife-4.25` (recomendada por los autores), `rife-4.26` (siguiente release) y `rife-4.25-lite` (bloque final más estrecho para menor coste).
- Backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados del proyecto fastforks).
- Compatibilidad con `torch.compile` y TensorRT (exportación ONNX y construcción de engine).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de imagen a imagen.

## Casos de uso

- Conversión de framerate en producción audiovisual: interpolar de 24 a 60 fps o de 30 a 120 fps en pipelines de vídeo, usando `rife-4.25` a 1080x1920 en unos 22-25 ms por fotograma, lo que permite procesar en tiempo real en una GPU de consumo.
- Cámara lenta (slow motion): generar fotogramas intermedios en cualquier instante de [0, 1] para crear secuencias de alta velocidad de fotogramas a partir de material rodado a menor fps, con control fino del instante de interpolación.
- Estabilización y suavizado de vídeo: rellenar huecos temporales tras corrección de movimiento o eliminación de fotogramas defectuosos, aprovechando la máscara de fusión para manejar oclusiones.
- Restauración de material de archivo: aumentar la fluidez de vídeo antiguo de bajo framerate sin reescalar, manteniendo la resolución nativa gracias al soporte de tamaños variables.
- Renderizado de animación: la release 4.25 incorpora escenas de anime en sus datos, lo que la hace adecuada para interpolar animación 2D con movimientos no rígidos.
- Procesado por lotes en servidor: desplegar con el backend `kernels` o TensorRT (17,6 ms por fotograma a 1080x1920 con TensorRT fp16) para pipelines de ingesta y transcodificación en infraestructura con GPU.
- Integración en herramientas de edición: al ser un modelo ligero con licencia MIT, puede embeberse en plugins de edición de vídeo o aplicaciones de escritorio con GPU de consumo.

## Benchmarks y rendimiento

Rendimiento de interpolación sobre entrada sintética de 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|
| `rife-4.25` | 24,5 | 25,0 | 21,9 | 570 / 616 |
| `rife-4.25-lite` | 21,3 | 21,1 | 19,4 | 551 / 616 |
| `rife-4.26` | 24,2 | 25,0 | 22,0 | 570 / 616 |

Aceleración con `torch.compile` y TensorRT a 1080x1920:

| Modelo | Portable | torch.compile | TensorRT (fp16) | Kernels |
|---|---|---|---|---|
| `rife-4.25` | 25,0 ms | 44,9 ms | 17,6 ms | 21,9 ms |
| `rife-4.25-lite` | 21,1 ms | 42,3 ms | 14,1 ms | 19,4 ms |
| `rife-4.26` | 25,0 ms | 44,5 ms | 17,6 ms | 22,0 ms |

Precisión sobre DAVIS 2017 trainval 480p: la model card incluye una tabla de PSNR y SSIM comparando `original fp32`, `original fp16` y `portable`, pero el contenido proporcionado se corta antes de mostrar los valores numéricos, por lo que no se reproducen aquí. No se han publicado en la información disponible resultados de benchmarks de calidad completos.

## Requisitos de hardware

- VRAM estimada: unos 570 MiB asignados (616 MiB reservados) para 1080x1920 en el backend portable con `rife-4.25`; hasta 5,5 GiB de pico asignado para 3000x4000 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor), A100, H100 para lotes grandes o resoluciones muy altas; cualquier GPU con soporte CUDA y fp16.
- Cabe en GPU de consumo: sí, con amplio margen; una GPU de 8 GB puede ejecutar las variantes a resolución 1080p e incluso 4K con margen.
- Opciones de despliegue: PyTorch portable, backend `kernels` de fastforks, exportación ONNX + TensorRT, y `torch.compile` (aunque en las pruebas `torch.compile` resultó más lento que el modo portable, 44,9 ms frente a 25,0 ms).
- Latencia y throughput: aproximadamente 22-25 ms por fotograma a 1080x1920 en portable/kernels y 17,6 ms con TensorRT fp16; el arranque es de 0,16-1,50 s según variante y backend.
- Memoria en entrenamiento: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de entrada | Velocidad (1080x1920) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RIFE 4.25/4.26 (este) | CNN de flujo intermedio | Variable, múltiplo de 128 | 21,9-25,0 ms (kernels/portable) | MIT | Pesos en enlaces de los autores, código en GitHub |
| RIFE original (arXiv:2011.06294) | CNN de flujo intermedio | Variable | 24,2-24,5 ms (referencia de la card) | MIT | GitHub de los autores |
| Otros modelos de interpolación (FILM, IFRNet, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con alternativas como FILM, IFRNet o Super SloMo, por lo que la comparativa se limita a las variantes del propio RIFE.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en esos dominios es inaplicable.
- Riesgo de artefactos en oclusiones complejas, movimientos rápidos o cambios de iluminación bruscos, inherente a la interpolación por flujo óptico.
- El contenido de la model card está parcialmente truncado en la información disponible (tabla de precisión DAVIS incompleta), por lo que no se pueden verificar los valores de PSNR/SSIM.
- El repositorio no aloja pesos: depende de enlaces externos de Google Drive, lo que introduce un punto de fallo y requiere verificación SHA-256 manual.
- La licencia MIT se aplica al código y a los pesos según la card, pero esta advierte que es un paquete de uso de investigación y recomienda revisar las cadenas de licencia originales antes de otros usos.
- No se documentan sesgos sociales (no procesa datos personales directamente), pero el modelo puede amplificar artefactos presentes en el material de entrada.
- Los datos de entrenamiento de las versiones 4.x no están completamente especificados, lo que dificulta evaluar su comportamiento en dominios no vistos.
- `torch.compile` no aporta mejora en las pruebas del autor (resulta más lento); para producción conviene usar kernels o TensorRT.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/rife
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- Paper RIFE (arXiv:2011.06294): https://arxiv.org/abs/2011.06294
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `rife-4.25`: https://drive.usercontent.google.com/download?id=1ZKjcbmt1hypiFprJPIKW0Tt0lr_2i7bg&export=download&confirm=t
- Pesos `rife-4.25-lite`: https://drive.usercontent.google.com/download?id=1zlKblGuKNatulJNFf5jdB-emp9AqGK05&export=download&confirm=t
- Pesos `rife-4.26`: https://drive.usercontent.google.com/download?id=1gViYvvQrtETBgU1w8axZSsr7YUuw31uy&export=download&confirm=t
