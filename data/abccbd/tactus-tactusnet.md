# abccbd/TACTUS-TactusNet

## Resumen

TACTUS-TactusNet es un conjunto de checkpoints de PyTorch para TACTUS (Tool, Action, Contact and Trajectory Understanding in Surgery), un benchmark y red de referencia para comprensión de vídeo quirúrgico. El modelo resuelve cuatro tareas encadenadas sobre vídeo de cirugía: clasificación semántica de herramienta y acción (cabezal Semantic), localización temporal de la ventana de interacción dentro de la ventana de acción (cabezal Temporal), detección de tres puntos de referencia del instrumento y cuatro esquinas de la región de contacto (cabezales Spatial), y refinado de puntos a resolución nativa (pixel refiner).

La arquitectura de TactusNet no entrena un encoder desde cero: congela un encoder de vídeo V-JEPA 2.1 ViT-L (16 fotogramas a 384 × 384) y entrena únicamente cabezales sobre sus tokens. El repositorio incluye además los mismos cabezales reentrenados sobre otros encoders congelados (V-JEPA 2 ViT-L a 256², VideoMAE ViT-L a 224² y Endo-FM ViT-B a 224²) y los checkpoints de las líneas base del benchmark (TSN, TSM, VideoMAE, X-CLIP, Endo-FM, ActionFormer, TriDet, QD-DETR, MS-TCN, HRNet-W32, ViTPose-B, DSTA, SegFormer-B2).

Es relevante porque publica pesos reproducibles y comparables para un benchmark quirúrgico concreto, con recetas de entrenamiento y sumas de verificación, algo poco habitual en el dominio de vídeo médico. El repositorio ocupa 15,9 GB, tiene 0 descargas y 2 likes en el momento de la consulta, y la licencia es mixta: MIT para los cabezales de TactusNet y las licencias heredadas de los pesos preentrenados de terceros para las líneas base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vídeo congelado (V-JEPA 2.1 ViT-L, 16 fotogramas a 384 × 384) más cabezales entrenados para clasificación semántica, localización temporal y detección de puntos clave/contacto |
| Parametros totales | No disponible (los cabezales Spatial ocupan unos 1,3 GB cada uno en disco porque incluyen el estado del entrenador; el encoder no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de vídeo de 16 fotogramas a 384 × 384 en TactusNet) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante; no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión sobre vídeo, sin componente de texto) |
| Licencia | Mixta: MIT para los cabezales de TactusNet (`tactusnet_gold/`, `tactusnet_gold_silver/`, `backbones/`); las líneas base heredan las licencias de sus pesos preentrenados, algunas sin uso comercial |
| Formato de pesos | Checkpoints de PyTorch (`.pt`), cargables con `torch.load(path, map_location="cpu", weights_only=False)`; incluye `SHA256SUMS` |

## Arquitectura y entrenamiento

TactusNet es un modelo de dos etapas: un encoder de vídeo congelado (V-JEPA 2.1 ViT-L, 16 fotogramas de 384 × 384) que produce tokens espacio-temporales, y cabezales específicos de tarea entrenados sobre esos tokens. El encoder no se incluye en el repositorio y debe descargarse por separado (`vjepa2_1_vitl_dist_vitG_384.pt`, de la release oficial de V-JEPA 2). Los cabezales cubren: Semantic (predice herramienta y acción como uno de los seis pares válidos), Temporal (predice la ventana de interacción dentro de la ventana de acción), Spatial en dos etapas (tres puntos de referencia del instrumento sobre el fotograma completo y luego sobre el recorte ampliado), un decoder de contacto (cuatro esquinas de la región de contacto, entrenado con objetivos derivados de las puntas de instrumento, "hindsight") y un refinador de píxel a resolución nativa.

Se publican dos variantes de entrenamiento: `tactusnet_gold/` (división Gold, la reportada como TactusNet) y `tactusnet_gold_silver/` (Gold más Silver). Los datos de entrenamiento provienen de Cholec80, HeiChole, CRCD, SurgVU y una colección de YouTube. El repositorio también incluye los mismos cabezales reentrenados con las mismas recetas sobre tokens de otros encoders congelados: V-JEPA 2 ViT-L (16 × 256²), VideoMAE ViT-L autosupervisado en Kinetics-400 (16 × 224²) y Endo-FM ViT-B (16 × 224²). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de las divisiones ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Clasificación semántica de herramienta y acción quirúrgica como pares válidos (seis combinaciones).
- Localización temporal de la ventana de interacción dentro de una ventana de acción.
- Detección de puntos clave: tres puntos de referencia del instrumento en el fotograma completo y en recorte ampliado.
- Detección de región de contacto mediante cuatro esquinas, con objetivos derivados de las puntas del instrumento.
- Refinado de puntos clave a resolución nativa del vídeo.
- Comprensión de vídeo quirúrgico con entrada de 16 fotogramas a 384 × 384 (TactusNet) o resoluciones menores en los backbones alternativos.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe: es un modelo puramente de visión sobre vídeo.

## Casos de uso

- Anotación automática de vídeo quirúrgico en investigación: el cabezal Semantic etiqueta herramienta y acción por ventana y el Temporal acota la interacción, lo que permite generar propuestas de anotación para revisión humana en estudios de Cholec80 o HeiChole.
- Análisis de destreza y cinemática de instrumentos: los puntos clave de tres referencias del instrumento en dos etapas (fotograma completo y recorte) más el refinado a resolución nativa permiten medir trayectorias y temblor del instrumental en vídeos de 384 × 384.
- Detección de contacto tejido-instrumento: el decoder de contacto con cuatro esquinas sirve para segmentar la zona de interacción en estudios de daño tisular o de fuerza de tracción.
- Evaluación comparativa de encoders de vídeo médico: los cabezales reentrenados sobre V-JEPA 2, VideoMAE y Endo-FM permiten comparar representaciones con recetas idénticas, útil para decidir qué encoder usar en un pipeline propio.
- Línea base reproducible para nuevos métodos: los checkpoints de TSN, TSM, VideoMAE, X-CLIP, Endo-FM, ActionFormer, TriDet, QD-DETR, MS-TCN, HRNet-W32, ViTPose-B, DSTA y SegFormer-B2 permiten reproducir la comparativa del benchmark sin reentrenar desde cero.
- Segmentación temporal de fases en vídeo quirúrgico: el cabezal Temporal, entrenado con ActionFormer, TriDet, QD-DETR y MS-TCN como referencia, puede emplearse para localizar ventanas de interacción en vídeos largos divididos en clips de 16 fotogramas.
- Docencia y auditoría de procedimientos: la combinación de etiqueta de acción y localización temporal facilita indexar vídeos quirúrgicos para búsqueda y revisión posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los cabezales Spatial ocupan unos 1,3 GB cada uno en disco (incluyen estado del entrenador) y el encoder V-JEPA 2.1 ViT-L debe cargarse aparte; el total en memoria depende del encoder y del lote.
- GPU recomendadas: no disponibles en la información proporcionada. El uso de un ViT-L con 16 fotogramas a 384 × 384 sugiere GPUs con al menos 16-24 GB de VRAM para inferencia en lote pequeño, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado; no hay datos publicados.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El flujo previsto es cargar los `.pt` con `torch.load(path, map_location="cpu", weights_only=False)` y ejecutar los scripts de evaluación del repositorio de código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TACTUS-TactusNet | Cabezales sobre encoder de vídeo congelado (V-JEPA 2.1 ViT-L) | No disponible (encoder aparte) | 16 fotogramas a 384 × 384 | MIT (cabezales) | Hugging Face, repo de 15,9 GB |
| TACTUS backbones (V-JEPA 2, VideoMAE, Endo-FM) | Mismos cabezales sobre otros encoders congelados | No disponible | 16 × 256² o 16 × 224² | MIT (cabezales) | Incluidos en el mismo repo |
| Líneas base del benchmark (TSN, TSM, VideoMAE, X-CLIP, Endo-FM, ActionFormer, TriDet, QD-DETR, MS-TCN, HRNet-W32, ViTPose-B, DSTA, SegFormer-B2) | Métodos publicados adaptados | No disponible | Según método | Licencias heredadas de pesos de terceros, algunas sin uso comercial | Incluidos en el mismo repo |

No se dispone de datos de rendimiento comparativo entre TactusNet y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento procede de Cholec80, HeiChole, CRCD, SurgVU y una colección de YouTube, por lo que el dominio queda restringido a esos procedimientos y fuentes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí hay riesgo de falsos positivos en detección de puntos clave y regiones de contacto en fotogramas con oclusión o instrumentos atípicos.
- Limitaciones de contexto o idioma: entrada fija de 16 fotogramas; no hay componente de texto ni soporte multilingüe. La resolución de entrada de TactusNet es 384 × 384, con recorte ampliado para la segunda etapa espacial.
- Restricciones de licencia: los cabezales de TactusNet son MIT, pero las líneas base heredan las licencias de sus pesos preentrenados y algunas no permiten uso comercial; hay que consultar `THIRD_PARTY.md` en cada directorio de línea base antes de cualquier uso más allá de investigación.
- Caveat para producción: el autor indica explícitamente que los pesos están destinados a investigación y no son un dispositivo médico. No se incluye el encoder V-JEPA 2.1 ViT-L en el repositorio y debe descargarse por separado. Los archivos Spatial incluyen el estado del entrenador, lo que infla su tamaño en disco.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/abccbd/TACTUS-TactusNet
- Código: https://github.com/Ruifreddie/TACTUS
- Dataset: https://huggingface.co/datasets/hding2455/TACTUS
- V-JEPA 2 (encoder): https://github.com/facebookresearch/vjepa2
