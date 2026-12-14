# hf-intelligence-index/resnet-cifar-degradation

## Resumen

`hf-intelligence-index/resnet-cifar-degradation` es un repositorio de reproducibilidad, no un modelo de lenguaje. Contiene una reproducción a pequeña escala del experimento de degradación por profundidad descrito en la sección 4.2 del artículo *Deep Residual Learning for Image Recognition* (He, Zhang, Ren, Sun, CVPR 2016, arXiv:1512.03385). El autor, `hf-intelligence-index`, entrena cuatro redes convolucionales sobre CIFAR-10 —`plain20`, `plain56`, `resnet20` y `resnet56`— con una receta idéntica y una única semilla, para comprobar si una red "plain" más profunda optimiza peor que una más superficial y si las conexiones residuales de identidad eliminan esa dificultad.

El interés del repositorio es metodológico: documenta con precisión qué afirma realmente el artículo original (que en CIFAR-10 la comparación plain-vs-plain solo aparece como curva en las figuras 1 y 6, sin valores numéricos en tabla) y reproduce el patrón cualitativo, no una cifra publicada. Incluye un script `reproduce.py` con dependencias fijadas mediante cabecera PEP 723, los `state_dict` de los cuatro modelos y un `results.json` con la ejecución de referencia.

No es un modelo utilizable para inferencia generativa ni para tareas de visión en producción: es un artefacto de investigación educativa sobre optimización de redes profundas, con pesos de 269.722 y 853.018 parámetros respectivamente para profundidades 20 y 56.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet / red convolucional "plain" (6n+2 capas ponderadas, filtros 16/32/64 sobre mapas 32/16/8) |
| Parametros totales | 269.722 (profundidad 20) y 853.018 (profundidad 56) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 32x32 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | `state_dict` de PyTorch en `checkpoints/` |

## Arquitectura y entrenamiento

Cuatro redes convolucionales con la arquitectura de la sección 4.2 del artículo: 6n+2 capas ponderadas, tres etapas con 16, 32 y 64 filtros sobre mapas de características de 32, 16 y 8 píxeles. Las variantes `plain` no tienen atajos; las `resnet` usan atajos de identidad de la opción A (sin parámetros, con zero-padding y subsampling cuando cambia la dimensión). El script verifica mediante aserciones tanto el número de capas como que cada pareja plain/residual tiene exactamente el mismo número de parámetros.

El entrenamiento sigue la receta del artículo con diferencias documentadas: subconjunto de 10.000 imágenes de entrenamiento y 2.000 de test (frente a 50.000 y 10.000), 3.000 iteraciones con batch 128 (unas 38 épocas frente a ~164), SGD con momentum 0,9 y weight decay 1e-4, learning rate inicial 0,1 con divisiones por 10 al 50% y 75% de los pasos, aumento de datos con pad-4, recorte aleatorio 32x32 y volteo horizontal, inicialización He, batch normalization, sin dropout y precisión fp32. La diferencia crítica es el presupuesto de pasos: ambas redes plain están claramente infraentrenadas en términos absolutos, de modo que solo el orden relativo entre ellas es informativo.

## Capacidades

- Clasificación de imágenes de 32x32 sobre CIFAR-10 (10 clases).
- Reproducción controlada de experimentos de degradación por profundidad con semilla configurable.
- Registro simultáneo de precisión de entrenamiento y de test, necesario porque la afirmación del artículo se formula sobre el error de entrenamiento.
- Comparación pareada plain/residual con igualdad de parámetros garantizada por aserciones.
- Ejecución reproducible con dependencias fijadas vía PEP 723 y `uv`.
- Configuración por flags: `--train-size`, `--test-size`, `--steps`, `--lr`, `--batch-size`, `--seed`, `--out`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Docencia de aprendizaje profundo: ilustrar en clase, con una ejecución de nueve minutos en una T4, por qué una red más profunda sin conexiones residuales optimiza peor que una más superficial, usando las cifras de precisión de entrenamiento y test del `results.json`.
- Validación de pipelines de reproducibilidad: servir de plantilla para scripts con dependencias fijadas mediante PEP 723 y `uv run`, con semillas y presupuestos de pasos parametrizados.
- Estudio de la brecha entre entrenamiento y test: el repositorio registra ambas métricas, lo que permite analizar si la degradación observada es un fallo de ajuste (como sostiene el artículo) y no sobreajuste.
- Auditoría de afirmaciones en artículos: el README documenta explícitamente que el artículo no publica valores numéricos plain-20/plain-56 en CIFAR-10, útil como ejemplo de lectura crítica de resultados gráficos frente a tabulares.
- Experimentos de escalado de presupuesto: los flags permiten subir `--steps` o el tamaño de datos para comprobar si `resnet56` se aproxima al 6,97% de error de la tabla 6 del artículo.
- Referencia base para comparar variantes de atajos: el código de la opción A (zero-pad más subsampling) sirve como punto de partida para probar alternativas de proyección con parámetros.
- Benchmark de hardware modesto: con 579 MB de memoria GPU pico, es un caso de prueba ligero para verificar entornos de entrenamiento en tarjetas de 16 GB o menos.

## Benchmarks y rendimiento

Resultados de la ejecución de referencia (semilla 1, T4, 532 s de entrenamiento total):

| run | test acc | train acc | parametros | tiempo de entrenamiento |
|---|---|---|---|---|
| `plain20` | 0.6765 | 0.7577 | 269.722 | 68 s |
| `plain56` | 0.2735 | 0.2631 | 853.018 | 188 s |
| `resnet20` | 0.6705 | 0.7335 | 269.722 | 71 s |
| `resnet56` | 0.5850 | 0.6357 | 853.018 | 200 s |

Lectura de los datos: `plain56` queda 40,3 puntos por debajo de `plain20` en test (27,35% frente a 67,65%) y la misma brecha aparece en entrenamiento (26,31% frente a 75,77%), lo que confirma que la red profunda no sobreajusta sino que no consigue ajustar los datos. `resnet56` supera a `plain56` en 31,2 puntos (58,50% frente a 27,35%) y más que duplica su precisión de entrenamiento. Aun así, `resnet56` sigue 8,6 puntos por debajo de `resnet20` en este presupuesto de pasos.

Cifras del artículo original (tabla 6, solo filas ResNet, error de test en CIFAR-10): 20 capas 8,75% con 0,27M parámetros; 32 capas 7,51% con 0,46M; 44 capas 7,17% con 0,66M; 56 capas 6,97% con 0,85M; 110 capas 6,43% (6,61±0,16) con 1,7M; 1202 capas 7,93% con 19,4M. La única tabla numérica plain-vs-plain del artículo es la tabla 2 de ImageNet: plain-18 con 27,94% de error top-1 frente a plain-34 con 28,54%, mientras ResNet-34 (25,03%) supera a ResNet-18 (27,88%).

## Requisitos de hardware

- VRAM pico medida: 579 MB en la ejecución de referencia, por lo que cabe en cualquier GPU de 16 GB o superior.
- GPU recomendadas: NVIDIA T4 (unos 9 minutos para los cuatro modelos), o cualquier GPU consumer moderna (RTX 3060, RTX 4090) con margen sobrado.
- Cabe en GPU consumer de gama baja y en tarjetas de 8 GB sin problema; el cuello de botella no es la memoria.
- Despliegue: no aplica servidor de inferencia; se ejecuta con `uv run reproduce.py --seed 1`. Alternativas de empaquetado como vLLM, llama.cpp, Ollama o TGI no son aplicables a este artefacto.
- Latencia y throughput: 68 s (`plain20`), 188 s (`plain56`), 71 s (`resnet20`) y 200 s (`resnet56`) en T4 con el presupuesto de 3.000 iteraciones.

## Comparativa con modelos similares

| Aspecto | Este repositorio | ResNet-20/56 original (Caffe, artículo) | Implementaciones de referencia tipo torchvision |
|---|---|---|---|
| Parametros | 269.722 / 853.018 | 0,27M / 0,85M (tabla 6) | ~0,27M / ~0,85M para CIFAR |
| Datos de entrenamiento | 10.000 imágenes (subconjunto con semilla) | 50.000 imágenes | Configurable, normalmente 50.000 |
| Épocas | ~38 | ~164 | Variable |
| Error de test CIFAR-10 | 32,35% (`plain20`), 72,65% (`plain56`), 32,95% (`resnet20`), 41,50% (`resnet56`) | 8,75% (ResNet-20), 6,97% (ResNet-56); sin cifras plain | Depende de la receta |
| Precisión | fp32 | fp32 (Caffe) | fp32 / fp16 / bf16 |
| Licencia | apache-2.0 | no disponible en el repositorio | BSD-3-Clause (torchvision) |
| Propósito | Reproducibilidad del experimento de degradación | Publicación original | Biblioteca de modelos preentrenados |

No se dispone de comparaciones con otros repositorios de reproducibilidad en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto y no soporta tool calling ni agentes.
- Las precisiones absolutas son bajas por diseño (subconjunto de datos y ~38 épocas); solo el orden relativo entre las cuatro ejecuciones es interpretable.
- Una sola semilla en la ejecución de referencia, frente a cinco ejecuciones para la profundidad 110 en el artículo; la variabilidad entre semillas no está caracterizada.
- El artículo no publica valores numéricos de error de test para plain-20 y plain-56 en CIFAR-10, por lo que no existe una cifra objetivo que reproducir exactamente.
- Los pesos son `state_dict` de PyTorch en fp32; no se ofrecen cuantizaciones ni formatos GGUF/ONNX.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el contenido es material de investigación sin garantías de idoneidad para producción.
- El repositorio ocupa 0,0 GB según los metadatos y no declara pipeline; no está pensado para descarga e inferencia directa mediante la API de Hugging Face.
- No se han documentado sesgos ni riesgos de alucinación porque el artefacto no realiza generación de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/resnet-cifar-degradation
- Artículo original (arXiv): https://arxiv.org/abs/1512.03385
- Badge de ML Intern: https://hf.co/datasets/huggingface/badges/resolve/main/built-with-ml-intern-lg.svg
- Ejecución con ML Intern (semilla 2): https://hf.co/chat?mode=ml-intern&prompt=Run%20reproduce.py%20with%20--seed%202%20and%20tell%20me%20whether%20plain56%20is%20still%20worse%20than%20plain20
- Ejecución con ML Intern (escalar presupuesto): https://hf.co/chat?mode=ml-intern&prompt=Raise%20the%20step%20budget%20in%20reproduce.py%20until%20resnet56%20approaches%20the%20paper%27s%206.97%25%20error
