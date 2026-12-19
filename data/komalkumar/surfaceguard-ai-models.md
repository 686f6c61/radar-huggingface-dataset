# KomalKumar/surfaceguard-ai-models

## Resumen

SurfaceGuard AI es un conjunto de tres modelos de segmentación de imágenes orientados a la detección de defectos en superficies industriales. Lo publica el usuario KomalKumar en Hugging Face bajo el identificador `KomalKumar/surfaceguard-ai-models`, con fecha de creación en diciembre de 2026. El paquete resuelve la segmentación semántica de cuatro clases de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`) sobre imágenes de tira en escala de grises de 128x800 píxeles, un formato típico de inspección en línea de materiales como acero, tejidos o papel.

El repositorio incluye tres variantes: una U-Net de cuatro niveles escrita desde cero, una U-Net con backbone ResNet-34 preentrenado en ImageNet y un UnetPlusPlus con EfficientNet-B0, también preentrenado. La variante UnetPlusPlus + EfficientNet-B0 es la marcada como "model of choice" por el autor, con una puntuación de validación aproximada de 0,7279, y el ensemble de las tres con flip TTA alcanza 0,7287.

Su relevancia radica en que ofrece un pipeline completo y reproducible (pesos, configuración de umbrales y postprocesado) para una tarea de visión industrial concreta, con modelos ligeros que caben en GPU de consumo y admiten inferencia en CPU tras convertir los pesos de fp16 a fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: U-Net de 4 niveles desde cero; U-Net (smp) + ResNet-34; UnetPlusPlus (smp) + EfficientNet-B0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | pesos almacenados en fp16; el autor recomienda convertir a fp32 para inferencia en CPU |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp16) |
| Entrada | 1 canal, 128x800, normalizada con media 0,5 y desviacion 0,5 |
| Salida | 4 logits sigmoideos por pixel (uno por clase de defecto) |
| Framework | PyTorch / segmentation-models-pytorch |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas de segmentación densa. La primera es una U-Net de cuatro niveles implementada desde cero, sin backbone preentrenado. La segunda emplea `smp.Unet` con un backbone ResNet-34 inicializado con pesos de ImageNet. La tercera usa `smp.UnetPlusPlus` con backbone EfficientNet-B0, también preentrenado en ImageNet. Las tres producen una máscara de cuatro canales mediante activación sigmoidea independiente por clase, lo que permite que un mismo píxel pertenezca a más de una clase de defecto.

El entrenamiento se realizó sobre imágenes de tira en escala de grises de 128x800 píxeles con cuatro clases de defecto. La model card no detalla el número de imágenes, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos más allá del flip TTA usado en inferencia. Tampoco se indica el uso de RLHF, DPO u otras técnicas de alineación, algo esperable en un modelo discriminativo de segmentación. El autor reporta puntuaciones de validación aproximadas de 0,6454 para la U-Net desde cero, 0,6683 para la U-Net con ResNet-34 y 0,7279 para UnetPlusPlus con EfficientNet-B0; el ensemble ponderado con flip TTA alcanza 0,7287. El archivo `run_config.json` contiene los umbrales por clase, el tamaño mínimo de blob y el área mínima de máscara ajustados en validación, lo que facilita reproducir el postprocesado.

## Capacidades

- Segmentación semántica multiclase de cuatro tipos de defecto superficial (`defect_a`, `defect_b`, `defect_c`, `defect_d`) sobre imágenes de 128x800 en escala de grises.
- Salida por píxel con cuatro logits sigmoideos independientes, apta para escenarios con defectos solapados.
- Postprocesado configurable mediante `run_config.json`: umbral por clase, tamaño mínimo de blob y área mínima de máscara.
- Ensemble de los tres modelos con ponderación `{'scratch': 0.5, 'pretrained_resnet34': 1, 'choice_unetpp_effnetb0': 1.5}` y flip TTA para mejorar la estabilidad de la predicción.
- Inferencia en CPU tras convertir los pesos de fp16 a fp32.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe, al ser un modelo puramente de visión.

## Casos de uso

- Inspección en línea de tiras metálicas: el modelo procesa imágenes de 128x800 en escala de grises capturadas por cámaras lineales y devuelve máscaras por clase de defecto, permitiendo marcar tramos defectuosos en la línea de producción con latencia baja al ser modelos ligeros.
- Control de calidad en fabricación de tejidos o papel: la U-Net con ResNet-34 preentrenado ofrece una buena relación coste/precisión (0,6683) para despliegues en los que no se justifica el coste del UnetPlusPlus + EfficientNet-B0.
- Clasificación y localización de defectos solapados: al usar cuatro sigmoides independientes por píxel, el modelo puede etiquetar simultáneamente dos clases de defecto en la misma región, algo útil cuando los fallos aparecen combinados.
- Sistemas de alerta con postprocesado configurable: los umbrales por clase y las áreas mínimas de `run_config.json` permiten filtrar falsos positivos pequeños y ajustar la sensibilidad por tipo de defecto sin reentrenar.
- Despliegue en dispositivos con recursos limitados: la conversión a fp32 y la naturaleza ligera de las tres arquitecturas permiten ejecutar la inferencia en CPU en entornos de borde junto a la cámara.
- Ensemble para inspección crítica: en líneas donde el coste de un falso negativo es alto, el ensemble ponderado con flip TTA (0,7287) reduce la varianza respecto a cualquiera de los modelos individuales.
- Generación de datasets etiquetados: las máscaras predichas por el modelo de mayor puntuación pueden usarse como preetiquetado para acelerar la anotación humana en nuevas líneas de producción.

## Benchmarks y rendimiento

| Modelo | Puntuacion de validacion aproximada |
|---|---|
| U-Net 4 niveles desde cero | 0,6454 |
| U-Net + ResNet-34 (ImageNet) | 0,6683 |
| UnetPlusPlus + EfficientNet-B0 (ImageNet) | 0,7279 |
| Ensemble ponderado con flip TTA | 0,7287 |

La model card no especifica qué métrica corresponde a la "validation score" (posiblemente Dice o IoU, pero no se indica) ni publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de segmentación. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y las arquitecturas (ResNet-34 y EfficientNet-B0), el consumo esperado es bajo, del orden de unos pocos cientos de MB en fp16 y algo más en fp32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para la tarea.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; también en CPU tras convertir los pesos a fp32.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`; no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (estas dos últimas no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (UnetPlusPlus + EfficientNet-B0) | no disponible | imagen 1x128x800 | 0,7279 (validacion, metrica no especificada) | no disponible | Hugging Face, 0 descargas, 0 likes |
| SurfaceGuard AI (U-Net + ResNet-34) | no disponible | imagen 1x128x800 | 0,6683 | no disponible | Hugging Face |
| SurfaceGuard AI (U-Net desde cero) | no disponible | imagen 1x128x800 | 0,6454 | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada, por lo que la comparativa se limita a las tres variantes del propio repositorio. Cualquier comparación con alternativas como Segment Anything (SAM) o arquitecturas de segmentación industrial de otros autores requeriría datos que no están disponibles.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si el uso comercial está permitido, lo que supone un riesgo legal relevante antes de integrar el modelo en producción.
- Métrica de validación no definida: la model card reporta "validation score" sin especificar si es Dice, IoU u otra métrica, lo que dificulta interpretar los valores (0,6454 a 0,7287) y compararlos con la literatura.
- Entrada muy restringida: solo acepta imágenes de un canal en escala de grises de exactamente 128x800 píxeles; cualquier cambio de resolución o de número de canales requiere adaptar el pipeline.
- Dominio específico: entrenado para cuatro clases de defecto superficiales sin detallar el dataset; es probable que generalice mal a otros materiales, iluminaciones o tipos de defecto no vistos.
- Sin información sobre sesgos ni composición del dataset: no se documenta la procedencia de las imágenes ni posibles desequilibrios entre clases.
- Riesgo de alucinación en segmentación: como todo modelo discriminativo, puede producir máscaras espurias en zonas sin defecto; el postprocesado de `run_config.json` (umbrales, área mínima) es imprescindible para mitigarlo.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Pesos en fp16: el autor advierte explícitamente de que hay que convertirlos a fp32 para inferencia en CPU; omitir esta conversión puede degradar los resultados o provocar errores.
- Ausencia de información sobre entrenamiento: no se detallan épocas, aumentos de datos, función de pérdida ni proceso de selección de hiperparámetros, lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KomalKumar/surfaceguard-ai-models
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
