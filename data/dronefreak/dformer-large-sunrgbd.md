# dronefreak/dformer-large-sunrgbd

## Resumen

DFormer-L es un modelo de segmentación semántica RGB-D diseñado para la comprensión de escenas interiores. Lo desarrollan Bowen Yin, Xuying Zhang, Zhong-Yu Li, Li Liu, Ming-Ming Cheng y Qibin Hou, del laboratorio VCIP de la Universidad de Nankai, y fue presentado en ICLR 2024 con el artículo "DFormer: Rethinking RGBD Representation Learning for Semantic Segmentation". El repositorio analizado es un espejo no oficial creado por el usuario dronefreak, que redistribuye los pesos originales sin modificar y añade una copia en formato safetensors junto con un `config.json`.

El modelo resuelve el problema de asignar una etiqueta de clase a cada píxel de una imagen de interior combinando información de color (RGB) y de profundidad (depth). Frente a aproximaciones que usan una red troncal RGB preentrenada y añaden la profundidad como un canal extra, DFormer propone un encoder específicamente preentrenado con pares RGB-D sobre ImageNet-1K, seguido de un decodificador ligero. Con 39,0 millones de parámetros y una licencia MIT, es un modelo compacto y desplegable en hardware modesto.

Su relevancia práctica está en que ofrece un punto de partida listo para usar en tareas de percepción de interiores (robótica móvil, realidad aumentada, análisis de escenas), con un rendimiento reportado de 52,5 mIoU en SUN RGB-D a escala única. El espejo facilita la carga desde el Hub mediante safetensors, aunque la inferencia real requiere el código oficial del repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFormer-L (encoder RGB-D preentrenado + decodificador ligero) |
| Parametros totales | 39.036.389 (39,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint original), `.safetensors` (copia solo de pesos), `.pth.tar` (encoder preentrenado) |

## Arquitectura y entrenamiento

DFormer es una red neuronal convolucional/transformer híbrida orientada a segmentación densa. El encoder se preentrena sobre ImageNet-1K incorporando profundidad junto al RGB, de modo que aprende representaciones conjuntas de apariencia y geometría en lugar de tratar la profundidad como un canal adicional de una red RGB. Sobre ese encoder se monta un decodificador ligero que produce el mapa de segmentación semántica por píxel. La variante Large (DFormer-L) es la de mayor capacidad de la familia y totaliza 39,0 M de parámetros.

El checkpoint de este repositorio corresponde al ajuste fino sobre SUN RGB-D, un dataset de referencia de escenas interiores con anotaciones semánticas densas. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a SUN RGB-D, y no se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo puramente perceptivo. Tampoco se describen innovaciones de inferencia como decodificación especulativa; el valor técnico está en el preentrenamiento RGB-D del encoder.

## Capacidades

- Segmentación semántica densa de imágenes RGB-D: asigna una clase a cada píxel combinando color y profundidad.
- Comprensión de escenas interiores: está entrenado específicamente sobre SUN RGB-D, con las clases de interior de ese dataset.
- Entrada multimodal RGB + depth: requiere ambos canales; la profundidad se aporta como imagen de 8 bits según la demo del autor.
- Preentrenamiento RGB-D reutilizable: el encoder incluido en `pretrained/` puede servir de inicialización para otras tareas densas.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de RGB-D.

## Casos de uso

- Robótica móvil de interior: el modelo etiqueta suelo, paredes, muebles y obstáculos a partir de RGB y profundidad, lo que permite a un robot construir mapas semánticos y planificar la navegación en interiores.
- Realidad aumentada: la segmentación densa por píxel permite ocluir objetos virtuales detrás de muebles reales y anclar contenido al plano del suelo usando la profundidad.
- Análisis automático de inmuebles: procesar capturas RGB-D de viviendas para inventariar estancias y mobiliario, útil en tasación, reformas o gestión de alquileres.
- Asistencia a personas con discapacidad visual: describir la escena y localizar obstáculos a partir del mapa semántico, con la profundidad como señal clave para estimar distancias.
- Preentrenamiento para tareas downstream: usar el encoder DFormer-L incluido en `pretrained/` como inicialización para detección de objetos o segmentación de instancias en interiores, aprovechando que ya ha visto pares RGB-D.
- Dataset augmentation y anotación asistida: generar máscaras semánticas preliminares sobre nuevas capturas de interior para reducir el trabajo de etiquetado manual, revisando después las predicciones.
- Investigación en percepción RGB-D: servir de baseline reproducible (52,5 mIoU en SUN RGB-D) para comparar nuevas arquitecturas de fusión de color y profundidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los reportados por los autores para este checkpoint:

| Benchmark | Metrica | Valor |
|---|---|---|
| SUN RGB-D | mIoU (single-scale) | 52,5 |

No se han publicado en la información disponible resultados de otros benchmarks (NYUv2, Cityscapes, etc.) ni comparativas numéricas con modelos alternativos. El repositorio remite al repositorio oficial para las tablas completas y los detalles de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: con 39,0 M de parámetros, los pesos en fp32 ocupan unos 156 MB; en fp16, unos 78 MB. Sumando activaciones y el decodificador, la inferencia cabe holgadamente en menos de 2 GB de VRAM para resoluciones habituales de interior.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4060 o superior ofrece margen sobrado. Para lotes grandes o alta resolución, una A100 o H100 aceleran el throughput, aunque no son necesarias.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el modelo no se carga con pipelines estándar de Transformers; hay que construir la red con el código oficial de `VCIP-RGBD/DFormer` y cargar `SUNRGBD_DFormer_Large.pth` o `model.safetensors` con `safetensors.torch.load_file`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información disponible no incluye comparativas numéricas con otros modelos de segmentación RGB-D. A modo orientativo por categoría y tamaño:

| Modelo | Parametros | Contexto/entrada | mIoU SUN RGB-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFormer-L (este) | 39,0 M | RGB + depth | 52,5 (single-scale) | MIT | Hub (espejo) + GitHub oficial |
| DFormer-S / DFormer-B | no disponible en la informacion | RGB + depth | no disponible | MIT | GitHub oficial |
| Otros segmentadores RGB-D (p. ej. CMX, Gemini) | no disponible en la informacion | RGB + depth | no disponible | no disponible | no disponible |

No se dispone de datos verificados de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son idénticos a los originales, pero el mantenimiento y el soporte dependen del usuario dronefreak, no de los autores.
- La inferencia exige el código oficial del repositorio de GitHub; el `config.json` y el safetensors por sí solos no bastan para ejecutar el modelo con librerías estándar.
- El encoder preentrenado en `pretrained/DFormer_Large.pth.tar` almacena argumentos de entrenamiento y debe cargarse con `weights_only=False`, lo que implica riesgos de seguridad al deserializar pickles de origen no verificado.
- Está especializado en escenas interiores y en las clases de SUN RGB-D; su rendimiento en exteriores, industria u otras distribuciones no está garantizado.
- Requiere profundidad como entrada: sin un sensor depth o una estimación monocular fiable, no puede usarse tal cual.
- Riesgo de errores en píxeles ambiguos (superficies reflectantes, cristales, objetos finos) y de confusión entre clases visualmente próximas, algo inherente a la segmentación semántica.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo perceptivo puede heredar los sesgos de composición de SUN RGB-D (entornos y mobiliario de ciertas regiones).
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el trabajo original y conservar el aviso de licencia.
- Para producción, validar el mIoU real sobre el dominio objetivo antes de desplegar, dado que el 52,5 reportado es a escala única sobre el test de SUN RGB-D.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/dformer-large-sunrgbd
- Repositorio oficial en GitHub: https://github.com/VCIP-RGBD/DFormer
- Artículo (arXiv): https://arxiv.org/abs/2309.09668
- Dataset SUN RGB-D (espejo): https://huggingface.co/datasets/dronefreak/SUN-RGBD
