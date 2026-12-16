# MedMLX/flexible-unet-effnetb2-mlx

## Resumen

FlexibleUNet es un modelo de segmentación de imágenes médicas que detecta y delimita instrumentos quirúrgicos en fotogramas RGB de endoscopia. Lo desarrolla MedMLX, que republica el bundle `endoscopic_tool_segmentation` del consorcio MONAI en formato nativo para MLX, el framework de aprendizaje automático de Apple para sus chips de silicio. La arquitectura combina un encoder EfficientNet-B2 con un decoder U-Net, una combinación clásica para segmentación biomédica de alta resolución.

El modelo resuelve una tarea concreta: generar una máscara a resolución completa que separe el instrumental quirúrgico del tejido circundante en vídeo endoscópico. Su relevancia actual radica en que permite ejecutar inferencia de visión médica en local sobre hardware Apple Silicon mediante Metal, sin depender de GPU dedicadas ni de servicios en la nube, lo que facilita prototipado e investigación en entornos de escritorio.

El checkpoint está pensado para investigación y educación, no está validado para uso clínico y se distribuye bajo licencia Apache-2.0. El repositorio ocupa 0.0 GB y el modelo base es `MONAI/endoscopic_tool_segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlexibleUNet: encoder EfficientNet-B2 + decoder U-Net |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (nativo para Apple Silicon); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentación semántica. El encoder es EfficientNet-B2, que aporta extracción de características con escalado compuesto de profundidad, anchura y resolución; el decoder es una U-Net con conexiones de salto que reconstruye la máscara a resolución completa a partir de los mapas de características multiescala. La combinación EfficientNet + U-Net es habitual en segmentación médica porque equilibra precisión y coste computacional.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con refuerzo o preferencias. El checkpoint es una conversión del bundle `endoscopic_tool_segmentation` de MONAI al runtime MLX; no se documenta un reentrenamiento propio por parte de MedMLX. La innovación técnica destacable es la portabilidad a MLX/Metal, que permite ejecutar el modelo en Apple Silicon de forma nativa.

## Capacidades

- Segmentación de imágenes: genera una máscara binaria a resolución completa del instrumental quirúrgico en fotogramas RGB de endoscopia.
- Procesamiento de imagen RGB: entrada de fotograma endoscópico, salida de máscara de herramienta.
- Inferencia local en Apple Silicon mediante MLX y Metal.
- Integración con la CLI y el servidor MCP de MedMLX para ejecución desde línea de comandos o agentes.
- Uso desde Python mediante el paquete `flexible-unet-mlx`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni tool calling en el sentido de los LLM.
- Capacidades multilingües: no aplica; la documentación está en inglés.

## Casos de uso

- Análisis offline de vídeo quirúrgico: procesar fotogramas extraídos de grabaciones endoscópicas para obtener máscaras de instrumentos y estudiar su trayectoria o tiempo de exposición, aprovechando la inferencia local en un Mac.
- Prototipado de investigación en segmentación médica: usar el modelo como línea base para comparar arquitecturas o para construir pipelines de anotación asistida antes de entrenar modelos propios.
- Herramienta docente: demostrar en un aula o laboratorio cómo funciona una U-Net con encoder EfficientNet sobre datos endoscópicos reales sin infraestructura de GPU.
- Preprocesado para modelos posteriores: generar máscaras de instrumental que sirvan como entrada a clasificadores o modelos de seguimiento en un pipeline de visión por computador.
- Integración en flujos con agentes: exponer la segmentación a través del servidor MCP de MedMLX para que un agente local invoque la herramienta sobre imágenes concretas.
- Evaluación de despliegue en dispositivo: medir latencia y consumo en Apple Silicon para decidir si un caso de uso de visión médica es viable en local frente a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo convolucional de tamaño moderado (encoder EfficientNet-B2), la huella de memoria es reducida, pero no se documenta una cifra concreta.
- GPU recomendadas: Apple Silicon con soporte Metal (el modelo está empaquetado para MLX). No se indican modelos concretos de chip.
- Cabe en consumer GPU: sí en equipos Apple Silicon; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: MLX nativo, paquete `flexible-unet-mlx`, CLI de MedMLX y servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/flexible-unet-effnetb2-mlx | EfficientNet-B2 + U-Net (MLX) | Segmentación de instrumental endoscópico | No aplica | Apache-2.0 | Hugging Face, MLX |
| MONAI/endoscopic_tool_segmentation | EfficientNet + U-Net (PyTorch/MONAI) | Segmentación de instrumental endoscópico | No aplica | No disponible en la información | Hugging Face, MONAI |
| Otros modelos de segmentación médica | No disponible | Segmentación de imagen médica | No aplica | No disponible | No disponible |

El modelo de MedMLX es esencialmente el bundle de MONAI repaquetado para MLX; la diferencia principal es el runtime (Apple Silicon frente a PyTorch). No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación.
- Sesgos conocidos: no disponible; al entrenarse sobre un dataset endoscópico concreto, puede generalizar mal a otras modalidades, anatomías o condiciones de iluminación.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero puede producir máscaras erróneas en fotogramas con oclusión, sangrado, humo quirúrgico o instrumentos poco visibles.
- Limitaciones de idioma: la documentación está en inglés; la tarea es visual, no lingüística.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de no validación clínica debe respetarse en cualquier despliegue sanitario.
- Caveat de producción: el modelo depende de MLX y de Apple Silicon; no hay soporte documentado para otros aceleradores. La inferencia está marcada como `inference: false` en los metadatos de la model card, lo que conviene verificar antes de integrarlo.
- El repositorio tiene tamaño 0.0 GB, lo que sugiere que los pesos pueden descargarse bajo demanda en una revisión fijada; hay que comprobar la disponibilidad de los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx
- Página del modelo: https://medmlx.org/models/flexible-unet-mlx/
- GitHub del modelo: https://github.com/MedMLX/flexible-unet-mlx
- GitHub de MedMLX: https://github.com/MedMLX/medmlx
- Ficheros del repositorio: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/tree/main
- Paper de MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Repositorio original MONAI model-zoo: https://github.com/Project-MONAI/model-zoo
- Pesos originales: https://huggingface.co/MONAI/endoscopic_tool_segmentation/tree/f0416a27d59516d9c1b6bec5181c9c33002c84fa
- Paper U-Net: https://arxiv.org/abs/1505.04597
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Licencia: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/NOTICE
