# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits (group_size=64, esquema affine) del modelo base master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, a su vez un fine-tune derivado de la familia Gemma 4. El autor de la conversion es el usuario master-is-six, que publica el modelo bajo licencia Apache 2.0 y lo orienta explicitamente a ejecucion en Apple Silicon mediante el framework MLX.

El modelo tiene 25.805.936.206 parametros totales (unos 25,8 mil millones) y una nomenclatura "A4B" que sugiere una arquitectura de mezcla de expertos con aproximadamente 4 mil millones de parametros activos por token, aunque la model card no detalla la configuracion de expertos. La designacion "Uncensored" indica que el fine-tune ha reducido o eliminado los mecanismos de rechazo alineados del modelo original, y la etiqueta "Coder-Agent" apunta a un entrenamiento orientado a generacion de codigo y uso agentico.

Es relevante para desarrolladores que trabajan en equipos con hardware Apple (MacBook Pro con chip M-series, Mac Studio) y necesitan un modelo multimodal (image-text-to-text) de gran tamano con pesos ya cuantizados para MLX, evitando el coste de conversion manual. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen ademas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4, presumiblemente MoE (nomenclatura A4B); detalles no disponibles |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4 mil millones, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits, group_size=64, affine |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 21,7 GB / 20,19 GiB |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base mas alla de la etiqueta gemma4 y la nomenclatura A4B, que en la convencion habitual de modelos de mezcla de expertos indica parametros activos por token. No se especifica el numero de expertos, la estrategia de enrutamiento ni si se emplea atencion lineal o sliding window attention. El pipeline image-text-to-text confirma que el modelo incorpora un codificador visual y es capaz de procesar imagenes junto con texto.

Tampoco se documentan en la informacion disponible los datos de entrenamiento del fine-tune (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni el proceso de "uncensoring" aplicado. La unica informacion tecnica verificable es la relativa a la cuantizacion: conversion a MLX de 6 bits con group_size=64 y esquema affine, verificada mediante una prueba de carga y decodificacion con la libreria mlx antes de la subida, segun declara el autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): el modelo puede recibir imagenes como entrada.
- Generacion de codigo y asistencia a tareas de programacion, segun la orientacion "Coder" del nombre.
- Uso agentico y razonamiento multi-paso, segun la orientacion "Agent" del nombre.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base alineado rechazaria.
- Despliegue via servidor compatible con OpenAI (mlx_lm.server), lo que permite integrarlo en herramientas como Open WebUI, SillyTavern, Claude Code u OpenCode.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede integrarse en editores o terminales mediante el servidor OpenAI-compatible de mlx_lm, aprovechando sus pesos MLX de 6 bits para mantener una calidad cercana al modelo completo con un consumo de memoria reducido en equipos Apple Silicon.
- Desarrollo de agentes autonomos en estaciones de trabajo Apple: la orientacion "Agent" del fine-tune y la posibilidad de ejecutar un servidor local permiten construir bucles de razonamiento multi-paso sin depender de APIs externas ni enviar codigo propietario a terceros.
- Analisis de capturas de pantalla y diagramas: al ser un modelo image-text-to-text, puede recibir imagenes (mockups, diagramas de arquitectura, capturas de errores) y generar explicaciones o codigo a partir de ellas.
- Prototipado de aplicaciones conversacionales sin filtros: el caracter "uncensored" lo hace adecuado para experimentacion creativa, generacion de ficcion o investigacion sobre alineacion, donde los rechazos del modelo base resultan un obstaculo.
- Entornos de investigacion con requisitos de privacidad: al ejecutarse completamente en local via MLX, los datos no salen del equipo, lo que encaja en laboratorios que manejan codigo o datos sensibles.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad de un modelo de ~26B al pasar a 6 bits MLX frente a otras cuantizaciones (4 bits, 8 bits, GGUF).
- Integracion en pipelines de CI/CD locales o scripts de automatizacion en macOS: el servidor local compatible con la API de OpenAI permite sustituir llamadas a servicios en la nube por inferencia en el propio Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una prueba de humo de carga y decodificacion con mlx, sin metricas de calidad ni de throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 20,19 GiB en pesos de 6 bits; para inferencia hay que sumar cache KV y overhead del runtime, por lo que se recomienda un minimo de 24 GB de memoria unificada y, preferiblemente, 32 GB o mas.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra). El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en consumer hardware Apple: si, en MacBook Pro y Mac Studio con 32 GB o mas de memoria unificada; en equipos de 16 GB no es viable con esta cuantizacion.
- Opciones de despliegue: LM Studio (backend MLX), mlx-vlm, mlx-lm (servidor OpenAI-compatible con `python -m mlx_lm.server`), Open WebUI, SillyTavern, Claude Code u OpenCode apuntando al servidor local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 25,8B totales (A4B) | no disponible | MLX safetensors 6-bit | Apache 2.0 | Solo Apple Silicon, uncensored, multimodal |
| Modelo base (Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored) | 25,8B totales | no disponible | safetensors sin cuantizar | Apache 2.0 | Referencia de calidad; requiere mas memoria |
| Familia Gemma 4 original | no disponible | no disponible | safetensors, GGUF, MLX | Gemma license | Alineado y con filtros; contexto y benchmarks no disponibles en esta ficha |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de la calidad del fine-tune ni de la degradacion introducida por la cuantizacion a 6 bits.
- El caracter "uncensored" implica que el modelo puede generar contenido que los modelos alineados rechazan; es responsabilidad del desplegador aplicar sus propias salvaguardas si el uso es publico o comercial.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo deriva de la familia Gemma; conviene verificar que los terminos del modelo base original (licencia Gemma) sean compatibles con el uso previsto, ya que la relicencia a Apache 2.0 por parte de un tercero puede no ser valida segun la licencia de origen.
- Riesgo de alucinacion no cuantificado; al ser un fine-tune sin documentacion de entrenamiento, no se conocen los sesgos introducidos ni la composicion del dataset.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue solido en castellano sin evaluacion propia.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo (analisis de repositorios completos, documentos extensos) sin verificacion empirica.
- Formato exclusivo MLX: no es portable a GPUs NVIDIA, AMD ni a servidores Linux convencionales; limita el despliegue en produccion a hardware Apple.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad, lo que aumenta el riesgo de defectos no detectados en la conversion.
- Fecha de creacion futura (diciembre de 2026) en los metadatos del repositorio: conviene tratar los datos con cautela y verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
