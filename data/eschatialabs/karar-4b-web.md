# eschatialabs/Karar-4B-web

## Resumen

Karar-4B-web es una distribución cuantizada en GGUF del modelo Karar-4B, publicada por eschatialabs para su ejecución en navegador mediante WebGPU y la librería wllama 4.0.0. El modelo base, mertkayacs/Karar-4B, es un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) orientado a la toma de decisiones conversacionales, con licencia Apache 2.0 y entrenado principalmente para turco. Esta variante concreta no es un modelo nuevo, sino un empaquetado en siete fragmentos Q4_K_M con manifiesto de carga, verificación de integridad por SHA-256 y ficheros de calibración incluidos.

La relevancia de esta publicación reside en su enfoque de despliegue: permite ejecutar un modelo de 4B en el propio navegador del usuario sin servidor intermedio, almacenando los fragmentos en OPFS (Origin Private File System) y aplicando una política de admisión que exige al menos 8 GiB de memoria de dispositivo y 3,1 GiB de almacenamiento libre. El autor documenta comprobaciones de paridad entre la versión nativa Q4_K_M y BF16 (96,72 % de coincidencia en el argmax sobre 61 decisiones reservadas) y una degradación de calibración nula tras el troceado.

El modelo está pensado para un caso de uso acotado: clasificación o selección de respuestas dentro de un conjunto cerrado de 62 tokens de respuesta, con una plantilla de chat Qwen3.5 embebida en el GGUF. No se trata, por tanto, de un modelo generativo de propósito general, sino de un modelo de decisión con salidas restringidas, lo que condiciona tanto sus capacidades como sus límites prácticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; plantilla de chat Qwen3.5 embebida) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (nativa, dividida en 7 fragmentos); calibración incluida |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (7 shards) y safetensors en el modelo base |
| Tamano total GGUF | 2.708.805.024 bytes (2,7 GB) |
| Shard mayor | 521.472.192 bytes |
| Plantilla de chat | Qwen3.5 (embebida en el GGUF) |
| Tokenizer | embebido en el GGUF |
| Tokens de respuesta | 62 IDs de respuesta + 1 token marcador de decisión (symbols.json) |
| Memoria viva estimada | 4,8 GiB |
| Requisitos de admisión | 8 GiB de memoria de dispositivo, 3,1 GiB de almacenamiento libre |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y de la plantilla de chat Qwen3.5 embebida en el GGUF, lo que sugiere una línea de entrenamiento derivada de la familia Qwen. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en el pipeline de exportación: el modelo se trocea en siete fragmentos Q4_K_M con un manifiesto (`browser-manifest.json`) que actúa como lista autoritativa de ficheros, verificación SHA-256 por fragmento, y un informe de exportación (`export-report.json`) que registra revisiones de origen, hashes, recuentos de paridad y una prueba en ZeroGPU. El autor verifica que los 426 tensores y los 39 campos de metadatos no pertenecientes a la cabecera coinciden con la fuente sin trocear, y que los bytes de calibración permanecen inalterados, con una degradación de ECE de 0,0000 tras la división (por debajo del umbral de reajuste de 0,02). Adicionalmente, se incluye un fichero `symbols.json` con los 62 IDs de token de respuesta y el ID del token marcador de decisión, lo que restringe el espacio de salida a un conjunto cerrado.

## Capacidades

- Toma de decisiones conversacionales: selecciona una respuesta entre un conjunto cerrado de 62 tokens definidos en `symbols.json`, con un token marcador de decisión asociado.
- Generación de texto restringida al espacio de respuestas del modelo de decisión; no se documenta generación abierta de texto libre.
- Soporte de conversación multi-turno mediante la plantilla de chat Qwen3.5 embebida en el GGUF.
- Ejecución en navegador vía WebGPU con wllama 4.0.0, con almacenamiento de los fragmentos en OPFS y verificación de integridad SHA-256 en la carga.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite su uso tras una API compatible con el formato de inferencia estándar.
- Capacidades multilingües limitadas al turco según la model card; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales en turco: el modelo puede recibir el historial de conversación y seleccionar una de las 62 respuestas predefinidas, lo que encaja en flujos de enrutamiento donde el espacio de salida está acotado y se necesita baja latencia sin servidor.
- Despliegue sin backend en aplicaciones web: al ejecutarse íntegramente en el navegador con WebGPU y almacenarse en OPFS, permite ofrecer un asistente de decisión en una página estática sin costes de infraestructura ni envío de datos del usuario a un servidor.
- Filtrado y moderación de contenido con categorías cerradas: los 62 tokens de respuesta pueden mapearse a etiquetas de política (permitir, revisar, bloquear, etc.), y el marcador de decisión permite registrar la elección de forma determinista.
- Enrutamiento de consultas en sistemas de atención al cliente: el modelo decide a qué cola o agente derivar una consulta en turco, aprovechando la plantilla de chat para mantener el contexto de los turnos previos.
- Pruebas de concepto de inferencia en el borde (edge): sirve como banco de pruebas para validar pipelines de cuantización Q4_K_M con verificación de integridad y calibración en entornos WebGPU, dado el detalle del informe de exportación.
- Aplicaciones educativas o de encuestas interactivas: selección de la siguiente pregunta o respuesta entre un conjunto fijo de opciones, con la ventaja de que el modelo cabe en memoria de dispositivo de 8 GiB y no requiere GPU dedicada de servidor.
- Validación de paridad en pipelines de cuantización: el par de ficheros `export-report.json` y `browser-manifest.json` permite reproducir las comprobaciones de integridad y paridad como parte de un proceso de control de calidad de despliegues GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta métricas internas de paridad y calibración:

| Metrica | Valor |
|---|---|
| Acuerdo de argmax Q4_K_M nativo vs. BF16 | 96,72 % sobre 61 decisiones reservadas |
| Brecha máxima de probabilidad nativa | 0,1430 |
| Integridad del troceado | 426 tensores y 39 campos de metadatos coinciden con la fuente |
| Degradación de ECE por el troceado | 0,0000 (umbral de reajuste: 0,02) |
| Prueba ZeroGPU | Coincidencia con la acción `socialize` registrada para la solicitud 6b92b455c99535f1df4b0045f5854573730ca95fc69103eb23af813a30aa0559 en NVIDIA RTX Pro 6000 Blackwell Server Edition |
| Velocidad WebGPU en navegador | no disponible (se reporta desde el runtime de Emberwick) |

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica VRAM de GPU dedicada; el autor indica una memoria viva estimada de 4,8 GiB en el dispositivo.
- Memoria de dispositivo mínima: 8 GiB según la política de admisión.
- Almacenamiento libre mínimo: 3,1 GiB para los siete fragmentos (2,7 GB de pesos más overhead).
- GPU recomendadas: no se documentan modelos concretos para navegador; la prueba de paridad se realizó en una NVIDIA RTX Pro 6000 Blackwell Server Edition con soporte de offload de GPU.
- ¿Cabe en GPU de consumo? No se confirma; el requisito de 8 GiB de memoria de dispositivo sugiere que puede ejecutarse en equipos con GPU integrada o dedicada de gama media, pero la velocidad WebGPU y el pico de memoria real deben medirse en el runtime de Emberwick.
- Opciones de despliegue: wllama 4.0.0 sobre WebGPU en navegador, con almacenamiento en OPFS; el modelo base es compatible con llama.cpp al ser GGUF, y la etiqueta `endpoints_compatible` sugiere servidores de inferencia compatibles.
- Latencia y throughput: no disponibles; el autor remite a las mediciones del lane de runtime de Emberwick para la velocidad WebGPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La comparación se limita a aspectos estructurales:

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Karar-4B-web (eschatialabs) | 4,2B | no disponible | GGUF Q4_K_M en 7 shards | Apache 2.0 | Decisión conversacional en turco, ejecución en navegador |
| Karar-4B (mertkayacs) | 4,2B | no disponible | safetensors | no disponible | Modelo base del que deriva esta cuantización |
| Alternativas de 4B para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos de decisión con espacio de salida cerrado y despliegue WebGPU que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El espacio de salida está restringido a 62 tokens de respuesta más un marcador de decisión; no es adecuado para generación abierta de texto, código o matemáticas.
- El soporte de idiomas se limita al turco según la model card; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en turco puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Riesgo de alucinación acotado por el espacio cerrado de respuestas, aunque la selección puede ser incorrecta; el acuerdo del 96,72 % con BF16 implica que aproximadamente 1 de cada 30 decisiones puede diferir de la versión de mayor precisión.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mertkayacs/Karar-4B no tiene licencia documentada en la información disponible, lo que conviene verificar antes de un despliegue en producción.
- Los requisitos de admisión (8 GiB de memoria, 3,1 GiB de almacenamiento) son estimaciones pendientes de medición real en hardware de navegador; el rendimiento WebGPU y el pico de memoria no están verificados.
- El autor no reporta velocidad ni latencia en navegador; la prueba ZeroGPU se realizó en hardware de servidor, no en un entorno WebGPU de usuario final.
- La fecha de creación del repositorio (2026-11-26) y el reducido número de descargas (109) y likes (0) indican un modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eschatialabs/Karar-4B-web
- Modelo base: https://huggingface.co/mertkayacs/Karar-4B
- Ficheros de referencia en el repositorio: `browser-manifest.json`, `export-report.json`, `symbols.json`, `Karar-4B-Q4_K_M-00001-of-00007.gguf`
- wllama 4.0.0: no disponible en la información proporcionada (no se incluye URL)
- Emberwick: no disponible en la información proporcionada (no se incluye URL)
