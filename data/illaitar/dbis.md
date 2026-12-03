# Illaitar/dbis

## Resumen

dbis (deblurring is solved) es una colección de pesos en PyTorch puro que reimplementa redes publicadas de deblurring (eliminación de desenfoque de movimiento) en imagen y vídeo. El repositorio lo mantiene el autor Illaitar y contiene 374 modelos organizados en carpetas individuales, cada una con su archivo de pesos, una tarjeta JSON con sha256, el checkpoint de origen y sus argumentos de red, una model card y los términos de licencia del checkpoint original. El objetivo es doble: ofrecer los resultados de los autores originales (prefijo `dbis-`) y versiones propias más rápidas y ligeras (prefijo `dbisf-`), con una pérdida máxima declarada de 0,05 dB en cada conjunto de test del benchmark.

La relevancia del proyecto es que unifica bajo una misma interfaz (la librería `deblurring-is-solved`) implementaciones dispersas de métodos como NAFNet, BSSTNet, DSTNet+, Turtle, Concertormer, AdaIR, AdaRevD y ALGNet, publicadas entre 2022 y 2025. No es un modelo generativo de lenguaje ni un modelo multimodal: es una familia de modelos image-to-image especializados en restauración de imagen, con tamaños de pesos que van desde 16 MB hasta 610 MB por variante. El repositorio completo ocupa unos 40 GB.

El contexto de uso es la restauración de fotografía y vídeo con desenfoque de movimiento, típicamente evaluada sobre el conjunto GoPro. La colección incluye variantes entrenadas en GoPro, en RealBlur y en mezclas all-in-one de cinco degradaciones (denoise, dehaze, derain, deblur y low light).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de redes CNN y transformer de deblurring (NAFNet, BSSTNet, DSTNet+, Turtle, Concertormer, AdaIR, AdaRevD, ALGNet) |
| Parametros totales | No disponible (depende de cada red; pesos entre 16 MB y 610 MB por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-image; sin ventana de tokens) |
| Tipos de cuantizacion | No disponible; pesos en safetensors y en formato propio .wpk para las variantes rápidas |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Por carpeta: MIT, Apache-2.0, BSD-3-Clause, Academic Public License no comercial, o sin licencia declarada (79 no comerciales, 84 sin licencia de 374) |
| Formato de pesos | safetensors (variantes `dbis-`) y .wpk (variantes `dbisf-`) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que agrupa reimplementaciones de varias redes publicadas. NAFNet (ECCV 2022) es una red de restauración basada en bloques sin activación no lineal; BSSTNet (CVPR 2024) y DSTNet+ (TPAMI 2025) son arquitecturas específicas de deblurring; Turtle (NeurIPS 2024) y Concertormer (ICCV 2025) incorporan mecanismos de atención de tipo transformer; AdaIR (ICLR 2025) es un modelo all-in-one para cinco degradaciones; AdaRevD (CVPR 2024) y ALGNet (ACM MM 2024) completan la colección. Las variantes `dbisf-` son versiones propias más ligeras y rápidas de las mismas redes, con una degradación declarada de como máximo 0,05 dB en PSNR respecto a los pesos de los autores.

El entrenamiento no lo realiza este repositorio: los pesos `dbis-` reproducen los checkpoints publicados por los autores originales, y las carpetas documentan el checkpoint de origen y su md5. Los conjuntos de entrenamiento declarados son GoPro (mayoría), RealBlur y una mezcla all-in-one de cinco degradaciones para AdaIR. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo que no aplica a modelos de restauración de imagen.

## Capacidades

- Deblurring de imagen: eliminación de desenfoque de movimiento en fotografías, con variantes entrenadas en GoPro y RealBlur.
- Deblurring de vídeo: etiquetas y variantes orientadas a vídeo, según los tags del repositorio.
- Restauración de imagen en general: la variante AdaIR cubre denoise, dehaze, derain, deblur y low light en un solo modelo all-in-one.
- Inferencia image-to-image: entrada y salida son imágenes; no hay generación de texto ni razonamiento simbólico.
- Variantes ligeras: las versiones `dbisf-` reducen el tamaño de pesos (por ejemplo, de 271 MB a 66 MB en NAFNet-64) manteniendo el PSNR dentro de 0,05 dB.
- Carga selectiva por modelo: la librería descarga solo el archivo de pesos solicitado y verifica su sha256.
- No dispone de tool calling, function calling, agentes, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Restauración de fotografía de acción y deporte: aplicar `dbisf-BSSTNet` o `dbis-BSSTNet` sobre imágenes con desenfoque de movimiento para recuperar detalle; su PSNR de 35,97 dB en GoPro lo sitúa entre las variantes con mejor rendimiento de la colección.
- Postprocesado de vídeo grabado en condiciones de poca luz: usar las variantes de deblurring de vídeo para reducir el arrastre de movimiento antes de la codificación final.
- Pipeline de restauración all-in-one: emplear `dbis-AdaIR` para tratar en una sola pasada imágenes con ruido, niebla, lluvia, desenfoque y baja luminosidad, útil en preprocesado de datasets heterogéneos.
- Evaluación y reproducción de benchmarks: cargar los pesos `dbis-` para reproducir los resultados publicados de cada método sobre GoPro y comparar con las versiones `dbisf-` en términos de PSNR y tamaño.
- Despliegue en dispositivos con recursos limitados: las variantes `dbisf-` de 16 a 148 MB permiten integrar deblurring en aplicaciones móviles o de borde donde los pesos originales de hasta 610 MB no caben.
- Investigación en restauración de imagen: usar la colección como banco de pruebas homogéneo para comparar arquitecturas CNN y transformer bajo la misma interfaz de carga.
- Preprocesado en pipelines de visión por computador: aplicar deblurring antes de tareas de detección o segmentación en imágenes de vigilancia o tráfico con movimiento.

## Benchmarks y rendimiento

Resultados de PSNR en el conjunto GoPro (dB) declarados en la model card:

| Modelo | Metodo | PSNR GoPro (dB) | Tamano |
|---|---|---:|---:|
| dbis-BSSTNet | BSSTNet (CVPR 2024) | 35,9662 | 175 MB |
| dbisf-BSSTNet | BSSTNet (CVPR 2024) | 35,9425 | 42 MB |
| dbis-DSTNetPlus-L | DSTNet+ L (TPAMI 2025) | 35,7078 | 56 MB |
| dbisf-DSTNetPlus-L | DSTNet+ L (TPAMI 2025) | 35,6999 | 16 MB |
| dbis-Turtle | Turtle (NeurIPS 2024) | 34,5598 | 236 MB |
| dbisf-Turtle | Turtle (NeurIPS 2024) | 34,5316 | 68 MB |
| dbis-AdaRevD-Btiled | AdaRevD (CVPR 2024) | 34,5014 | 610 MB |
| dbisf-AdaRevD-Btiled | AdaRevD (CVPR 2024) | 34,4935 | 148 MB |
| dbis-NAFNet-64 | NAFNet (ECCV 2022) | 33,7103 | 271 MB |
| dbisf-NAFNet-64 | NAFNet (ECCV 2022) | 33,7041 | 66 MB |
| dbis-AdaRevD-B | AdaRevD (CVPR 2024) | 33,4447 | 610 MB |
| dbis-RevD-S | AdaRevD (CVPR 2024) | 33,3449 | 433 MB |
| dbis-ALGNetTLC | ALGNet (ACM MM 2024) | 33,4942 | 133 MB |
| dbis-ALGNet | ALGNet (ACM MM 2024) | 32,8873 | 133 MB |
| dbis-AdaIR | AdaIR (ICLR 2025) | 28,1216 | 115 MB |
| dbis-ALGNet-RealBlur | ALGNet (ACM MM 2024) | 25,2296 | 133 MB |

Concertormer y Concertormer-lite no tienen PSNR declarado en la tabla de la model card. No se han publicado en la información disponible resultados de otros benchmarks (SSIM, LPIPS, latencia o throughput).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, las variantes `dbisf-` de 16 a 148 MB caben holgadamente en cualquier GPU consumer, mientras que las variantes `dbis-` de hasta 610 MB requieren más memoria según resolución de entrada.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 o superior es suficiente para todas las variantes, y las ligeras funcionan en GPUs de gama media.
- Cabe en GPU consumer: sí, todas las variantes por tamaño de pesos; la resolución de imagen procesada condiciona el consumo real de memoria.
- Opciones de despliegue: PyTorch nativo, la librería `deblurring-is-solved` (instalable vía pip desde GitHub) y `huggingface_hub` para descarga selectiva; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Metodo | PSNR GoPro (dB) | Tamano | Licencia |
|---|---|---:|---:|---|
| dbis-BSSTNet | BSSTNet (CVPR 2024) | 35,9662 | 175 MB | MIT; BSD-3-Clause |
| dbisf-BSSTNet | BSSTNet (CVPR 2024) | 35,9425 | 42 MB | MIT; BSD-3-Clause |
| dbis-DSTNetPlus-L | DSTNet+ L (TPAMI 2025) | 35,7078 | 56 MB | Apache-2.0 |
| dbis-NAFNet-64 | NAFNet (ECCV 2022) | 33,7103 | 271 MB | MIT |
| dbis-AdaRevD-Btiled | AdaRevD (CVPR 2024) | 34,5014 | 610 MB | No comercial |
| dbis-AdaIR | AdaIR (ICLR 2025) | 28,1216 | 115 MB | MIT |

La comparación relevante es interna a la colección: BSSTNet ofrece el mejor PSNR con un tamaño moderado, DSTNet+ L logra un PSNR cercano con solo 56 MB (y 16 MB en su versión rápida), y NAFNet-64 queda por debajo con un tamaño mayor. No se dispone de comparación con modelos de deblurring externos a este repositorio en la información proporcionada.

## Limitaciones y advertencias

- Licencia heterogénea: los términos difieren por carpeta; 79 de los 374 modelos son solo para uso no comercial y 84 provienen de repositorios sin licencia declarada, por lo que sus autores retienen todos los derechos y solo se comparten para investigación y evaluación. Es obligatorio leer el `LICENSE.md` de cada carpeta antes de usarla.
- Las variantes AdaRevD están bajo Academic Public License no comercial, lo que impide su uso en productos comerciales.
- El rendimiento está medido principalmente en GoPro; la generalización a otros tipos de desenfoque o dominios no está garantizada.
- Las variantes `dbisf-` pierden hasta 0,05 dB de PSNR respecto a los pesos originales, una diferencia relevante solo en contextos de evaluación estricta.
- El repositorio no incluye métricas de latencia, throughput ni consumo de memoria, por lo que el dimensionado de producción debe medirse por cuenta propia.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto ni datos lingüísticos.
- La fecha de creación del repositorio (2026-11-25) es posterior a la de los métodos que reimplementa; conviene verificar la procedencia de los checkpoints de origen mediante el sha256 y el md5 documentados en cada carpeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Illaitar/dbis
- Repositorio de código: https://github.com/illaitar/deblurring-is-solved
- Sitio del benchmark: https://deblurring.io/
- Carpeta dbis-NAFNet-64: https://huggingface.co/Illaitar/dbis/tree/main/dbis-NAFNet-64
- Carpeta dbisf-NAFNet-64: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-NAFNet-64
- Carpeta dbis-BSSTNet: https://huggingface.co/Illaitar/dbis/tree/main/dbis-BSSTNet
- Carpeta dbisf-BSSTNet: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-BSSTNet
- Carpeta dbis-DSTNetPlus-L: https://huggingface.co/Illaitar/dbis/tree/main/dbis-DSTNetPlus-L
- Carpeta dbisf-DSTNetPlus-L: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-DSTNetPlus-L
- Carpeta dbis-Turtle: https://huggingface.co/Illaitar/dbis/tree/main/dbis-Turtle
- Carpeta dbisf-Turtle: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-Turtle
- Carpeta dbis-Concertormer: https://huggingface.co/Illaitar/dbis/tree/main/dbis-Concertormer
- Carpeta dbis-Concertormer-lite: https://huggingface.co/Illaitar/dbis/tree/main/dbis-Concertormer-lite
- Carpeta dbis-AdaIR: https://huggingface.co/Illaitar/dbis/tree/main/dbis-AdaIR
- Carpeta dbis-AdaRevD-B: https://huggingface.co/Illaitar/dbis/tree/main/dbis-AdaRevD-B
- Carpeta dbis-AdaRevD-Btiled: https://huggingface.co/Illaitar/dbis/tree/main/dbis-AdaRevD-Btiled
- Carpeta dbis-RevD-S: https://huggingface.co/Illaitar/dbis/tree/main/dbis-RevD-S
- Carpeta dbisf-AdaRevD-B: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-AdaRevD-B
- Carpeta dbisf-AdaRevD-Btiled: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-AdaRevD-Btiled
- Carpeta dbisf-RevD-S: https://huggingface.co/Illaitar/dbis/tree/main/dbisf-RevD-S
- Carpeta dbis-ALGNet: https://huggingface.co/Illaitar/dbis/tree/main/dbis-ALGNet
- Carpeta dbis-ALGNetTLC: https://huggingface.co/Illaitar/dbis/tree/main/dbis-ALGNetTLC
- Carpeta dbis-ALGNet-RealBlur: https://huggingface.co/Illaitar/dbis/tree/main/dbis-ALGNet-RealBlur
