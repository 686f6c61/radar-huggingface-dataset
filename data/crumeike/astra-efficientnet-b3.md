# crumeike/astra-efficientnet-b3

## Resumen

ASTRA EfficientNet-B3 es un modelo de clasificación de imágenes especializado en la evaluación de daños estructurales en edificios tras el paso de un tornado, a partir de fotografías de vista a nivel de calle. Lo desarrolla el grupo de investigación liderado por Robinson Umeike y colaboradores, y se publica junto al artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition" en Expert Systems with Applications (2026). El modelo resuelve un problema concreto: asignar automáticamente uno de los seis estados de daño de la taxonomía IN-CORE (DS0 a DS5) a cada imagen, lo que acelera la inspección post-desastre frente a la evaluación manual.

Técnicamente es un fine-tuning de EfficientNet-B3, una CNN con bloques MBConv y atención de canal (squeeze-and-excitation), con 10.792.750 parámetros y entrada de 384x384 píxeles. No es un modelo generativo ni un transformer: es un clasificador de imagen puro, por lo que su relevancia está acotada a pipelines de visión por computador para respuesta ante desastres.

Su interés actual radica en la combinación de un backbone ligero y bien conocido con un dataset específico de tornado (Quad-State Tornado Damage, QSTD) y una evaluación zero-shot sobre otro dataset (TMTD), lo que permite estimar su capacidad de generalización entre eventos distintos. La licencia MIT y el tamaño reducido del repo (0,1 GB) facilitan su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (CNN con bloques MBConv y squeeze-and-excitation) |
| Parametros totales | 10.792.750 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384x384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, pero no se documenta) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un EfficientNet-B3 adaptado a clasificación de 6 clases. EfficientNet-B3 emplea escalado compuesto de profundidad, anchura y resolución, con bloques MBConv y módulos de squeeze-and-excitation; la entrada se redimensiona a 384x384 y se normaliza con media y desviación estándar de ImageNet. La cabeza de clasificación se sustituye por una de 6 salidas correspondientes a los estados de daño DS0-DS5.

El entrenamiento se realizó sobre el dataset QSTD (Quad-State Tornado Damage), con los siguientes hiperparámetros: batch size 64, optimizador Adam, learning rate 0,001, sin weight decay, sin scheduler, pérdida de entropía cruzada, sin dropout, aumentación de datos básica, 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `efficientnet_b3_20250520_022026`. No se documenta el número de imágenes de entrenamiento, la composición del dataset ni si hubo etapas de preentrenamiento adicionales más allá del backbone ImageNet. Los datasets QSTD y TMTD están pendientes de publicación según la model card.

## Capacidades

- Clasificación de imágenes de vista a nivel de calle en seis estados de daño: DS0 (sin daño), DS1 (leve), DS2 (moderado), DS3 (extenso), DS4 (completo) y DS5 (escombros).
- Evaluación ordinal: además de la accuracy Top-1, se reporta una accuracy ordinal que tiene en cuenta la proximidad entre clases de daño.
- Generalización zero-shot a otros eventos de tornado (evaluado sobre TMTD sin entrenamiento previo en ese dataset).
- Inferencia sobre imágenes RGB redimensionadas a 384x384 con normalización ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general más allá de la clasificación de daño.

## Casos de uso

- Evaluación rápida de daños post-tornado: el modelo clasifica imágenes de calle en uno de los seis estados IN-CORE, lo que permite priorizar inspecciones presenciales en las zonas con mayor severidad estimada.
- Triaje de imágenes en plataformas de crowdsourcing: integrado en un pipeline que recibe fotos de ciudadanos o drones, filtra y etiqueta automáticamente las que muestran daño estructural relevante.
- Apoyo a agencias de gestión de emergencias: genera mapas de severidad a partir de recorridos fotográficos georreferenciados, con la accuracy reportada (78,46 % en QSTD) como referencia de fiabilidad.
- Investigación en ingeniería de vientos: permite etiquetar grandes volúmenes de imágenes de campo para estudios de fragilidad y modelos de pérdida, reduciendo el trabajo manual de anotación.
- Seguimiento de la recuperación: al aplicar el modelo a imágenes repetidas en el tiempo de las mismas ubicaciones, se puede monitorizar la evolución del estado de los edificios.
- Validación cruzada entre eventos: la evaluación zero-shot en TMTD (46,30 % de accuracy) sirve para estimar el rendimiento esperado al desplegar el modelo en un tornado distinto al de entrenamiento, útil para calibrar expectativas antes de producción.
- Componente de un sistema mayor de inspección automatizada: al ser un modelo ligero (10,8 M de parámetros), puede ejecutarse en GPUs de consumo o incluso en CPU para lotes pequeños, integrándose como etapa de clasificación dentro de un pipeline de visión más amplio.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Accuracy ordinal Top-1 |
|---|---|---|---|---|
| QSTD test | 78,46 | 67,69 | 77,49 | 90,97 |
| TMTD (zero-shot) | 46,30 | 34,84 | 45,36 | 76,26 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de ese dataset. No se han publicado en la información disponible comparaciones con otros modelos en las mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (10,8 M de parámetros, unos 43 MB de pesos) más el espacio de activaciones para imágenes de 384x384, que es reducido.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sobradamente. También es viable en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos integrados con suficiente memoria.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, o el código ASTRA disponible en el repositorio del autor (`python main.py --hf_model crumeike/astra-efficientnet-b3`). No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA EfficientNet-B3 | 10,79 M | 384x384 | Clasificación de daño post-tornado (6 clases) | MIT | Hugging Face |
| EfficientNet-B3 (ImageNet) | 12,23 M | 300x300 | Clasificación ImageNet (1000 clases) | Apache 2.0 (referencia) | Amplia |
| ResNet-50 | 25,6 M | 224x224 | Clasificación ImageNet | BSD-3 | Amplia |

La comparación con backbones genéricos es solo orientativa: ASTRA está especializado en una tarea de dominio muy concreto y no compite en clasificación general. No se dispone de otros modelos públicos de clasificación de daño post-tornado con los que comparar directamente en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en evaluación zero-shot sobre otro evento (46,30 % de accuracy en TMTD frente a 78,46 % en QSTD), lo que indica una generalización limitada entre tornados y condiciones de captura distintas.
- El Macro-F1 en QSTD (67,69) es sensiblemente inferior a la accuracy, lo que sugiere desequilibrio entre clases y peor rendimiento en las clases minoritarias.
- No se documentan sesgos específicos, pero al entrenarse sobre un único evento (Quad-State Tornado) puede estar sesgado hacia las condiciones arquitectónicas, de iluminación y de captura de ese evento.
- Riesgo de clasificación errónea en imágenes con oclusión, daño parcial o vistas no frontales; no se reportan análisis de calibración ni de incertidumbre.
- Los datasets QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad y la evaluación independiente.
- La model card no documenta el número de imágenes de entrenamiento ni la composición del dataset, lo que limita el análisis de posibles sesgos.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- No apto para decisiones críticas de seguridad sin supervisión humana: es una herramienta de apoyo a la inspección, no un sustituto de la evaluación estructural profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-efficientnet-b3
- Código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
