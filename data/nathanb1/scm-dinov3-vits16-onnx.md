# nathanb1/scm-dinov3-vits16-onnx

## Resumen

scm-dinov3-vits16-onnx es una exportación a ONNX del modelo de visión DINOv3 ViT-S/16 publicado originalmente por Meta AI y redistribuido por el proyecto timm bajo el identificador `timm/vit_small_patch16_dinov3.lvd1689m`. Lo desarrolla el usuario nathanb1 y su función no es otra que empaquetar los pesos en formato ONNX (opset 17) para que puedan consumirse desde SCM mediante el comando `scm encoders pull`, como encoder opcional dentro de ese ecosistema.

Se trata, por tanto, de un encoder visual y no de un modelo generativo: es un Vision Transformer pequeño (ViT-S/16) entrenado con el método de autosupervisión DINOv3, que produce representaciones densas de imágenes útiles para tareas aguas abajo como clasificación, segmentación o recuperación. El repositorio ocupa 0,1 GB y contiene únicamente `model.onnx`, una copia íntegra de la licencia DINOv3 y un `manifest.json` con los detalles de la exportación y de la paridad numérica.

Su relevancia es acotada: no aporta innovación algorítmica, sino una vía de despliegue alternativa (ONNX en lugar de PyTorch) para quienes trabajan con SCM o necesitan ejecutar el encoder fuera del stack de PyTorch. Al no tener descargas ni likes, debe tratarse como un artefacto de nicho cuya utilidad depende del ecosistema SCM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), entrenamiento autosupervisado DINOv3 |
| Parametros totales | no disponible (ViT-S/16, del orden de 22 M en la familia ViT-S, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagen; patch size 16) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye `model.onnx` sin variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (Meta, actualizada el 19 de agosto de 2025) |
| Formato de pesos | ONNX (opset 17) |
| Modelo base | timm/vit_small_patch16_dinov3.lvd1689m (revision 3bf4720a82ec2066db88137180ff1f83a675cef0) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Vision Transformer de la familia small con patch size 16, es decir, divide la imagen en parches de 16x16 píxeles y los procesa con un transformer estándar. El entrenamiento original corresponde al método DINOv3 de Meta AI, descrito en el paper arXiv:2508.10104, que produce representaciones visuales autosupervisadas de propósito general sin necesidad de etiquetas. El sufijo `lvd1689m` del identificador de timm hace referencia a la configuración de entrenamiento del checkpoint original.

Esta ficha no aporta información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con preferencias; esos detalles pertenecen a la model card del modelo base de Meta. La única intervención técnica de este repositorio es la exportación a ONNX con opset 17, y el `manifest.json` recoge los detalles de exportación y de paridad, presumiblemente comparando las salidas ONNX con las del modelo PyTorch original.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen y representaciones densas por parche, aptas para tareas aguas abajo.
- Clasificación de imágenes mediante cabeza lineal sobre las características congeladas.
- Segmentación semántica densa aprovechando los tokens por parche.
- Recuperación de imágenes (image retrieval) por similitud de embeddings.
- Detección y tareas de visión que requieran un backbone ViT-S/16.
- Ejecución mediante runtime ONNX, sin dependencia de PyTorch.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un encoder visual.

## Casos de uso

- Pipeline de clasificación de imágenes en producción: se carga `model.onnx` con ONNX Runtime, se extraen embeddings y se entrena una cabeza lineal ligera sobre ellos, evitando desplegar PyTorch en el servidor de inferencia.
- Segmentación semántica en aplicaciones de visión industrial: los tokens por parche del ViT-S/16 sirven como entrada a un decodificador ligero para delimitar regiones en imágenes de inspección.
- Búsqueda visual por similitud: se indexan embeddings de un catálogo de imágenes y se consultan por vecino más cercano para recuperación.
- Integración en SCM: uso directo mediante `scm encoders pull`, que es el propósito declarado del repositorio, para experimentos dentro de ese ecosistema.
- Preprocesado de datasets visuales: generación por lotes de características para análisis, clustering o deduplicación de imágenes.
- Despliegue en entornos con runtime ONNX ya estandarizado (por ejemplo, servicios que ya sirven otros modelos ONNX) donde añadir una dependencia de PyTorch no es deseable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo menciona "export and parity details" en el `manifest.json`, sin cifras de rendimiento en tareas aguas abajo.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un ViT-S/16 y un repositorio de 0,1 GB, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna con soporte de ONNX Runtime (RTX 3060 o superior, A100, H100); para un modelo de este tamaño no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; la cifra exacta no está confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y conversión adicional a otros runtimes ONNX si se necesitara.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scm-dinov3-vits16-onnx | ViT-S/16 (cifra exacta no disponible) | no aplica | Encoder visual | DINOv3 License | ONNX en Hugging Face |
| timm/vit_small_patch16_dinov3.lvd1689m | ViT-S/16 | no aplica | Encoder visual | DINOv3 License | PyTorch en Hugging Face |
| DINOv3 ViT original (Meta AI) | varias tallas | no aplica | Encoder visual | DINOv3 License | Pesos originales de Meta |

La comparación relevante es con el modelo base de timm: misma arquitectura y mismos pesos, con la diferencia del formato (ONNX frente a PyTorch) y del ecosistema de consumo (SCM frente a timm). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3, no Apache-2.0: exige que una copia del acuerdo acompañe cualquier distribución de los pesos o de sus derivados, y limita usos como la ingeniería inversa y aquellos sujetos a controles comerciales. Revisar antes de cualquier uso comercial.
- Es un encoder visual, no un modelo de lenguaje: no genera texto ni admite instrucciones.
- No se han publicado métricas de calidad ni de paridad numérica en la información disponible; el `manifest.json` las contendría, pero no se han verificado aquí.
- Sin descargas ni validación comunitaria: el artefacto es de nicho y no ha sido contrastado por terceros.
- No se ofrecen variantes cuantizadas; quien necesite INT8 u otras precisiones deberá generarlas por su cuenta.
- El modelo base pertenece a Meta AI y su comportamiento y sesgos son los del checkpoint original, no los de esta exportación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov3-vits16-onnx
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3 de Meta: https://ai.meta.com/resources/models-and-libraries/dinov3-license
