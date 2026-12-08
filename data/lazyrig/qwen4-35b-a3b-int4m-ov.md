# LazyRig/Qwen4-35B-A3B-int4m-ov

## Resumen

Qwen4-35B-A3B-int4m-ov es una exportación cuantizada en formato OpenVINO del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por Qwen (Alibaba). La conversión la firma LazyRig y emplea una estrategia de cuantización mixta en precisión (INT4M) que combina pesos INT4 asimétricos, INT8 simétrico y tensores en BF16 original para acercar la calidad de salida a una cuantización INT8 manteniendo un tamano cercano a INT4.

El modelo base es un MoE (Mixture of Experts) de 35B parámetros totales con 3B activos por token, orientado a tareas image-text-to-text con soporte conversacional y de razonamiento. La exportación ocupa 38,97 GiB en disco y está pensada para ejecutarse sobre hardware Intel (CPU, iGPU y Arc) mediante OpenVINO GenAI.

Su relevancia radica en que permite desplegar un MoE multimodal de 35B en GPUs de consumo profesional como la Intel Arc Pro B60 de 24 GB sin offload de expertos, algo que las versiones BF16 no permiten. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención lineal, hiper-conexiones por bloque y PLE (probablemente positional/linear embedding) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, A3B) |
| Longitud de contexto | 128K configurado en las pruebas de calidad (límite de contexto) |
| Tipos de cuantizacion | INT4 asimétrico (group size 128) en expertos enrutados y proyecciones clave; INT8 simétrico per-channel en atención y proyecciones compartidas; BF16 en output head, routers MoE, indexers QSA y normas; embeddings en INT8 simétrico |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (exportación INT4M), compatible con OpenVINO GenAI |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación elevada. Incorpora componentes propios de la familia Qwen4 como atención lineal, hiper-conexiones por bloque, proyecciones PLE (key/value), indexers QSA y un grafo MTP (multi-token prediction) separado. La modalidad es image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card de esta exportación solo documenta el proceso de cuantización: conversión directa desde el checkpoint BF16 oficial, con asignación de precisión por tipo de tensor. Los expertos enrutados y las proyecciones clave se guardan en INT4 asimétrico con group size 128; las proyecciones de atención, hiper-conexiones e proyecciones del experto compartido en INT8 simétrico per-channel; y los tensores sensibles (output head, routers MoE, indexers QSA, convoluciones de atención lineal, normas y biases) se mantienen en BF16 original. El grafo MTP usa INT4 asimétrico.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 128K tokens.
- Procesamiento de imágenes junto con texto (image-text-to-text): descripción, respuesta a preguntas visuales y seguimiento de rutas visuales.
- Generación de código: la model card reporta éxito en la generación de un juego HTML funcional a partir de una imagen de referencia y en la resolución de consultas SQL.
- Razonamiento estructurado: resolución de problemas de planificación (scheduling) con respuesta óptima.
- Capacidades de agente y multi-step reasoning implícitas en el modelo base (no documentadas explícitamente en esta exportación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual conversacional: el modelo puede mantener diálogos multi-turno con imágenes intercaladas, adecuado para aplicaciones de soporte técnico donde el usuario adjunta capturas o fotos y el modelo responde con contexto de hasta 128K tokens.
- Generación de código a partir de maquetas o capturas: la model card demuestra la generación de un juego HTML jugable a partir de una imagen de referencia, lo que lo hace útil en prototipado rápido de interfaces.
- Análisis de documentos técnicos con tablas y figuras: la ventana de 128K permite procesar manuales extensos junto con sus diagramas en una sola pasada.
- Automatización de consultas SQL: la exportación superó 5/5 fixtures de SQL en las pruebas del autor, lo que respalda su uso en asistentes de bases de datos y generación de consultas verificables.
- Planificación y scheduling: fue la única exportación que resolvió la tarea de scheduling con una solución óptima, útil en herramientas de gestión de proyectos y asignación de recursos.
- Navegación visual y seguimiento de rutas: con 3/5 comprobaciones superadas, puede emplearse en asistentes de navegación indoor o guiado por imágenes, aunque con margen de mejora.
- Conciliación de datos (ledger reconciliation): aunque en las pruebas produjo datos correctos con formato incorrecto, el modelo es apto para tareas de extracción y verificación de datos financieros con post-procesado.
- Despliegue en estaciones de trabajo Intel: gracias a OpenVINO y a los 24 GB de la Arc Pro B60, permite inferencia local de un MoE de 35B sin offload de expertos, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una comparativa cualitativa de calidad entre exportaciones, ejecutada una vez por tarea y exportación sobre Intel Arc Pro B60 (24 GB) con LazyRig v0.42.1, caché KV U8, prefix caching activo, contexto de 128K y límite de salida de 64K:

| Test | LazyRig INT4M | Intel INT4 | LazyRig INT8 |
|---|---|---|---|
| HTML racer desde imagen de referencia | Jugable | Error de JavaScript; no arrancó | Jugable |
| Consulta SQL | 5/5 fixtures superados | 0/5 fixtures superados | 5/5 fixtures superados |
| Scheduling | Encontró el schedule óptimo | Alcanzó el límite de salida sin respuesta final | Alcanzó el límite de salida sin respuesta final |
| Seguimiento visual de rutas | 3/5 comprobaciones | 1/5 comprobaciones | 4/5 comprobaciones |
| Conciliación de ledger | Datos correctos, formato incorrecto | Datos correctos, formato incorrecto | Datos y formato incorrectos |

El autor advierte que estos resultados reflejan una sola ejecución por tarea y exportación y no establecen un ranking general de calidad. INT4M superó tres de las cinco tareas; Intel INT4 no superó ninguna completamente; INT8 obtuvo la mejor puntuación en la tarea visual (4/5).

## Requisitos de hardware

- VRAM estimada: el export completo ocupa 38,97 GiB en disco; en las pruebas se ejecutó en una Intel Arc Pro B60 de 24 GB con caché KV U8, sin offload de expertos para INT4M.
- GPU recomendadas: Intel Arc Pro B60 (24 GB) es la plataforma validada. Otras GPU Intel Arc con suficiente memoria podrían funcionar, aunque no se documentan pruebas.
- Cabe en GPU de consumo: sí, en GPUs Intel Arc de gama profesional con 24 GB. No se documenta compatibilidad con GPUs NVIDIA o AMD, ya que el formato es OpenVINO IR.
- Opciones de despliegue: OpenVINO GenAI con las wheels nightly de OpenVINO, GenAI y Tokenizers del 4 de diciembre de 2026 (`2027.0.0.0.dev20261204`) o posterior; LazyRig Server v0.42.1 como servidor validado.
- Latencia y throughput: no disponibles. La model card solo indica que INT4M e INT4 corrieron sin offload de expertos, mientras que INT8 usó 65 % de offload de expertos, lo que sugiere una ventaja de latencia para las variantes INT4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LazyRig/Qwen4-35B-A3B-int4m-ov | 35B totales / 3B activos | 128K (configurado) | OpenVINO IR INT4 mixto | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible en la información | Safetensors BF16 | Apache-2.0 | Hugging Face |
| Exportación Intel INT4 de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | OpenVINO IR INT4 | Apache-2.0 | Referenciada en la model card, sin URL directa |
| LazyRig INT8 de Qwen4-35B-A3B | 35B totales / 3B activos | 128K (configurado) | OpenVINO IR INT8 | Apache-2.0 | Referenciada en la model card, sin URL directa |

No se dispone de datos de benchmarks estándar para comparar rendimiento numérico entre estas variantes; la única comparación disponible es la cualitativa de la sección anterior.

## Limitaciones y advertencias

- La cuantización INT4 mixta puede degradar la calidad frente al checkpoint BF16 original, especialmente en tareas de razonamiento complejo o generación de formato estructurado (la conciliación de ledger produjo formato incorrecto).
- Los resultados de calidad publicados corresponden a una sola ejecución por tarea y exportación; no constituyen una evaluación estadísticamente significativa.
- El modelo está validado únicamente en Windows con Intel Arc Pro B60 y LazyRig Server v0.42.1; el soporte en otras plataformas o servidores no está documentado.
- Requiere versiones nightly específicas de OpenVINO, GenAI y Tokenizers (diciembre de 2026); versiones anteriores pueden no ser compatibles.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo o toxicidad para esta exportación.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del modelo base enlazada en la model card para confirmar términos de uso comercial.
- El límite de salida de 64K en las pruebas puede truncar respuestas largas en tareas de planificación, como ocurrió con las exportaciones INT4 de Intel y INT8 de LazyRig.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Dataset de pruebas de calidad: https://huggingface.co/datasets/LazyRig/qwen4-quant-quality-tests
- LazyRig Server v0.42.1: https://github.com/LazyRig/lazyrig-server/releases/tag/v0.42.1
