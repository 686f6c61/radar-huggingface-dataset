# JihoonJung2/assembleguide-recog-head

## Resumen
AssembleGuide recog head es una pequeña cabeza de embeddings (embedding head) entrenada para el reconocimiento de bloques LEGO en el proyecto AssembleGuide (proyecto de prácticas de IA de la Universidad de Gachon, 2026-2), orientado a la asistencia de tareas de montaje con realidad aumentada. El modelo no es un modelo generativo ni un transformer completo: es un MLP de dos capas que se monta sobre características fijas de un backbone preentrenado (DINOv2 ViT-S/14 o ResNet18) y produce un vector L2-normalizado de 128 dimensiones.

Su relevancia radica en el enfoque de aprendizaje métrico few-shot: la cabeza se entrena una sola vez con bloques existentes y, para incorporar bloques nuevos, basta con registrar 3-5 fotografías sin reentrenar (el prototipo es la media de las características de las imágenes registradas). El repositorio incluye dos variantes de cabeza (DINOv2 y ResNet18), ficheros de registro precalculados para 6 bloques base y cabezas auxiliares para reproducir experimentos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas sobre backbone fijo (DINOv2 ViT-S/14 o ResNet18) |
| Parametros totales | no disponible (cabeza: 384→256→128 o 512→256→128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y NumPy (.npz para registros) |

## Arquitectura y entrenamiento
La cabeza es un perceptrón multicapa de dos capas que proyecta características congeladas del backbone a un espacio métrico de 128 dimensiones L2-normalizado. Dos variantes: DINOv2 ViT-S/14 (CLS token, 384→256→128) y ResNet18 (ImageNet, 512→256→128). La configuración final recomendada es la de DINOv2; la de ResNet18 es comparativa y el autor indica que ResNet18 funciona mejor sin cabeza.

El entrenamiento usa pérdida prototípica (prototypical loss) con temperatura 0,1 y aumento de datos de 4 rotaciones × 2 volteos horizontales. Los datos provienen del dataset de Kaggle "Images of LEGO Bricks" (20 clases) en configuración estricta sin piezas inclinadas, más el 40% de las colocaciones de los 6 bloques D1 propios. Los bloques nuevos R2x2S y B2x2S (2x2 inclinados) no se usaron ni en entrenamiento ni en validación. Se entrenó con seed 0 en una Kaggle T4; la variación entre seeds 0, 1 y 2 es de ±0,2 puntos porcentuales.

## Capacidades
- Reconocimiento de bloques LEGO mediante similitud de embeddings (clasificación por prototipos).
- Aprendizaje few-shot: registro de bloques nuevos con 3-5 fotografías sin reentrenamiento.
- Combinación con reglas de color HSV y área (mm²) para desambiguar.
- Normalización de brillo y representantes por rotación para robustez ante condiciones de captura.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Asistencia AR de montaje de LEGO: el modelo identifica la pieza colocada en cada paso mediante similitud con los prototipos registrados, permitiendo validar la instrucción en tiempo real.
- Registro rápido de piezas nuevas en producción: incorporar bloques no vistos con solo 3-5 fotos y su área en mm², sin reentrenar la cabeza.
- Clasificación de inventario de piezas: reconocer bloques en fotografías cenitales para inventariar sets o kits.
- Control de calidad en línea de montaje: verificar que la pieza correcta se ha colocado comparando el embedding de la captura con el prototipo esperado.
- Prototipado de sistemas de guiado visual: usar el pipeline `Recognizer` como base para aplicaciones de asistencia visual con cámaras de bajo coste.
- Investigación en aprendizaje métrico few-shot: reproducir los experimentos de seeds y variantes incluidas en `seeds/*.pt` para comparar configuraciones.
- Integración en aplicaciones móviles o de escritorio: la cabeza añade solo 0,1 ms por inferencia sobre las 257 ms que tarda DINOv2 con 3 imágenes en una CPU i7-1165G7.

## Benchmarks y rendimiento

Rendimiento en el conjunto D1 (escenario de campo: 6 bloques base pre-registrados + 2 bloques nuevos con K imágenes registradas, combinado con color y área):

| Método | Base (antes→después registro) | Nuevo K=5 | Media por bloque K=5 |
|---|---|---|---|
| Reglas HSV color + área | 100 → 77,1 | 49,2 | 70,7 |
| ResNet18 sin cabeza | 100 → 97,2 | 84,8 | 94,1 |
| DINOv2 + cabeza (12/4) | 100 → 99,3 | 84,7 | 95,5 ± 0,2 |
| DINOv2 + cabeza + rotación 4 + normalización brillo + representante por rotación (12/5 final) | 100 → 97,6 | 92,0 | 96,1 ± 0,7 |

Tiempo de inferencia en CPU i7-1165G7: 257 ms para DINOv2 con 3 imágenes; 0,1 ms para la cabeza.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente; por el tamaño del backbone (ViT-S/14 o ResNet18) y la cabeza MLP, el consumo es reducido y cabe en GPU consumer (RTX 3060 o inferior) y en CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una Kaggle T4.
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: inferencia directa con PyTorch usando el código del repositorio (`assembleguide.recog.recognizer.Recognizer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 257 ms por imagen (DINOv2, 3 imágenes) + 0,1 ms de cabeza en CPU i7-1165G7; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Dimensión embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AssembleGuide recog head (DINOv2) | Cabeza métrica few-shot | DINOv2 ViT-S/14 | 128 | MIT | Hugging Face |
| AssembleGuide recog head (ResNet18) | Cabeza métrica few-shot | ResNet18 | 128 | MIT | Hugging Face |
| ResNet18 sin cabeza (baseline del autor) | Clasificador/embedding | ResNet18 | 512 | MIT (torchvision) | torchvision |
| DINOv2 ViT-S/14 (backbone) | Modelo de visión auto-supervisado | ViT-S/14 | 384 | Apache 2.0 (según fuente original) | Hugging Face / Meta |

No se dispone de comparativas con otros modelos de reconocimiento de bloques LEGO en la información proporcionada.

## Limitaciones y advertencias
- La precisión de los bloques base se midió en el mismo entorno de captura que el entrenamiento (misma placa, iluminación y cámara); puede degradarse al cambiar de entorno.
- La precisión con bloques nuevos K=5 es del 92,0%; el error principal es confundir bloques del mismo color y tamaño (R2x2S → R2x2, 14%).
- El conjunto D1 tiene exposiciones automáticas distintas por bloque; se corrigió con normalización de brillo, pero está pendiente una recaptura con exposición fija.
- Diseñado específicamente para recortes cenitales de bloques Duplo (el doble de tamaño que LEGO estándar).
- Los ficheros de registro solo son legibles con la misma configuración (`brightness_norm`, `target_l`, `register_views`, cabeza); si se cambia la configuración hay que regenerarlos con `scripts/build_registry.py`.
- Licencia MIT: permite uso comercial, pero el modelo depende de backbones con sus propias licencias (DINOv2, ResNet18) que deben respetarse.
- No es un modelo de propósito general: no genera texto, no razona y no soporta otras modalidades.

## Enlaces
- Hugging Face: https://huggingface.co/JihoonJung2/assembleguide-recog-head
- Dataset de Kaggle "Images of LEGO Bricks": no disponible (enlace no incluido en la información)
- Repositorio del proyecto AssembleGuide: no disponible (se menciona código `experiments/exp2_recog/d1_head_joint.py`, commit 89ca75b, pero sin URL)
