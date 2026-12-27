# kishor1123/docshred-cnn

## Resumen

`docshred-cnn` es un conjunto de modelos baseline de visión por computador publicados por el usuario de Hugging Face `kishor1123` para una tarea muy específica: la reconstrucción de documentos triturados. Dado un conjunto de fragmentos de una página pasada por una trituradora, el modelo produce un vector por cada lado de cada fragmento, de modo que el producto escalar entre vectores permite estimar qué fragmento va a la derecha o debajo de otro y reordenar la página completa resolviendo un problema de ensamblaje tipo puzle. El repositorio agrupa dos arquitecturas CNN: ResNet-50 (`timm/resnet50.a1_in1k`) y EfficientNetV2-S (`timm/tf_efficientnetv2_s.in21k_ft_in1k`), con un modelo independiente por tipo de trituradora (corte en tiras, corte cruzado y microcorte) y una variante de EfficientNetV2-S reentrenada para tiras reales.

El modelo no es un modelo generativo ni un LLM: es una red neuronal convolucional pequeña (0,7 GB de repositorio, pesos de unos 90 MB por variante) que actúa como extractor de embeddings de bordes. Su relevancia es metodológica: sirve como línea base de comparación frente a los modelos propios del autor basados en DINOv3 y ConvNeXtV2 (`docshred-dinov3` y `docshred-convnextv2`), que el propio autor describe como claramente superiores. El repositorio incluye código de evaluación (`shredbench`), tabla de resultados sobre 4.999 páginas de test y una demo web independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet-50 y EfficientNetV2-S) con cabeza de attention pooling por lado del fragmento |
| Parametros totales | no disponible (peso por checkpoints de unos 90 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es modelo de lenguaje; trabaja con imagen de fragmento a 150 dpi) |
| Tipos de cuantizacion | no disponible (solo se menciona una demo con Shred-JEPA de 4 bits perteneciente a otro modelo) |
| Idiomas soportados | no disponible (documentos en DocLayNet, sin desglose idiomático) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `timm`) |

## Arquitectura y entrenamiento

Los dos backbones son CNN estándar preentrenados en ImageNet (`timm/resnet50.a1_in1k` y `timm/tf_efficientnetv2_s.in21k_ft_in1k`) sobre los que se añade una pequeña cabeza de attention pooling que devuelve un embedding por cada lado del fragmento. Cada fragmento se lleva a un lienzo (`canvas`) definido por la especificación de la trituradora (`spec.flat` o `spec.curled`) antes de pasar por la red. El entrenamiento es contrastivo con pérdida InfoNCE y optimizador AdamW con planificador coseno: los vecinos verdaderos de cada fragmento se comparan contra el resto de fragmentos del batch, mayoritariamente pertenecientes a la misma página. Las primeras ejecuciones se hicieron a 20.000 pasos con una mezcla equilibrada de fragmentos planos y curvados. Existe una variante `strip/effnetv2_s_robust` reentrenada con bordes que no encajan exactamente, para tiras procedentes de trituradoras reales.

El dataset de entrenamiento es DocShred (`kishor1123/DocShred`), generado a partir de páginas de DocLayNet (documentos financieros, científicos, legales y técnicos, patentes y manuales). El conjunto de test consta de 4.999 páginas. No se documentan innovaciones técnicas como decodificación especulativa ni atención lineal; la aportación se reduce al esquema de puntuación por producto escalar entre embeddings de lado.

## Capacidades

- Estimación de vecino derecho e inferior entre fragmentos de una página triturada mediante producto escalar de embeddings.
- Soporte de tres tipos de corte: tiras (6 mm, unas 37 piezas por página), corte cruzado (4 x 40 mm, unas 450 piezas) y microcorte (2 x 15 mm, unas 2.200 piezas).
- Manejo de fragmentos planos y curvados (dos variantes de evaluación por especificación).
- Integración con resolución de puzles mediante la librería `elkai` (resolución del ciclo de orden óptimo tras la matriz de puntuación).
- Inferencia sobre GPU CUDA o CPU (`torch.device("cuda" if ... else "cpu")`).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni visión general más allá de la clasificación de bordes de fragmento.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Reconstrucción de documentos triturados en contexto forense: a partir de trozos escaneados a 150 dpi, el modelo puntúa pares de fragmentos y un solver de puzle recupera el orden de la página, útil como apoyo a peritos documentales.
- Línea base de investigación en reconstrucción documental: permite comparar nuevos modelos (DINOv3, ConvNeXtV2, futuros backbones) frente a un baseline reproducible con código de evaluación incluido (`shredbench.evaluate`).
- Evaluación de pipelines de digitalización segura: los resultados sobre 4.999 páginas de DocLayNet (por ejemplo, 87,9 % de vecino inferior correcto en corte cruzado plano con EfficientNetV2-S) permiten dimensionar si el método es viable antes de invertir en otro backbone.
- Recuperación de documentos para cumplimiento normativo: en escenarios donde se han triturado expedientes por error o por destrucción no autorizada, el modelo puede procesar fragmentos de documentos financieros, legales o patentes, categorías presentes en DocLayNet.
- Procesado de tiras reales con la variante `strip/effnetv2_s_robust`: sobre 100 páginas reales de S-Cdip (2.291 tiras) alcanza 77,4 % de vecino derecho correcto y 34 páginas perfectas de 100, lo que permite plantear su uso en pruebas controladas con trituradoras de tiras.
- Integración en herramientas de escritorio o web sin GPU: al ser CNN de unos 90 MB y permitir inferencia en CPU, encaja en utilidades locales que reconstruyan páginas sin enviar imágenes a la nube.
- Benchmarking de algoritmos de ensamblaje: la separación entre el módulo de puntuación (matriz `right[i, j]`) y el solver de puzle permite sustituir únicamente este último para medir el impacto del ensamblaje sobre los embeddings del modelo.

## Benchmarks y rendimiento

Resultados en test sobre 4.999 páginas (porcentajes). "Right" y "below" indican el porcentaje de fragmentos cuyo vecino verdadero en ese lado obtiene la puntuación más alta entre todos los fragmentos de la página; "perfect pages" es el porcentaje de páginas reordenadas correctamente por completo.

| Corte (piezas/página) | Modelo | Flat: right | Flat: below | Flat: perfect pages | Curled: right | Curled: below | Curled: perfect pages |
|---|---|---|---|---|---|---|---|
| Tiras 6 mm (~37) | ResNet-50 | 35,3 | no disponible | 0,0 | 25,2 | no disponible | 0,1 |
| Tiras 6 mm (~37) | EfficientNetV2-S | 47,7 | no disponible | 0,0 | 31,7 | no disponible | 0,9 |
| Corte cruzado 4x40 mm (~450) | ResNet-50 | 8,3 | 72,2 | no disponible | 12,3 | 50,6 | no disponible |
| Corte cruzado 4x40 mm (~450) | EfficientNetV2-S | 13,1 | 87,9 | no disponible | 40,9 | 61,7 | no disponible |
| Microcorte 2x15 mm (~2.200) | ResNet-50 | 7,5 | 83,8 | no disponible | 1,0 | 37,3 | no disponible |
| Microcorte 2x15 mm (~2.200) | EfficientNetV2-S | 46,4 | 93,3 | no disponible | 7,4 | 57,2 | no disponible |

Resultados sobre 100 páginas reales de S-Cdip (2.291 tiras, Paixão et al., 2020), sin entrenamiento con tiras reales salvo donde se indica:

| Modelo | Tamano | Vecino derecho | Joins tras resolver | Paginas perfectas |
|---|---|---|---|---|
| `strip/effnetv2_s` antes del reentrenamiento | 90 MB | 55,0 | 69,9 | 9 de 100 |
| `strip/effnetv2_s_robust` | 90 MB | 77,4 | 89,8 | 34 de 100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de backbone (ResNet-50 o EfficientNetV2-S con safetensors de ~90 MB), las exigencias deben situarse en el orden de pocos GB, pero no hay cifra publicada.
- GPU recomendadas: el código soporta cualquier dispositivo CUDA (`torch.device("cuda" if torch.cuda.is_available() else "cpu")`) y CPU; no se recomiendan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabida en GPU de consumo: si cabe, dado el tamaño reducido del checkpoint, aunque no se cuantifica; también funciona en CPU.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` + `timm` + `safetensors`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Contexto / entrada | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `docshred-cnn` (ResNet-50) | ResNet-50 | Fragmento a 150 dpi | 87,9 % below en cross flat con EffNet; ResNet queda por debajo (72,2 % below en cross flat) | Apache-2.0 | HF: kishor1123/docshred-cnn |
| `docshred-cnn` (EfficientNetV2-S) | EfficientNetV2-S | Fragmento a 150 dpi | 46,4 % right en micro flat; 40,9 % right en cross curled | Apache-2.0 | HF: kishor1123/docshred-cnn |
| `docshred-dinov3` (Shred-JEPA) | DINOv3 | Fragmento a 150 dpi | 81,2 % vecino derecho en tiras reales | no disponible en la informacion | HF: kishor1123/docshred-dinov3 |
| `docshred-convnextv2` | ConvNeXtV2 | Fragmento a 150 dpi | descritos por el autor como superiores a los CNN baseline | no disponible en la informacion | HF: kishor1123/docshred-convnextv2 |
| DeepRec (Paixão et al., 2020) | no disponible | Tiras reales S-Cdip | benchmark de tiras reales de referencia, usado como test | no disponible | github.com/thiagopx/deeprec-pr20 |

## Limitaciones y advertencias

- Entrenados solo con trituradora simulada: los modelos de las tablas dependen de la línea de corte, que la simulación deja idéntica en ambos lados. Sobre tiras reales solo rinde la variante `strip/effnetv2_s_robust`.
- Los modelos reentrenados aceptan únicamente piezas planas.
- No hay pruebas sobre piezas reales de corte cruzado ni de microcorte.
- Las piezas deben estar en posición vertical, con la cara impresa hacia arriba, a 150 dpi y proceder de una única página.
- Los datos de entrenamiento son páginas de DocLayNet (financieras, científicas, legales y técnicas, patentes y manuales); no están representados manuscritos, recibos ni cartas.
- Las tiras curvadas siguen siendo un caso difícil, con porcentajes entre 1,0 % y 40,9 % en "right" según el modelo y tipo de corte.
- Riesgo de alucinación no aplica directamente (no es modelo generativo), pero el modelo puede asignar vecinos incorrectos cuando los bordes no aportan señal suficiente, dando lugar a reconstrucciones erróneas sin aviso.
- Sesgos no documentados, aunque heredan los del dataset DocLayNet y de los backbones preentrenados en ImageNet.
- Licencia Apache-2.0 por heredad de los pesos preentrenados, según la model card; sin restricciones adicionales publicadas para uso comercial.
- No dispone de pipeline de Hugging Face ni de interfaz de inferencia directamente invocable desde la API de HF.

## Enlaces

- Hugging Face: https://huggingface.co/kishor1123/docshred-cnn
- Dataset: https://huggingface.co/datasets/kishor1123/DocShred
- Código, resultados y white paper: https://github.com/kishordgupta/docshred
- Demo web (usa docshred-dinov3, no estos modelos): https://kishordgupta.github.io/docshred/webdemo/
- Modelo de referencia superior: https://huggingface.co/kishor1123/docshred-dinov3
- Modelo alternativo: https://huggingface.co/kishor1123/docshred-convnextv2
- Benchmark S-Cdip (Paixão et al., 2020): https://github.com/thiagopx/deeprec-pr20
- Backbones base: https://huggingface.co/timm/resnet50.a1_in1k y https://huggingface.co/timm/tf_efficientnetv2_s.in21k_ft_in1k
