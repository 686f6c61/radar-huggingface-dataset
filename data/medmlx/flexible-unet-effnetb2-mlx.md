# MedMLX/flexible-unet-effnetb2-mlx

## Resumen

FlexibleUNet (EfficientNet-B2) en formato MLX es un modelo de segmentación de imágenes médicas que detecta instrumental quirúrgico en fotogramas RGB de endoscopia. Lo publica MedMLX, que repaqueta el bundle `endoscopic_tool_segmentation` del consorcio MONAI para ejecutarlo de forma nativa en Apple Silicon mediante el framework MLX y Metal. No es un modelo de lenguaje: es una red convolucional de segmentación semántica binaria (herramienta frente a fondo) que devuelve una máscara a resolución completa.

El modelo combina el decodificador U-Net de Ronneberger et al. (2015) con un codificador EfficientNet-B2 de Tan y Le (2019), una arquitectura estándar en imagen médica por su buena relación precisión/coste computacional. Su relevancia actual es práctica: permite inferencia local en portátiles Mac sin GPU dedicada ni envío de datos clínicos a la nube, algo crítico en un dominio con requisitos de privacidad. La licencia Apache-2.0 y el formato MLX nativo lo hacen útil para prototipado e investigación, aunque el propio autor advierte de que no está validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (decodificador) + EfficientNet-B2 (codificador), CNN fully convolutional |
| Parametros totales | no disponible (EfficientNet-B2 tiene ~9,1 M de parametros; el total del modelo no se indica en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (pesos nativos de Apple MLX); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue el esquema FlexibleUNet de MONAI: un codificador EfficientNet-B2 extrae características multiescala y un decodificador U-Net con conexiones de salto las recombina para producir una máscara de segmentación a resolución completa. La entrada es un fotograma RGB de endoscopia y la salida es una máscara binaria de la herramienta quirúrgica. El repositorio no repite el entrenamiento: es un repaqueteado de los pesos originales de `MONAI/endoscopic_tool_segmentation` (revisión f0416a27) para ejecución en MLX sobre Apple Silicon con Metal.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (número de imágenes, composición, aumento de datos), el procedimiento de optimización ni si hubo ajuste fino adicional. Tampoco se documentan innovaciones técnicas propias más allá de la conversión a MLX y el empaquetado como paquete instalable (`flexible-unet-mlx`) con CLI y servidor MCP.

## Capacidades

- Segmentación binaria de instrumental quirúrgico en fotogramas RGB de endoscopia, con máscara a resolución completa.
- Procesamiento de imagen individual (`image_path` → máscara); no se documenta procesamiento por lotes ni vídeo en streaming.
- Inferencia local en Apple Silicon (Metal) sin dependencia de CUDA ni de servicios en la nube.
- Integración con CLI de MedMLX y servidor MCP para uso desde agentes o herramientas externas.
- No soporta generación de texto, razonamiento, código, tool calling conversacional, visión general ni capacidades multilingües: es exclusivamente un modelo de segmentación de imagen médica.

## Casos de uso

- Investigación en cirugía asistida por ordenador: cuantificar la presencia y posición del instrumental en fotogramas de endoscopia para estudios de seguimiento de herramientas.
- Prototipado de sistemas de navegación quirúrgica: generar máscaras de la herramienta que alimenten módulos de estimación de pose o de detección de fases del procedimiento.
- Anotación asistida de datasets: preetiquetar instrumental en vídeos endoscópicos para acelerar la revisión manual por parte de anotadores.
- Educación y formación médica: superponer la máscara predicha sobre el fotograma para mostrar al residente qué regiones corresponden al instrumento.
- Validación de pipelines en local: ejecutar inferencia en un Mac portátil para comprobar el comportamiento del modelo antes de desplegarlo en un entorno con GPU.
- Integración en flujos con agentes: usar el servidor MCP de MedMLX para que un agente solicite la segmentación de un fotograma y reciba la máscara como resultado.
- Evaluación comparativa de arquitecturas: servir como referencia reproducible de FlexibleUNet/EfficientNet-B2 al comparar con otros modelos de segmentación en el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante Metal; el modelo está empaquetado específicamente para MLX.
- No se documenta VRAM ni memoria unificada mínima; por el tamaño típico de EfficientNet-B2 (decenas de MB de pesos) cabe con holgura en cualquier Mac con Apple Silicon.
- No se documentan requisitos para GPU NVIDIA ni CUDA; el paquete no está orientado a ese entorno.
- Despliegue: paquete Python `flexible-unet-mlx>=0.4.2` (Python 3.13), CLI `medmlx run flexible-unet` y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexibleUNet EfficientNet-B2 (MLX) | Segmentación de imagen (CNN) | no disponible | no aplica | Apache-2.0 | Hugging Face, MLX |
| MONAI `endoscopic_tool_segmentation` (original) | Segmentación de imagen (CNN) | no disponible | no aplica | Apache-2.0 | Hugging Face, PyTorch |
| Otros modelos de segmentación endoscópica | no disponible | no disponible | no aplica | no disponible | no disponible |

La comparación relevante es con el bundle original de MONAI, del que este repositorio es una conversión a MLX: mismos pesos y arquitectura, distinto runtime (MLX/Metal frente a PyTorch). No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es para investigación y educación y que no está validado para uso clínico; no debe usarse en decisiones diagnósticas o quirúrgicas reales.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en un dominio acotado (endoscopia) su generalización a otras modalidades de imagen médica es incierta.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí puede producir máscaras incorrectas en condiciones de iluminación, oclusión o instrumentos no vistos durante el entrenamiento.
- Limitación de idioma: la etiqueta es `en`, aunque el modelo no procesa texto; no hay implicaciones multilingües.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero la advertencia de "no validado para uso clínico" debe respetarse en producción sanitaria.
- Dependencia de plataforma: el paquete MLX está pensado para Apple Silicon; no se ofrece soporte documentado para CUDA ni para CPU de otros fabricantes.
- No se documentan requisitos de cuantización ni opciones de compresión; el despliegue en dispositivos con memoria muy limitada no está cubierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx
- Página del modelo en MedMLX: https://medmlx.org/models/flexible-unet-mlx/
- Guía de inicio de MedMLX: https://medmlx.org/get-started/
- GitHub del proyecto: https://github.com/MedMLX/flexible-unet-mlx
- Paquete MedMLX: https://github.com/MedMLX/medmlx
- Modelo base (MONAI): https://huggingface.co/MONAI/endoscopic_tool_segmentation
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Paper U-Net: https://arxiv.org/abs/1505.04597
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/LICENSE
- Avisos legales: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/NOTICE
