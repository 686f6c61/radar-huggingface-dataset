# 1aurent/resnet18.anaus

## Resumen

`1aurent/resnet18.anaus` es el codificador de imagen ResNet-18 del marco ANAUS (Anatomy-Anchored Ultrasound Self-Supervision), un método de aprendizaje autosupervisado para representaciones de ecografía publicado en MICCAI 2026 por Chunzheng Zhu, Yijun Wang, Jianxin Lin, Feng Wang, Hongwei Wang, Lei Zhao, Shengli Li y Kenli Li. El modelo ha sido portado a la librería `timm` desde el checkpoint oficial `pre-trained-anaus.pth` del repositorio `zhcz328/ANAUS`, eliminando la cabeza clasificadora (`num_classes=0`) para usarlo como extractor de características.

El problema que resuelve es la obtención de representaciones invariantes de imagen ecográfica sin anotaciones: ANAUS emplea un módulo LP-SAM (adaptador sobre SAM ViT-B más un motor de prompts latentes aprendibles) que delimita estructuras anatómicas de forma automática y, a partir de esas máscaras, preentrena el tronco ResNet-18 con dos mecanismos complementarios de alineamiento y predicción de región nuclear contextual. El resultado es un backbone de 11,2 M de parámetros y salida de 512 dimensiones, con licencia Apache-2.0 y formato `safetensors`, listo para extracción de características en tareas descendentes de clasificación y segmentación ecográfica.

Su relevancia ahora es doble: por un lado, ofrece un backbone médico ligero y de licencia permisiva que se ejecuta en GPUs de consumo; por otro, demuestra que la destilación de modelos fundacionales de visión mediante anclaje anatómico puede sustituir la supervisión manual en dominios con escasez de etiquetas como la ecografía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (BasicBlock [2,2,2,2]), stem conv1 7x7 stride 2 + bn1 + ReLU + maxpool, stride global 32; encoder-only (`num_classes=0`) |
| Parametros totales | 11.186.112 (11,2 M, tronco ResNet-18 sin cabeza `fc`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 3 x 224 x 224 px) |
| Tipos de cuantizacion | no disponible (checkpoint en `safetensors` de precisión estándar; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (librería `timm`) |

## Arquitectura y entrenamiento

El backbone es una ResNet-18 estándar con bloques `BasicBlock` en configuración [2,2,2,2], convolución inicial 7x7 con stride 2 seguida de normalización por lotes, ReLU y max-pooling, y un stride efectivo total de 32. El puerto a `timm` elimina la capa `fc` y devuelve un tensor de características de 512 dimensiones por imagen. La entrada esperada es 224 x 224 x 3 en RGB, con preprocesado equivalente a `Resize((224,224))` bilineal, escalado a [0,1] y `Normalize(mean=[0.5,0.5,0.5], std=[0.25,0.25,0.25])`; en `timm` esto se configura con `crop_mode="squash"`, `crop_pct=1.0` e `input_size=[3,224,224]`.

El preentrenamiento sigue el marco ANAUS. Primero, LP-SAM —un adaptador sobre SAM ViT-B junto con un motor de prompts latentes aprendibles— se especializa una sola vez en el dominio con pares imagen-máscara de DDTI, TG3K y CAMUS; después, con SAM congelado, se entrena el motor de prompts latentes para generar máscaras anatómicas sin anotaciones. Los datos de preentrenamiento son ecografías de Butterfly Network y ecocardiografía CAMUS. Sobre esas máscaras, el ResNet-18 se entrena con dos mecanismos sinérgicos: alineamiento inter-vista sensible a la semántica y separador de anatomía (estilo DetCon, con `mask_rois=16` y `pool_size=7`) y predicción contextual de la región nuclear. La cabeza de proyección es un MLP 256→1024→256 y el predictor un MLP 256→4096→256; el entrenamiento usa LARS con learning rate 0,3 durante 300 épocas en 2 tarjetas RTX 4090. La evaluación descendente upstream cubre clasificación en POCUS y BUSI y segmentación en UDIAT-B, TN3K, BUSI y HMC-QU con validación cruzada de cinco pliegues.

## Capacidades

- Extracción de características de imagen ecográfica: produce vectores de 512 dimensiones por imagen, aptos para clasificación, recuperación y segmentación posteriores mediante cabezas específicas.
- Representación invariante sin anotaciones: el preentrenamiento autosupervisado aprovecha máscaras anatómicas generadas automáticamente, reduciendo la dependencia de etiquetado manual.
- Clasificación descendente: evaluado en POCUS y BUSI (clasificación de imágenes ecográficas y de mama).
- Segmentación descendente: evaluado en UDIAT-B, TN3K, BUSI y HMC-QU con validación cruzada de cinco pliegues.
- Procesamiento de imagen en RGB a 224 x 224 con transformadas estándar de `timm`.
- Integración directa con el ecosistema `timm` (`timm.create_model(model_name="hf-hub:1aurent/resnet18.anaus", pretrained=True)`).
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión multimodal, audio ni multilingüismo.

## Casos de uso

- Clasificación de imágenes de punto de atención (POCUS): se usa el backbone congelado o afinado con una cabeza lineal sobre los embeddings de 512 dimensiones para discriminar categorías clínicas en ecografía portátil, aprovechando que el preentrenamiento ya incluyó datos de Butterfly Network.
- Clasificación de lesiones mamarias en BUSI: los embeddings sirven de entrada a un clasificador supervisado para distinguir benigno y maligno, escenario en el que el modelo fue evaluado upstream.
- Segmentación asistida de estructuras anatómicas: los mapas de características del tronco alimentan cabezas de segmentación (por ejemplo, U-Net o decodificadores ligeros) en conjuntos como UDIAT-B, TN3K y HMC-QU, donde el modelo fue validado con cinco pliegues.
- Recuperación de imágenes ecográficas similares: el vector de 512 dimensiones permite indexar y buscar estudios por similitud en bases de datos hospitalarias, útil para construcción de casos de referencia.
- Preetiquetado y filtrado de datasets: al generar embeddings de grandes volúmenes de ecografías no anotadas, se pueden agrupar y seleccionar muestras representativas antes de la anotación manual, reduciendo el coste de etiquetado.
- Investigación en aprendizaje autosupervisado médico: el checkpoint sirve como línea base reproducible para comparar métodos de preentrenamiento en ecografía, dado que el código y el checkpoint original están publicados.
- Despliegue en equipos de baja potencia: con 11,2 M de parámetros y entrada de 224 x 224, el modelo cabe en GPUs de consumo e incluso en inferencia sobre CPU para procesamiento por lotes offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el marco ANAUS se evaluó upstream en clasificación (POCUS, BUSI) y segmentación (UDIAT-B, TN3K, BUSI, HMC-QU) con validación cruzada de cinco pliegues, pero no incluye cifras concretas de métricas ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 11,2 M de parámetros; en FP32 son aproximadamente 45 MB de pesos y en FP16 unos 22 MB. Con lotes pequeños y activaciones de 224 x 224, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; el propio preentrenamiento se hizo en 2 x RTX 4090, pero la inferencia del backbone es mucho más ligera. Para entrenamiento de cabezas descendentes, una RTX 4090, A100 o H100 acelera los experimentos; para extracción de características, una RTX 3090 o RTX 4090 es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 3080 y RTX 4090, y también en CPU para lotes offline.
- Opciones de despliegue: `timm` (vía `timm.create_model` con `hf-hub`), PyTorch nativo, exportación a ONNX o TorchScript para servidores de inferencia; no se publican variantes GGUF ni recetas para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1aurent/resnet18.anaus` | 11,2 M | Imagen 224 x 224 x 3 | Sin cifras publicadas en la ficha | Apache-2.0 | Hugging Face (`timm`) y checkpoint original en GitHub |
| ResNet-18 ImageNet (timm) | 11,7 M | Imagen 224 x 224 x 3 | Preentrenado en ImageNet-1k; no específico de ecografía | Apache-2.0 (según distribución de timm) | Ampliamente disponible en timm |
| ResNet-50 ImageNet (timm) | 25,6 M | Imagen 224 x 224 x 3 | Mayor capacidad y coste computacional; no específico de ecografía | Apache-2.0 (según distribución de timm) | Ampliamente disponible en timm |

La comparativa se limita a backbones ResNet de propósito general porque no se dispone en la información proporcionada de otros modelos específicos de ecografía con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se realizó con ecografías de Butterfly Network y ecocardiografía CAMUS, por lo que la representación puede no generalizar a otros fabricantes, sondas o protocolos de adquisición no representados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de caracterizar erróneamente tejidos atípicos o artefactos ecográficos no vistos durante el preentrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; su entrada es exclusivamente una imagen RGB de 224 x 224, y el redimensionado a esa resolución puede perder detalle en hallazgos pequeños.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso clínico real exige validación regulatoria adicional y no está cubierto por la licencia del modelo.
- Caveat para producción: el checkpoint es un backbone sin cabeza clasificadora (`num_classes=0`); es necesario entrenar y validar una cabeza descendente con datos propios antes de cualquier despliegue. Además, el preprocesado debe replicarse exactamente (`mean=[0.5,0.5,0.5]`, `std=[0.25,0.25,0.25]`, `crop_mode="squash"`, `crop_pct=1.0`) para no degradar los embeddings.
- El modelo no debe usarse como dispositivo médico ni como sustituto del criterio de un profesional sanitario.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/resnet18.anaus
- Repositorio original ANAUS: https://github.com/zhcz328/ANAUS
- Checkpoint original: `checkpoint/pre-trained-anaus.pth` en el repositorio anterior
- Paper (arXiv 2605.25402): https://arxiv.org/abs/2605.25402
- Figura de arquitectura: https://raw.githubusercontent.com/zhcz328/ANAUS/main/figs/ANAUS.png
- Licencia Apache-2.0 del proyecto: https://github.com/zhcz328/ANAUS/blob/main/LICENSE
