# kishor1123/docshred-cnn

## Resumen

DocShred CNN es un conjunto de modelos de visión por computador desarrollados por el usuario kishor1123 para una tarea muy específica: la reconstrucción de documentos triturados. Dado un conjunto de fragmentos de una página destruida, el modelo genera un vector unitario por cada lado de cada fragmento, de modo que la probabilidad de que el fragmento *j* esté a la derecha (o debajo) del fragmento *i* se calcula como un producto escalar. Esto permite puntuar una página completa con una única multiplicación de matrices, lo que abre la puerta a resolver el rompecabezas mediante algoritmos de optimización combinatoria.

El repositorio agrupa dos arquitecturas CNN de referencia, ResNet-50 y EfficientNetV2-S, ambas partidas de pesos preentrenados en ImageNet (`timm/resnet50.a1_in1k` y `timm/tf_efficientnetv2_s.in21k_ft_in1k`), y tres variantes por tipo de trituradora: corte en tiras (strip-cut, unos 37 fragmentos por página), corte cruzado (cross-cut, unos 450 fragmentos) y micro-corte (micro-cut, unos 2.200 fragmentos). El autor las presenta explícitamente como líneas base débiles, incluidas para comparar con sus modelos más potentes basados en DINOv3 y ConvNeXtV2.

Su relevancia actual es acotada pero real: la recuperación de documentos destruidos tiene aplicaciones forenses, archivísticas y de investigación, y este repositorio aporta una metodología reproducible (dataset DocShred, pipeline de evaluación y código de inferencia) aunque el rendimiento en páginas reales no está validado. El tamaño del repositorio es de 0,6 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 y EfficientNetV2-S) con cabeza de attention-pooling por lado del fragmento |
| Parametros totales | no disponible (pesos derivados de ResNet-50 y EfficientNetV2-S, cifras exactas no publicadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

Cada modelo parte de un backbone convolucional preentrenado en ImageNet y le añade una pequeña cabeza de attention-pooling que produce un embedding por cada lado de un fragmento. La puntuación de adyacencia entre dos fragmentos es el producto escalar de sus vectores, lo que reduce el coste de evaluar una página completa a una única operación matricial.

El entrenamiento es contrastivo con pérdida InfoNCE, optimizador AdamW y esquema de learning rate coseno. En cada lote se enfrenta a los vecinos verdaderos de un fragmento contra el resto de fragmentos del lote, la mayoría procedentes de la misma página. Las primeras ejecuciones se hicieron durante 20.000 pasos con una mezcla equilibrada de fragmentos planos y curvados. Todos los modelos se entrenaron sobre el dataset DocShred, que contiene 4.999 páginas en el split de test. Los hiperparámetros de cada variante se guardan en el `config.json` de su carpeta correspondiente.

## Capacidades

- Predicción de adyacencia direccional entre fragmentos de una página triturada: para cada par (i, j) estima si j es el vecino derecho o inferior de i.
- Generación de embeddings por lado de fragmento, reutilizables para construir matrices de puntuación y resolver el orden con solvers tipo TSP (el ejemplo oficial usa `elkai`).
- Tres especializaciones por tipo de trituradora: strip-cut, cross-cut y micro-cut.
- Dos backbones alternativos (ResNet-50 y EfficientNetV2-S) para comparar coste y precisión.
- Procesamiento de imágenes RGBA a 150 dpi con fondo transparente alrededor del papel.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Reconstrucción forense de documentos triturados en investigaciones: el modelo puntúa la adyacencia entre fragmentos y un solver combinatorio reconstruye el orden; útil cuando se dispone de fragmentos digitalizados a 150 dpi y orientación correcta.
- Archivística y recuperación de patrimonio documental: permite priorizar qué páginas pueden reconstruirse automáticamente antes de recurrir a restauración manual, usando la variante cross-cut o micro-cut según el tipo de trituradora.
- Evaluación comparativa de modelos de reconstrucción: al ser líneas base publicadas con métricas reproducibles sobre el split de test de DocShred, sirven para medir la mejora de arquitecturas más modernas como DINOv3 o ConvNeXtV2.
- Investigación en visión por computador: el pipeline contrastivo con attention-pooling por lado es un caso de estudio reutilizable para tareas de matching y puzzle solving.
- Desarrollo de herramientas de escritorio o servidor para digitalización de archivos destruidos: la inferencia es ligera (dos CNN estándar) y puede ejecutarse en CPU o en GPU de consumo.
- Generación de datos sintéticos y benchmarking interno: el código `shredbench` permite repetir la evaluación sobre copias locales del dataset y comparar configuraciones planas frente a curvadas.
- Docencia y prototipado: el repositorio incluye un ejemplo mínimo de carga, extracción de vectores y cálculo de la matriz de adyacencia que sirve para explicar pipelines de matching visual.

## Benchmarks y rendimiento

Resultados sobre el split de test (4.999 páginas), en porcentaje. "Right" y "below" indican la proporción de fragmentos cuyo vecino verdadero en ese lado obtiene la puntuación más alta entre todos los fragmentos de la página. "Perfect pages" es la proporción de páginas reconstruidas por completo en el orden correcto.

### Strip-cut (tiras de 6 mm, unas 37 piezas por página)

| Modelo | Flat: right | Flat: perfect pages | Curled: right | Curled: perfect pages |
|---|---|---|---|---|
| ResNet-50 | 35,3 | 0,0 | 25,2 | 0,1 |
| EfficientNetV2-S | 47,7 | 0,0 | 31,7 | 0,9 |

### Cross-cut (4 x 40 mm, unas 450 piezas por página)

| Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|
| ResNet-50 | 8,3 | 72,2 | 12,3 | 50,6 |
| EfficientNetV2-S | 13,1 | 87,9 | 40,9 | 61,7 |

### Micro-cut (2 x 15 mm, unas 2.200 piezas por página)

| Modelo | Flat: right | Flat: below | Curled: right | Curled: below |
|---|---|---|---|---|
| ResNet-50 | 7,5 | 83,8 | 1,0 | 37,3 |
| EfficientNetV2-S | 46,4 | 93,3 | 7,4 | 57,2 |

EfficientNetV2-S supera a ResNet-50 en todas las configuraciones. La predicción del vecino inferior es mucho más fiable que la del vecino derecho en cross-cut y micro-cut, y el rendimiento cae de forma notable con fragmentos curvados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de ResNet-50 y EfficientNetV2-S en inferencia, el consumo es bajo (del orden de pocos GB con lotes pequeños), pero el autor no publica cifras.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el ejemplo oficial funciona también en CPU (`torch.device("cuda" if torch.cuda.is_available() else "cpu")`).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX moderna; no hay mediciones publicadas.
- Opciones de despliegue: PyTorch + `timm` + `safetensors`, con `huggingface_hub` para descargar los pesos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CNN de visión).
- Latencia y throughput: no disponibles.
- Dependencias del ejemplo oficial: `torch`, `timm`, `safetensors`, `huggingface_hub`, `pyarrow`, `pillow`, `numpy`, `elkai`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| docshred-cnn (este repo) | ResNet-50 / EfficientNetV2-S | Reconstrucción de documentos triturados | Strip-cut flat right 47,7 % (EffNetV2-S); micro-cut flat below 93,3 % | Apache-2.0 | Hugging Face |
| docshred-dinov3 | DINOv3 (según el autor, superior) | Reconstrucción de documentos triturados | No disponible en la información proporcionada | no disponible | Hugging Face |
| docshred-convnextv2 | ConvNeXtV2 (según el autor, superior) | Reconstrucción de documentos triturados | No disponible en la información proporcionada | no disponible | Hugging Face |

El propio autor indica que docshred-cnn es "mucho más débil" que docshred-dinov3 y docshred-convnextv2, y que se incluye como línea base de comparación. No se dispone de cifras de esos dos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente sobre triturados simulados; no se ha probado con papel triturado real.
- Los fragmentos deben estar en orientación vertical correcta, con la cara impresa hacia arriba, a 150 dpi y proceder de una sola página.
- El dominio de las páginas es el de DocLayNet (documentos financieros, científicos, legales y técnicos, patentes y manuales); no cubre escritura manuscrita, recibos ni cartas.
- Las tiras curvadas siguen siendo difíciles: en strip-cut curled, la tasa de páginas perfectas es de 0,0 % (ResNet-50) y 0,9 % (EfficientNetV2-S).
- En cross-cut y micro-cut la predicción del vecino derecho es muy baja en algunos casos (por ejemplo, 1,0 % en micro-cut curled con ResNet-50), lo que limita la reconstrucción automática completa.
- El modelo no es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Aunque la licencia es Apache-2.0, el uso comercial debería considerar que el rendimiento es de línea base y que no hay validación en escenarios reales.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual de los LLM, pero sí un riesgo claro de falsos positivos en la adyacencia que puede producir reconstrucciones incorrectas si se confía en la salida sin verificación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kishor1123/docshred-cnn
- Dataset DocShred: https://huggingface.co/datasets/kishor1123/DocShred
- Modelo base ResNet-50: https://huggingface.co/timm/resnet50.a1_in1k
- Modelo base EfficientNetV2-S: https://huggingface.co/timm/tf_efficientnetv2_s.in21k_ft_in1k
- Modelo comparativo docshred-dinov3: https://huggingface.co/kishor1123/docshred-dinov3
- Modelo comparativo docshred-convnextv2: https://huggingface.co/kishor1123/docshred-convnextv2
- Dataset de referencia DocLayNet (mencionado en las limitaciones): no se proporciona enlace en la información disponible
