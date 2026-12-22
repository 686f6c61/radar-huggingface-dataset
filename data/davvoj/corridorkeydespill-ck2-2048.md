# davvoj/CorridorKeyDespill-ck2-2048

## Resumen

CorridorKeyDespill-ck2-2048 es un ajuste fino (fine-tune) comunitario del modelo CorridorKey 2.0 de Corridor Digital, desarrollado por el usuario davvoj. Su propósito es resolver en una sola pasada la extracción de matte (chroma key), el despill y el relighting de la luz de pantalla verde o azul en material de video, generando cuatro salidas por fotograma: el canal alfa, el primer plano despillado (A), el primer plano sin luz de pantalla (N) y el primer plano con la luz de pantalla neutralizada en gris (G).

La relevancia de este modelo radica en que permite recalcular cualquier color de luz de pantalla mediante una fórmula lineal en espacio de escena (`FG(m) = N + m · (G − N)`) sin necesidad de volver a ejecutar la red, lo que agiliza flujos de trabajo VFX. Está entrenado para fotogramas de 2048 × 2048 píxeles e incluye un refinador a resolución completa que afina el matte y corrige el primer plano despillado. Los pesos ocupan 2,7 GB en formato safetensors y la licencia es la Corridor Key Licence 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de CorridorKey 2.0 con salidas adicionales para respill (N y G) y refinador a resolución completa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | corridor-key-licence-2.0 |
| Formato de pesos | safetensors (ck2-2048.safetensors, 2,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de la red de CorridorKey 2.0 y le añade salidas extra para el respill (N y G), junto con un refinador a resolución completa que afina el matte y corrige el primer plano despillado al tamano nativo del fotograma. El proceso de ajuste fino se realizó en dos fases: primero a 1024 × 1024 y después a 2048 × 2048, partiendo de los pesos originales de Corridor Digital.

El modelo opera en espacio de color scene-linear tanto en entrada como en salida, conservando valores HDR superiores a 1. Funciona sin necesidad de pista (hint), aunque acepta opciones como una clave de color automática, un matte del primer fotograma o un matte por fotograma. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de matte (alpha) para pantalla verde y azul en una sola pasada.
- Despill del primer plano (salida A): neutraliza el derrame de color de la pantalla.
- Generación de salidas N (primer plano sin luz de pantalla) y G (primer plano con la luz de pantalla en gris neutro) para relighting posterior.
- Recálculo de cualquier color de luz de pantalla mediante la fórmula lineal `FG(m) = N + m · (G − N)` sin reejecutar el modelo.
- Procesamiento de fotogramas a 2048 × 2048 píxeles con refinador a resolución completa.
- Soporte de valores HDR superiores a 1 en espacio scene-linear.
- Funcionamiento sin hint, con clave de color automática, con matte del primer fotograma o con matte por fotograma.
- Modo de bajo consumo de VRAM (`--low_vram`) que procesa el refinador por franjas.
- No dispone de capacidades de generación de texto, razonamiento, código ni tool calling; es un modelo exclusivamente de segmentación y matting de imagen/video.

## Casos de uso

- Postproducción VFX con pantalla verde: el modelo genera el matte y el despill en una sola pasada a 2048 × 2048, reduciendo el número de herramientas y pasos manuales en el pipeline de composición.
- Relighting de luz de pantalla: a partir de las salidas N y G guardadas con `--save_parts`, se puede recalcular cualquier color de luz de pantalla con `recolor.py` sin volver a ejecutar la red, lo que acelera iteraciones de color en planos complejos.
- Limpieza de derrame de color en planos con props de color similar a la pantalla: el modelo conserva el color de objetos como una taza verde, a diferencia de alternativas como GreenFormer que tienden a eliminarlos.
- Eliminación de fondo de estudio en planos amplios: el modelo tiende a eliminar paredes y techo alrededor de la pantalla, manteniendo equipamiento como soportes de luz y rigging como primer plano de forma intencionada.
- Procesamiento de material HDR: al operar en scene-linear y conservar valores superiores a 1, es adecuado para flujos de trabajo con footage HDR sin recortes de rango dinámico.
- Integración en pipelines automatizados de chroma key: la CLI del fork (`infer.py`) permite procesar videos completos con `--respill` aceptando colores hex, luces en RGB lineal o parámetros hsk, lo que facilita su inclusión en scripts de procesamiento por lotes.
- Experimentación con mattes guiados: el soporte de hints (matte del primer fotograma o matte por fotograma) permite refinar resultados en planos difíciles donde la clave automática no es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima: al menos 6 GB según la model card.
- En fotogramas completos, el refinador a resolución completa necesita aproximadamente 5 GB más que CorridorKey 2.0.
- El modo `--low_vram` (activado automáticamente en GPUs con poca memoria) procesa el refinador por franjas y reduce el consumo al nivel de CorridorKey 2.0.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA con PyTorch y CUDA.
- No se indica si cabe en GPUs de consumo como RTX 4090; el requisito mínimo de 6 GB sugiere compatibilidad con GPUs consumer de gama media-alta, pero no está confirmado.
- Opciones de despliegue: el fork proporciona scripts propios (`infer.py`, `recolor.py`, `download_weights.py`) y requiere `ffmpeg` (vía `imageio-ffmpeg`) solo para salida de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Uso recomendado | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| ck2-2048 (este modelo) | Footage con un lado superior a 1024 px | 2048 × 2048 | corridor-key-licence-2.0 | Hugging Face (davvoj/CorridorKeyDespill-ck2-2048) |
| ck2-1024 | Footage de hasta 1024 × 1024 | 1024 × 1024 | corridor-key-licence-2.0 | Hugging Face (davvoj/CorridorKeyDespill-ck2-1024) |
| gf-2048 / gf-1024 (GreenFormer) | Experimentos | 2048 / 1024 | no disponible | Hugging Face (davvoj/CorridorKeyDespill-gf-2048, gf-1024) |
| CorridorKey 2.0 original | Base sin respill | no disponible | no disponible | Hugging Face (nikopueringer/CorridorKey2.0) |

Según la model card, CorridorKey 2.0 (y sus variantes ck2) produce mattes más limpios que GreenFormer, especialmente en footage real y planos difíciles: elimina con frecuencia el estudio alrededor de la pantalla, conserva el color de props con color de pantalla y mantiene valores HDR superiores a 1. No se dispone de datos cuantitativos de benchmarks para comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- Los colores de respill tienden a salir algo más tenues de lo solicitado, no más fuertes; el modelo adopta un enfoque conservador para mantenerse cerca de la luz realista.
- El modelo se entrenó con luces de intensidad moderada; colores saturados como rojo puro o azul puro superan ese rango ya con fuerza 1, y el fork avisa e indica el ajuste máximo para el que fue entrenado.
- En planos amplios de estudio, el modelo intenta eliminar el fondo más allá de la pantalla (paredes, techo) y suele hacerlo bien, pero mantiene equipamiento como soportes de luz y rigging como primer plano de forma intencionada; un matte aproximado del sujeto (`--hint video`) indica qué dejar fuera.
- Es un fork comunitario no mantenido ni respaldado por Corridor Digital; los errores deben reportarse en el repositorio del fork, no en el de CorridorKey 2.0.
- La licencia Corridor Key Licence 2.0 es de tipo "other"; no se detallan en la información disponible las restricciones concretas para uso comercial.
- Requiere GPU NVIDIA con CUDA; no hay soporte documentado para CPU u otras plataformas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-2048
- Repositorio del fork: https://github.com/davvoj/CorridorKeyDespill
- Issues del fork: https://github.com/davvoj/CorridorKeyDespill/issues
- Modelo base original: https://huggingface.co/nikopueringer/CorridorKey2.0
- Variante 1024: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-1024
- Variantes GreenFormer: https://huggingface.co/davvoj/CorridorKeyDespill-gf-2048 y https://huggingface.co/davvoj/CorridorKeyDespill-gf-1024
