# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

gemma-4-31b-it-abliterated-4bit-mlx es una cuantizacion en 4 bits del modelo Gemma 4 31B instruct de Google, publicada por el usuario divinetribe (Matt Macosko) y derivada del checkpoint abliterado de null-space. El modelo base ha sido sometido a una ablacion de la direccion de rechazo siguiendo el metodo de Arditi et al. (2024), lo que elimina los comportamientos de negativa del modelo original. Esta version concreta aplica una cuantizacion afina de 4 bits con grupo de tamano 64 en formato MLX safetensors, reduciendo el peso de aproximadamente 62 GB en BF16 a unos 17,3 GB en disco.

El objetivo principal es la inferencia local en Apple Silicon: el modelo cabe comodamente en un Mac con 32 GB de memoria unificada y funciona con holgura en equipos de 64 GB o mas. Se integra con la libreria mlx-lm y con el stack claude-code-local del mismo autor, que permite ejecutar Claude Code completamente en local mediante un servidor compatible con la API de Anthropic. Con 30.697.345.280 parametros totales, es un modelo denso de gran tamano orientado a generacion de texto conversacional, con etiquetas que indican capacidades multimodales heredadas del Gemma 4 original.

Su relevancia actual radica en la combinacion de tres factores: tamano de 31B con contexto de Gemma 4, cuantizacion eficiente para hardware de consumo Apple y ausencia de filtros de rechazo. Esto lo hace atractivo para flujos de trabajo con requisitos de privacidad estrictos (procesamiento en air-gap) o para investigacion sobre alineacion y comportamiento de modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), multimodal segun etiquetas del autor |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afina (affine), group size 64; el modelo base en BF16 |
| Idiomas soportados | Ingles (segun metadatos); el modelo base Gemma 4 soporta mas idiomas, no detallado |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | MLX safetensors (4 bits), libreria mlx-lm |
| Tamano en disco | ~17,3 GB (repo); ~16 GB indicado en la model card |
| Modelo base | null-space/gemma-4-31b-it-abliterated (BF16, ~62 GB) |
| Fecha de creacion | 2026-04-09 |
| Descargas | 4.139 (en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante instruct de 31B, un transformer denso con capacidades multimodales segun las etiquetas del repositorio. El autor no documenta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original; esa informacion corresponde a la model card oficial de Gemma 4, no incluida aqui. Lo que si se documenta es el proceso de abliteracion: se aplica una proyeccion de la direccion de rechazo segun Arditi et al. (2024), una tecnica que identifica la direccion en el espacio de activaciones asociada a las respuestas de negativa y la elimina de los pesos, de modo que el modelo deja de producir rechazos sistematicos.

La innovacion tecnica de esta ficha concreta es la cuantizacion: 4 bits afina con grupo de tamano 64, empaquetada en safetensors MLX. Esta cuantizacion reduce el peso aproximadamente 3,6 veces respecto al BF16 del modelo base y esta optimizada para el backend MLX de Apple, que aprovecha la memoria unificada de los chips M-series. La model card reporta un rendimiento de unos 15 tokens por segundo en un M4 Max medido con mlx-lm 0.21 o superior. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones (variante instruct del modelo base).
- Capacidades multimodales heredadas de Gemma 4 segun las etiquetas del autor (no verificadas en la model card).
- Comportamiento sin rechazos (uncensored) gracias a la ablacion de la direccion de rechazo.
- Integracion con mlx-lm para carga y generacion mediante API de Python.
- Compatibilidad con el servidor local compatible con la API de Anthropic del stack claude-code-local, lo que habilita su uso como agente de codificacion local.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: el modelo se usa en el leaderboard Agent-12 del autor para tareas de agente, aunque no se detallan resultados.
- Idiomas: metadatos indican solo ingles; no se confirma soporte multilingue en esta cuantizacion.

## Casos de uso

- Asistencia de codificacion en local: integrado en claude-code-local mediante el servidor MLX compatible con la API de Anthropic, permite ejecutar tareas de generacion y edicion de codigo sin enviar datos a la nube, adecuado para equipos con requisitos de confidencialidad.
- Procesamiento en air-gap para sectores regulados: el autor comercializa AirGap AI para flujos legales, sanitarios y con NDA; el modelo, al ejecutarse en un Mac sin conexion, encaja en entornos donde no se permite salida de datos.
- Investigacion sobre alineacion y seguridad: la version abliterada permite estudiar el comportamiento del modelo sin la capa de rechazo, util para analizar sesgos, direcciones de activacion y eficacia de tecnicas de ablacion.
- Prototipado de agentes locales: el modelo figura en el leaderboard Agent-12 del autor para tareas de agente evaluadas por el sistema de ficheros; sirve para experimentar con flujos multi-paso en hardware de consumo.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido donde los filtros del modelo original limitarian la salida, con la advertencia de que el usuario asume la moderacion.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion 4-bit MLX de un modelo de 31B, es util para medir la perdida de calidad frente al BF16 en tareas concretas sobre Apple Silicon.
- Despliegue en MacBook de 32 GB: con ~17 GB en disco y ejecucion comoda en 32 GB de memoria unificada, permite tener un modelo de 31B en un portatil sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una entrada sin resultados (`results: []`). El unico dato de rendimiento reportado es el throughput de aproximadamente 15 tokens por segundo en un M4 Max con mlx-lm 0.21 o superior.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,3 GB de pesos en 4 bits; se recomienda al menos 24-32 GB de memoria unificada para margen de contexto y overhead. La model card indica que funciona comodamente en 32 GB y con holgura en 64 GB o mas.
- GPU recomendadas: exclusivamente Apple Silicon (chips M-series) por el backend MLX. El autor cita M4 Max como referencia de rendimiento. No es compatible con CUDA sin conversion de formato.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada. No aplica a GPUs NVIDIA/AMD de consumo en este formato.
- Opciones de despliegue: mlx-lm (libreria Python), servidor MLX del stack claude-code-local (`scripts/start-mlx-server.sh`), y cualquier runtime compatible con MLX safetensors.
- Latencia y throughput: ~15 tok/s en M4 Max segun el autor; no se reportan datos para otros chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | ~30,7B | No disponible | MLX 4-bit | Apache 2.0 | Apple Silicon |
| null-space/gemma-4-31b-it-abliterated (base) | ~30,7B | No disponible | BF16 safetensors | Apache 2.0 | GPU con ~62 GB |
| Gemma 4 31B instruct (original) | ~30,7B | No disponible | BF16 | Licencia Gemma 4 | GPU con ~62 GB |
| Llama 3.3 70B abliterado MLX (misma coleccion) | ~70B | No disponible | MLX | Licencia Llama | Apple Silicon 64 GB+ |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos del modelo: puede generar contenido danino, ilegal o eticamente problematico sin filtro. El autor advierte explicitamente que el usuario asume el rol de moderador.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos sobre la tasa en esta cuantizacion.
- La cuantizacion 4-bit puede degradar la calidad respecto al BF16 del modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Idiomas: los metadatos declaran solo ingles; el uso en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible.
- Licencia: aunque el repositorio declara Apache 2.0, el modelo base Gemma 4 remite a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial; conviene revisar ambos terminos.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA sin conversion, lo que limita el despliegue en infraestructura convencional.
- Capacidades multimodales: las etiquetas las sugieren, pero no se confirman en la model card ni se detalla como usarlas con mlx-lm.
- Soporte de tool calling y agentes: no confirmado explicitamente; el uso en el leaderboard Agent-12 es indicativo pero no concluyente.
- Modelo con pocas descargas y un solo like en el momento de la consulta: menor validacion comunitaria que otros checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Coleccion Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- Portfolio de software: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
