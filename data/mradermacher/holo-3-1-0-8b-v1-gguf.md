# mradermacher/Holo-3.1-0.8B-v1-GGUF

## Resumen

Holo-3.1-0.8B-v1 es un modelo de lenguaje y vision (vision-language model, VLM) de pequeno tamano orientado a tareas de computer use y GUI grounding: localizar elementos de interfaz en capturas de pantalla y traducir instrucciones en lenguaje natural a coordenadas o acciones sobre la pantalla. Lo desarrolla el usuario Solfanbtc y esta publicado bajo licencia Apache 2.0. Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware modesto mediante llama.cpp y derivados.

El modelo declara 752.393.024 parametros reales en safetensors (etiquetado comercialmente como 0.8B) y su model card lo asocia a la familia Qwen3.5 y a una arquitectura con gated deltanet, segun las etiquetas del repositorio. Esta especializado en el dominio de agentes que operan interfaces graficas, con benchmarks de referencia declarados como ScreenSpot-Pro y OSWorld-G, mas que en conversacion general.

Su relevancia practica esta en el nicho: un modelo sub-1B con capacidad de grounding visual permite desplegar agentes de automatizacion de escritorio en local, sin GPU de datacenter y con cuantizaciones de 0,5 a 1,6 GB. La informacion publica disponible es escasa (sin model card tecnica detallada del autor original, sin resultados numericos de benchmarks y con 0 descargas en el momento de la consulta), por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con gated deltanet (segun etiquetas del repo); detalles no disponibles |
| Parametros totales | 752.393.024 (safetensors) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors/transformers) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no aporta detalles sobre la arquitectura interna mas alla de las etiquetas: se identifica como vision-language model de la familia Qwen3.5 y menciona gated deltanet, un mecanismo de estado recurrente con compuertas que se ha usado en modelos hibridos para reducir el coste de atencion en contextos largos. No se especifica el numero de capas, dimensiones ocultas, tamano del encoder visual ni la composicion exacta del bloque multimodal; el repositorio incluye un proyector mmproj separado, lo que confirma un diseno de encoder visual mas proyector hacia el modelo de lenguaje.

No hay informacion publica sobre el volumen de tokens de entrenamiento, la mezcla del dataset, el uso de RLHF o DPO, ni sobre innovaciones de decodificacion. Las etiquetas screenpot-pro y osworld-g sugieren que el entrenamiento o la evaluacion se orientaron a esos benchmarks de grounding de interfaces, pero no se aportan cifras. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de esto seria especulativa.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz (botones, campos, iconos) sobre capturas de pantalla a partir de instrucciones en lenguaje natural.
- Computer use: generacion de acciones sobre la pantalla para agentes de automatizacion de escritorio.
- Comprension de imagenes: al ser un VLM, procesa entradas visuales junto con texto mediante el proyector mmproj.
- Generacion de texto conversacional: el repositorio declara la etiqueta conversational.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo puede recibir una captura de pantalla y una instruccion ("pulsa el boton de guardar") y devolver la coordenada o accion correspondiente, lo que permite construir agentes que operan aplicaciones nativas o web sin API.
- Testing de interfaces automatizado: integrado en pipelines de QA, puede localizar elementos por descripcion semantica en lugar de selectores fragiles, reduciendo el mantenimiento de tests de UI.
- Asistentes de accesibilidad: traducir instrucciones verbales de un usuario a acciones concretas sobre la pantalla, ayudando a personas con dificultades motoras a operar el escritorio.
- RPA ligera en local: al caber en cuantizaciones de 0,5-0,9 GB, se puede ejecutar en el propio puesto de trabajo sin enviar capturas de pantalla a la nube, lo que ayuda con requisitos de privacidad.
- Extraccion de datos de formularios y pantallas: identificar campos y valores en capturas para poblar bases de datos o sistemas legacy sin integracion directa.
- Prototipado de agentes de computer use: su tamano reducido permite iterar rapidamente en investigacion sobre politicas de accion y grounding antes de escalar a modelos mayores.
- Automatizacion de flujos en entornos aislados: desplegado con llama.cpp en maquinas sin GPU dedicada para tareas de grounding de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan ScreenSpot-Pro y OSWorld-G, pero no se incluyen cifras ni tablas comparativas en la model card consultada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con Q2_K a Q4_K_M; 0,7 GB con Q5_K_M/Q6_K; 0,9 GB con Q8_0; 1,6 GB con f16. Hay que sumar el proyector multimodal (0,2 GB en Q8_0 o 0,3 GB en f16).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU. Para lotes grandes o baja latencia, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF y mmproj; el formato original es compatible con transformers.
- Latencia y throughput estimados: no disponibles. Por el tamano (sub-1B), se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-3.1-0.8B-v1 | 752 M | no disponible | GUI grounding / computer use | Apache 2.0 | GGUF y safetensors en HF |
| Qwen2.5-VL-3B | 3 B aprox. | no disponible en esta ficha | VLM generalista | Apache 2.0 | HF |
| UI-TARS (variantes) | no disponible | no disponible | Agentes de GUI | no disponible | HF |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; los modelos citados se incluyen solo como referencia de categoria y sus datos exactos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Dominio estrecho: el modelo esta orientado a grounding de interfaces; su calidad en conversacion general, codigo o matematicas no esta documentada y probablemente sea limitada por su tamano.
- Riesgo de alucinacion: como todo VLM pequeno, puede devolver coordenadas plausibles pero incorrectas; en produccion conviene validar acciones antes de ejecutarlas.
- Sesgos: no hay informacion publica sobre sesgos evaluados; el entrenamiento en capturas de pantalla puede heredar sesgos de las interfaces y datos de origen.
- Datos de evaluacion ausentes: no hay cifras publicadas de ScreenSpot-Pro u OSWorld-G pese a las etiquetas, lo que impide verificar el rendimiento real.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la ficha del modelo base (Solfanbtc/Holo-3.1-0.8B-v1) por si hubiera condiciones adicionales no reflejadas en esta cuantizacion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion por la comunidad.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la precision en tareas de grounding, donde pequenos errores de coordenadas tienen impacto directo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Holo-3.1-0.8B-v1-GGUF
- Modelo base: https://huggingface.co/Solfanbtc/Holo-3.1-0.8B-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Holo-3.1-0.8B-v1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
