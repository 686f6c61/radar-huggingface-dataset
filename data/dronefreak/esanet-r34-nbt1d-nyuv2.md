# dronefreak/esanet-r34-nbt1d-nyuv2

## Resumen

ESANet (ResNet34-NBt1D) es un modelo de segmentación semántica RGB-D disenado para la comprensión de escenas de interior. Lo desarrolla el grupo de Neuroinformática y Robótica Cognitiva de la TU Ilmenau (Daniel Seichter et al.) y se presentó en la ICRA 2021 con el artículo "Efficient RGB-D Semantic Segmentation for Indoor Scene Analysis". El checkpoint de este repositorio es un espejo no oficial de los pesos originales, con una copia en safetensors y un `config.json` añadidos, pero con los pesos sin modificar.

El modelo resuelve la segmentación densa de 40 clases sobre imágenes de interior combinando información de color (RGB) y de profundidad (depth). Su arquitectura ESANet emplea dos codificadores ResNet34-NBt1D independientes, uno para RGB y otro para profundidad, con un módulo de fusión basado en atención. Con 47,0 millones de parámetros, está pensado para robótica móvil y análisis de escenas en tiempo real, donde el coste computacional importa tanto como la precisión.

Es relevante para quien necesite un baseline ligero y reproducible de segmentación RGB-D en interiores, especialmente en robótica de servicio, navegación asistida o percepción embebida. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de visión pura, y su uso requiere el código oficial del repositorio de los autores para construir la red y cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESANet: dos codificadores ResNet34-NBt1D (RGB y depth) con fusión por atención |
| Parametros totales | 47.006.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `r34_NBt1D.pth` (checkpoint original), `model.safetensors` (copia bit-exacta), `config.json` |

## Arquitectura y entrenamiento

ESANet es una red convolucional encoder-decoder para segmentación semántica RGB-D. Utiliza dos codificadores ResNet34-NBt1D, uno por modalidad (RGB y profundidad), inicializados con pesos de ImageNet. La innovación principal es un módulo de fusión selectiva por atención (selective feature fusion) que combina las características de ambas modalidades en distintos niveles del decoder, en lugar de una concatenación simple. El decoder reconstruye la resolución completa para producir el mapa de segmentación denso.

El modelo se entrena sobre NYUv2, un dataset de escenas de interior con 40 clases semánticas, usando el checkpoint de ImageNet para inicializar los codificadores. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de la referencia a NYUv2. No se documenta RLHF, DPO ni técnicas de alineación, al no tratarse de un modelo generativo. El repositorio incluye además el checkpoint `pretrained/imagenet_r34_NBt1D.pth` del codificador preentrenado en ImageNet, útil para reentrenar o hacer fine-tuning.

## Capacidades

- Segmentación semántica densa de 40 clases en escenas de interior a partir de pares RGB-D.
- Fusión multimodal RGB + profundidad mediante atención selectiva, lo que mejora la delimitación de objetos frente a modelos solo RGB.
- Inferencia eficiente orientada a robótica y sistemas embebidos, con 47,0 M de parámetros.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión generativa ni audio; su única salida es un mapa de segmentación.

## Casos de uso

- Robótica móvil de interior: el modelo segmenta suelo, paredes, muebles y obstáculos a partir de RGB-D para planificación de navegación y evitación de colisiones, con un coste de 47 M de parámetros adecuado para cómputo a bordo.
- Asistencia a personas con discapacidad visual: un sistema portátil con cámara RGB-D puede usar las predicciones para describir obstáculos y superficies transitables en tiempo real.
- Manipulación robótica: la segmentación de objetos y superficies de apoyo permite localizar regiones de agarre y estimar la extensión de mesas o estanterías.
- Análisis de escenas de interior para domótica: identificación de estancias, mobiliario y elementos estructurales a partir de capturas RGB-D para automatización del hogar.
- Reconstrucción y etiquetado de mapas 3D: las máscaras semánticas por fotograma se proyectan sobre nubes de puntos para generar mapas semánticos de interiores.
- Baseline de investigación en segmentación RGB-D: punto de partida reproducible (pesos en safetensors, licencia Apache-2.0) para comparar nuevas arquitecturas de fusión multimodal sobre NYUv2.
- Preentrenamiento de codificadores: el checkpoint `imagenet_r34_NBt1D.pth` sirve para inicializar redes de percepción en tareas de interior con pocos datos etiquetados.

## Benchmarks y rendimiento

Los autores reportan un único valor en la model card:

| Metrica | Valor |
|---|---|
| mIoU (NYUv2 test) | 50,30 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, comparativas con otras arquitecturas o métricas de velocidad) más allá de la tabla completa a la que remite el README oficial del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en FP32 para el modelo (47 M de parámetros, ~188 MB de pesos) más el espacio de activaciones, que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4090 o A100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: PyTorch nativo con el código oficial de TUI-NICR/ESANet; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión convolucional).
- Latencia y throughput: no disponibles en la información proporcionada; el README oficial remite a tablas de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | mIoU NYUv2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESANet (este checkpoint) | 47,0 M | RGB-D | 50,30 | Apache-2.0 | Hugging Face (espejo) y GitHub oficial |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos de segmentación RGB-D para establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el repositorio no está mantenido por los autores; para soporte y actualizaciones debe acudirse al repositorio oficial de GitHub.
- Entrenado exclusivamente en NYUv2 (interiores): el rendimiento puede degradarse en escenas exteriores, iluminación extrema o dominios visuales distintos.
- Requiere entrada de profundidad: sin un sensor depth o una estimación fiable de profundidad, el modelo no puede usarse en su configuración prevista.
- Riesgo de errores de segmentación en clases poco representadas u objetos ocluidos; el mIoU de 50,30 sobre 40 clases indica un margen considerable de error por clase.
- No es un modelo generativo: no produce texto, no razona y no debe evaluarse con métricas de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero debe citarse el artículo original y respetarse la atribución a los autores.
- Para producción, conviene validar el modelo en el dominio concreto de despliegue y considerar fine-tuning con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/esanet-r34-nbt1d-nyuv2
- Repositorio oficial: https://github.com/TUI-NICR/ESANet
- Artículo (arXiv): https://arxiv.org/abs/2011.06961
- Dataset NYUv2 (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
- Tablas de resultados oficiales: https://github.com/TUI-NICR/ESANet#results--weights
