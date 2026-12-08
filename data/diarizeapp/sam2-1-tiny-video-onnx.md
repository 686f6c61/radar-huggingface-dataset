# diarizeapp/sam2.1-tiny-video-onnx

## Resumen

SAM 2.1 Tiny Video Segmentation ONNX es una exportación a formato ONNX del modelo de segmentación de vídeo facebook/sam2.1-hiera-tiny, publicada por el usuario diarizeapp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los grafos de inferencia del SAM 2.1 original al formato ONNX, divididos en cinco artefactos independientes que cubren el codificador visual, la atención y el codificador de memoria, el decodificador de máscaras y la codificación posicional temporal. El objetivo es permitir la ejecución del modelo fuera del ecosistema PyTorch nativo, con onnxruntime como motor de inferencia.

El modelo hereda la arquitectura Hiera-Tiny del SAM 2.1 de Meta, un transformer jerárquico pensado para segmentación de imágenes y vídeo con propagación temporal de máscaras a través de una memoria. La segmentación de vídeo de SAM 2.1 permite introducir prompts (puntos, cajas o máscaras) sobre un fotograma y propagar la máscara a lo largo del clip gracias al banco de memoria. La variante Tiny es la más ligera de la familia, lo que la hace apta para despliegues con recursos limitados.

La relevancia de esta ficha radica en su carácter práctico: es un artefacto de despliegue, no un modelo con benchmarks propios. El repositorio ocupa 0,2 GB y está pensado para la resolución automática de modelos según el hardware dentro de la herramienta `diarize`. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiera-Tiny (SAM 2.1), transformer jerárquico con memoria temporal para vídeo |
| Parametros totales | no disponible (variante Tiny de SAM 2.1; el dato exacto no figura en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa fotogramas y un banco de memoria temporal, no texto) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible (modelo de segmentación visual, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (vision_encoder.onnx, memory_attention.onnx, memory_encoder.onnx, mask_decoder.onnx, pointer_tpos.onnx) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de facebook/sam2.1-hiera-tiny. La arquitectura subyacente es Hiera, un transformer jerárquico con atención por ventanas que reduce el coste computacional frente a los ViT planos, diseñado específicamente para segmentación. Sobre el codificador visual, SAM 2.1 incorpora un mecanismo de memoria que condiciona la predicción del fotograma actual con las máscaras y features de fotogramas anteriores, lo que permite el seguimiento de objetos en vídeo. El repositorio separa ese pipeline en cinco grafos ONNX: `vision_encoder.onnx` (extracción de features por fotograma), `memory_attention.onnx` y `memory_encoder.onnx` (acondicionamiento y codificación del banco de memoria), `mask_decoder.onnx` (decodificación de máscaras guiada por prompts) y `pointer_tpos.onnx` (codificación posicional temporal).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de alineación como RLHF. Esos datos corresponden al modelo original de Meta y no se reproducen en esta exportación. La innovación técnica de este artefacto es la división en grafos independientes, que permite ejecutar cada etapa por separado en onnxruntime y facilita la resolución de modelos según el hardware dentro de la herramienta `diarize`.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas o máscaras iniciales.
- Segmentación y seguimiento de objetos en vídeo mediante propagación de máscaras a través del banco de memoria temporal.
- Generación de máscaras de alta calidad por objeto, con soporte de múltiples objetos simultáneos.
- Ejecución en onnxruntime, lo que permite despliegue en CPU y GPU sin dependencia de PyTorch.
- Integración en pipelines de resolución automática de modelos según el hardware (caso de uso declarado por el autor en `diarize`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente visual.

## Casos de uso

- Edición de vídeo asistida: el modelo permite aislar y seguir a una persona u objeto a lo largo de un clip para aplicar efectos, recortes o correcciones de color por máscara, gracias a la propagación temporal del banco de memoria.
- Rotoscopia automatizada: sustituye el trabajo manual de recortar elementos fotograma a fotograma; se introduce un prompt en el primer fotograma y el modelo propaga la máscara.
- Vídeo vigilancia y análisis de escenas: seguimiento de objetos o personas en secuencias grabadas para conteo o análisis de trayectorias, ejecutable en onnxruntime sobre hardware modesto.
- Segmentación en aplicaciones móviles o de escritorio: al estar en ONNX y ser la variante Tiny, puede integrarse en apps que no pueden cargar un runtime de PyTorch completo.
- Preprocesado para pipelines de visión: generar máscaras que alimenten etapas posteriores (reconocimiento, matting, sustitución de fondo) en un flujo de producción.
- Investigación en segmentación: servir como referencia ligera y reproducible para comparar exportaciones ONNX frente a la implementación nativa de SAM 2.1.
- Automatización de flujos con `diarize`: el autor declara su uso para la resolución automática de modelos según el hardware disponible en esa herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de IoU, velocidad ni comparativas con el modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser la variante Tiny y ocupar el repo 0,2 GB, la huella es reducida, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas. Por tamaño, es plausible su ejecución en GPUs consumer, pero no hay dato confirmado.
- ¿Cabe en GPU consumer? Probable por el tamaño del artefacto, pero no confirmado en la información proporcionada.
- Opciones de despliegue: onnxruntime (CPU o GPU) es el motor previsto; los cinco grafos ONNX se ejecutan por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/sam2.1-tiny-video-onnx | no disponible (Tiny) | no aplica (visión) | ONNX | Apache 2.0 | Hugging Face |
| facebook/sam2.1-hiera-tiny | no disponible (Tiny) | no aplica (visión) | PyTorch (safetensors) | Apache 2.0 | Hugging Face |
| SAM 2.1 variantes mayores (base/large) | mayores que Tiny | no aplica (visión) | PyTorch | Apache 2.0 | Hugging Face |

La comparación se limita al modelo base del que deriva y a las variantes de mayor tamaño de la misma familia; no se dispone de datos de benchmarks para contrastar rendimiento.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo entrenado de forma independiente: su comportamiento depende del modelo base facebook/sam2.1-hiera-tiny.
- No se han publicado benchmarks ni métricas de calidad en el repositorio; no hay evidencia de que la exportación ONNX reproduzca exactamente los resultados del modelo original.
- La variante Tiny es la de menor capacidad de la familia; la precisión en objetos pequeños o escenas complejas será inferior a la de variantes mayores.
- El modelo es puramente visual: no procesa texto ni idiomas, por lo que las etiquetas de idioma no aplican.
- Riesgo de deriva temporal en vídeos largos: la propagación por memoria puede acumular errores en secuencias extensas.
- No hay información sobre sesgos; al ser un modelo de segmentación, los sesgos potenciales provendrían de los datos de entrenamiento del modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/sam2.1-tiny-video-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Perfil del autor: https://huggingface.co/diarizeapp
