# LibreYOLO/LibreMarigoldV2b-normal

## Resumen

LibreMarigoldV2b-normal es un adaptador de estimación de mapas de normales de superficie (surface normal estimation) empaquetado para la librería LibreYOLO. No es un modelo autónomo: se trata de un checkpoint que contiene el adaptador y los tensores de prompt fijos extraídos del subdirectorio `normals` de Marigold V2, el modelo de difusión de Huawei para tareas de visión geométrica, y que requiere descargar por separado el base congelado Qwen/Qwen-Image-Edit-2509.

La relevancia del artefacto es de integración y empaquetado: LibreYOLO convierte el adaptador original de Marigold V2 al formato `.pt` de su ecosistema, añade metadatos y un marcador de variante, y omite dos tensores de proyección iREPA usados solo en entrenamiento. La inferencia (adaptador, decodificador y tensores de prompt) queda sin cambios respecto al original, y el autor reporta paridad de implementación con diferencia absoluta máxima de 0.0 frente a la implementación nativa en una GPU NVIDIA L40S.

El modelo resuelve la predicción de normales por píxel en el marco de cámara OpenCV (x derecha, y abajo, z hacia la escena), devolviendo vectores unitarios con orientación hacia la cámara. La predicción se hace por defecto sobre el lienzo nativo redondeado a múltiplos de 16, o sobre un lienzo cuadrado fijo con `imgsz=512`, y la salida se reescala a la resolución original. El repo ocupa 1.9 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (adaptador Marigold V2 sobre base Qwen-Image-Edit-2509) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | NF4 y BF16 (probados en CUDA según la model card) |
| Idiomas soportados | no disponible (tarea de visión, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoint LibreYOLO); base en safetensors descargado aparte |
| Tamaño del repo | 1.9 GB |
| Pipeline | image-to-image |
| Modelo base | huawei-bayerlab/marigold-v2-0 (revisión `6fd6d1ca…`, subcarpeta `normals`) y Qwen/Qwen-Image-Edit-2509 (revisión `d3968ef9…`, congelado) |
| Librería | libreyolo (extra `libreyolo[marigold]`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador de la familia Marigold V2, construida sobre un transformer de difusión para edición y generación de imagen (Qwen-Image-Edit-2509) que permanece congelado. El adaptador y los tensores de prompt se toman del subdirectorio `normals` del repo de Huawei en la revisión indicada, de modo que la tarea de estimación de normales se resuelve mediante el pipeline de difusión con condicionamiento por prompt, sin reentrenar el base.

LibreYOLO no reentrena: aplica una conversión implementada en `libreyolo/models/marigold_v2/convert.py` que añade metadatos y un marcador de variante, y elimina dos tensores de proyección iREPA que solo intervienen en entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un adaptador derivado, esos datos corresponden al modelo upstream de Huawei, no a este checkpoint.

## Capacidades

- Estimación de mapas de normales de superficie por píxel a partir de una imagen RGB.
- Salida en forma de vectores unitarios en el marco de cámara OpenCV (x derecha, y abajo, z hacia la escena), con orientación hacia la cámara.
- Predicción sobre lienzo nativo redondeado a múltiplos de 16 o sobre lienzo cuadrado fijo con `imgsz=512`.
- Reescalado automático de la predicción a la resolución original de la imagen.
- Inferencia en CUDA con cuantización NF4 y BF16 (probadas).
- Visualización integrada mediante `result.plot().save(...)`.
- No soporta tool calling, agentes, modo thinking ni procesamiento de audio o texto: es un modelo puramente image-to-image.

## Casos de uso

- Reconstrucción 3D y fotogrametría: los mapas de normales por píxel alimentan etapas de integración de profundidad y refinado de mallas en pipelines de reconstrucción a partir de imágenes, donde la orientación consistente en marco de cámara simplifica la fusión entre vistas.
- Relighting y composición en posproducción: las normales permiten estimar la orientación de las superficies para recalcular iluminación virtual sobre imágenes o vídeo en herramientas de VFX.
- Aumento de datos para visión artificial: generar normales de referencia sobre imágenes sintéticas o reales para entrenar redes de estimación de geometría o de segmentación consciente de la forma.
- Control de calidad en inspección industrial: detectar irregularidades de relieve en superficies planas comparando el mapa de normales predicho con un plano de referencia.
- Realidad aumentada: anclar objetos virtuales sobre superficies reales usando la orientación local derivada de las normales, con salida reescalada a la resolución de la cámara.
- Preprocesado para modelos de difusión de imagen: usar las normales como condicionamiento geométrico (ControlNet y similares) en edición o generación de imagen coherente con la escena.
- Investigación en geometría monocular: banco de pruebas reproducible para comparar estimadores de normales, con paridad verificada frente a la implementación nativa de Marigold V2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación de paridad de implementación: dos comparaciones de salida upstream/nativa en el mismo worker, con diferencia absoluta máxima de 0.0, en NVIDIA L40S con PyTorch 2.10.0+cu128. El autor aclara explícitamente que esto verifica paridad de implementación, no precisión de benchmarks publicados ni coincidencia bit a bit entre máquinas distintas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 1.9 GB y la model card solo confirma ejecución en CUDA con NF4 y BF16. El base Qwen-Image-Edit-2509 se descarga aparte y condiciona el consumo real.
- GPU validadas: NVIDIA L40S (40 GB) para la comparación de paridad.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del base de difusión, se requiere una GPU con memoria sustancial, y no hay confirmación de que quepa en GPU de consumo.
- Opciones de despliegue: la vía documentada es la librería LibreYOLO con el extra `libreyolo[marigold]` (rama `feat/marigoldv2`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline.
- Latencia y throughput: no disponibles.
- Plataformas no soportadas por la integración: entrenamiento, exportación y MPS (Apple Silicon).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreMarigoldV2b-normal | Adaptador de estimación de normales | Qwen-Image-Edit-2509 congelado | no aplica | Apache 2.0 | Hugging Face, vía LibreYOLO |
| huawei-bayerlab/marigold-v2-0 | Modelo original de estimación de normales | Qwen-Image-Edit-2509 | no aplica | Apache 2.0 | Hugging Face |
| Qwen/Qwen-Image-Edit-2509 | Modelo base de edición de imagen | no aplica | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada; la única comparación documentada es la paridad de salida entre LibreMarigoldV2b-normal y la implementación nativa upstream.

## Limitaciones y advertencias

- No es un modelo autónomo: el checkpoint no contiene el base Qwen-Image-Edit-2509, que debe descargarse por separado; sin él no hay inferencia posible.
- La validación reportada cubre solo paridad de implementación, no precisión frente a benchmarks publicados ni reproducibilidad bit a bit entre máquinas.
- Entrenamiento, exportación y MPS no están soportados por esta integración.
- Solo se han probado NF4 y BF16 en CUDA; otros backends y precisiones no están verificados.
- Riesgo de alucinación geométrica: al ser un modelo de difusión, puede generar normales plausibles pero incorrectas en superficies ambiguas, reflectantes o sin textura.
- No se documentan sesgos conocidos ni comportamiento multilingüe, al no existir interfaz de texto.
- Licencia: los pesos preentrenados están bajo Apache 2.0 y no quedan cubiertos por la licencia MIT del código fuente de LibreYOLO; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- La integración depende de una rama en desarrollo (`feat/marigoldv2`), lo que implica riesgo de cambios de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreMarigoldV2b-normal
- Modelo base Marigold V2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Revisión concreta del adaptador: https://huggingface.co/huawei-bayerlab/marigold-v2-0/tree/6fd6d1ca246c9d2d99a4d8ac375a4eccc87178ad
- Base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509/tree/d3968ef930e841f4c73640fb8afa3b306a78167e
- Implementación fuente de Marigold V2: https://github.com/huawei-bayerlab/marigold-v2/tree/cc6a7031abcd59fd9e1ceff7fdd0d9687d389bc5
- Rama de integración en LibreYOLO: https://github.com/LibreYOLO/libreyolo/tree/feat/marigoldv2
- Script de conversión: https://github.com/LibreYOLO/libreyolo/blob/feat/marigoldv2/libreyolo/models/marigold_v2/convert.py
