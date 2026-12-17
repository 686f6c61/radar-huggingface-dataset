# fastforks/rife-4-25-lite-fp16

## Resumen

`fastforks/rife-4-25-lite-fp16` es una conversión a safetensors en precisión mixta FP16/FP32 del checkpoint `flownet.pkl` del proyecto Practical-RIFE (versión 4.25 lite), una red neuronal de interpolación de fotogramas (frame interpolation) desarrollada por hzwer y colaboradores. El modelo original estima el flujo óptico entre dos imágenes consecutivas y sintetiza fotogramas intermedios, una tarea clásica en postproducción de vídeo, generación de contenido a mayor tasa de refresco y pipelines de vídeo generativo.

El trabajo de fastforks no implica reentrenamiento: se limita a extraer el checkpoint oficial, eliminar claves de entrenamiento, plegar 40 escalas residuales en sus pesos y sesgos de convolución en FP32 y redondear a FP16 las partes compatibles. El resultado reduce el tamaño de 24,47 MB a 11,27 MB, lo que disminuye el almacenamiento y la transferencia sin prometer ninguna mejora de velocidad de inferencia.

Es relevante porque demuestra el patrón de conversión reproducible (scripts y hashes SHA-256 públicos) para llevar modelos de visión de pequeño tamaño a formatos safetensors consumibles por runners CUDA en FP16, algo útil en despliegues ligeros de interpolación en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para estimación de flujo óptico e interpolación de fotogramas (Practical-RIFE 4.25 lite) |
| Parametros totales | No disponible (checkpoint de 24,47 MB en origen; 11,27 MB tras conversión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 mixto con capas residuales plegadas en FP32; checkpoint original en precisión completa |
| Idiomas soportados | No aplica (modelo de imagen/vídeo) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16/FP32 mixto); origen en `.pkl`/`.pth` |

## Arquitectura y entrenamiento

Practical-RIFE es una arquitectura de interpolación de fotogramas basada en estimación de flujo óptico con refinamiento iterativo. El checkpoint `flownet.pkl` corresponde a la variante lite de la versión 4.25. La conversión de fastforks no modifica la arquitectura: extrae `train_log/flownet.pkl` del archivo oficial, elimina las claves usadas solo durante el entrenamiento y pliega 40 escalas residuales en los pesos y sesgos de convolución en FP32 antes de redondear a FP16.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicó RLHF o DPO, ya que el modelo no es de lenguaje. La validación realizada por el autor de la conversión compara el checkpoint original cargado en CUDA FP16 con la copia convertida en dos modos: modo portable (158 tensores, 1 llamada golden, 5 muestras DAVIS) y modo kernels (164 tensores, 2 llamadas golden, 5 muestras DAVIS), con resultados idénticos en cada modo comparado consigo mismo sobre una RTX 5060 Ti.

## Capacidades

- Interpolación de fotogramas entre dos imágenes consecutivas mediante estimación de flujo óptico.
- Generación de fotogramas intermedios para aumentar la tasa de refresco de vídeo.
- Procesamiento de vídeo en pipelines CUDA en precisión half (FP16) mediante el runner de FastForks.
- Ejecución en modo portable o modo kernels según el runner seleccionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Postproducción de vídeo a mayor tasa de refresco: el modelo sintetiza fotogramas intermedios entre dos frames consecutivos, permitiendo convertir material grabado a 30 fps en 60 fps o 120 fps sin recaptura.
- Cámara lenta (slow motion) sintética: a partir de vídeo a 24 o 30 fps se generan frames intermedios para obtener reproducción fluida a velocidades reducidas, útil en edición deportiva o publicitaria.
- Restauración de vídeo antiguo de baja tasa de fotogramas: se interpola entre frames para suavizar el movimiento antes de un reescalado o remasterizado.
- Pipelines de vídeo generativo: se emplea como módulo de interpolación entre keyframes producidos por modelos de difusión de vídeo, reduciendo el número de frames que debe generar el modelo generativo.
- Despliegue en hardware de gama media: con 11,27 MB en FP16, el checkpoint cabe holgadamente en cualquier GPU consumer y puede ejecutarse en tarjetas como la RTX 5060 Ti usada en la validación, lo que facilita integraciones en tiempo real.
- Procesamiento por lotes en servidores CUDA: el modo kernels (164 tensores) está pensado para runners con kernels optimizados, adecuado para procesar secuencias de vídeo completas en batch.
- Investigación en flujo óptico: sirve como referencia reproducible para comparar conversiones FP16 frente al checkpoint original en precisión completa sobre el conjunto DAVIS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional entre el checkpoint original en CUDA FP16 y la copia convertida (tensores, llamadas golden y 5 muestras DAVIS idénticas en cada modo comparado consigo mismo sobre una RTX 5060 Ti). No se reportan métricas como PSNR, SSIM ni LPIPS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint pesa 11,27 MB en FP16, por lo que el consumo de memoria es mínimo y dominado por los búferes de imagen de entrada y salida.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con CUDA.
- Opciones de despliegue: runner CUDA half-precision de FastForks (modos portable y kernels). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor indica explícitamente que la reducción de tamaño no implica mejora de velocidad de inferencia.
- Entorno probado: torch 2.14.1+cu130, safetensors 0.8.0 y NumPy 2.5.4.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rife-4-25-lite-fp16 | Interpolación de fotogramas (Practical-RIFE 4.25 lite) | 11,27 MB | FP16/FP32 mixto | MIT | Hugging Face (fastforks) |
| Practical-RIFE 4.25 lite original | Interpolación de fotogramas | 24,47 MB | Precisión completa | MIT | GitHub hzwer/Practical-RIFE |
| Otras variantes de Practical-RIFE (4.x) | Interpolación de fotogramas | No disponible | No disponible | MIT | GitHub hzwer/Practical-RIFE |

No se dispone de datos de benchmarks comparativos frente a alternativas como FILM, DAIN o Super SloMo en la información proporcionada.

## Limitaciones y advertencias

- La conversión a FP16 puede introducir pérdida de precisión numérica frente al checkpoint original; el autor recomienda usar el checkpoint original cuando se requiera precisión completa.
- La reducción de tamaño no conlleva ninguna aceleración de inferencia; no debe esperarse mejora de latencia por usar esta copia.
- El modelo está pensado exclusivamente para interpolación de fotogramas; no es un modelo de lenguaje y no ofrece generación de texto, código ni razonamiento.
- No hay información sobre sesgos, dominios de entrenamiento ni comportamiento en escenas con oclusiones severas, movimiento no rígido o cambios de iluminación.
- La licencia MIT permite uso comercial, pero el proyecto original Practical-RIFE debe citarse y respetarse según su propia licencia.
- El repositorio en Hugging Face muestra 0 descargas y 0 likes y un tamaño de repo de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que las métricas no se han actualizado.
- La fecha de creación indicada (2026-12-17) es futura respecto a la información habitual; conviene verificar la integridad del repositorio y el SHA-256 esperado del archivo safetensors antes de usarlo en producción.
- Requiere el runner CUDA half-precision de FastForks; no es un checkpoint utilizable directamente con frameworks estándar sin adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rife-4-25-lite-fp16
- Repositorio Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- Pesos originales (Google Drive): https://drive.usercontent.google.com/download?id=1zlKblGuKNatulJNFf5jdB-emp9AqGK05&export=download&confirm=t
- Herramientas de conversión FastForks: https://github.com/kleinicke/fastforks/tree/b8bd34908/tools
- Configuración con `base_model_sha256`: https://huggingface.co/fastforks/rife-4-25-lite-fp16/blob/main/config.json
