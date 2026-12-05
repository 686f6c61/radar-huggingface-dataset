# ahmedihamdy/Ornith-1.5-122B-MLX-mixed-2bit-vision-DFLASH2

## Resumen

Ornith-1.5-122B-MLX-mixed-2bit-vision-DFLASH2 es una compilación cuantizada y empaquetada del modelo multimodal Ornith 1.5 122B, publicada por el usuario ahmedihamdy sobre el trabajo previo de araysuter (versión MLX mixed-2bit) e incoai (modelo draft DFlash2). El objetivo es permitir la ejecución local de un modelo de mezcla de expertos de 122.562 millones de parámetros en Apple Silicon, reduciendo el peso en disco a unos 38,5 GB mediante cuantización mixta y añadiendo decodificación especulativa con un modelo draft integrado.

El modelo conserva la torre de visión completa en bf16 (27 bloques, 451 millones de parámetros) y una ventana de contexto de 262.144 tokens. Emplea una arquitectura de mezcla de expertos con 256 expertos por capa, de los cuales 8 se activan por token en cada una de las 48 capas. Está pensado para ejecutarse con la aplicación Astronomical, que gestiona la memoria y puede leer expertos desde el SSD cuando la RAM es insuficiente.

Su relevancia actual radica en que demuestra la viabilidad de servir un modelo multimodal de gran tamaño en hardware de consumo Apple, combinando cuantización agresiva de expertos (2 bits), precisión mixta y decodificación especulativa adaptativa. No obstante, se trata de un artefacto de conversión derivado, no de un modelo entrenado desde cero, y su ecosistema está limitado a la librería MLX y a la aplicación Astronomical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia qwen3_5_moe, con torre de visión |
| Parametros totales | 122.562.817.776 (122,56 B) |
| Parametros activos | 8 de 256 expertos por token, en 48 capas (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Mixta: expertos enrutados a 2 bits, otras proyecciones cuantizadas a 4 bits, routers a 8 bits, grupo de tamaño 64; torre de visión en bf16 completo |
| Idiomas soportados | Inglés (en) |
| Licencia | other, con nombre mit-and-apache-2.0 (ver NOTICE del repositorio) |
| Formato de pesos | safetensors, librería MLX |
| Tamano del repositorio | 41,3 GB (descarga indicada de unos 38,5 GB) |
| Memoria de modelo completa | Unos 39,6 GB (modelo y drafter) |
| Memoria mínima | Unos 5,6 GB (con expertos leídos desde SSD) |
| Modelo base | araysuter/Ornith-1.5-122B-MLX-mixed-2bit e incoai/Ornith-1.5-122B-DFlash2 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de la familia qwen3_5_moe, con 48 capas y 256 expertos por capa, de los que se activan 8 por token mediante enrutamiento. Incorpora una torre de visión completa de 27 bloques y 451 millones de parámetros mantenida en bf16, lo que permite entrada de imagen y texto (pipeline image-text-to-text). La cuantización es mixta: los expertos enrutados se comprimen a 2 bits, otras proyecciones cuantizadas a 4 bits y los routers a 8 bits, todos con grupo de tamaño 64.

Esta publicación no entrena ni reentrena el modelo: según la model card, los 41 shards de pesos, la configuración, el tokenizador y el manifiesto de conversión son los archivos sin cambios de su revisión de origen, y se incluye un archivo `astronomical-build.json` con el tamaño y el SHA-256 de cada archivo para verificación. La innovación principal es el empaquetado del modelo draft DFlash2 de Inco AI dentro del mismo repositorio, habilitando decodificación especulativa con árbol de borradores (draft-tree): en cada ronda el drafter propone 3 tokens como un árbol pequeño y el modelo grande verifica las 4 filas en un solo paso, conservando los tokens aceptados más uno propio. Astronomical mide el coste de cada ronda frente a un paso simple y desactiva el drafting cuando deja de ser rentable.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento previo a la respuesta (modo de razonamiento, según la model card "reasons before it answers").
- Comprensión de imágenes y texto combinados (image-text-to-text) gracias a la torre de visión completa.
- Llamada a herramientas (tool calling / function calling).
- Ejecución como agente de código mediante `astronomical launch claude`, `codex` u `opencode`.
- Compatibilidad con la API local de OpenAI y Anthropic para integrarse en clientes externos.
- Ventana de contexto larga de 262.144 tokens para conversaciones multi-turno prolongadas.
- Decodificación especulativa adaptativa con el drafter DFlash2 integrado.
- Ejecución con memoria reducida leyendo expertos desde el SSD (función Astronomical).

## Casos de uso

- Asistencia conversacional local y privada: el modelo gestiona diálogos multi-turno de hasta 262.144 tokens y se ejecuta íntegramente en el Mac del usuario, sin que los datos salgan del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Agente de programación en local: mediante `astronomical launch claude`, `codex` u `opencode` se puede levantar un agente de código que usa el modelo como backend, aprovechando la decodificación especulativa, que rinde mejor en texto predecible como el código.
- Análisis de imágenes con descripción textual: el comando `astronomical respond "What is in this image?" --image photo.png` permite consultar el contenido de una imagen junto con una pregunta en lenguaje natural, útil para catalogación o accesibilidad.
- Automatización de flujos con tool calling: al exponer una API compatible con OpenAI y Anthropic, el modelo puede integrarse en pipelines que requieran llamadas a funciones, por ejemplo para consultar servicios internos o ejecutar acciones estructuradas.
- Prototipado de investigación en Apple Silicon: sirve para experimentar con modelos MoE multimodales de gran tamaño en hardware de consumo, evaluando el impacto de la cuantización mixta y del drafting especulativo en la calidad de salida.
- Despliegue en estaciones de trabajo con RAM limitada: con unos 5,6 GB de memoria de modelo y lectura de expertos desde SSD, permite usar el modelo en Macs con menos de 64 GB, a costa de menor velocidad, para tareas por lotes no interactivas.
- Verificación de integridad de artefactos: el manifiesto `astronomical-build.json` con SHA-256 por archivo facilita auditorías de reproducibilidad en entornos que exigen trazabilidad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Disco: aproximadamente 38,5 GB para la descarga; el repositorio ocupa 41,3 GB.
- Memoria para el modelo completo: unos 39,6 GB (modelo más drafter), lo que en la práctica requiere un Mac con 64 GB o más de RAM unificada.
- Memoria mínima: unos 5,6 GB, con Astronomical manteniendo en memoria los expertos en uso y leyendo el resto desde el SSD; el modelo funciona más lentamente en este modo.
- Plataforma: Apple Silicon con macOS 14 o posterior; la librería es MLX, por lo que no está orientado a GPU NVIDIA.
- Opciones de despliegue: aplicación Astronomical (descarga y ejecución guiada), comando `astronomical` en terminal, y servidor de API local compatible con OpenAI y Anthropic para clientes externos.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada; la model card indica únicamente que el drafting ayuda más cuando el modelo completo está en memoria y el texto es predecible, y que se desactiva cuando los expertos se leen desde el SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-122B-MLX-mixed-2bit-vision-DFLASH2 | 122,56 B (MoE, 8/256 expertos) | 262.144 | Si (bf16) | safetensors MLX | other (mit-and-apache-2.0) | Hugging Face, via Astronomical |
| araysuter/Ornith-1.5-122B-MLX-mixed-2bit (base) | 122 B (MoE) | no disponible | no disponible | safetensors MLX | no disponible | Hugging Face |
| incoai/Ornith-1.5-122B-DFlash2 (drafter) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según el campo de idiomas de la model card; el rendimiento en castellano no está documentado.
- Es un artefacto de conversión derivado, no un modelo entrenado por el autor de esta publicación; los pesos y el comportamiento heredan las limitaciones de los modelos base.
- La cuantización a 2 bits de los expertos puede degradar la calidad respecto al modelo original en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos; la model card no documenta mitigaciones específicas.
- No se documentan sesgos conocidos en la información disponible.
- La licencia es "other" con nombre mit-and-apache-2.0; es imprescindible revisar el archivo NOTICE del repositorio antes de cualquier uso comercial, ya que las condiciones exactas no están detalladas en la model card.
- El uso está atado al ecosistema MLX y a la aplicación Astronomical; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El modo de memoria mínima (unos 5,6 GB) implica lectura de expertos desde SSD en cada token, con una penalización de velocidad no cuantificada.
- La decodificación especulativa no siempre está activa: Astronomical la desactiva cuando deja de ser rentable, por lo que el rendimiento varía según la carga y el hardware.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ornith-1.5-122B-MLX-mixed-2bit-vision-DFLASH2
- Modelo base cuantizado: https://huggingface.co/araysuter/Ornith-1.5-122B-MLX-mixed-2bit
- Modelo draft DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Aplicación Astronomical: https://getastronomical.com/
- Descarga de Astronomical para Mac: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Archivo NOTICE de licencia: https://huggingface.co/ahmedihamdy/Ornith-1.5-122B-MLX-mixed-2bit-vision-DFLASH2/blob/main/NOTICE
