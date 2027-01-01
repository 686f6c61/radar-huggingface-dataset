# bola23/mobilenetv3-small-plate-verification

## Resumen
`bola23/mobilenetv3-small-plate-verification` es un clasificador binario de visión por computador publicado por Bola Maged que puntúa un recorte candidato como matrícula de vehículo (`plate`) o como una región parecida a una matrícula, como una rejilla o un soporte vacío (`nonplate`). Está pensado como etapa de verificación dentro de un pipeline más amplio de detección y reconocimiento de matrículas: filtros de detección producen recortes candidatos y este modelo descarta los falsos positivos antes de pasar el recorte a un OCR.

El modelo se construye sobre la backbone MobileNetV3-Small de TorchVision congelada y sustituye el clasificador original por una capa lineal de 576→2 entrenada sobre características cacheadas. La entrada es un único recorte ajustado en RGB de 96×160 píxeles con normalización de ImageNet. El repositorio no incluye pesos preentrenados dentro del tamaño del repo (0.0 GB), sino que distribuye un único checkpoint PyTorch (`plate-verifier-v5.pt`) que debe descargarse por separado y verificarse con el SHA-256 indicado en la model card.

Es relevante ahora por dos motivos: primero, porque añade negativos duros que especifican explícitamente rejillas verticales y soportes vacíos, que son los falsos positivos más habituales en sistemas de lectura de matrículas en producción; segundo, porque en el último checkpoint consigue retener 142 de 152 recortes positivos (93,4 %) sobre un test agrupado por identidad de matrícula, frente a 125 con el checkpoint anterior, manteniendo un umbral de decisión calibrado de aproximadamente 0,138.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (TorchVision, backbone congelada) + cabeza lineal 576→2 |
| Parametros totales | No disponible (la backbone MobileNetV3-Small tiene 2,94 M según TorchVision; la cabeza entrenada sustituye el clasificador original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada fija 96×160 RGB) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en PyTorch fp32 (no se mencionan versiones cuantizadas) |
| Idiomas soportados | No disponible (no aplica; clasificador visual sin salida textual) |
| Licencia | `other` / `cc-by-4.0-contributions` (CC BY 4.0 sobre las contribuciones originales de fine-tuning); la backbone de TorchVision y las imágenes fuente tienen sus propios términos |
| Formato de pesos | PyTorch `.pt` (`plate-verifier-v5.pt`, diccionario con clave `state_dict`) |

## Arquitectura y entrenamiento
El modelo parte de la backbone MobileNetV3-Small de TorchVision con pesos preentrenados en ImageNet y la mantiene congelada durante todo el entrenamiento. Tras el pooling global se obtiene un vector de 576 dimensiones que se pasa por una nueva cabeza lineal de dos clases: índice 0 = `nonplate`, índice 1 = `plate`. La salida es una puntuación de ranking; la model card insiste en que debe calibrarse un umbral sobre ejemplos del propio dominio de cámara antes de usarla en producción.

El entrenamiento se realizó sobre características cacheadas con entropía cruzada ponderada, optimizador AdamW, tasa de aprendizaje 0,01 y 50 actualizaciones de batch completo. Se incluyeron negativos duros explícitos: rejillas verticales, soportes vacíos y otras regiones similares a matrículas. La calibración del punto de operación usó el quinto percentil de 70 recortes de desarrollo separados. La división del test está agrupada por identidad de matrícula para evitar fugas entre recortes de la misma matrícula. No se documenta el número total de tokens ni de imágenes de entrenamiento, ni procesos de RLHF/DPO (no aplican a un clasificador visual).

## Capacidades
- Clasificación binaria de imagen: puntúa un recorte ajustado como `plate` o `nonplate`.
- Puntuación de ranking continua (softmax en el índice 1) para integrar en sistemas con umbral configurable.
- Detección de falsos positivos estructurales: negativos duros explícitos para rejillas verticales y soportes vacíos de matrícula.
- Entrada fija de 96×160 RGB con normalización estándar de ImageNet; manejo de orientación EXIF a través de `ImageOps.exif_transpose` en el ejemplo de uso.
- Integrable en pipelines de visión en PyTorch con `torch.inference_mode()`; no soporta tool calling, agentes, capacidades multilingües ni salida textual.
- Punto de operación calibrado público (0,13802316784858704) para reproducir el comportamiento reportado.

## Casos de uso
- Verificación de candidatos tras detección de matrícula: tras un detector YOLO o similar, pasar cada recorte al verificador para descartar regiones parecidas antes del OCR, reduciendo el coste de reconocimiento sobre falsos positivos.
- Filtrado en dispositivos de control de acceso o parking: en una cámara fija con iluminación controlada, calibrar el umbral sobre 50-100 muestras del propio dominio y usar el modelo como etapa final de confirmación antes de abrir la barrera.
- Etiquetado asistido en herramientas de anotación: pre-puntuar recortes candidatos para que el revisor humano solo confirme los de mayor puntuación, acelerando la construcción de datasets de matrículas.
- Reentrenamiento de cabezas específicas de dominio: al mantener la backbone congelada y distribuir solo el `state_dict`, es posible reemplazar la cabeza 576→2 con datos propios de una cámara concreta o de una región con matrículas particulares.
- Control de calidad en pipelines de OCR de matrículas: usar la puntuación como indicador de confianza para marcar recortes dudosos y derivarlos a revisión humana en lugar de confiar ciegamente en la lectura OCR.
- Sistemas embebidos o de bajo coste: la MobileNetV3-Small congelada más una cabeza lineal 576→2 cabe en CPU y en GPUs integradas, lo que permite desplegar verificación en dispositivos de borde sin necesidad de aceleradores dedicados.

## Benchmarks y rendimiento
La model card reporta retención de positivos en un split de test agrupado por identidad de matrícula (152 recortes positivos). No se reportan métricas de rechazo de negativos reales, aunque se menciona que se usaron negativos duros en entrenamiento.

| Variante de entrenamiento | Aciertos a 0,50 | Umbral calibrado | Aciertos al umbral calibrado |
| --- | ---: | ---: | ---: |
| Pilot | 96 | 0,3904 | 147 |
| Expanded | 128 | 0,5238 | 126 |
| Vertical negatives (checkpoint publicado) | 125 | 0,1380 | 142 |

El checkpoint publicado retiene 142 de 152 recortes positivos (93,4 %) al umbral calibrado de 0,138. La calibración usó el quinto percentil de 70 recortes de desarrollo separados. La model card advierte explícitamente de que estos recuentos son solo de positivos y no permiten estimar la tasa de rechazo de falsas detecciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; los pesos son los de MobileNetV3-Small (del orden de 2,9 M parámetros en la backbone más una cabeza 576×2) y la entrada es de 96×160×3. En fp32 cabe holgadamente por debajo de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM; funciona también en iGPU y en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo moderna (GTX 1650 o superior) y también en CPU con latencias de milisegundos por recorte.
- Opciones de despliegue: PyTorch (ejemplo oficial con `torch.load` y `torch.inference_mode()`), TorchScript o exportación a ONNX no documentadas en la model card, pero viables por ser una MobileNetV3-Small estándar. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo cabría esperar decenas de milisegundos por imagen en CPU y menos de un milisegundo por imagen en GPU, pero estos valores no están documentados.

## Comparativa con modelos similares
No se han documentado comparativas con modelos externos en la model card. La única referencia que hace el autor es la del clasificador original de ImageNet de TorchVision, que no tiene cabeza binaria de matrícula y por tanto no es utilizable directamente para esta tarea.

| Modelo | Tipo de tarea | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| bola23/mobilenetv3-small-plate-verification | Clasificación binaria plate/nonplate | No disponible (backbone MobileNetV3-Small ≈ 2,9 M) | Imagen 96×160 RGB | CC BY 4.0 (contribuciones) | Hugging Face, `.pt` |
| TorchVision mobilenet_v3_small (ImageNet) | Clasificación 1000 clases | 2,94 M | Imagen 224×224 | BSD-3-Clause | torchvision |
| Alternativas específicas de verificación de matrículas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La model card advierte de que la salida es una puntuación de ranking, no una probabilidad calibrada. Es obligatorio calibrar un umbral sobre ejemplos de la cámara o dominio de destino antes de usar el modelo en producción.
- No se han publicado métricas de rechazo de falsos positivos: los resultados (142/152) solo miden retención de positivos. La tasa real de falsos positivos sobre negativos del mundo real es desconocida.
- El umbral calibrado (0,138) se obtuvo sobre un conjunto de desarrollo pequeño (70 recortes, quinto percentil). Puede no generalizar a dominios con distinta iluminación, ángulo o tipo de placa.
- La backbone está congelada y es de ImageNet; el modelo no se ha entrenado de extremo a extremo sobre datos de matrículas, lo que limita su capacidad para aprender invarianzas específicas del dominio.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni cobertura geográfica o idiomática de las matrículas usadas.
- Licencia: `cc-by-4.0-contributions` solo cubre las contribuciones originales del autor (la cabeza entrenada y el material propio). La backbone de TorchVision tiene su propia licencia y las imágenes de entrenamiento conservan sus términos; el uso comercial debe revisarse caso por caso.
- El repositorio de Hugging Face no contiene los pesos en línea (tamaño 0.0 GB); el checkpoint debe descargarse por separado y verificarse con el SHA-256 `7f2715c40036ed44dfc48f6fd718ef15eba7b555e8eb0a957691a83f1e0c0840`.
- Al ser un modelo de 2026 con 0 descargas y 1 like, no hay validación independiente de la comunidad sobre su robustez en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bola23/mobilenetv3-small-plate-verification
- Archivos y versiones: https://huggingface.co/bola23/mobilenetv3-small-plate-verification/tree/main
- Licencia: https://huggingface.co/bola23/mobilenetv3-small-plate-verification/blob/main/LICENSE.md
- Documentación de la backbone MobileNetV3-Small de TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.mobilenet_v3_small.html
- Repositorio de TorchVision: https://github.com/pytorch/vision
- Texto de la licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
