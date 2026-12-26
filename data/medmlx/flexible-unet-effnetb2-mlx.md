# MedMLX/flexible-unet-effnetb2-mlx

## Resumen

FlexibleUNet EfficienNet-B2 en MLX es un checkpoint de segmentación de imagen repaquetado por MedMLX a partir del bundle `endoscopic_tool_segmentation` del MONAI Consortium. El modelo segmenta instrumentos quirúrgicos en fotogramas RGB de endoscopia: recibe una imagen y devuelve una máscara a resolución completa del instrumental presente en el campo de visión. La arquitectura combina un decoder U-Net (Ronneberger et al., 2015) con un encoder EfficientNet-B2 (Tan y Le, 2019), siguiendo el esquema FlexibleUNet implementado en MONAI.

El interés inmediato del repositorio es la ejecución nativa en Apple Silicon: los pesos se han convertido al framework MLX para aprovechar Metal en equipos con chips M, sin dependencias de CUDA ni de contenedores pesados. El uso previsto es investigación, docencia y prototipado on-device de análisis de vídeo endoscópico, con despliegue mediante el CLI y el servidor MCP de MedMLX o mediante el paquete `flexible-unet-mlx`.

Se distribuye bajo licencia Apache-2.0, con idioma declarado inglés (etiqueta de metadatos), y el propio autor advierte de que no está validado para uso clínico. El tamaño del repositorio aparece como 0.0 GB en Hugging Face, y no se publican en la model card cifras de parámetros ni de rendimiento cuantitativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlexibleUNet: encoder EfficientNet-B2 + decoder U-Net (CNN, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen; entrada por fotograma) |
| Tipos de cuantizacion | no disponible (pesos nativos en formato MLX; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiqueta de metadatos; el modelo procesa imagen, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos convertidos para Apple Silicon; no se distribuye safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentación semántica de tipo FlexibleUNet. El encoder es un EfficientNet-B2, que aporta extracción jerárquica de características con escalado compuesto de profundidad, anchura y resolución; el decoder es un U-Net con conexiones de salto que reconstruye la máscara a resolución completa de la imagen de entrada. El checkpoint procede del bundle `MONAI/endoscopic_tool_segmentation` del model zoo de MONAI, un paquete de segmentación de instrumental endoscópico. Este repositorio no entrena el modelo: repaqueta los pesos liberados por MONAI en el framework MLX, fijando una revisión concreta del repositorio original.

No se documentan en la información disponible el número de imágenes o fotogramas de entrenamiento, la composición del dataset endoscópico empleado, ni si hubo fases de ajuste fino supervisado adicionales, refuerzo o datos sintéticos. Tampoco se describen innovaciones técnicas propias de MedMLX más allá de la conversión a MLX para ejecución nativa con Metal en Apple Silicon. Los ingredientes arquitectónicos se remiten a los artículos originales de U-Net (arXiv:1505.04597) y EfficientNet (arXiv:1905.11946).

## Capacidades

- Segmentación semántica binaria de instrumental quirúrgico en fotogramas RGB de endoscopia, con máscara de salida a resolución completa.
- Procesamiento de imagen única por invocación: entrada `image_path`, salida de máscara en un directorio de destino.
- Ejecución nativa en Apple Silicon mediante MLX y Metal, sin dependencias CUDA.
- Integración con el CLI de MedMLX y con su servidor MCP para flujos automatizados; también disponible como paquete Python (`flexible-unet-mlx>=0.4.3`, Python 3.13).
- Descarga de pesos atada a una revisión fijada del repositorio de Hugging Face, con opción de descarga manual y paso de la carpeta como `weights_path`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling de propósito general ni capacidades de agentes: es un modelo puramente de visión por computador.
- No se documentan capacidades multimodales adicionales (audio, vídeo continuo, visión-lenguaje) ni modo de razonamiento explícito.

## Casos de uso

- Análisis offline de grabaciones endoscópicas en investigación: el modelo segmenta el instrumental fotograma a fotograma para construir métricas de presencia y cobertura del instrumento en el campo quirúrgico, un paso previo habitual en estudios de destreza y calidad de procedimiento.
- Prototipado on-device en portátiles Mac: al ejecutarse con MLX sobre Metal, permite probar la segmentación en un MacBook sin GPU dedicada ni servidor CUDA, útil para laboratorios con presupuesto reducido.
- Docencia y formación quirúrgica: superponer la máscara predicha sobre el vídeo para señalar la posición del instrumento y contrastarla con la referencia anotada, tal como muestra el ejemplo del propio repositorio.
- Etiquetado asistido de datasets: generar máscaras preliminares que luego se revisan y corrigen manualmente, reduciendo el coste de anotación de nuevos conjuntos endoscópicos propios.
- Integración en pipelines de automatización vía MCP: invocar el servidor MCP de MedMLX desde un agente o script para procesar lotes de imágenes y devolver rutas de máscara, aprovechando la interfaz estandarizada.
- Comparativas de modelos de segmentación: servir como referencia de baseline CNN en estudios que comparen FlexibleUNet con alternativas segmentativas en el mismo conjunto de imágenes endoscópicas.
- Evaluación de portabilidad de pesos: validar el proceso de conversión de un bundle MONAI a MLX como plantilla para portar otros modelos del model zoo a Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de Dice, IoU ni comparativas cuantitativas con otros modelos de segmentación, ni tampoco latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un EfficientNet-B2 con decoder U-Net, el consumo de memoria unificada esperado es modesto (cientos de MB a pocos GB según resolución de entrada y tamaño de lote), pero no hay cifras publicadas.
- GPU recomendadas: Apple Silicon con soporte Metal (chips de la familia M). El repositorio está explícitamente orientado a ejecución nativa en Apple Silicon con MLX; no se documenta ejecución en GPU NVIDIA.
- GPU de consumo: no hay datos publicados de compatibilidad con tarjetas NVIDIA de consumo; el modelo no se distribuye en formatos CUDA (safetensors/GGUF/PyTorch) en este repositorio.
- Opciones de despliegue: paquete Python `flexible-unet-mlx` (Python 3.13, entorno gestionado con `uv`), CLI `medmlx` con extra `segment,mcp`, y servidor MCP de MedMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen MLX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/flexible-unet-effnetb2-mlx | FlexibleUNet (EfficientNet-B2 + U-Net), MLX | no disponible | Imagen RGB de endoscopia | Apache-2.0 | Hugging Face, paquete MLX |
| MONAI/endoscopic_tool_segmentation | FlexibleUNet (EfficientNet-B2 + U-Net), MONAI/PyTorch | no disponible | Imagen RGB de endoscopia | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de segmentación endoscópica | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable(documentada en la propia ficha) es el bundle original de MONAI, del que este repositorio es una conversión: comparten pesos y arquitectura, y difieren en el runtime (MLX/Apple Silicon frente a PyTorch/MONAI). No se dispone de datos de otros segmentadores endoscópicos en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: la model card indica explícitamente que su uso es para investigación y educación. No debe emplearse en decisiones diagnósticas o quirúrgicas sin validación regulatoria propia.
- Dominio restringido: está entrenado para instrumental endoscópico en fotogramas RGB de endoscopia; fuera de ese dominio (otras modalidades médicas, imágenes naturales) el rendimiento no está caracterizado.
- Sesgos y generalización desconocidos: no se documenta la composición del dataset de entrenamiento ni la diversidad de equipos, hospitales o poblaciones, por lo que se desconoce su robustez ante cambios de iluminación, movimiento, sangrado o instrumentales no vistos.
- Riesgo de alucinación visual: como cualquier segmentador, puede predecir máscaras espurias o bordes imprecisos en fotogramas con oclusión, desenfoque de movimiento o bajo contraste.
- Limitaciones de contexto: es un modelo por imagen; el procesamiento de vídeo continuo requiere gestión externa del flujo de fotogramas y no hay memoria temporal.
- Idioma: la etiqueta de idioma es inglés y el modelo no procesa texto, por lo que no ofrece capacidades multilingües.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos (véase NOTICE); los pesos originales son de MONAI y se recomienda citar los artículos de U-Net y EfficientNet, además del artículo de MedMLX.
- Dependencia de plataforma: la ejecución nativa está ligada a Apple Silicon y MLX; el despliegue en Linux con GPU NVIDIA exige recurrir al bundle original de MONAI u otra conversión.
- Revisión fijada de pesos: la descarga automática apunta a una revisión concreta; cambios en el repositorio remoto pueden requerir actualizar la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx
- Archivos del repositorio: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/tree/main
- Licencia: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/NOTICE
- Página del modelo en MedMLX: https://medmlx.org/models/flexible-unet-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Repositorio GitHub del modelo: https://github.com/MedMLX/flexible-unet-mlx
- Documentación de ejecución: https://github.com/MedMLX/flexible-unet-mlx/blob/main/README.md#run
- Artículo de MedMLX (medRxiv): https://doi.org/10.64898/2026.10.28.26366762
- Versión en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Repositorio original (model zoo de MONAI): https://github.com/Project-MONAI/model-zoo
- Pesos originales (MONAI): https://huggingface.co/MONAI/endoscopic_tool_segmentation/tree/f0416a27d59516d9c1b6bec5181c9c33002c84fa
- Artículo U-Net: https://arxiv.org/abs/1505.04597
- Artículo EfficientNet: https://arxiv.org/abs/1905.11946
