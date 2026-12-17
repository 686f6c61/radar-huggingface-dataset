# AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit

## Resumen

Gemma-4-Chronos-26B-A4B-VLM-4bit es un paquete de pesos en formato safetensors cuantizado a 4 bits que adapta el modelo google/gemma-4-26B-A4B-it (un VLM de tipo mixture-of-experts con 26B de parametros totales y 4B activos, segun la nomenclatura del identificador) para su uso con el framework Chronos v0.6.16 de aprendizaje continuo. Lo publica el usuario AtomGradient y conserva integramente las capas de vision (`vision_tower.*` y `embed_vision.*`), ademas de incluir dos puentes de rol-manifold firmados: uno de texto (`chronos_coupling.v9rk`, con firma 0x1c9/VSP1) y otro visual (`chronos_coupling_vision.v9rk`, con firma flags=25).

El modelo resuelve el problema de dotar a un VLM de memoria persistente y aprendizaje continuo mediante el runtime Chronos (`chronos-learn` y `chronos-infer`), que expone una API tipo `ChronosBrain` con metodos `remember` y `ask`. Es relevante porque combina un modelo multimodal de ultima generacion con un mecanismo de cognicion persistente en disco (`state_dir`), orientado a despliegues on-device.

La ficha se basa unicamente en la informacion disponible en Hugging Face; muchos datos tecnicos (idiomas, benchmarks, detalles de entrenamiento) no estan publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en google/gemma-4-26B-A4B-it (transformer multimodal con mezcla de expertos, segun nomenclatura A4B); detalles internos no disponibles |
| Parametros totales | 26B (segun identificador; alcance no verificado) |
| Parametros activos | 4B (segun nomenclatura A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX quantization heredada de mlx-community/gemma-4-26b-a4b-it-4bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 15.4 GB) |

## Arquitectura y entrenamiento

El paquete deriva de google/gemma-4-26B-A4B-it, un modelo de vision-lenguaje con arquitectura de mezcla de expertos (26B parametros totales, 4B activos) que fue cuantizado a 4 bits mediante MLX en el repositorio mlx-community/gemma-4-26b-a4b-it-4bit. Sobre esa base, AtomGradient conserva todas las capas del torre de vision (`vision_tower.*`) y del proyector de embeddings visuales (`embed_vision.*`), y anade dos puentes de rol-manifold firmados para el framework Chronos v0.6.16: `chronos_coupling.v9rk` (firma 0x1c9, VSP1, para roles de texto) y `chronos_coupling_vision.v9rk` (firma flags=25, para roles visuales).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable del paquete es la integracion con Chronos para aprendizaje continuo: el runtime `chronos_infer` expone una clase `ChronosBrain` que mantiene un directorio de estado (`state_dir`) con memoria persistente, permitiendo operaciones `remember` (almacenar hechos) y `ask` (consultar con recuperacion de esa memoria). Los detalles del mecanismo de coupling entre los puentes y los pesos no estan documentados en la model card.

## Capacidades

- Generacion de texto y razonamiento multimodal (vision-lenguaje), heredadas del modelo base gemma-4-26B-A4B-it.
- Procesamiento de imagenes y texto combinados gracias a la retencion completa de `vision_tower.*` y `embed_vision.*`.
- Memoria persistente y aprendizaje continuo mediante Chronos: almacenamiento de hechos con `remember` y recuperacion en `ask`.
- API programatica de alto nivel (`ChronosBrain.open`, `remember`, `ask`) con estado en disco (`state_dir`).
- Ejecucion on-device (etiqueta `on-device`), orientada a despliegues locales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal con memoria a largo plazo: usando `ChronosBrain` con un `state_dir` persistente, el modelo almacena hechos del usuario (por ejemplo, puertos o configuraciones de proyectos) mediante `remember` y los recupera en `ask`, evitando repetir contexto en cada sesion.
- Analisis de documentos e imagenes en local: al conservar el torre de vision completo, el modelo puede responder preguntas sobre capturas, diagramas o documentos escaneados sin enviar datos a la nube, gracias a la cuantizacion 4-bit y la etiqueta on-device.
- Base para agentes de soporte tecnico con conocimiento acumulado: el mecanismo de aprendizaje continuo permite incorporar resoluciones de incidencias nuevas sin reentrenar, consultandolas despues en conversaciones posteriores.
- Prototipado de pipelines de vision-lenguaje en entornos MLX/Apple Silicon: el origen en mlx-community indica compatibilidad con cuantizacion MLX, util para desarrolladores que trabajan en macOS con Apple Silicon.
- Investigacion en aprendizaje continuo: el paquete sirve como banco de pruebas para estudiar como los puentes de rol-manifold (`chronos_coupling*.v9rk`) afectan al comportamiento del modelo base frente a la version sin adaptar.
- Despliegue de bajo consumo en dispositivos: con 15.4 GB de pesos en 4 bits y 4B parametros activos, es viable en estaciones de trabajo con GPU de consumo alta o equipos Apple Silicon con memoria unificada amplia, para tareas de asistencia multimodal local.
- Integracion en aplicaciones de conocimiento personal: el modelo puede actuar como capa de consulta sobre notas y hechos almacenados por el usuario, combinando recuperacion de memoria con generacion multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15.4 GB en safetensors a 4 bits; se requiere al menos esa cantidad de memoria mas overhead de activaciones y KV cache (estimacion no oficial, no verificada).
- GPU recomendadas: no disponible en la informacion proporcionada; por el origen MLX, se espera compatibilidad con Apple Silicon (memoria unificada), y en GPU NVIDIA se requeriria un runtime compatible con safetensors/MLX, no documentado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o Apple Silicon con 24 GB o mas de memoria unificada, aunque no hay confirmacion oficial.
- Opciones de despliegue: runtime propio `chronos-infer` (con `chronos-learn` para aprendizaje); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-Chronos-26B-A4B-VLM-4bit | 26B totales / 4B activos (no verificado) | no disponible | Apache-2.0 | Hugging Face (AtomGradient) |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Apache-2.0 (segun origen) | Hugging Face (google) |
| mlx-community/gemma-4-26b-a4b-it-4bit | 26B totales / 4B activos | no disponible | Apache-2.0 (segun origen) | Hugging Face (mlx-community) |

La diferencia principal frente a los dos modelos de origen es la adicion de los puentes Chronos para aprendizaje continuo y memoria persistente, y el requisito de usar el runtime `chronos-infer` en lugar de un runtime estandar. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar el modelo base, es previsible que comparta sus sesgos, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; el mecanismo de memoria `remember`/`ask` puede recuperar hechos incorrectos si se almacenan datos erroneos, sin validacion documentada.
- Limitaciones de contexto o idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones indicadas en NOTICE.md y LICENSE-weights.txt del repositorio.
- Dependencia de un runtime propietario/de terceros: el modelo requiere los paquetes `chronos-learn` y `chronos-infer` (Chronos v0.6.16), lo que limita la portabilidad a otros motores de inferencia.
- Los puentes de rol-manifold firmados (`chronos_coupling.v9rk` y `chronos_coupling_vision.v9rk`) son especificos de la version 0.6.16 de Chronos; versiones distintas del runtime podrian no ser compatibles.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de los pesos ni la VRAM necesaria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- La cuantizacion 4-bit puede degradar la precision frente al modelo original en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-26B-A4B-VLM-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion MLX de origen: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Atribucion y licencia (referenciados en la model card): NOTICE.md y LICENSE-weights.txt dentro del repositorio de Hugging Face.
