# Dh293/P2I-nuScenes

## Resumen

P2I (π²) es un modelo de registro imagen-nube de puntos (image-to-point-cloud registration) desarrollado por Dh293, que acompaña al artículo *π²: A Simple Framework for 2D-to-3D Registration* presentado en NeurIPS 2026. Dado un par formado por una imagen RGB y una nube de puntos LiDAR no alineada, el modelo predice coordenadas en el sistema de referencia de la cámara para una muestra de puntos y posteriormente recupera la pose rígida mediante alineamiento SVD. Resuelve el problema de estimar la transformación 6-DoF entre una cámara y un sensor LiDAR sin necesidad de calibración manual.

El checkpoint publicado corresponde a los pesos entrenados y evaluados sobre el dataset nuScenes, e incluye el backbone de imagen DINOv2 ViT-S/14 en formato timm. Se trata de un modelo de investigación con un único artefacto de pesos PyTorch (state dict de 290 MB), no de un modelo generativo de lenguaje, por lo que sus capacidades se limitan al registro geométrico entre modalidades.

Su relevancia actual radica en que aborda un problema clásico de calibración y fusión sensorial en conducción autónoma y robótica con un enfoque simple (predicción de coordenadas + SVD) y un rendimiento reportado del 98,009% de registros exitosos sobre el split de validación de nuScenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de imagen DINOv2 ViT-S/14 (timm) con cabecera de predicción de coordenadas en marco de cámara y alineamiento SVD posterior |
| Parametros totales | no disponible (repo de 0,3 GB; state dict de 290 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/registro, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se publica state dict PyTorch en fp32/fp16 según el artefacto) |
| Idiomas soportados | no aplica (modelo de visión y nube de puntos) |
| Licencia | no disponible (el backbone DINOv2 upstream es Apache-2.0; la licencia del checkpoint no se especifica) |
| Formato de pesos | PyTorch state dict (`p2i_nuscenes.pth`) |

## Arquitectura y entrenamiento

El modelo combina un codificador de imagen DINOv2 ViT-S/14, inicializado desde los pesos de timm (`vit_small_patch14_dinov2.lvd142m`), con un módulo que predice coordenadas en el sistema de referencia de la cámara para un conjunto de puntos LiDAR muestreados. La pose rígida final se obtiene resolviendo un problema de alineamiento mediante SVD sobre las correspondencias predichas, lo que evita cabeceras de regresión directa de pose y simplifica el pipeline.

El checkpoint de nuScenes fue seleccionado en la época 92 de un entrenamiento de 100 épocas con la implementación actualizada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del uso de nuScenes, ni si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovación principal es el enfoque de predicción de coordenadas más SVD, que desacopla la estimación de correspondencias de la recuperación de la pose.

## Capacidades

- Registro imagen-a-nube de puntos: estima la transformación rígida entre una imagen RGB y una nube LiDAR no alineada.
- Predicción de coordenadas en marco de cámara para puntos LiDAR muestreados.
- Recuperación de pose 6-DoF mediante alineamiento SVD.
- Evaluación sobre el dataset nuScenes con métricas de error de traslación y rotación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá del registro geométrico.

## Casos de uso

- Calibración automática cámara-LiDAR en vehículos autónomos: el modelo estima la pose relativa entre ambos sensores a partir de un par imagen-nube, sustituyendo procedimientos manuales de calibración con un error medio reportado de 0,588 m y 0,571°.
- Fusión sensorial en pipelines de percepción: integrado en el preprocesado de nuScenes, permite alinear nubes LiDAR al marco de cámara antes de tareas de detección o segmentación 3D.
- Validación de calibraciones existentes: comparar la pose predicha por P2I con la calibración de fábrica para detectar desviaciones o fallos de sensor en flotas de vehículos.
- Robótica móvil con sensores heterogéneos: alinear un LiDAR y una cámara montados en un robot para construir mapas o realizar odometría multimodal.
- Recalibración en línea tras vibraciones o impactos: el modelo puede ejecutarse sobre pares capturados en marcha para corregir derivas de calibración sin intervención humana.
- Investigación en registro 2D-3D: servir como baseline reproducible para comparar nuevos métodos de registro imagen-nube de puntos sobre nuScenes.
- Generación de datos aumentados: usar las poses estimadas para proyectar puntos LiDAR sobre imágenes y generar pares etiquetados para entrenar otros modelos.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre el split de validación de nuScenes (13.158 pares):

| Metrica | Valor |
|---|---|
| Registros exitosos | 12.896 / 13.158 (98,009%) |
| Error medio de traslación | 0,588 m |
| Error medio de rotación | 0,571° |
| Criterio de éxito | traslación < 2 m y rotación < 5° |

No se han publicado en la información disponible resultados comparativos con otros modelos en tablas de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el state dict ocupa 290 MB y el backbone es ViT-S/14, por lo que se espera un consumo moderado (del orden de pocos GB con batch pequeño).
- GPU recomendadas: no especificadas; el comando de evaluación usa `CUDA_VISIBLE_DEVICES=0` con `--eval_batch_size 4`.
- Compatibilidad con GPU de consumo: probable dada la baja huella del backbone ViT-S, aunque no se confirma en la información disponible.
- Opciones de despliegue: ejecución mediante el repositorio oficial (`evaluate.py`) con PyTorch y CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de registro imagen-nube de puntos para establecer una comparativa cuantitativa. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P2I (este modelo) | no disponible (ViT-S/14 + cabecera) | no aplica | 98,009% éxito en nuScenes val | no disponible | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación sin licencia especificada en el repo; verificar términos antes de uso comercial (el backbone DINOv2 upstream es Apache-2.0, pero la licencia del checkpoint no se declara).
- Entrenado y evaluado exclusivamente sobre nuScenes; el rendimiento en otros datasets o dominios (otras cámaras, otros LiDAR, condiciones meteorológicas distintas) no está validado.
- El criterio de éxito es laxo (2 m y 5°), por lo que un 98% de éxito no implica precisión submétrica en todos los casos; el error medio reportado es de 0,588 m.
- Riesgo de fallo en escenarios con poca textura visual, oclusiones severas o nubes LiDAR muy dispersas, no cuantificado en la información disponible.
- No es un modelo generativo: no genera texto, no soporta agentes ni tool calling, y no debe presentarse como tal.
- Requiere el repositorio de código y la preparación de datos paired NumPy con la variable `P2I_NUSCENES_DATA_PATH`; no es un artefacto plug-and-play.
- Sesgos conocidos: no documentados; al depender de nuScenes, puede heredar sesgos de distribución geográfica y de sensores de dicho dataset.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Dh293/P2I-nuScenes
- Pesos: https://huggingface.co/Dh293/P2I-nuScenes/resolve/main/p2i_nuscenes.pth?download=true
- Repositorio del proyecto: https://github.com/DengH293/P2I
- Backbone DINOv2 ViT-S/14 (timm): https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m
- Artículo: *π²: A Simple Framework for 2D-to-3D Registration* (NeurIPS 2026); enlace al paper no disponible en la información proporcionada.
