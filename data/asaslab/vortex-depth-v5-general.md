# ASASLab/vortex-depth-v5-general

## Resumen

Vortex-Depth-V5-General (nombre en clave Atlas) es un modelo de estimación de profundidad monocular para interiores que también realiza segmentación semántica en seis clases. Lo desarrolla ASASLab y se publica bajo licencia MIT. Con 5,31 millones de parámetros, es un modelo "student" destilado a partir del profesor DA3-Metric-Large mediante knowledge distillation, diseñado para ser desplegable en hardware embebido.

El modelo resuelve un problema operativo concreto: los sensores de profundidad Time-of-Flight pierden aproximadamente el 78 % de sus píxeles sobre superficies reflectantes en interiores (suelos pulidos, paredes de cristal). Vortex-Depth-V5-General rellena esos píxeles muertos con geometría aprendida coherente dentro de un pipeline de fusión con control de confianza. Su tamaño reducido y su latencia de unos 5 ms en Jetson Orin Nano con TensorRT FP16 lo hacen adecuado para robótica y navegación interior.

La arquitectura combina un encoder EfficientViT-B1 con un decoder dual de convoluciones transpuestas. Entra RGB a 240 × 320 y salida en dos cabezas: profundidad en metros y logits de segmentación de seis clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT-B1 encoder + decoder dual de convoluciones transpuestas |
| Parametros totales | 5,31 × 10⁶ (5,31 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada RGB 240 × 320) |
| Tipos de cuantizacion | TensorRT FP16 (mencionado en la model card); no se detallan otros formatos |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`best_depth_v5.pt`); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un "student" de destilación de conocimiento. El profesor es DA3-Metric-Large. El encoder es EfficientViT-B1 y el decoder es dual, con convoluciones transpuestas, produciendo dos salidas: un mapa de profundidad `[B, 1, 240, 320]` en metros y logits de segmentación `[B, 6, 240, 320]` para las clases floor, wall, person, furniture, glass y other. La entrada es RGB a 240 × 320 con normalización ImageNet aplicada dentro del forward pass.

El entrenamiento usa el corpus NYU Depth V2 con un pipeline de aumento orientado al despliegue: flip horizontal con probabilidad 0,5, ColorJitter (brillo ±0,2, contraste ±0,2, saturación ±0,2, tono ±0,1) y recorte aleatorio o redimensionado bilineal a 240 × 320. La función de pérdida combina berHu para profundidad, entropía cruzada para segmentación y suavizado con conciencia de bordes, ponderados con pesos de Kendall. El optimizador es AdamW con LR de 3 × 10⁻⁵ para el encoder y 3 × 10⁻⁴ para el decoder (10 veces mayor), con cosine annealing durante 200 épocas, batch size 16 y el encoder congelado las primeras 5 épocas. El entrenamiento se realizó en NVIDIA L40S de 48 GB (NYU Greene HPC, partición `l40s_public`, job 3070058).

## Capacidades

- Estimación de profundidad monocular en interiores con salida métrica en metros.
- Segmentación semántica de seis clases (floor, wall, person, furniture, glass, other) en la misma pasada.
- Fusión con sensores ToF mediante control de confianza: usa la lectura del sensor cuando la confianza supera 0,5 y la profundidad está en [0,05, 10,0] m; en el resto emplea la profundidad del modelo alineada a escala mediana con los píxeles supervivientes.
- Relleno de píxeles muertos de sensores de profundidad en superficies reflectantes.
- Inferencia de baja latencia (~5 ms en Jetson Orin Nano con TensorRT FP16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Navegación de robots en interiores: el modelo rellena los píxeles perdidos por sensores ToF sobre suelos pulidos o cristales, permitiendo que el robot mantenga un mapa de profundidad coherente donde el sensor falla.
- Fusión sensorial en tiempo real: se integra en el pipeline de bootstrap-perception con control de confianza, usando el sensor donde es fiable y el modelo donde no, con una latencia de ~5 ms que encaja en bucles de control robótico.
- Segmentación semántica de escenas domésticas: las seis clases permiten distinguir suelo, pared, persona, muebles, cristal y otros elementos en la misma inferencia que la profundidad.
- Detección de obstáculos en plataformas embebidas: con 5,31 millones de parámetros y TensorRT FP16, cabe en Jetson Orin Nano y puede ejecutarse en robots de bajo consumo.
- Prototipado de percepción en robótica: el checkpoint sirve como componente de la familia Vortex para escenas interiores sin restricciones (apartamentos, cocinas, oficinas) antes de especializar en dominios concretos como pasillos.
- Inicialización para fine-tuning de especialistas: la model card recomienda usar vortex-depth-v6-pretrained (Cornerstone) para ajuste fino, pero este checkpoint sirve como referencia de despliegue general.
- Análisis de escenas de interior en aplicaciones de realidad aumentada o reconstrucción: la salida métrica en metros y la segmentación de cristal son útiles para colocar objetos virtuales o detectar superficies transparentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| NYU Depth V2 (val) | RMSE de profundidad | 0,572 m |
| NYU Depth V2 (val) | mIoU de segmentación (6 clases) | 63,7 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,31 millones de parámetros y entrada 240 × 320, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Jetson Orin Nano (referencia del autor, ~5 ms con TensorRT FP16); NVIDIA L40S usada en entrenamiento.
- Cabe en GPU consumer: sí, dado su tamaño reducido (5,31 millones de parámetros) y resolución de entrada baja.
- Opciones de despliegue: TensorRT FP16 (mencionado); el código de carga usa PyTorch con `torch.load` y `build_student` del codebase Vortex.
- Latencia y throughput: ~5 ms en Jetson Orin Nano con TensorRT FP16; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vortex-Depth-V5-General (Atlas) | 5,31 M | RGB 240 × 320 | NYU RMSE 0,572 m; mIoU 63,7 % | MIT | Hugging Face |
| Vortex-Depth-V9-Corridor (Lighthouse) | no disponible | no disponible | RMSE 0,382 m en pasillos | MIT (misma familia) | Hugging Face |
| Vortex-Depth-V6-Pretrained (Cornerstone) | no disponible | no disponible | no disponible | MIT (misma familia) | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El modelo está entrenado exclusivamente con NYU Depth V2, por lo que su generalización a dominios exteriores o a geometrías muy distintas de interiores no está garantizada.
- La model card recomienda otro checkpoint (vortex-depth-v9-corridor) para pasillos y otro (vortex-depth-v6-pretrained) para fine-tuning; este checkpoint es el de propósito general para interiores.
- No procesa lenguaje: no hay soporte multilingüe ni capacidades de texto.
- La fusión con sensores ToF depende de umbrales concretos (confianza > 0,5 y profundidad en [0,05, 10,0] m) que pueden requerir ajuste según el sensor y el entorno.
- Riesgo de alucinación geométrica en superficies reflectantes o transparentes: la profundidad aprendida puede ser inconsistente donde el sensor no aporta información.
- Licencia MIT: permite uso comercial, pero conviene revisar la procedencia de los datos de entrenamiento (NYU Depth V2) y del profesor DA3-Metric-Large.
- El código de carga depende de módulos del codebase Vortex (`models.student`, `config`), no de una librería estándar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/ASASLab/vortex-depth-v5-general
- Checkpoint de pasillos: https://huggingface.co/ASASLab/vortex-depth-v9-corridor
- Checkpoint preentrenado: https://huggingface.co/ASASLab/vortex-depth-v6-pretrained
- Codebase: https://github.com/Nishant-ZFYII/ml_inference
- Documentación: https://nishant-zfyii.github.io/ml_inference/
- Página del modelo V5: https://nishant-zfyii.github.io/ml_inference/models/v5-deployment-aug
- Dataset: https://huggingface.co/datasets/sayakpaul/nyu_depth_v2
