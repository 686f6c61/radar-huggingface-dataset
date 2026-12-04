# emon4075/banglafakecard-resnet50

## Resumen

El modelo `emon4075/banglafakecard-resnet50` es un clasificador de imágenes basado en ResNet-50, desarrollado por Md Abdullah Al Mamun Emon y colaboradores, que distingue photocards (tarjetas gráficas de noticias) auténticas de falsificadas en el contexto de medios bengalíes. Se enmarca en el corpus BanglaFakeCard, un conjunto de 3.962 photocards procedentes de 19 medios, presentado como material complementario para ICCIT 2026. El problema que aborda es la detección de desinformación visual en un ecosistema mediático donde las tarjetas gráficas se comparten masivamente en redes sociales y son difíciles de verificar manualmente.

Técnicamente es una CNN clásica de 23,51 millones de parámetros y 4,11 GFLOPs, con entrada de 224x224 RGB y normalización ImageNet. Su relevancia metodológica reside en la evaluación *outlet-disjoint*: en lugar de un split aleatorio (donde un clasificador que solo lee metadatos alcanza el 93,8% de accuracy), se retienen medios completos, forzando al modelo a generalizar más allá de las marcas de agua y las resoluciones de captura. Bajo ese protocolo obtiene un Macro-F1 de 0,695, con el ROC-AUC más alto del benchmark (0,792) y la menor varianza entre folds.

El modelo se distribuye en formato safetensors y ONNX, con licencia MIT, y está pensado exclusivamente como referencia de investigación en el benchmark, no como herramienta de moderación o verificación periodística en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) |
| Parametros totales | 23,51 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX en precisión original) |
| Idiomas soportados | bn, en (etiquetas del corpus; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (single-file) |
| Entrada | 224x224 RGB, Resize(255) → CenterCrop(224) → normalización ImageNet |
| Etiquetas | 0 = Real (auténtica), 1 = Fake (fabricada) |
| Cómputo por inferencia | 4,11 GFLOPs |
| Protocolo de pesos incluidos | outlet_disjoint (folds 0 a 4) |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de tipo CNN con bloques residuales, importada a través de la librería `timm`. No incorpora mecanismos de atención, transformers ni componentes multimodales: el modelo procesa únicamente la imagen de la photocard, sin leer el texto del titular en bengalí (la fusión OCR/multimodal quedó explícitamente excluida del benchmark). La cabeza de clasificación produce dos logits (Real/Fake).

El entrenamiento se realizó sobre el corpus BanglaFakeCard (3.962 photocards, 19 medios), con validación cruzada de 5 folds bajo protocolo *outlet-disjoint*: en cada fold se retienen medios completos, incluyendo pares de parodia completos (KK/BK, DS/DES, PA/PU, JM/JO, CH/CB). Durante el entrenamiento se aplica `ResolutionJitter` para evitar que el modelo explote la resolución de captura como atajo. La innovación metodológica destacable no está en la arquitectura sino en la evaluación: el autor documenta que un clasificador basado solo en metadatos alcanza el 93,8% y un histograma de color de 16 bins el 82,6% bajo split aleatorio, mientras que bajo el protocolo outlet-disjoint el suelo del histograma de color cae a 0,682, evidenciando cuánto del rendimiento aparente era *shortcut learning*.

## Capacidades

- Clasificación binaria de imágenes de photocards: Real (auténtica) vs. Fake (fabricada).
- Detección de señales visuales de marca y convenciones gráficas de medios bengalíes.
- Evaluación robusta a cambios de resolución gracias al `ResolutionJitter` aplicado en entrenamiento.
- Inferencia sobre imágenes individuales mediante un helper `BanglaFakeCardPredictor` incluido en el repositorio.
- Exportación a ONNX para despliegue en runtimes no Python.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No procesa texto: no lee titulares ni OCR.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Investigación en detección de desinformación visual: servir como baseline reproducible en estudios sobre *shortcut learning* en clasificación de imágenes periodísticas, gracias a la separación explícita entre split aleatorio y outlet-disjoint.
- Benchmark de referencia para nuevos modelos: el protocolo outlet-disjoint y las métricas por fold publicadas permiten comparar arquitecturas CNN bajo una evaluación menos sesgada que el split aleatorio convencional.
- Auditoría de sesgos en datasets: analizar por qué el modelo cae al 25,5% de recall en fabricaciones sin marca (Tier 3) ayuda a documentar la dependencia de convenciones visuales frente a contenido factual.
- Docencia en visión por computador: ejemplo práctico de cómo el rendimiento aparente de un clasificador se desploma cuando se eliminan atajos de metadatos y resolución.
- Prototipado de pipelines de verificación asistida: como componente de señal (no decisor) en flujos donde un humano revisa las alertas, dado su ROC-AUC de 0,792.
- Evaluación comparativa de modelos de imagen en contextos de bajos recursos: el corpus de 3.962 imágenes y 19 clases de medio permite estudiar generalización con datos limitados.
- Pruebas de despliegue ONNX en entornos edge: el modelo es lo bastante pequeño (23,51 M de parámetros, 4,11 GFLOPs) para validar pipelines de inferencia en CPU o GPUs modestas.

## Benchmarks y rendimiento

Resultados publicados por el autor (ICCIT 2026):

| Protocolo | Accuracy | Macro-F1 | Balanced Acc. | ROC-AUC | Notas |
|---|---|---|---|---|---|
| Outlet-Disjoint (5-Fold CV) | 0,703 | 0,695 ± 0,048 | 0,700 ± 0,046 | 0,792 ± 0,068 | IC bootstrap 95%: [0,564, 0,811] |
| Random Stratified (70/15/15) | 0,9560 | 0,9560 | 0,9562 | 0,9933 | Techo de atajo por outlet visto (Δ = 0,253) |

Desglose por fold (outlet-disjoint):

| Fold | Medios retenidos | Macro-F1 | Balanced Acc. | ROC-AUC |
|---|---|---|---|---|
| Fold 0 | KK, BK, ST, BS | 0,695 | 0,696 | 0,771 |
| Fold 1 | DS, DES, IT, GV | 0,634 | 0,641 | 0,697 |
| Fold 2 | PA, PU, RT, XX | 0,677 | 0,688 | 0,836 |
| Fold 3 | JM, JO, JG | 0,702 | 0,702 | 0,779 |
| Fold 4 | CH, CB, SM, MB | 0,768 | 0,770 | 0,876 |

Recall por nivel de credibilidad (outlet-disjoint):

| Nivel | Recall | Descripción |
|---|---|---|
| Tier 1 (Auténtica) | 0,659 | Tarjetas de medios auténticos verificados |
| Tier 2 (Fake con marca) | 0,830 | Fabricaciones con branding falso o de parodia consistente |
| Tier 3 (Fake sin marca) | 0,255 | Fabricaciones genéricas sin marca (XX, solo Fold 2) |

El autor indica que el modelo queda estadísticamente empatado con DenseNet-121 (p = 0,966) y ocupa el puesto n.º 2 del benchmark en Macro-F1 outlet-disjoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch pequeño; el modelo pesa 23,51 M de parámetros (unos 94 MB en FP32) y el repositorio completo ocupa 0,9 GB.
- GPU recomendadas: cualquier GPU moderna sirve; para throughput alto, A100, H100 o L4; para desarrollo, RTX 4090, RTX 3090 o RTX 4060.
- Cabe holgadamente en GPU de consumo: incluso GPUs integradas o CPU pueden ejecutar la inferencia a velocidades aceptables dado el bajo cómputo (4,11 GFLOPs por imagen).
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch con `timm`, y cualquier runtime compatible con safetensors. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Macro-F1 outlet-disjoint | ROC-AUC | Licencia |
|---|---|---|---|---|---|
| ResNet-50 (este modelo) | 23,51 M | 224x224 RGB | 0,695 ± 0,048 | 0,792 ± 0,068 | MIT |
| DenseNet-121 (referencia del benchmark) | no disponible | no disponible | empatado estadísticamente (p = 0,966) | no disponible | no disponible |
| Clasificador de metadatos (baseline) | no aplica | metadatos | no disponible | no disponible | no disponible |
| Histograma de color 16 bins (baseline) | no aplica | píxeles | suelo de 0,682 | no disponible | no disponible |

El benchmark del autor solo detalla explícitamente a DenseNet-121 como comparador directo; no se dispone de cifras completas de otros modelos del mismo benchmark en la información proporcionada.

## Limitaciones y advertencias

- Solo para investigación: el autor declara explícitamente que no es apto para moderación automática de contenido ni verificación periodística.
- No lee texto: el modelo es únicamente de imagen y no realiza OCR ni procesa titulares en bengalí.
- Dependencia de la marca visual: el recall en fabricaciones sin marca (Tier 3) es del 25,5%, lo que demuestra que el modelo detecta convenciones de branding, no la veracidad factual.
- Riesgo de *shortcut learning* residual: aunque el protocolo outlet-disjoint y el `ResolutionJitter` mitigan los atajos, el propio autor documenta que un histograma de color alcanza 0,682 de suelo, muy cerca del 0,695 del modelo.
- Varianza entre folds notable: la desviación estándar de Macro-F1 es 0,048 y el IC bootstrap del 95% es amplio ([0,564, 0,811]), lo que limita la confianza en despliegues con datos fuera de distribución.
- Sesgo de dominio: entrenado solo con photocards de medios bengalíes; no se espera transferencia directa a otros idiomas, países o formatos gráficos.
- Restricciones de datos: las imágenes del corpus son material de terceros con copyright y no se incluyen en el repositorio; el acceso académico requiere solicitud vía Harvard Dataverse (DOI: 10.7910/DVN/W8K5BE).
- Licencia MIT para los pesos, pero el uso comercial debe considerar las restricciones del corpus subyacente y la ausencia de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emon4075/banglafakecard-resnet50
- Demo interactiva (Space): https://huggingface.co/spaces/emon4075/banglaphotocard-checker
- Dataset en Harvard Dataverse (DOI): https://doi.org/10.7910/DVN/W8K5BE
- Repositorio del corpus BanglaFakeCard: no disponible
- Paper ICCIT 2026: no disponible (referenciado en la model card, sin enlace directo)
