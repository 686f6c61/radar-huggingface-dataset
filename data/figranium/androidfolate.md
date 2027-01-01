# figranium/androidfolate

## Resumen

AndroidFolate es un modelo discriminativo de tipo cross-encoder disenado como motor de grounding de interfaz de usuario (UI grounding) para automatizacion autonoma en Android. Lo desarrolla el usuario figranium y se obtiene mediante fine-tuning de google/electra-large-discriminator (335 millones de parametros) sobre arboles de accesibilidad de multiples frameworks (Android nativo/Jetpack Compose, React Native, Flutter y WebView). Su tarea es, dada una instruccion en lenguaje natural y un conjunto de nodos interactivos extraidos de AccessibilityNodeInfo, asignar una probabilidad calibrada de relevancia a cada candidato y devolver el nodo correcto.

El modelo esta planteado para ejecutarse en el dispositivo mediante LiteRT, con cuantizacion estatica INT8 (~335 MB) y delegados de NPU para Google Tensor, Qualcomm Hexagon, Samsung Exynos y MediaTek APU, ademas de soporte de emuladores en escritorio mediante aceleradores del host. Requiere un minimo de 6 GB de RAM fisica (8 GB o mas recomendados). La relevancia actual es limitada: el propio autor indica que el desarrollo esta aplazado indefinidamente y que los pesos y resultados de benchmarks se publicarian en una release prevista para enero de 2027. A la fecha de esta ficha no hay descargas ni likes registrados y la model card describe un diseno planificado, no un artefacto verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ElectraForSequenceClassification (transformer encoder, 24 capas, hidden size 1024, 16 cabezas de atencion, num_labels=1) |
| Parametros totales | 335 millones (heredados de google/electra-large-discriminator) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona longitudes WordPiece fijas en buckets para compilacion determinista en NPU, sin cifra concreta) |
| Tipos de cuantizacion | INT8 estatico (cabecera de clasificacion en mayor precision); checkpoint en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (model_quantized.tflite, ~335 MB) y safetensors float32 (~1.34 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/electra-large-discriminator y se configura como un cross-encoder de clasificacion de secuencias con una unica salida logit (num_labels=1), sobre la que se aplica una sigmoide para obtener una probabilidad calibrada de relevancia entre 0 y 1. La entrada combina una consulta de accion en lenguaje natural con un nodo de UI serializado en un esquema unificado que captura framework de origen, clase acortada del widget, resource-id o testID, etiqueta de accesibilidad (contentDescription, accessibilityLabel, label/hint de Flutter Semantics, ARIA label), texto visible y flags de estado interactivo (clickable, focusable, scrollable, checked, selected). Los contenedores de layout no interactivos y sin etiqueta se podan del arbol.

El entrenamiento se basa en pares binarios (consulta, nodo serializado) construidos a partir de arboles de accesibilidad de Android en los cuatro stacks soportados. Se aplica normalizacion de consultas, serializacion unificada entre frameworks y muestreo de negativos duros procedentes de la misma pantalla, incluidos elementos hermanos en listas RecyclerView y LazyColumn, con particiones de validacion estratificadas por framework. La cuantizacion y exportacion se realizan con litert-torch y ai-edge-quantizer, y la compilacion se orienta a delegados de NPU en dispositivo y a Apple Neural Engine, GPU o CPU XNNPACK en sesiones emuladas en escritorio. No se dispone de datos sobre volumen de tokens, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot de candidatos de UI: asigna una probabilidad de relevancia a cada nodo interactivo dada una instruccion y devuelve el nodo resuelto garantizado presente en la jerarquia de accesibilidad.
- Grounding de acciones de un solo paso: click, type, scroll y long_click.
- Cobertura multi-framework: Android nativo/Jetpack Compose, React Native, Flutter (Semantics) y WebViews embebidas.
- Integracion en agentes de automatizacion movil como selector determinista de objetivos, con salida numerica calibrada y sin generacion de texto libre.
- Ejecucion en dispositivo con aceleracion por NPU en plataformas moviles y en emuladores de escritorio.
- Capacidad de ranking ordenado por relevancia descendente con multiples candidatos.
- Soporte de tool calling, agentes multi-paso, vision, audio y modo de razonamiento: no disponibles, el modelo es un clasificador discriminativo de una sola fase.
- Multilingue: solo ingles.

## Casos de uso

- Automatizacion de pruebas de aceptacion en Android: el modelo identifica el nodo objetivo a partir de una instruccion como "tap Search flights button" en arboles de accesibilidad de Compose, React Native o Flutter, sirviendo como localizador robusto frente a cambios de estructura de views en pipelines de QA.
- Agentes de computer-use en movil: un agente de nivel superior decide la accion y AndroidFolate resuelve que nodo clicar, teclear o desplazar entre los candidatos de la pantalla actual, con una probabilidad calibrada que permite fijar umbrales de confianza antes de ejecutar la accion.
- Asistentes de accesibilidad en dispositivo: guias paso a paso para usuarios con discapacidad visual que traducen una peticion en lenguaje natural a la accion concreta sobre el elemento correcto, ejecutandose localmente con NPU y sin enviar la jerarquia de UI a la nube.
- Automatizacion de tareas repetitivas en aplicaciones empresariales: rellenado de formularios, busqueda en listados y navegacion por flujos conocidos, donde el modelo puntua campos de texto y controles interactivos a partir de descripciones y resource-id.
- Analisis de cobertura de accesibilidad: al puntuar nodos frente a consultas, permite detectar controles relevantes sin etiqueta accesible o con descripciones ambiguas en auditorias de apps.
- Ejecucion en granjas de emuladores de escritorio: sesiones Android emuladas que delegan la inferencia al host mediante ANE, GPU o XNNPACK, útil para orquestar pruebas masivas de apps sin depender de un dispositivo fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los pesos y resultados se publicarian en la release prevista para enero de 2027 y describe un plan de evaluacion estratificado por framework con Top-1, Top-3, Top-5, MRR y latencias p50/p95 de NPU para los cuatro stacks, sin valores numericos.

## Requisitos de hardware

- RAM en dispositivo: minimo 6 GB fisica, 8 GB o mas recomendados; no se especifica VRAM porque la inferencia se plantea en NPU movil.
- Tamano de artefacto: cuantizado INT8 ~335 MB; checkpoint float32 ~1.34 GB.
- Aceleradores moviles previstos: Google Tensor, Qualcomm Hexagon, Samsung Exynos y MediaTek APU mediante delegados de LiteRT.
- Emuladores en escritorio: ejecucion nativa en Apple Neural Engine, GPU o CPU XNNPACK, sin necesidad de PyTorch ni de la libreria transformers en inferencia.
- GPU de servidor o consumer (A100, H100, RTX 4090): no disponible; el modelo no esta disenado para despliegue en GPU de centro de datos.
- Opciones de despliegue: LiteRT/TFLite con delegados de NPU o CPU, y PyTorch para entrenamiento o evaluacion del checkpoint float32. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (el plan de evaluacion menciona p50/p95 de NPU sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| figranium/androidfolate | 335 M | No disponible | Sin benchmarks publicados | Apache 2.0 | Modelo planificado, desarrollo aplazado; pesos no publicados |
| google/electra-large-discriminator | ~335 M | 512 tokens (configuracion estandar de ELECTRA large) | Benchmark GLUE publicado por Google en el articulo ELECTRA | Apache 2.0 | Disponible en Hugging Face |
| figranium/folate (variante web) | No disponible | No disponible | No disponible | Apache 2.0 | Referenciado por el autor; sin datos publicados |

No se dispone de alternativas comparables directamente medidas en grounding de UI movil en la informacion proporcionada; cualquier comparacion con modelos de computer-use multimodal (tamano y arquitectura distintos) no seria homogenea.

## Limitaciones y advertencias

- El desarrollo esta aplazado indefinidamente y no hay fecha fija de publicacion de pesos; la model card describe un diseno planificado que puede cambiar, por lo que no debe tratarse como un modelo desplegable.
- Solo admite consultas y textos de UI en ingles.
- Es un clasificador discriminativo restringido a acciones de un solo paso; no genera texto, no razona sobre objetivos de varios pasos ni planifica trayectorias.
- La exactitud depende de la calidad de la serializacion del arbol de accesibilidad: apps ofuscadas, controles personalizados sin etiqueta o interfaces no accesibles pueden degradar el ranking, y la model card no publica tasas de fallo.
- No hay benchmarks publicados que permitan validar las afirmaciones de calibracion de probabilidades ni de latencia en NPU.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de artefactos verificados impide certificar rendimiento o cumplimiento de requisitos de produccion.
- El modelo base hereda los sesgos propios de un encoder entrenado principalmente con texto web en ingles; en nombres de paquetes o etiquetas de UI poco frecuentes la relevancia puede ser poco fiable.
- No se documentan medidas especificas de mitigacion de alucinacion; el diseno de ranking con nodos existentes reduce el riesgo de inventar objetivos, pero no hay datos que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/figranium/androidfolate
- Modelo base: https://huggingface.co/google/electra-large-discriminator
- Variante web referenciada: https://huggingface.co/figranium/folate
- Repositorio del autor: https://github.com/figranium/androidfolate
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
