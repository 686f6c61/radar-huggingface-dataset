# JuggyBob/ema-vfi-small

## Resumen

EMA-VFI Small es un modelo de interpolación de fotogramas (frame interpolation) exportado a formato ONNX con formas dinámicas (opset 17) a partir de los pesos oficiales "ours_small" del proyecto EMA-VFI, desarrollado por el grupo MCG-NJU. El autor de esta exportación es JuggyBob, que la publica como componente de su herramienta PixelForge. No se trata de un modelo de lenguaje: es una red neuronal especializada en visión por computador cuyo objetivo es sintetizar el fotograma intermedio entre dos fotogramas consecutivos de un vídeo.

El modelo resuelve el problema de la conversión de tasa de fotogramas (por ejemplo, pasar de 30 a 60 fps) generando un fotograma en el instante t=0.5 a partir de los fotogramas t y t+1. La arquitectura es una variante "Small" de EMA-VFI basada en atención eficiente, y el export ONNX fija el batch a 1 pero deja dinámicas las dimensiones espaciales H y W (que deben ser múltiplos de 64). El fichero pesa aproximadamente 58,5 MB (0,1 GB de repositorio).

Es relevante para desarrolladores que necesitan un interpolador de fotogramas ligero, portable y ejecutable fuera de PyTorch (por ejemplo con ONNX Runtime), con licencia Apache-2.0 y sin dependencia de frameworks de deep learning pesados. No obstante, la exportación solo soporta el modo punto medio (2x), lo que limita su uso a conversiones de tasa de fotogramas fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EMA-VFI Small (variante de atención eficiente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (export en float32) |
| Idiomas soportados | no aplica (modelo de vídeo, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, formas dinámicas en H y W, batch fijo a 1) |

## Arquitectura y entrenamiento

EMA-VFI Small es una red de interpolación de fotogramas basada en atención eficiente, según se describe en la model card. La exportación es una conversión directa de los pesos oficiales "ours_small" del proyecto EMA-VFI de MCG-NJU; el autor indica explícitamente que no se realizó entrenamiento, ajuste fino ni modificación de pesos. Por tanto, las características de entrenamiento (número de tokens o fotogramas, composición del dataset, uso de RLHF/DPO u otras técnicas) corresponden al proyecto upstream y no se detallan en la información disponible.

La innovación técnica relevante de esta publicación es la exportación a ONNX con formas dinámicas: la entrada es un tensor float32 NCHW de forma [1, 6, H, W] (los dos fotogramas concatenados en el eje de canales) y la salida es [1, 3, H, W] (el fotograma intermedio). H y W son ejes dinámicos, pero deben ser múltiplos de 64, de modo que el consumidor debe rellenar (pad) y recortar (crop) según sea necesario. El batch está fijado a 1 y solo se soporta el instante t=0.5 (modo punto medio). El fichero ONNX tiene un tamaño de 58.503.505 bytes y un SHA-256 documentado en la model card.

## Capacidades

- Interpolación de fotogramas de vídeo: genera el fotograma intermedio (t=0.5) entre dos fotogramas consecutivos.
- Conversión de tasa de fotogramas 2x (por ejemplo, de 30 a 60 fps o de 24 a 48 fps).
- Ejecución portable mediante ONNX Runtime y otros motores compatibles con ONNX opset 17.
- Entrada con resolución espacial dinámica (H y W múltiplos de 64), lo que permite procesar distintos formatos previo padding y recorte.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión de alto nivel, audio ni otras capacidades generativas de texto.

## Casos de uso

- Conversión de vídeo de 30 a 60 fps: el modelo sintetiza el fotograma intermedio de cada par consecutivo, duplicando la tasa de fotogramas con una calidad superior a la interpolación lineal o de duplicación de fotogramas.
- Restauración de vídeo de baja tasa: en material antiguo o grabado a 24 fps, se puede interpolar para suavizar el movimiento antes de la reproducción o el reescalado.
- Postproducción y edición: generación de fotogramas intermedios para cámara lenta (slow motion) sin necesidad de grabar a alta velocidad, procesando los pares de fotogramas con ONNX Runtime.
- Integración en pipelines de vídeo en producción: al ser un modelo ONNX de ~58 MB, puede desplegarse en servidores sin GPU dedicada o en entornos con ONNX Runtime, dentro de flujos de transcodificación automatizados.
- Herramientas de escritorio y aplicaciones de edición: la portabilidad de ONNX permite integrar la interpolación en aplicaciones nativas o web (por ejemplo, mediante ONNX Runtime Web) sin depender de PyTorch.
- Procesamiento por lotes de archivos de vídeo: el modelo se puede invocar fotograma a fotograma sobre pares consecutivos para aumentar la fluidez de bibliotecas de vídeo completas.
- Prototipado e investigación en interpolación de fotogramas: sirve como referencia exportada y reproducible de EMA-VFI Small para comparar con otras técnicas de interpolación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un fichero ONNX de ~58 MB en float32, el modelo es muy ligero y puede ejecutarse en CPU o en GPU con poca memoria, aunque el consumo real depende de la resolución de entrada.
- GPU recomendadas: no disponible en la información proporcionada; por su tamaño, es plausible su ejecución en GPU de gama consumer, pero no se confirma.
- ¿Cabe en GPU consumer? No confirmado en la información disponible; el tamaño del modelo (~58 MB) sugiere que sí, pero no se aportan datos de memoria ni de latencia.
- Opciones de despliegue: ONNX Runtime (formato nativo), y cualquier motor compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EMA-VFI Small (esta exportación) | Interpolación de fotogramas, ONNX | no disponible | no aplica | Apache-2.0 | Hugging Face (ONNX) |
| EMA-VFI oficial (MCG-NJU) | Interpolación de fotogramas, PyTorch | no disponible | no aplica | Apache-2.0 | GitHub (código y pesos) |
| Otras variantes de EMA-VFI (p. ej. Base) | Interpolación de fotogramas | no disponible | no aplica | Apache-2.0 | GitHub (upstream) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta el modo punto medio (t=0.5); no permite interpolar en otros instantes de tiempo, lo que limita su uso a conversiones 2x.
- El batch está fijado a 1, por lo que no admite procesamiento por lotes en una sola inferencia.
- H y W deben ser múltiplos de 64; es necesario aplicar padding y recorte, lo que añade complejidad al pipeline.
- La entrada debe ser un tensor BGR float32 NCHW con los dos fotogramas concatenados en el eje de canales; un formato incorrecto provocará errores o resultados degradados.
- Es una exportación directa sin ajuste fino; la calidad depende enteramente de los pesos upstream de EMA-VFI Small.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni razonamiento, por lo que no debe evaluarse con benchmarks de LLM.
- Riesgo de artefactos en escenas con oclusiones, movimientos rápidos o cambios de iluminación, inherente a la interpolación de fotogramas; no se documentan sesgos específicos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del proyecto upstream EMA-VFI para confirmar compatibilidad y atribución.
- No se han publicado métricas de calidad (PSNR, SSIM, VFIPS) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/JuggyBob/ema-vfi-small
- Repositorio upstream EMA-VFI: https://github.com/MCG-NJU/EMA-VFI
- Proyecto PixelForge (consumidor): https://github.com/JuggyBob/PixelForge
