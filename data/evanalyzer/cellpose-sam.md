# evanalyzer/cellpose-sam

## Resumen

Cellpose-SAM `cpsam_v2` es un modelo de segmentación de células en imágenes de microscopía desarrollado por Pachitariu, Rariden y Stringer (MouseLand) y publicado originalmente en `mouseland/cellpose-sam`. Este repositorio concreto (`evanalyzer/cellpose-sam`) es una conversión del checkpoint original de PyTorch a formato safetensors, sin reentrenamiento ni ajuste fino: los pesos son idénticos y solo cambia el contenedor del fichero.

El modelo parte del codificador de imágenes de Segment Anything (SAM, Meta) y lo adapta a la tarea de segmentación celular, prediciendo un campo de flujos (`dY`, `dX`) y la probabilidad de célula por píxel. La conversión se realizó para el proyecto EVAnalyzer, una implementación en Rust que ejecuta el modelo sin depender de Python ni PyTorch, lo que reduce la huella de despliegue en pipelines de bioimagen.

Es relevante porque demuestra que el modelo puede ejecutarse en entornos ligeros (Rust, C++) mediante safetensors estándar, manteniendo la fidelidad numérica verificada frente al módulo `CPSAM` original de Cellpose. El fichero pesa aproximadamente 1,2 GB en precisión f32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer tipo SAM (ViT) adaptado a segmentación celular |
| Parametros totales | no disponible (el fichero f32 ocupa ~1,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada por tiles de 256 × 256 px) |
| Tipos de cuantizacion | no disponible (pesos en f32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause (pesos originales); codificador SAM subyacente Apache-2.0 |
| Formato de pesos | safetensors (extensión `.evanet`, renombrable a `.safetensors`) |

Configuración interna declarada en los metadatos del fichero: `in_channels: 3`, `tile_size: 256`, `patch_size: 8`, `embed_dim: 1024`, `depth: 24`, `num_heads: 16`, `mlp_dim: 4096`, `neck_dim: 256`, `out_channels: 3`.

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con 24 bloques, dimensión de embedding 1024, 16 cabezas de atención y MLP de 4096, con parche de 8 × 8 píxeles y entrada de 3 canales. Incluye tablas de posición relativa con tamaños originales de SAM (27 filas en los bloques con ventana y 127 en los bloques globales). La cabeza de salida produce 3 canales: los flujos `dY` y `dX` y el logit de probabilidad de célula, a partir de los cuales se obtienen las máscaras mediante el postprocesado de seguimiento de flujos de Cellpose.

La conversión elimina el prefijo `module.` de DataParallel, conserva los nombres de tensor de PyTorch de Cellpose y descarta la matriz `W2` (identidad fija del pixel shuffle de salida, verificada como identidad antes de eliminarla) y los parámetros `diam_labels` y `diam_mean`, que la red no emplea. La fidelidad se comprobó ejecutando el módulo `CPSAM` original en CPU sobre tres tiles fijos de 256 × 256 (gris con canales a cero, gris replicado en todos los canales y un solo canal).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card advierte que los datos de entrenamiento de Cellpose están licenciados bajo CC-BY-NC.

## Capacidades

- Segmentación de células en imágenes de microscopía mediante predicción de campo de flujos y probabilidad celular.
- Entrada por tiles de 256 × 256 píxeles con 3 canales; normalización recomendada `normalize99` (percentiles 1 y 99) antes de trocear.
- Salida de 3 canales (`dY`, `dX`, logit de probabilidad) que se convierten en máscaras con el postprocesado de seguimiento de flujos de Cellpose.
- Ejecución independiente de Python/PyTorch mediante la implementación en Rust de EVAnalyzer.
- Carga directa en el módulo `CPSAM` de Cellpose reinsertando la matriz identidad `W2`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Segmentación de células en imágenes de microscopía de fluorescencia: el modelo recibe tiles normalizados de 256 × 256 px y devuelve flujos y probabilidad celular que se convierten en máscaras para cuantificar número y morfología de células.
- Pipelines de bioimagen en producción sin Python: al ser un safetensors estándar y existir una implementación en Rust (EVAnalyzer), puede integrarse en servicios de análisis de imágenes sin arrastrar el stack de PyTorch.
- Procesamiento por lotes de grandes volúmenes de tiles: la arquitectura ViT con entrada fija de 256 × 256 permite trocear imágenes grandes y procesar tiles de forma independiente y paralelizable.
- Herramientas de escritorio o embebidas de análisis celular: el fichero único de ~1,2 GB en f32 y la ausencia de dependencias de Python facilitan el empaquetado en aplicaciones nativas.
- Reproducción y validación de resultados: los tiles de referencia incluidos permiten comprobar que una implementación alternativa reproduce las salidas del `CPSAM` original.
- Investigación en segmentación celular: sirve como punto de partida para experimentos de comparación de arquitecturas o de postprocesado de flujos, al estar los pesos en un formato abierto y documentado.
- Integración en flujos de análisis con otras herramientas que lean safetensors: cualquier runtime capaz de cargar safetensors puede consumir los pesos renombrando la extensión a `.safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos en f32 ocupan ~1,2 GB, por lo que se necesita al menos esa cantidad más el margen de activaciones para tiles de 256 × 256 px.
- GPU recomendadas: no disponible; el modelo original se ejecuta en CPU (f32) en la verificación de la conversión, y en GPU cabe en tarjetas consumer con suficiente VRAM para 1,2 GB de pesos más activaciones.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con varios GB de VRAM (no se especifica el mínimo exacto).
- Opciones de despliegue: implementación en Rust de EVAnalyzer (`.evanet`), carga en `CPSAM` de Cellpose con PyTorch, o cualquier runtime que lea safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evanalyzer/cellpose-sam (esta conversión) | no disponible (~1,2 GB en f32) | tiles 256 × 256 px, 3 canales | pesos idénticos a `cpsam_v2`; sin benchmarks propios | BSD-3-Clause (datos de entrenamiento CC-BY-NC) | Hugging Face, safetensors |
| mouseland/cellpose-sam (original) | no disponible | tiles 256 × 256 px, 3 canales | referencia original de Cellpose-SAM | BSD-3-Clause | Hugging Face, checkpoint PyTorch |
| Cellpose (versiones previas) | no disponible | imágenes de microscopía | no disponible en esta ficha | BSD-3-Clause | GitHub MouseLand |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia de los datos de entrenamiento: la model card advierte que los datos de Cellpose están bajo CC-BY-NC; conviene verificar su compatibilidad con uso comercial antes de desplegar.
- Licencias combinadas: los pesos son BSD-3-Clause (Cellpose, HHMI) y el codificador SAM subyacente es Apache-2.0 (Meta); deben respetarse ambas.
- Repositorio no oficial: esta conversión no está afiliada ni respaldada por MouseLand ni por Meta.
- Sin reentrenamiento: los pesos son idénticos al original; cualquier limitación del modelo original se mantiene.
- Entrada restringida: solo tiles de 256 × 256 px con 3 canales; requiere normalización `normalize99` previa y troceado manual de imágenes grandes.
- Postprocesado obligatorio: la salida son flujos y logits, no máscaras; es necesario aplicar el seguimiento de flujos de Cellpose para obtener segmentaciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas en imágenes fuera de la distribución de entrenamiento.
- Sin datos de benchmarks ni de latencia publicados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/evanalyzer/cellpose-sam
- Modelo original: https://huggingface.co/mouseland/cellpose-sam
- Proyecto EVAnalyzer: https://github.com/evanalyzer/evanalyzer
- Cellpose (MouseLand): https://github.com/MouseLand/cellpose
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Safetensors: https://github.com/huggingface/safetensors
- Artículo Cellpose-SAM: https://doi.org/10.1101/2025.04.28.651001
