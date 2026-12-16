# Linwei-Chen/FreqFusion

## Resumen

FreqFusion es un módulo de fusión de características consciente de la frecuencia, publicado en TPAMI 2024, que se integra en arquitecturas de predicción densa (detección de objetos, segmentación semántica, de instancias y panóptica). Lo desarrolla Linwei-Chen y su equipo, y su objetivo es corregir uno de los problemas clásicos del upsampling en redes convolucionales: la inconsistencia de características dentro de un mismo objeto y la pérdida de detalle en los bordes. La idea central es separar la información de alta y baja frecuencia y aplicar una reasignación adaptativa similar a CARAFE, de modo que la interpolación respete las fronteras de los objetos.

No es un modelo generativo ni un LLM: es un componente de visión por computador que se inserta en el cuello (neck) de detectores como Faster R-CNN, Mask R-CNN y Panoptic FPN, o en el decodificador de píxeles de Mask2Former. El repositorio de Hugging Face distribuye la implementación PyTorch (`pip install freqfusion`) y nueve checkpoints de red completa entrenados sobre COCO y ADE20K, con resultados que van de 39,5 Box AP a 44,1 PQ y de 55,7 a 57,0 mIoU según backbone.

Su relevancia actual radica en que ofrece una mejora plug-and-play sobre detectores y segmentadores estándar sin cambiar el backbone ni el pipeline de entrenamiento, y además permite usar el bloque de fusión de forma aislada sin depender de MMCV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulo de fusión de características consciente de la frecuencia (inspirado en CARAFE) integrado en Faster R-CNN, Mask R-CNN, Panoptic FPN y Mask2Former |
| Parametros totales | No disponible (depende del backbone: R50/R101, Swin-B/Swin-L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints en FP32 `.pth`) |
| Idiomas soportados | zh, en (etiquetas de la model card; no aplica a la tarea de visión) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pth` (state_dict para MMDetection, `model` para Mask2Former) |

## Arquitectura y entrenamiento

FreqFusion es un bloque de upsampling y fusión que opera sobre pares de mapas de características de distinta resolución. A diferencia de una interpolación bilineal o de un CARAFE estándar, descompone la señal en componentes de alta y baja frecuencia, genera un mapa de pesos de reasignación (kernel adaptativo) guiado por esa separación y recombina ambas ramas para producir una característica de alta resolución con bordes nítidos e interior homogéneo. El módulo devuelve tres tensores: la máscara de pesos, la rama de alta frecuencia y la rama de baja frecuencia.

El entrenamiento se realizó sobre los pipelines originales de MMDetection (COCO, 1x schedule) y Mask2Former (ADE20K, 160k iteraciones, resolución 640). Los checkpoints publicados corresponden a los registros de entrenamiento originales: Faster R-CNN R50 alcanza 39,5 Box AP y R101 41,1 Box AP; Mask R-CNN R50 llega a 36,0 Mask AP y R101 a 37,3 Mask AP; Panoptic FPN R50 obtiene 42,7 PQ y R101 44,1 PQ; Mask2Former con Swin-B logra 55,7 mIoU y con Swin-L 57,0 mIoU. Existe una variante de Panoptic FPN R101 con `model.neck.feature_resample_norm=False` que reporta 44,0 PQ. El autor advierte que estos valores provienen de los logs de entrenamiento y no se han re-ejecutado las evaluaciones completas de COCO o ADE20K.

La verificación de los pesos se hizo con RTX 3090, PyTorch 1.11.0+cu113, MMCV 1.5.0 y `freqfusion==0.1.0`, comparando capa por capa en FP32 contra los ficheros de entrenamiento originales; los nueve ficheros contienen 5.843 tensores en total.

## Capacidades

- Detección de objetos en imágenes (Faster R-CNN con backbones ResNet-50 y ResNet-101).
- Segmentación de instancias (Mask R-CNN R50/R101).
- Segmentación panóptica (Panoptic FPN R50/R101).
- Segmentación semántica (Mask2Former con Swin-B y Swin-L sobre ADE20K).
- Uso del bloque FreqFusion de forma aislada como capa de upsampling/fusión en cualquier red convolucional, sin necesidad de MMCV.
- Sustitución directa de CARAFE en arquitecturas existentes.
- No dispone de tool calling, agentes, razonamiento multi-paso, multimodalidad texto-imagen ni modo thinking: es un componente puramente visual.

## Casos de uso

- Detección de objetos en producción con Faster R-CNN: sustituir el upsampling del FPN por FreqFusion mejora el Box AP (39,5 con R50, 41,1 con R101) manteniendo el mismo pipeline de MMDetection, lo que permite desplegar el detector sin reentrenar desde cero si se parte de los checkpoints publicados.
- Segmentación semántica de escenas urbanas o interiores con Mask2Former: los checkpoints Swin-B (55,7 mIoU) y Swin-L (57,0 mIoU) sobre ADE20K sirven para tareas de etiquetado denso donde los bordes entre clases son críticos, como mapas de ocupación o análisis de escenas.
- Segmentación panóptica para robótica y conducción autónoma: Panoptic FPN R101 con 44,1 PQ permite obtener simultáneamente instancias y clases "stuff", útil en percepción de entorno donde se necesita distinguir objetos individuales y superficies.
- Segmentación de instancias en imágenes médicas o industriales: Mask R-CNN con FreqFusion (36,0–37,3 Mask AP en COCO) es adecuado para conteo y delimitación de objetos con bordes poco definidos, donde el upsampling consciente de frecuencia reduce la mezcla de píxeles en fronteras.
- Integración como capa en modelos propios: el bloque `FreqFusion` se puede extraer de un checkpoint con `from_checkpoint(weights, prefix=...)` e insertar en una red PyTorch personalizada sin instalar MMCV, lo que facilita prototipado e investigación.
- Reemplazo de CARAFE en arquitecturas existentes: al compartir la filosofía de reasignación adaptativa, FreqFusion puede sustituir a CARAFE en necks y decodificadores ya entrenados para ganar definición de bordes con un coste de integración bajo.
- Evaluación comparativa de métodos de upsampling: el paquete `freqfusion` expone el módulo de forma independiente, lo que permite usarlo como baseline en experimentos de fusión de características frente a bilineal, CARAFE o DySample.

## Benchmarks y rendimiento

| Modelo | Backbone | Dataset | Metrica | Valor |
|---|---|---|---|---|
| Faster R-CNN | R50 | COCO | Box AP | 39,5 |
| Faster R-CNN | R101 | COCO | Box AP | 41,1 |
| Mask R-CNN | R50 | COCO | Mask AP | 36,0 |
| Mask R-CNN | R101 | COCO | Mask AP | 37,3 |
| Panoptic FPN | R50 | COCO | PQ | 42,7 |
| Panoptic FPN | R101 | COCO | PQ | 44,1 |
| Panoptic FPN | R101 (sin normalización en resample) | COCO | PQ | 44,0 |
| Mask2Former | Swin-B | ADE20K | mIoU | 55,7 |
| Mask2Former | Swin-L | ADE20K | mIoU | 57,0 |

Los valores proceden de los logs de entrenamiento originales, redondeados a un decimal; el autor indica que no se han re-ejecutado las evaluaciones completas. No se proporcionan resultados de comparación con CARAFE u otros métodos de upsampling en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los checkpoints ocupan entre 190,3 MB (Faster R-CNN R50) y 867,4 MB (Mask2Former Swin-L), por lo que la inferencia en FP32 requiere del orden de 1–4 GB de VRAM según el modelo y el tamaño de imagen.
- GPU recomendadas: el autor verificó los pesos en una RTX 3090; para entrenamiento se recomiendan GPU de gama alta (A100, H100, RTX 4090) según el backbone (Swin-L es el más exigente).
- Cabe en GPU de consumo: sí, los modelos con backbone R50/R101 y Swin-B son ejecutables en GPU de consumo con 8–12 GB de VRAM; Swin-L requiere más margen.
- Opciones de despliegue: MMDetection (para detectores y Panoptic FPN) y Mask2Former (para segmentación semántica); el módulo aislado se usa vía `pip install freqfusion` en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FreqFusion | Módulo de fusión de características | No disponible (según backbone) | No aplica | 39,5–44,1 AP/PQ en COCO; 55,7–57,0 mIoU en ADE20K | No disponible | Hugging Face + GitHub + PyPI |
| CARAFE | Módulo de upsampling adaptativo | No disponible | No aplica | No disponible en la información | No disponible | Repositorio público |
| DySample | Módulo de upsampling por muestreo dinámico | No disponible | No aplica | No disponible en la información | No disponible | Repositorio público |

La comparación cuantitativa con CARAFE, DySample u otros métodos de upsampling no está disponible en la información proporcionada; el artículo de TPAMI (arXiv:2408.12879) es la referencia para esos datos.

## Limitaciones y advertencias

- La licencia no está indicada en la model card ni en los metadatos de Hugging Face, por lo que el uso comercial no puede confirmarse sin consultar al autor o al repositorio de GitHub.
- Los checkpoints son pesos de red completa que requieren el framework original (MMDetection o Mask2Former) y su configuración para la inferencia; no son autocontenidos.
- Los resultados reportados provienen de logs de entrenamiento y no han sido re-evaluados de forma completa por el autor en esta publicación.
- Los ficheros `.pth` no conservan el estado del optimizador ni los logs de entrenamiento, por lo que no permiten reanudar el entrenamiento de forma exacta.
- El modelo está entrenado sobre COCO y ADE20K; su rendimiento en dominios muy distintos (imágenes médicas, satelitales, etc.) no está validado en la información disponible.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni capacidades multilingües más allá de las etiquetas de la model card.
- El tamaño del repositorio (3,1 GB) incluye código, historial y checkpoints; la descarga completa no es necesaria si solo se quiere un checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Linwei-Chen/FreqFusion
- Paper (arXiv): https://arxiv.org/abs/2408.12879
- GitHub: https://github.com/Linwei-Chen/FreqFusion
- PyPI: https://pypi.org/project/freqfusion/
- Checkpoints: https://huggingface.co/Linwei-Chen/FreqFusion/tree/main/checkpoints
- Código fuente completo: https://huggingface.co/Linwei-Chen/FreqFusion/tree/main/github
- Historial Git: https://huggingface.co/Linwei-Chen/FreqFusion/blob/main/history/README.md
- Manifiesto de ficheros: https://huggingface.co/Linwei-Chen/FreqFusion/blob/main/checkpoints/manifest.json
- Checksums SHA-256: https://huggingface.co/Linwei-Chen/FreqFusion/resolve/main/checkpoints/SHA256SUMS
