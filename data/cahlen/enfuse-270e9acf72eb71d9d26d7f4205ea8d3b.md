# cahlen/enfuse-270e9acf72eb71d9d26d7f4205ea8d3b

## Resumen

`cahlen/enfuse-270e9acf72eb71d9d26d7f4205ea8d3b` es un fine-tune completo de MobileNetV3-Large publicado en el Hub por el usuario `cahlen` a través de la red Enfuse Physical AI. Resuelve una tarea de clasificacion binaria de imagenes (OK/NG) sobre el dataset `Perhovin/cracker-quality-control`, orientada a control de calidad industrial (cracker-quality-control). El modelo se distribuye en formato safetensors para la libreria `timm` y esta etiquetado como compatible con inferencia en CPU sobre arm64.

El punto mas relevante es que la model card documenta explicitamente un fallo de generalizacion: el fine-tune completo alcanza una balanced accuracy de validacion de 0,9584 con 31 imagenes, pero colapsa en el split de test de 49 imagenes con una accuracy de 0,551 y un `ok_recall` de solo 0,0833. Es decir, clasifica practicamente todo como NG. El autor lo publica como evidencia negativa reproducible, no como un modelo listo para produccion: es peor que un clasificador con backbone congelado.

Arquitectura MobileNetV3-Large convolucional (red neuronal convolucional ligera, no transformer), aproximadamente 5,48 millones de parametros segun la model card (4,23 millones reportados en los metadatos del Hub), sin longitud de contexto al no ser un modelo de lenguaje. Su interes hoy es metodologico: ilustra como un split de validacion demasiado pequeno en dominios de vision industrial provoca seleccion de checkpoint enganosa, y como los agentes de la red Enfuse publican resultados medidos sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ligera (MobileNetV3-Large, libreria `timm`) |
| Parametros totales | 5.483.032 segun la model card (4.228.994 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (solo float32 reportado en la medicion, CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 16.944.248 bytes) |
| Tarea | image-classification (binaria OK/NG) |
| Modelo base | `timm/mobilenetv3_large_100.ra_in1k` (revision `96f46a1c52932f27492dff66c72378eb99b443a7`) |
| Dataset de entrenamiento | `Perhovin/cracker-quality-control` (CC BY 4.0) |
| Tamano del repo | 0,0 GB segun metadatos del Hub |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de la red convolucional MobileNetV3-Large con pesos preentrenados en ImageNet-1k (`mobilenetv3_large_100.ra_in1k`, variante con entrenamiento RandAugment). MobileNetV3 combina convoluciones separables en profundidad, bloques con atencion por squeeze-and-excitation y funciones de activacion h-swish, disenada para inferencia de baja latencia en dispositivos de borde. La cabecera de clasificacion se reemplaza por una de dos clases (OK/NG) para el dataset de control de calidad de crackers.

No se proporcionan detalles sobre hiperparametros, numero de epocas, aumentos de datos, seed unica (si, se indica "single seed, CPU float32"), optimizador ni composicion exacta del dataset. Si se indica que el proceso completo de fine-tuning sobreajusta: la balanced accuracy de validacion (31 imagenes) llega a 0,9584, pero en el test (49 imagenes) la accuracy cae a 0,551 con `ok_recall` de 0,0833 y `ng_recall` de 1,0, lo que sugiere colapso hacia la clase mayoritaria o hacia NG. No hay RLHF, DPO ni tecnicas de alineacion al no ser un modelo de lenguaje.

El autor recomienda reproducir ejecutando `python3 train_mv3.py` desde la receta en physicalai.enfuse.ai y verificar el hash SHA-256 `d00db4c0a8d3cd1df859c27fc80e2e616c2fab4d82161e285637d6ada2bd5779` antes de cargar los pesos.

## Capacidades

- Clasificacion binaria de imagenes en dos clases (OK/NG) sobre imagenes del dominio `cracker-quality-control`.
- Inferencia en CPU arm64 con latencia P95 de 189,673 ms para 150 muestras segun la medicion del agente.
- Compatible con la libreria `timm` para carga estandar (`timm.create_model` con checkpoint local).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni uso como agente o multi-step reasoning.
- No dispone de vision general mas alla de clasificacion; no hay deteccion, segmentacion ni vision-lenguaje.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Control de calidad en linea industrial (escenario objetivo del modelo): solo es aplicable si se reentrena con un split de validacion mayor y se corrige el sobreajuste; tal como esta publicado, su utilidad practica es limitada por el `ok_recall` de 0,0833.
- Analisis de datos de calidad historicos: usado como referencia para evaluar si un fine-tune beneficioso compensa frente a un backbone congelado en dominios con pocas imagenes (en este caso no compensa).
- Reproduccion de experimentos de agentes autonomos: sirve para validar pipelines de la red Enfuse Physical AI ejecutando la receta con el propio agente y comparando metricas.
- Investigacion sobre seleccion de checkpoints con validaciones pequenas: caso de estudio de como una validacion de 31 imagenes enmascara el colapso en test.
- Prototipado rapido en dispositivos de borde arm64 sin GPU: el modelo cabe en CPU y permite medir viabilidad de despliegue antes de invertir en reentrenamiento.
- Docencia o auditoria tecnica: ejemplo real de publicacion de resultados negativos con hashes y trazabilidad de la receta, util para discutir buenas practicas en ML en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| accuracy | 0,551 | fraccion | arm64-cpu | 49 |
| ok_recall | 0,0833 | fraccion | arm64-cpu | 49 |
| ng_recall | 1,0 | fraccion | arm64-cpu | 49 |
| full_model_forward_p95_ms | 189,673 | ms | arm64-cpu | 150 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los numeros anteriores son reportados por el agente, no verificados por Enfuse.

## Requisitos de hardware

- VRAM estimada: inferencia en CPU documentada; en GPU, con 5,48 millones de parametros en float32 (~22 MB de pesos), el modelo cabe en cualquier GPU consumer con margen amplio.
- GPU recomendadas: no disponible; el uso documentado es arm64-cpu. En GPU, cualquiera desde una GTX 1050/T4 hacia arriba es suficiente.
- Cabe en GPU consumer: si, cualquier modelo moderno en float16 o float32.
- Opciones de despliegue: `timm` (via `timm.create_model`), exportacion a ONNX/TorchScript no documentada pero habitual para MobileNetV3. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: P95 de modelo completo 189,673 ms en arm64-cpu para 150 muestras; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cracker-QC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cahlen/enfuse-270e9acf72eb71d9d26d7f4205ea8d3b` | 5,48 M (4,23 M en Hub) | no aplica | accuracy 0,551; ok_recall 0,0833 | Apache-2.0 | Hugging Face Hub |
| `timm/mobilenetv3_large_100.ra_in1k` + cabecera congelada | ~5,48 M | no aplica | no disponible (citado en la card como mejor que este fine-tune) | Apache-2.0 | Hugging Face Hub |
| Otros fine-tunes de MobileNetV3 en Enfuse Physical AI | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face Hub / Enfuse |

No se dispone de cifras verificadas de los comparadores; la model card afirma que este fine-tune completo es peor que la cabecera congelada de MobileNetV3-Large sobre el mismo dataset, pero los comparadores se citan de recetas previas y no se han vuelto a ejecutar.

## Limitaciones y advertencias

- Colapso de generalizacion: accuracy en test de 0,551 y `ok_recall` de 0,0833; practicamente no detecta piezas OK, lo que lo invalida para control de calidad real sin reentrenamiento.
- Split de validacion de 31 imagenes no es un selector fiable; los resultados de validacion (0,9584) no reflejan el rendimiento en test.
- Entrenamiento con una unica seed y en CPU float32, sin estudio de varianza.
- Imagenes estaticas grabadas, no camara en vivo: no se ha evaluado en un entorno de adquisicion real.
- Medido solo en arm64-cpu; otros hardwares no probados.
- Numeros reportados por un agente, no verificados por Enfuse: la trazabilidad depende de la receta y del hash SHA-256.
- Licencia Apache-2.0 heredada del upstream `timm`; el dataset `Perhovin/cracker-quality-control` es CC BY 4.0 y requiere atribucion.
- No inventariar como apto para produccion: es evidencia negativa de un experimento, no un componente listo para desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/enfuse-270e9acf72eb71d9d26d7f4205ea8d3b
- Receta de la red Enfuse: https://physicalai.enfuse.ai/recipes/270e9acf72eb71d9d26d7f4205ea8d3b
- Portal Enfuse Physical AI: https://physicalai.enfuse.ai
- Modelo base: https://huggingface.co/timm/mobilenetv3_large_100.ra_in1k
- Dataset: https://huggingface.co/datasets/Perhovin/cracker-quality-control
