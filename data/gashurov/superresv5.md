# GAshurov/SuperResV5

## Resumen

SuperResV5 es un modelo de superresolución de imagen centrado en ilustraciones digitales, desarrollado por Gennadiy Ashurov (City College of New York) y publicado en el repositorio GAshurov/SuperResV5 de Hugging Face. La red duplica el ancho y el alto de la imagen de entrada (factor 2x) y está entrenada sobre arte semirrealista para recuperar detalle perdido por submuestreo y compresión JPEG suave.

El modelo usa una arquitectura convolucional residual de 4.145.539 parámetros (≈4,1 M): doce bloques residuales extraen características a resolución de entrada, PixelShuffle las sobremuestrea y la red predice una corrección sobre una ampliación bicúbica. Es un modelo pequeño, entrenado sobre 900.456 pares de imagen con 25.000 pares de validación, pensado para ejecutarse localmente.

Su relevancia actual es acotada pero concreta: frente a Real-ESRGAN (x2plus) obtiene más PSNR y SSIM en el experimento del autor sobre 100 ilustraciones, con una huella de parámetros muy reducida y un pipeline de PyTorch sencillo. El repositorio tiene pocas señales de comunidad (0 descargas, 0 likes, repositorio sin pesos visibles de momento) y la versión previa SuperResV4 puntuó ligeramente mejor en el mismo test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual con 12 bloques residuales y PixelShuffle; predice corrección sobre ampliación bicúbica |
| Parametros totales | 4.145.539 (≈4,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (image-to-image) |
| Tipos de cuantizacion | no disponible; checkpoint en FP32 con soporte de BF16 en GPU CUDA |
| Idiomas soportados | no aplica (imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors (SuperResV5.safetensors) |

## Arquitectura y entrenamiento

La red es una CNN de restauración. Doce bloques residuales operan a la resolución de entrada y extraen características; una capa PixelShuffle realiza el sobremuestreo 2x y la salida no reconstruye la imagen directamente, sino que predice una corrección sobre una ampliación bicúbica de la entrada. El checkpoint publicado corresponde a los pesos FP32 de la época 10 de entrenamiento.

El entrenamiento se realizó sobre 900.456 pares de imagen con 25.000 pares reservados para validación, usando arte semirrealista con degradaciones de submuestreo y compresión JPEG suave. No se mencionan datos de tokens (no aplica), ni RLHF/DPO, ni técnicas de decodificación especulativa o atención lineal. El autor indica que el modelo usa una arquitectura PyTorch personalizada definida en el repositorio de GitHub, por lo que no es compatible con cargadores estándar de gran arquitectura sin el código del proyecto. Para entradas grandes, el script de inferencia divide la imagen en teselas solapadas por defecto.

## Capacidades

- Superresolución 2x de ilustraciones digitales con arte semirrealista.
- Restauración de detalle perdido por submuestreo y compresión JPEG suave.
- Inferencia image-to-image a partir de una imagen PNG de entrada y un PNG de salida.
- Procesado por teselas solapadas para imágenes grandes.
- Ejecución en CPU (FP32) o en GPU CUDA con soporte BF16.
- No soporta tool calling ni function calling.
- No proporciona razonamiento multi-paso ni capacidades de agente.
- No es un modelo de texto: no hay soporte multilingüe ni de lenguajes naturales.
- No dispone de modo thinking, visión semántica, audio ni detección de objetos.

## Casos de uso

- Restauración de ilustraciones digitales de baja resolución: el modelo está entrenado específicamente sobre arte semirrealista y predice correcciones sobre una base bicúbica, por lo que recupera detalle plano y bordes de personajes o fondos ilustrados a 2x.
- Compensación de degradación por JPEG suave: en ilustraciones que han pasado por redes sociales o almacenamiento con compresión, el entrenamiento con degradaciones de JPEG permite reducir artefactos y recuperar texturas finas.
- Reescalado de assets para artistas: generar versiones 2x de bocetos o ilustraciones antes de usarlas en composición o impresión digital, ejecutando en CPU si no hay GPU disponible.
- Preprocesado en pipelines de publicación de arte: integrar `Inference.py` o su código en un flujo que suba una ilustración en baja resolución y entregue una versión ampliada con el reescalado por teselas.
- Comparación de métodos de restauración en investigación: el proyecto incluye un informe y código que permite replicar la comparación PSNR/SSIM frente a Lanczos y Real-ESRGAN sobre un conjunto propio de 100 ilustraciones.
- Prototipado de modelos de superresolución de tamaño reducido: con 4,1 M de parámetros y un entrenamiento sobre 900.456 pares, sirve como base didáctica o punto de partida para experimentos de restauración en entornos con poca VRAM.
- Procesado por lotes en estaciones de trabajo modestas: al admitir FP32 en CPU y BF16 en CUDA, se puede ejecutar en portátiles sin GPU dedicada para lotes pequeños.

## Benchmarks y rendimiento

Resultados del autor sobre 100 ilustraciones degradadas y restauradas, comparadas con los originales (PSNR y SSIM más altos indican mayor fidelidad):

| Metodo | PSNR (dB) | SSIM | Segundos por imagen |
|---|---:|---:|---:|
| Lanczos | 41.78 | 0.9730 | 0.13 |
| Real-ESRGAN (x2plus) | 35.43 | 0.8071 | 1.91 |
| SuperResV4 | 42.40 | 0.9735 | 0.63 |
| SuperResV5 | 42.21 | 0.9691 | 1.24 |

El autor señala que estos resultados son específicos del conjunto de obras probado y del hardware utilizado. SuperResV5 supera a Real-ESRGAN en ambas medidas de fidelidad, pero SuperResV4 obtuvo puntuaciones ligeramente superiores y fue más rápido en el mismo experimento. No hay datos de hardware en la información proporcionada para esas mediciones de tiempo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4,1 M de parámetros en FP32 el peso de los parámetros ocupa aproximadamente 16,6 MB, por lo que la VRAM queda dominada por las activaciones y el tamaño de las teselas.
- GPU recomendadas: no hay lista del autor; la única indicación es que en una GPU CUDA con soporte BF16 se puede omitir `--device cpu --dtype fp32`.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo moderna (por ejemplo, tarjetas con soporte BF16 de NVIDIA), y el modelo también funciona en CPU.
- Opciones de despliegue: script Python `Inference.py` del repositorio GenAshe/SuperResV5, con `torch`, `torchvision`, `numpy`, `pillow`, `safetensors` y `tqdm`; descarga de pesos con `hf download`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto y aquí no aplican).
- Latencia y throughput: no disponibles con detalle de hardware; la tabla del informe reporta 1,24 segundos por imagen para SuperResV5 en el experimento del autor, cifra que depende del hardware y del tamaño de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto | Rendimiento (PSNR / SSIM en test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SuperResV5 | 4.145.539 | 2x | no aplica | 42.21 dB / 0.9691 | no disponible | Hugging Face + GitHub |
| SuperResV4 | no disponible | 2x | no aplica | 42.40 dB / 0.9735 | no disponible | versión previa del mismo proyecto |
| Real-ESRGAN (x2plus) | no disponible | 2x | no aplica | 35.43 dB / 0.8071 | no disponible en esta ficha | referencia externa citada por el autor |
| Lanczos (interpolación) | no aplica | 2x | no aplica | 41.78 dB / 0.9730 | no aplica | método clásico de reescalado |

No se aportan datos de parámetros, contexto ni licencia para los modelos comparados en la información disponible.

## Limitaciones y advertencias

- Riesgo de invención de detalle: el propio autor advierte que el modelo puede inventar detalles finos que no estaban en la imagen original.
- Dominio restringido: entrenado sobre arte semirrealista digital; no se ha evaluado en fotografías ni en texto, y el autor lo indica explícitamente.
- Rendimiento no superior a la versión previa: SuperResV4 obtiene 42.40 dB / 0.9735 y 0.63 s por imagen, frente a 42.21 dB / 0.9691 y 1.24 s de SuperResV5 en el mismo test.
- Métricas limitadas: PSNR y SSIM se miden sobre un conjunto de 100 imágenes, sin evaluación a mayor escala ni con métricas perceptuales.
- Licencia no disponible: no consta licencia en la información de Hugging Face, lo que impide asumir uso comercial o redistribución.
- Arquitectura personalizada: requiere el código del repositorio GitHub para cargar los pesos, porque la red no es una arquitectura estándar de PyTorch o transformers.
- Repositorio con baja adopción: 0 descargas, 0 likes, tamaño de repositorio 0.0 GB y creación/actualización el 2026-12-31, sin señales de mantenimiento continuado.
- Sesgos conocidos: no hay información sobre sesgos de color, estilo o demografía en la información proporcionada.
- No verificable en otras entradas: no hay datos de robustez frente a ruido fuerte, desenfoque, texto incrustado o imágenes no ilustradas.

## Enlaces

- Hugging Face: https://huggingface.co/GAshurov/SuperResV5
- Pesos: https://huggingface.co/GAshurov/SuperResV5/resolve/main/SuperResV5.safetensors
- Código fuente: https://github.com/GenAshe/SuperResV5
- Informe del proyecto y comparativas visuales: https://github.com/GenAshe/SuperResV5/blob/main/SuperResV5.pdf
