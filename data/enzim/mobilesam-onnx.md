# enzim/MobileSAM-ONNX

## Resumen

MobileSAM-ONNX es la exportación al formato ONNX del modelo MobileSAM, una versión ligera de Segment Anything (SAM) de Meta AI, desarrollada originalmente por Chaoning Zhang, Dongshen Han, Yu Qiao, Jung Uk Kim, Sung-Ho Bae, Seungkyu Lee y Choong Seon Hong. Este repositorio, publicado por el usuario enzim, no introduce cambios en los pesos ni en la arquitectura: únicamente convierte los ficheros originales a ONNX (opset 17) para facilitar su despliegue en entornos de inferencia sin dependencias de PyTorch.

El modelo resuelve la tarea de segmentación de imágenes guiada por prompts (puntos o cajas delimitadoras), generando máscaras de objeto. Su relevancia radica en que reduce drásticamente el coste computacional respecto al SAM original, lo que lo hace apto para ejecución en dispositivos móviles y aplicaciones de selección de objetos en tiempo real. La exportación separa el modelo en dos grafos: un codificador de imagen que produce embeddings de 1×256×64×64 a partir de entradas de 1×3×1024×1024, y un decodificador de prompts que devuelve máscaras, predicciones de IoU y máscaras de baja resolución.

El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta. Está pensado como artefacto de despliegue para la aplicación de fotos de enzimOS, que verifica cada fichero contra un digest SHA-256 fijado antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de segmentación de imágenes (SAM ligero, codificador + decodificador de prompts) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1×3×1024×1024) |
| Tipos de cuantizacion | no disponible (exportación en ONNX, opset 17) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) |

## Arquitectura y entrenamiento

MobileSAM sigue la arquitectura de Segment Anything: un codificador de imagen que extrae embeddings y un decodificador de prompts que, a partir de puntos o cajas, predice máscaras de segmentación. La innovación principal del trabajo original es la sustitución del codificador ViT-H pesado de SAM por un codificador ViT-T ligero, manteniendo el decodificador original y empleando destilación desde el modelo SAM original para conservar la calidad de segmentación. El resultado es un modelo con un coste de cómputo muy inferior, adecuado para dispositivos con recursos limitados.

En esta exportación concreta, el codificador recibe una imagen RGB normalizada y con relleno de ceros de 1×3×1024×1024 y produce `image_embeddings` de 1×256×64×64. El decodificador acepta prompts de punto y de caja (las cajas usan etiquetas de punto 2 y 3 para las esquinas superior izquierda e inferior derecha, como en el decodificador ONNX original de SAM) y devuelve `masks`, `iou_predictions` y `low_res_masks`. El script de exportación `export_mobilesam.py` usa opset 17. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Segmentación de imágenes guiada por prompts de punto y de caja delimitadora.
- Generación de máscaras de objeto con una única máscara óptima por prompt en el decodificador exportado.
- Predicción de calidad de máscara mediante `iou_predictions`.
- Producción de máscaras de baja resolución (`low_res_masks`) para post-procesado.
- Ejecución en formato ONNX, compatible con runtimes de inferencia sin PyTorch.
- Adecuado para selección de objetos en aplicaciones móviles y de escritorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Selección de objetos en aplicaciones de fotografía: la app de fotos de enzimOS usa esta exportación para seleccionar objetos sobre la imagen con prompts de punto, verificando la integridad de los ficheros mediante SHA-256 antes de cargarlos.
- Herramientas de edición de imagen en el navegador: al estar en ONNX, puede ejecutarse con ONNX Runtime Web para segmentar regiones seleccionadas por el usuario sin backend de GPU dedicado.
- Recorte automático de productos en comercio electrónico: con prompts de caja delimitadora se obtienen máscaras del producto para fondos transparentes en lotes de imágenes.
- Anotación asistida en pipelines de etiquetado: el modelo pre-segmenta objetos candidatos para que anotadores humanos solo revisen y corrijan, acelerando la creación de datasets de visión.
- Segmentación en dispositivos de borde: su bajo coste computacional permite ejecutarlo en móviles o Raspberry Pi dentro de aplicaciones de realidad aumentada o análisis de imágenes en campo.
- Preprocesado para modelos de visión posteriores: las máscaras generadas pueden aislar regiones de interés antes de pasarlas a clasificadores o detectores, reduciendo ruido de fondo.
- Integración en aplicaciones de escritorio multiplataforma: el formato ONNX permite desplegar el mismo artefacto en Windows, macOS y Linux con el runtime correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo está diseñado para ser ligero y ejecutable en dispositivos móviles.
- GPU recomendadas: no disponible; al ser una exportación ONNX de un modelo ligero, puede ejecutarse en CPU y en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el diseño móvil del modelo original, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web y ONNX Runtime Mobile), y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MobileSAM-ONNX (este) | no disponible | Imagen 1×3×1024×1024 | Apache 2.0 | ONNX | Exportación ligera de MobileSAM |
| Segment Anything (SAM) de Meta AI | no disponible | Imagen de alta resolución | Apache 2.0 | PyTorch | Modelo original, mayor coste computacional |
| MobileSAM original | no disponible | Imagen 1×3×1024×1024 | Apache 2.0 | PyTorch (`.pt`) | Pesos originales; esta exportación solo cambia el formato |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación de formato, no un modelo nuevo: la calidad y los sesgos son los del MobileSAM original.
- El decodificador exportado devuelve una única máscara óptima por prompt, no las tres máscaras con puntuaciones del SAM original.
- No procesa lenguaje ni texto; no admite prompts textuales.
- Riesgo de segmentación imprecisa en objetos pequeños, ocluidos o con bordes ambiguos, inherente a los modelos de segmentación.
- No se especifican sesgos del dataset de entrenamiento en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio por posibles atribuciones adicionales.
- El repositorio no registra descargas ni validación comunitaria; conviene verificar los digests SHA-256 de los ficheros antes de usarlos en producción.
- No se documentan limitaciones de idioma porque el modelo no opera sobre texto.

## Enlaces

- Hugging Face: https://huggingface.co/enzim/MobileSAM-ONNX
- Repositorio original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Segment Anything (SAM) de Meta AI: https://github.com/facebookresearch/segment-anything
- Paper: https://arxiv.org/abs/2306.14289
- Aplicación enzimOS: https://enzim.dev
