# arvin-samuel-a/dlp-w11-depth-estimation

## Resumen
Modelo de estimación de profundidad monocular derivado de Depth Anything Large (LiheYoung/depth-anything-large-hf), afinado por el usuario arvin-samuel-a para el reto Kaggle de la semana 11 del curso DLP del IITM. Su particularidad es que aborda escenas degradadas (baja iluminación y ruido) aprovechando información temporal: además de la imagen actual, la red recibe como canales adicionales los mapas de profundidad normalizados de los fotogramas etiquetados más cercanos del mismo vídeo (anterior y siguiente).

La arquitectura es un ViT grande (Depth Anything) con un codificador de parches ampliado para aceptar 5 canales en lugar de 3, más un pequeño U-Net residual a resolución completa que fusiona la predicción con los mapas temporales. El repositorio pesa 4,0 GB e incluye pesos en safetensors, `config.json` y un clasificador JSON de fotogramas casi duplicados (`dup.json`) que mezcla la salida hacia la profundidad de un fotograma etiquetado casi idéntico.

Es relevante como ejemplo de adaptación de un modelo de profundidad estándar a un dominio degradado mediante fusión temporal, aunque su alcance es académico y su uso en producción requeriría revisar la dependencia de fotogramas vecinos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Depth Anything Large) con patch embedding de 5 canales y U-Net residual a resolución completa |
| Parametros totales | 336.189.730 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model*.safetensors`, promediados) + `config.json` + `dup.json` |

## Arquitectura y entrenamiento
El modelo parte de Depth Anything Large (`LiheYoung/depth-anything-large-hf`), un ViT de aproximadamente 336 M de parámetros con cabecera DPT para predicción densa de profundidad. Sobre esa base se modifica el patch embedding para admitir dos canales extra correspondientes a los mapas de profundidad min-max normalizados de los fotogramas etiquetados anterior y siguiente del mismo flujo de vídeo. Además, se añade una pequeña U-Net residual a resolución completa que combina la predicción del backbone con esos mapas temporales, implementada en `DepthNet` dentro de los notebooks del curso.

El ajuste fino se realizó para el reto Kaggle de la semana 11 del curso DLP del IITM, orientado a imágenes con baja iluminación y ruido. El repositorio incluye `dup.json`, un clasificador de fotogramas casi duplicados basado en árboles de gradient boosting en JSON plano que, en inferencia, mezcla la predicción hacia la profundidad de un fotograma etiquetado casi idéntico. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de profundidad).

## Capacidades
- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Fusión temporal opcional: incorpora mapas de profundidad de fotogramas vecinos etiquetados como canales adicionales.
- Detección de fotogramas casi duplicados mediante el clasificador JSON `dup.json` para mezclar predicciones.
- Diseñado específicamente para escenas degradadas (baja luz, ruido).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso
- Reconstrucción de profundidad en vídeo con poca luz: el modelo usa los mapas de profundidad de fotogramas vecinos etiquetados para estabilizar la predicción en escenas oscuras o ruidosas, algo útil en vigilancia nocturna o conducción con iluminación pobre.
- Procesado de vídeo académico o de competición: encaja en pipelines de retos Kaggle o investigación donde se dispone de fotogramas etiquetados dispersos y se quiere propagar profundidad al resto.
- Análisis de escenas degradadas en robótica de interior: permite estimar profundidad en entornos con iluminación deficiente si se cuenta con mapas de referencia cercanos.
- Reconstrucción 3D aproximada a partir de secuencias: al mantener coherencia temporal entre fotogramas, la salida es más estable para generar nubes de puntos o mapas de disparidad.
- Filtrado de fotogramas casi duplicados: el clasificador `dup.json` puede reutilizarse para descartar o mezclar fotogramas redundantes en pipelines de vídeo.
- Investigación sobre fusión temporal en modelos de profundidad: sirve como base para estudiar cómo incorporar canales extra en el patch embedding de un ViT de profundidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp32 solo para pesos (336 M de parámetros), más activaciones; en la práctica se recomienda al menos 4-6 GB para imágenes de resolución moderada.
- GPU recomendadas: RTX 3090/4090, A100 o H100 para procesar vídeo a mayor resolución o en lote.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (por ejemplo RTX 3060, RTX 4070) si se ajusta la resolución de entrada.
- Opciones de despliegue: `transformers` con `AutoModelForDepthEstimation` para el backbone; el pipeline completo (`DepthNet` + `dup.json`) requiere cargar el código del curso, ya que no es un pipeline estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arvin-samuel-a/dlp-w11-depth-estimation | 336 M | no aplica | no disponible | Apache-2.0 | Hugging Face |
| LiheYoung/depth-anything-large-hf | ~336 M | no aplica | referencia del backbone | Apache-2.0 | Hugging Face |
| Depth Anything V2 (variantes Large) | ~335 M | no aplica | mejoras publicadas frente a V1 | Apache-2.0 (según variante) | Hugging Face |
| MiDaS / DPT Large | ~345 M | no aplica | referencia clásica | MIT / Apache-2.0 | Hugging Face |

El modelo aquí descrito no mejora necesariamente al backbone original en escenas estándar; su ventaja declarada está en escenas degradadas con apoyo temporal.

## Limitaciones y advertencias
- Depende de mapas de profundidad etiquetados de fotogramas vecinos: sin ellos, el pipeline no funciona como se diseñó.
- El clasificador `dup.json` y la U-Net residual están implementados en código de notebooks del curso, no como pipeline estándar de `transformers`, lo que complica su integración en producción.
- Riesgo de sobreajuste al dataset del reto Kaggle (IITM DLP Week 11); el rendimiento fuera de ese dominio no está documentado.
- No se han publicado métricas ni benchmarks, por lo que no se puede verificar su calidad frente a alternativas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar también la licencia del backbone y del código del curso.
- Sin información sobre sesgos, idiomas ni alucinación (no aplica texto), pero la salida de profundidad puede ser imprecisa en superficies reflectantes, transparentes o con oclusiones severas.

## Enlaces
- Hugging Face: https://huggingface.co/arvin-samuel-a/dlp-w11-depth-estimation
- Modelo base: https://huggingface.co/LiheYoung/depth-anything-large-hf
