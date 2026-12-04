# emon4075/banglafakecard-densenet121

## Resumen

DenseNet-121 — BanglaFakeCard es un clasificador de imágenes binario (Real vs. Fake) especializado en fotocards de noticias bengalíes, desarrollado por emon4075 como artefacto de referencia para el benchmark académico BanglaFakeCard (ICCIT 2026). Se trata de una CNN DenseNet-121 de 6,96 millones de parámetros y 2,87 GFLOPs que opera sobre entradas RGB de 224x224, sin componente textual ni OCR: clasifica únicamente a partir de señales visuales de la tarjeta.

Su relevancia no reside en el rendimiento absoluto, sino en la metodología de evaluación. El corpus BanglaFakeCard contiene 3.962 fotocards de 19 medios, donde cada medio es 100% auténtico o 100% falso y existen diferencias sistemáticas de resolución entre ambas clases. Bajo un split aleatorio estratificado el modelo alcanza 97,12% de accuracy, pero bajo evaluación outlet-disjoint (medios completos retenidos) cae a un Macro-F1 de 0,697 ± 0,149. Esa brecha de 0,268 cuantifica el atajo de aprendizaje (shortcut learning) que infla los resultados en benchmarks mal diseñados.

El modelo se publica con pesos en safetensors y ONNX, licencia MIT, e incluye un script de inferencia propio. Es un artefacto de investigación, no una herramienta de producción para moderación de contenido o verificación periodística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, timm) |
| Parámetros totales | 6,96 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantización | no disponible (pesos safetensors y ONNX en precisión original) |
| Idiomas soportados | bn, en (etiquetas de metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`model.onnx`) |
| Cómputo | 2,87 GFLOPs |
| Preprocesado | Resize(255) → CenterCrop(224) → normalización ImageNet |
| Etiquetas | 0 = Real (auténtica), 1 = Fake (fabricada) |
| Variantes incluidas | `outlet_disjoint` (folds 0-4) y `random` (fold 0) |

## Arquitectura y entrenamiento

DenseNet-121 es una red convolucional con conexiones densas entre bloques: cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque, lo que favorece la reutilización de características y reduce el número de parámetros frente a arquitecturas equivalentes en profundidad. Con 6,96 M de parámetros y 2,87 GFLOPs es un modelo muy ligero, adecuado para inferencia en CPU o GPUs de gama baja.

El entrenamiento se realizó sobre BanglaFakeCard (3.962 fotocards, 19 medios). La innovación metodológica clave es la evaluación outlet-disjoint con validación cruzada de 5 folds: se retienen pares completos de parodia (KK/BK, DS/DES, PA/PU, JM/JO, CH/CB) para evitar que el modelo memorice cabeceras o resolución. Además se aplica `ResolutionJitter` durante el entrenamiento para romper la correlación entre resolución de captura y etiqueta. No se especifica en la información disponible el número de épocas, el optimizador ni si hubo aumento de datos más allá del jitter de resolución.

## Capacidades

- Clasificación binaria de imágenes: distingue fotocards auténticas de fabricadas a partir de señales visuales.
- Detección de convenciones de branding visual: funciona mejor con fabricaciones que imitan marcas existentes (Tier 2) que con fabricaciones genéricas sin marca (Tier 3).
- Inferencia sobre imágenes RGB de 224x224 con preprocesado estándar ImageNet.
- Exportación a ONNX para despliegue en runtimes no Python.
- Script de inferencia incluido (`inference.py`) con API `BanglaFakeCardPredictor` y selección de protocolo (`outlet_disjoint` o `random`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No realiza OCR ni lee titulares en bengalí: la fusión multimodal quedó excluida del benchmark.

## Casos de uso

- Investigación en shortcut learning: el par de pesos `random` y `outlet_disjoint` permite reproducir la brecha de 0,268 en Macro-F1 y estudiar cómo los modelos CNN explotan metadatos de resolución y cabeceras de medio.
- Establecimiento de líneas base en benchmarks de verificación visual: el modelo sirve como suelo de referencia (junto al histograma de color de 16 bins con 0,682) contra el que medir arquitecturas más complejas.
- Docencia en evaluación de modelos: ilustra de forma cuantitativa por qué un split aleatorio estratificado no es válido cuando las clases correlacionan con la fuente de los datos.
- Auditoría de datasets de desinformación: permite detectar si un corpus de noticias falsas tiene fugas por medio o resolución antes de entrenar modelos mayores.
- Prototipado de clasificadores de imágenes de bajo coste: con 6,96 M de parámetros y exportación ONNX, sirve para validar pipelines de preprocesado e inferencia en entornos con recursos limitados.
- Comparación de protocolos de validación: el desglose por fold (Macro-F1 entre 0,470 y 0,886) es útil para estudiar la varianza entre particiones y el efecto de medios concretos en el rendimiento.

## Benchmarks y rendimiento

| Protocolo | Accuracy | Macro-F1 | Balanced Acc. | ROC-AUC |
|---|---|---|---|---|
| Outlet-disjoint (5-fold CV) | 0,703 | 0,697 ± 0,149 | 0,706 ± 0,148 | 0,764 ± 0,185 |
| Random estratificado (70/15/15) | 0,9712 | 0,9712 | 0,9714 | 0,9943 |

Desglose por fold en outlet-disjoint:

| Fold | Medios retenidos | Macro-F1 | Balanced Acc. | ROC-AUC |
|---|---|---|---|---|
| 0 | KK, BK, ST, BS | 0,703 | 0,714 | 0,705 |
| 1 | DS, DES, IT, GV | 0,470 | 0,479 | 0,476 |
| 2 | PA, PU, RT, XX | 0,691 | 0,699 | 0,831 |
| 3 | JM, JO, JG | 0,734 | 0,750 | 0,845 |
| 4 | CH, CB, SM, MB | 0,886 | 0,891 | 0,965 |

Recall por nivel de credibilidad (outlet-disjoint):

| Nivel | Recall | Descripción |
|---|---|---|
| Tier 1 (auténtica) | 0,715 | Tarjetas de medios verificados |
| Tier 2 (falsa con marca) | 0,759 | Fabricaciones con branding de parodia consistente |
| Tier 3 (falsa sin marca) | 0,297 | Fabricaciones genéricas sin marca (XX, solo fold 2) |

Referencias del benchmark: un clasificador que solo lee metadatos (cero píxeles) obtiene 93,8% en split aleatorio; un histograma de color de 16 bins obtiene 82,6% en split aleatorio y 0,682 de suelo en outlet-disjoint. El intervalo de confianza bootstrap al 95% para el Macro-F1 outlet-disjoint es [0,558, 0,820].

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (6,96 M de parámetros, ~28 MB de pesos); el cuello de botella es el tamaño de lote, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, T4, L4, A100 y H100 sin problemas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: 2,87 GFLOPs por imagen permiten decenas de imágenes por segundo en CPU moderna.
- Opciones de despliegue: PyTorch/timm, ONNX Runtime (peso `model.onnx` incluido), y cualquier servidor de inferencia compatible con ONNX (Triton, ONNX Runtime Server). No aplica vLLM, llama.cpp ni Ollama por ser un modelo de visión.
- Latencia y throughput: no se han publicado mediciones concretas en la información disponible; por el perfil de cómputo se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Protocolo | Macro-F1 / métrica | Licencia |
|---|---|---|---|---|---|
| DenseNet-121 BanglaFakeCard | 6,96 M | Clasificación Real/Fake | Outlet-disjoint | 0,697 | MIT |
| Histograma de color 16 bins | 0 (no paramétrico) | Clasificación Real/Fake | Outlet-disjoint | 0,682 (suelo) | no aplica |
| Clasificador de metadatos | 0 (solo metadatos) | Clasificación Real/Fake | Random split | 93,8% accuracy | no aplica |

No se dispone en la información proporcionada de otros modelos neuronales comparables publicados sobre el mismo corpus BanglaFakeCard; el autor menciona que este es uno de los dos únicos modelos que superan el suelo del histograma de color, pero no detalla el segundo.

## Limitaciones y advertencias

- Solo para investigación: el autor declara explícitamente que no es apto para moderación automática de contenido ni verificación periodística.
- No lee texto: al ser un modelo puramente visual, no procesa titulares en bengalí; la fusión OCR/multimodal quedó fuera del benchmark.
- Dependencia del branding: el recall en fabricaciones sin marca (Tier 3) cae al 29,7%, lo que indica que el modelo aprende convenciones visuales de marca, no veracidad factual.
- Varianza alta entre folds: el Macro-F1 oscila entre 0,470 (fold 1) y 0,886 (fold 4); el intervalo bootstrap [0,558, 0,820] refleja una incertidumbre considerable.
- Riesgo de fuga por resolución: a pesar del `ResolutionJitter`, la diferencia de resolución entre clases reales y falsas sigue siendo un atajo potencial en despliegues con datos de distinta procedencia.
- Dataset no incluido: las imágenes son material con copyright de terceros y deben solicitarse vía Harvard Dataverse (DOI 10.7910/DVN/W8K5BE); esto limita la reproducibilidad directa.
- Sesgo de dominio: entrenado exclusivamente con fotocards de medios bengalíes; no se espera generalización a otros idiomas, formatos de tarjeta o dominios visuales.
- Licencia MIT permite uso comercial del código y pesos, pero el corpus subyacente tiene sus propias restricciones de acceso académico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emon4075/banglafakecard-densenet121
- Demo interactiva (Space): https://huggingface.co/spaces/emon4075/banglaphotocard-checker
- Dataset BanglaFakeCard (Harvard Dataverse): https://doi.org/10.7910/DVN/W8K5BE
- Repositorio timm (librería): https://github.com/huggingface/pytorch-image-models
- ONNX Runtime: https://onnxruntime.ai/
