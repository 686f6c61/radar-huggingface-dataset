# fastforks/rife-4-26-fp16

## Resumen

`fastforks/rife-4-26-fp16` es una conversión a precisión mixta FP16/FP32 del checkpoint oficial de Practical-RIFE (versión 4.26), un modelo de interpolación de fotogramas (frame interpolation) desarrollado por hzwer y colaboradores. No es un modelo de lenguaje: es una red neuronal convolucional especializada en generar fotogramas intermedios entre dos imágenes consecutivas de un vídeo, tarea conocida como VFI (video frame interpolation). La conversión la firma el usuario fastforks y se publica bajo licencia MIT.

El propósito de esta versión es puramente de almacenamiento y transferencia: el checkpoint original pesa 24,64 MB y esta copia 11,36 MB, sin reentrenamiento y sin que el autor afirme ninguna mejora de velocidad de inferencia. La conversión elimina claves de solo entrenamiento y pliega 40 escalas residuales en los pesos y sesgos de convolución en FP32 antes del redondeo a FP16. Está pensada para usarse con el runner CUDA de media precisión de FastForks.

Es relevante para desarrolladores que integren interpolación de vídeo en pipelines de postproducción, generación de contenido o aumento de tasa de fotogramas, y que necesiten reducir el tamaño del artefacto descargado manteniendo, según la validación del autor, salidas idénticas a las del checkpoint original en modo FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (Practical-RIFE, con bloques FlowNet y escalas residuales plegadas) |
| Parametros totales | No disponible (el checkpoint ocupa 11,36 MB en FP16/FP32 mixto; el original 24,64 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16/FP32 mixto (safetensors); el checkpoint original en FP32 está disponible por separado |
| Idiomas soportados | No aplica (procesa imágenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (precisión mixta FP16/FP32) |

## Arquitectura y entrenamiento

Practical-RIFE es una variante optimizada de RIFE (Real-time Intermediate Flow Estimation), una arquitectura de interpolación de fotogramas basada en estimación de flujo óptico mediante una red FlowNet y módulos de refinamiento. El modelo estima el flujo bidireccional entre dos fotogramas y sintetiza el fotograma intermedio a partir de ese flujo. La versión 4.26 corresponde a un checkpoint entrenado publicado por el proyecto Practical-RIFE.

Esta copia concreta no ha sido reentrenada. El proceso de conversión documentado por el autor consiste en: extraer `train_log/flownet.pkl` del archivo oficial, aplanar el checkpoint con `flatten_checkpoint.py`, plegar las 40 escalas residuales en los pesos y sesgos de convolución en FP32 con `fold_rife.py`, y convertir a FP16 con `convert_fp16.py`. Se eliminan las claves usadas solo durante el entrenamiento. El SHA-256 esperado del archivo resultante es `4309116139a144ec4a33f4698b6069d48de16fa47a2f3c33aa8bda18e2915fa2`.

La validación del autor compara el checkpoint original cargado en CUDA FP16 con esta copia en un RTX 5060 Ti: en modo portable (158 tensores, 1 llamada golden, 5 muestras DAVIS) y en modo kernels (164 tensores, 2 llamadas golden, 5 muestras DAVIS) se obtuvieron tensores de runner, salidas golden y resultados DAVIS idénticos. Las pruebas comparan cada modo consigo mismo, no entre modos.

## Capacidades

- Interpolación de fotogramas de vídeo: genera uno o varios fotogramas intermedios entre dos imágenes consecutivas.
- Estimación de flujo óptico bidireccional mediante FlowNet.
- Aumento de tasa de fotogramas (por ejemplo, de 30 a 60 fps) sin necesidad de capturar a mayor velocidad.
- Procesamiento de imágenes en CUDA en media precisión (FP16) mediante el runner de FastForks.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión para VFI.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Aumento de tasa de fotogramas en postproducción: interpolar vídeo grabado a 24 o 30 fps para entregar a 60 fps, usando el modelo en CUDA FP16 con el runner de FastForks.
- Cámaras lentas (slow motion): sintetizar fotogramas intermedios para ralentizar secuencias sin recurrir a duplicación de fotogramas.
- Restauración de material de archivo: elevar la fluidez de vídeo antiguo de baja tasa de fotogramas antes de su publicación o reedición.
- Pipelines de generación de vídeo con IA: suavizar transiciones entre fotogramas generados por modelos de difusión de vídeo, reduciendo el efecto de parpadeo o salto entre fotogramas.
- Compresión y transmisión adaptativa: transmitir a menor tasa de fotogramas y reconstruir la tasa original en el receptor mediante interpolación, reduciendo el ancho de banda.
- Prototipado en investigación de VFI: usar esta copia ligera (11,36 MB) para pruebas rápidas de integración en entornos con espacio de almacenamiento o transferencia limitados, dado que el autor confirma resultados idénticos al original en FP16.
- Integración en aplicaciones de edición de vídeo en tiempo real: el modelo es lo bastante pequeño para cargarse en GPU de consumo y procesar fotogramas en un flujo de edición.

## Benchmarks y rendimiento

El autor no publica métricas de calidad (PSNR, SSIM, LPIPS) ni de velocidad en la información disponible. La única validación reportada es de equivalencia funcional: en un RTX 5060 Ti, el checkpoint original en CUDA FP16 y esta copia produjeron tensores de runner, salidas golden y resultados DAVIS idénticos en los modos portable y kernels.

| Modo | Tensores | Llamadas golden | Muestras DAVIS |
|---|---:|---:|---:|
| portable | 158 | 1 | 5 |
| kernels | 164 | 2 | 5 |

No se han publicado resultados de benchmarks de calidad (PSNR/SSIM/LPIPS) ni de throughput en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 11,36 MB en FP16/FP32 mixto, por lo que cabe holgadamente en cualquier GPU con varios GB de VRAM.
- GPU recomendadas: el autor validó en una RTX 5060 Ti; por el tamaño del modelo, cualquier GPU NVIDIA con soporte CUDA es suficiente (RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA CUDA moderna; el requisito real vendrá de la resolución y el número de fotogramas procesados, no del peso del modelo.
- Opciones de despliegue: runner CUDA de media precisión de FastForks (método previsto por el autor); también puede cargarse con PyTorch y safetensors (probado con torch 2.14.1+cu130, safetensors 0.8.0 y NumPy 2.5.4).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica explícitamente que la reducción de tamaño no implica mejora de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/rife-4-26-fp16 | VFI (Practical-RIFE 4.26, FP16/FP32 mixto) | 11,36 MB | MIT | Hugging Face (fastforks) |
| Practical-RIFE 4.26 original | VFI (FP32) | 24,64 MB | MIT | Repositorio oficial de hzwer |
| Otras variantes RIFE (RIFE, RIFE-v4.x) | VFI | No disponible | MIT | Repositorio oficial de hzwer |

No se dispone de datos de rendimiento comparativo (PSNR/SSIM/LPIPS ni velocidad) en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, código o razonamiento.
- La conversión no aporta mejora de velocidad; solo reduce el tamaño en disco y transferencia. Para precisión completa debe usarse el checkpoint original.
- La validación de equivalencia es limitada: 5 muestras DAVIS y comparaciones de cada modo consigo mismo en un único hardware (RTX 5060 Ti); no se reportan métricas de calidad objetivas.
- Requiere el runner CUDA de media precisión de FastForks o una integración compatible con el formato safetensors de precisión mixta; no se garantiza compatibilidad con otros runners sin adaptación.
- La licencia MIT del modelo original permite uso comercial, pero las herramientas de conversión de FastForks están bajo Apache-2.0; conviene revisar ambas licencias antes de redistribuir.
- Riesgo de artefactos en contenido con oclusiones complejas, movimiento rápido o escenas con múltiples objetos, inherente a los métodos de interpolación por flujo óptico; no se documentan análisis de fallos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado por Hugging Face es 0.0 GB, lo que sugiere que el artefacto puede no estar aún subido o indexado correctamente; verificar la integridad del archivo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/rife-4-26-fp16
- Proyecto Practical-RIFE (código y checkpoints oficiales): https://github.com/hzwer/Practical-RIFE
- Sección de modelos entrenados de Practical-RIFE: https://github.com/hzwer/Practical-RIFE#trained-model
- Pesos originales (Google Drive): https://drive.usercontent.google.com/download?id=1gViYvvQrtETBgU1w8axZSsr7YUuw31uy&export=download&confirm=t
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/b8bd34908/tools
