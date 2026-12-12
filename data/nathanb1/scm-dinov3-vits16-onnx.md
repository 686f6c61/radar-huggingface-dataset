# nathanb1/scm-dinov3-vits16-onnx

## Resumen

scm-dinov3-vits16-onnx es una exportación a formato ONNX del modelo de visión DINOv3 ViT-S/16 desarrollado por Meta AI y redistribuido por el proyecto timm. Lo publica el usuario nathanb1 como encoder opcional para SCM (un framework cuyo comando `scm encoders pull` permite descargar encoders de imagen). No es un modelo de lenguaje: es un backbone visual auto-supervisado que produce representaciones densas de imágenes, útil como extractor de características para tareas de visión por computador.

El modelo subyacente es un Vision Transformer pequeño (ViT-S) con parches de 16x16, preentrenado con el método DINOv3 sobre el conjunto LVD-1689M. La exportación se realizó con opset 17 de ONNX y se distribuye junto a un `manifest.json` con detalles de exportación y paridad numérica. El repositorio ocupa aproximadamente 0,1 GB, coherente con el tamaño reducido de un ViT-S.

Su relevancia radica en que ofrece un encoder visual moderno en un formato portable (ONNX) que puede ejecutarse con runtimes ligeros sin depender de PyTorch, y en que DINOv3 ha demostrado representaciones de propósito general competitivas sin ajuste fino. La licencia, sin embargo, es la DINOv3 License de Meta, no Apache-2.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16) preentrenado con DINOv3 |
| Parametros totales | no disponible (ViT-S, del orden de ~21M; cifra no confirmada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por imagen con parches de 16x16) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` en opset 17) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (Meta, actualizada el 19 de agosto de 2025) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer small con patch size de 16, es decir, divide la imagen en parches de 16x16 píxeles y los procesa con un transformer. El preentrenamiento utiliza DINOv3, el método auto-supervisado de Meta AI descrito en arXiv:2508.10104, que entrena sin etiquetas sobre el dataset LVD-1689M. DINOv3 se caracteriza por producir características visuales densas de alta calidad que generalizan bien a tareas downstream como segmentación, detección o clasificación lineal.

La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicionales. La exportación a ONNX se hizo con opset 17 y el repositorio incluye un `manifest.json` con los detalles de exportación y de paridad respecto al modelo original de timm (revisión 3bf4720a82ec2066db88137180ff1f83a675cef0). No se documentan innovaciones de inferencia como decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Extracción de características visuales densas a partir de imágenes.
- Generación de embeddings de imagen para búsqueda, recuperación o clustering.
- Base para tareas downstream: clasificación lineal, segmentación semántica, detección, estimación de profundidad (según las capacidades generales de DINOv3; no verificadas específicamente para esta exportación).
- Ejecución mediante runtime ONNX, sin necesidad de PyTorch en producción.
- Integración con el framework SCM como encoder opcional (`scm encoders pull`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking mode).

## Casos de uso

- Búsqueda visual por similitud: usar los embeddings del encoder para indexar un catálogo de imágenes y recuperar las más parecidas mediante distancia coseno, aprovechando que DINOv3 produce representaciones de propósito general sin ajuste fino.
- Etiquetado y clustering no supervisado: agrupar grandes volúmenes de imágenes sin etiquetas para triaje previo o curación de datasets, extrayendo características con el ONNX y aplicando k-means o UMAP.
- Clasificación con pocas etiquetas: entrenar un clasificador lineal sobre las características congeladas del encoder, un flujo habitual y económico para prototipado rápido.
- Segmentación y detección como backbone: emplear las características densas como entrada a cabezas ligeras en pipelines de visión, sustituyendo backbones más pesados cuando el presupuesto de cómputo es limitado.
- Preprocesado en pipelines de datos: ejecutar el encoder en entornos con runtime ONNX (por ejemplo, servicios en C++ o edge) para generar características sin dependencias de PyTorch.
- Moderación o deduplicación de contenido visual: detectar imágenes duplicadas o casi duplicadas en plataformas mediante comparación de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona detalles de exportación y paridad numérica en `manifest.json`, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de un ViT-S (~21M parámetros, cifra no confirmada) y un repositorio de 0,1 GB, la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos unos pocos GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), así como el propio framework SCM. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| scm-dinov3-vits16-onnx | ViT-S (cifra no confirmada) | imagen, parches 16x16 | DINOv3 License | ONNX | Exportación para SCM |
| timm/vit_small_patch16_dinov3.lvd1689m | ViT-S | imagen, parches 16x16 | DINOv3 License | safetensors (PyTorch) | Modelo original del que deriva |
| Otros backbones ViT-S (p. ej. CLIP ViT-S/16) | ViT-S | imagen, parches 16x16 | variable (MIT/Apache en algunos) | PyTorch/ONNX | Alternativa con embeddings texto-imagen; datos no verificados aquí |

La información disponible no permite comparar rendimiento numérico con alternativas; los datos de la tabla se limitan a lo documentado o a características generales de la categoría.

## Limitaciones y advertencias

- Licencia DINOv3 License, no Apache-2.0: exige acompañar cualquier distribución de los pesos o derivados con una copia del acuerdo y limita usos como ingeniería inversa y usos sujetos a controles comerciales. Revisar antes de uso comercial.
- Modelo de visión sin capacidades de lenguaje, razonamiento ni generación de texto.
- Sesgos: no documentados en la información disponible; al entrenarse sobre LVD-1689M puede heredar sesgos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las características pueden producir resultados poco fiables en dominios muy alejados del entrenamiento.
- No se documentan límites de resolución de entrada ni requisitos de preprocesado en la información disponible.
- La exportación ONNX es de un único autor y cuenta con pocas descargas (18) y ningún "like"; conviene validar la paridad numérica con el modelo original antes de usarla en producción.
- No hay información sobre idiomas ni sobre cuantizaciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-dinov3-vits16-onnx
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3 de Meta: https://ai.meta.com/resources/models-and-libraries/dinov3-license
