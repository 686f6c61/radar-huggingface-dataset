# mobilint/YOLO11l-seg

## Resumen

YOLO11l-seg es la variante grande de segmentación de instancias de la familia YOLO11 de Ultralytics, publicada en Hugging Face por el fabricante de aceleradores Mobilint como un artefacto cuantizado en su formato propietario MXQv7 orientado a su hardware ARIES-RB. No es un modelo de lenguaje, sino un modelo de visión por computador para detección y segmentación de instancias, derivado del checkpoint base Ultralytics/YOLO11 y compilado por la toolchain de Mobilint.

El modelo resuelve el problema de segmentar instancias individuales (máscaras por objeto) en imágenes, con un rendimiento reportado de mAP50-95 de 0,42082 sobre COCO val2017 (5000 muestras) en su release check 1.5.1, con una retención del 99,82 % respecto al modelo de referencia. Su relevancia radica en que demuestra el flujo de cuantización y despliegue de Mobilint sobre un modelo estándar de Ultralytics, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`.

El repositorio ocupa aproximadamente 0,5 GB y se distribuye con licencia AGPL-3.0, lo que condiciona su uso comercial. No se dispone de información sobre idiomas (es un modelo de visión) ni sobre parámetros totales o arquitectura interna en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de segmentación de instancias derivada de YOLO11 (familia Ultralytics); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica) |
| Tipos de cuantizacion | Cuantización propietaria MXQv7 (formato de Mobilint); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el tag `onnx` aparece en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo es una variante `l` (large) de segmentación de instancias de YOLO11, la familia de detectores de Ultralytics. La arquitectura concreta (backbone, neck, cabezas de detección y máscaras) no se detalla en la información proporcionada, aunque por su origen en Ultralytics/YOLO11 se trata de una red convolucional de una etapa con predicción conjunta de cajas y máscaras de instancia. El checkpoint ha sido cuantizado y compilado por la toolchain de Mobilint (hash `2ce0bc8a4676`) al formato MXQv7 para su ejecución en el acelerador ARIES-RB.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino o destilación. El único dato de evaluación es el release check 1.5.1 (run `20261205T091459Z-5ad655d2`) sobre COCO val2017 completo (5000 muestras), con protocolo `coco/coco-mask-map@1`, que reporta un mAP50-95 de 0,42082 y una retención del 99,82 % respecto al modelo de referencia. El artefacto MXQv7 pesa 32 556 681 bytes con SHA-256 `44ffed6075916acf71c736c323ffceeae82120df329aa1a2276a2a991be8111c`.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por objeto además de las detecciones, con evaluación oficial en COCO val2017.
- Detección de objetos implícita en la cabeza de segmentación (cajas y máscaras conjuntas).
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o agrupación en el acelerador ARIES-RB.
- Integración con el runtime `mobilint` (librería declarada en el repo).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente visual.
- No se documentan capacidades de visión-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Segmentación de objetos en líneas de inspección industrial: el modelo puede ejecutarse sobre el acelerador ARIES-RB para obtener máscaras de instancia de piezas o defectos en imágenes de cámara, con los modos `single` o `multi` según el número de flujos concurrentes.
- Análisis de imágenes médicas o de laboratorio: segmentación de instancias (células, tejidos, regiones de interés) aprovechando el mAP50-95 de 0,42082 en COCO como referencia de calidad general, siempre que el dominio esté cubierto por el entrenamiento base.
- Conteo y medición de objetos en escenas: al producir máscaras por instancia, permite calcular áreas, solapamientos y recuentos en aplicaciones de logística, agricultura o aforo.
- Procesamiento embebido en el borde: el artefacto MXQv7 de ~32,5 MB está pensado para el acelerador ARIES-RB de Mobilint, lo que lo hace adecuado para dispositivos con recursos limitados y requisitos de latencia baja.
- Vehículos autónomos o robótica: segmentación de instancias de peatones, vehículos y obstáculos como módulo de percepción, con la cautela de que la licencia AGPL-3.0 condiciona su uso en productos comerciales.
- Pipelines de anotación asistida: generación automática de máscaras iniciales para revisión humana en conjuntos de datos propios, acelerando el etiquetado de instancias.
- Evaluación comparativa de cuantización: el repositorio incluye métricas de retención (99,82 %) y protocolo de evaluación, útil para validar el impacto de la cuantización MXQv7 frente al modelo Ultralytics original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| COCO val2017 | mAP50-95 (máscaras) | 0,42082 | 5000 muestras | Release check 1.5.1, run `20261205T091459Z-5ad655d2`, toolchain `2ce0bc8a4676` |
| COCO val2017 | Retención de mAP50-95 | 99,82 % | 5000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, mAP50, latencia o throughput) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 32 556 681 bytes (~32,5 MB), pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El modelo está compilado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es propietario y requiere el runtime `mobilint`, por lo que no se garantiza su ejecución en GPUs estándar.
- Opciones de despliegue: runtime `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11l-seg | no disponible | no aplica (visión) | mAP50-95 0,42082 en COCO val2017 (MXQv7) | AGPL-3.0 | Hugging Face (repo `mobilint/YOLO11l-seg`) |
| Ultralytics/YOLO11 (modelo base) | no disponible | no aplica (visión) | no disponible en la información proporcionada | AGPL-3.0 (según el modelo base) | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO11-seg (n, s, m, x) | no disponible | no aplica (visión) | no disponible en la información proporcionada | AGPL-3.0 | Hugging Face / GitHub Ultralytics |

La comparativa se limita al modelo base y a las variantes de la misma familia; no se dispone de datos de modelos alternativos de segmentación de instancias (por ejemplo, Mask R-CNN o Segment Anything) en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicación de código fuente en caso de distribución o de ofrecer el modelo como servicio en red; es un caveat importante para uso comercial cerrado.
- Formato propietario MXQv7 y dependencia del runtime `mobilint`: no es un checkpoint estándar (safetensors/GGUF/ONNX ejecutable directamente) y su portabilidad a otros hardware no está documentada.
- Modelo puramente visual: no tiene capacidades de lenguaje, razonamiento ni tool calling; no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinación en detección: como todo detector, puede producir falsos positivos y máscaras imprecisas en objetos ocluidos, pequeños o fuera de la distribución de COCO.
- Sesgos del conjunto de entrenamiento: al derivar de Ultralytics/YOLO11, hereda los sesgos de las clases y dominios de COCO; el rendimiento en dominios específicos (médico, industrial, aéreo) no está garantizado.
- Sin información sobre parámetros, arquitectura interna ni datos de entrenamiento: dificulta la reproducibilidad y el análisis de errores.
- El repositorio tiene muy pocas descargas (11) y ningún like en el momento de la consulta, lo que sugiere una validación comunitaria limitada.
- Las métricas reportadas provienen del release check del propio autor (Mobilint) y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11l-seg
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO11l_seg
- Código fuente de Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
