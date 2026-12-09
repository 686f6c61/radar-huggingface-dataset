# Boni98/videoslopdetection

## Resumen

Video AI Slop Detection es un detector de vídeo basado en perceptores de Meta (PE-AV Large) afinado para clasificar contenido audiovisual generado por IA de bajo esfuerzo, el denominado "AI slop". El modelo lo publica el desarrollador Boni98 (Diego Bonilla) como artefacto de inferencia del proyecto Video-AI-Slop-Detection, y combina un codificador audiovisual grande con sondas de clasificación calibradas sobre las representaciones que produce el encoder.

El repositorio no contiene un modelo entrenado desde cero, sino dos variantes de inferencia: una rama que empaqueta el encoder PE-AV Large de Meta junto con los parámetros de sonda del proyecto, y otra rama compacta que exporta PE-Core Small a TorchScript FP16 para CUDA, acompañada de EfficientAT para la parte de audio. El repositorio ocupa 9 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es práctica: ofrece un pipeline multimodal (vídeo + audio) listo para usar en una aplicación Gradio que descarga el checkpoint en el primer uso y lo cachea localmente. No se han publicado resultados de benchmarks ni métricas de precisión en la información disponible, por lo que su utilidad debe validarse empíricamente en el dominio objetivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder audiovisual PE-AV Large (Meta) con sonda de clasificación calibrada; variante compacta con PE-Core Small exportado a TorchScript FP16 + EfficientAT (audio) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación por clip, no generativo) |
| Tipos de cuantización | FP16 (exportación TorchScript de la rama PE-Core Small); el encoder PE-AV Large se distribuye en su formato original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (componente EfficientAT bajo MIT) |
| Formato de pesos | safetensors (encoder PE-AV Large), TorchScript FP16 (rama PE-Core Small) |

## Arquitectura y entrenamiento

El modelo se apoya en dos codificadores preentrenados de Meta: PE-AV Large, un encoder audiovisual de gran tamaño, y PE-Core Small (timm/PE-Core-S-16-384), un encoder visual compacto con parches de 16x16 a resolución 384. Sobre las representaciones de estos encoders se ajustan sondas de clasificación específicas del proyecto, con parámetros de scoring calibrados. Para la rama de audio se emplea EfficientAT (MN04), un clasificador de audio eficiente de Florian Schmid bajo licencia MIT.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un clasificador y no en un modelo generativo. La innovación principal es de ingeniería: la exportación de la rama visual compacta a TorchScript FP16 para ejecución en CUDA, lo que reduce requisitos de hardware frente al encoder grande y permite desplegar el detector en GPUs de gama media con una latencia menor.

## Capacidades

- Clasificación de vídeo para detectar contenido generado por IA de baja calidad ("AI slop").
- Clasificación de audio mediante el componente EfficientAT, integrado en el pipeline multimodal.
- Procesamiento conjunto de vídeo y audio a través del encoder PE-AV Large.
- Distribución de dos checkpoints alternativos según el equilibrio entre fidelidad y coste computacional.
- Aplicación Gradio incluida en el repositorio del proyecto para inferencia interactiva con caché local de checkpoints.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo de lenguaje.

## Casos de uso

- Moderación de plataformas de vídeo: filtrar automáticamente clips sospechosos de ser generados por IA antes de la revisión humana, usando la rama PE-AV Large para máxima fidelidad en el análisis conjunto de imagen y sonido.
- Curaduría de datasets de entrenamiento: descartar muestras sintéticas de baja calidad en corpus audiovisuales recolectados de la web, evitando contaminar conjuntos de datos de modelos generativos.
- Investigación sobre detección de contenido sintético: servir como línea base reproducible (Apache 2.0) para comparar con detectores propios en experimentos académicos.
- Despliegue en entornos con GPU limitada: la rama PE-Core Small en TorchScript FP16 permite ejecutar el detector en GPUs de consumo para triaje masivo por lotes.
- Monitorización de feeds de redes sociales: puntuar automáticamente vídeos subidos por usuarios y priorizar los de mayor probabilidad de ser slop para revisión.
- Integración en pipelines de ingestión de contenido: usar la aplicación Gradio o el código del repositorio como servicio interno que descarga el checkpoint en el primer uso y lo cachea, reduciendo el coste de arranque en despliegues repetidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo pesa 9 GB, por lo que la rama PE-AV Large requiere presumiblemente una GPU con al menos 16-24 GB para cargar el encoder en precisión original.
- La rama PE-Core Small exportada a FP16 TorchScript está pensada para ejecución en CUDA y reduce sustancialmente el consumo frente al encoder grande.
- GPU recomendadas: no disponibles; por tamaño, la rama grande encaja en A100/H100 o RTX 4090, y la compacta en GPUs de consumo con soporte CUDA.
- Opciones de despliegue: aplicación Gradio del proyecto, ejecución directa de TorchScript en CUDA y carga del encoder PE-AV Large vía transformers/timm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Video AI Slop Detection (este) | Clasificador audiovisual | no disponible | no aplica | Apache 2.0 | Hugging Face |
| facebook/pe-av-large | Encoder audiovisual base | no disponible | no aplica | Apache 2.0 | Hugging Face |
| timm/PE-Core-S-16-384 | Encoder visual base | no disponible | no aplica | Apache 2.0 | Hugging Face |
| EfficientAT (MN04) | Clasificador de audio | no disponible | no aplica | MIT | GitHub |

No se dispone de modelos comparables específicos de detección de AI slop con métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión, recall ni curvas ROC; el rendimiento real en producción es desconocido.
- Al ser un clasificador binario o de scoring, puede producir falsos positivos sobre vídeo legítimo con estética sintética o filtros intensos.
- El dominio de entrenamiento no está documentado, por lo que la generalización a nuevas plataformas o estilos de generación es incierta.
- Los archivos del modelo no contienen los vídeos fuente; no es posible auditar el dataset original desde el repositorio.
- La licencia Apache 2.0 permite uso comercial del modelo, pero el componente EfficientAT se rige por MIT y conviene conservar su aviso de licencia.
- La rama PE-Core Small está exportada a TorchScript FP16 para CUDA, lo que limita su ejecución a entornos con GPU NVIDIA y puede introducir pérdida de precisión respecto a FP32.
- No soporta idiomas ni texto: cualquier evaluación multilingüe debe hacerse sobre el audio o los subtítulos incrustados en el vídeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Boni98/videoslopdetection
- Repositorio del proyecto: https://github.com/diegobonilla98/Video-AI-Slop-Detection
- Encoder base PE-AV Large: https://huggingface.co/facebook/pe-av-large
- Encoder base PE-Core Small: https://huggingface.co/timm/PE-Core-S-16-384
- EfficientAT: https://github.com/fschmid56/EfficientAT
