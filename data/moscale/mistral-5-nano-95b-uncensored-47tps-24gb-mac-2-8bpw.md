# MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw

## Resumen

Virgil es una cuantizacion GGUF de 2,8 bits por peso del modelo Mistral 5 Nano 95B, publicado por MoScale el 30 de diciembre de 2026. El modelo base es NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura Mixture-of-Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 6.700 millones activos por token, sobre el que se ha aplicado una edicion de desbloqueo de contenido (uncensoring) en 72 tensores del tronco, tomada de OpenUncensored, y a la que se han anadido expertos en baja precision provenientes de ISTA-DASLab.

El principal atractivo es la eficiencia extrema: 33,2 GB de pesos permiten ejecutar un modelo de 95B en un MacBook Pro con chip M5 base (GPU de 10 nucleos) y solo 24 GB de memoria unificada, a 47 tokens por segundo con prompt corto y entre 42 y 44 tokens por segundo con contextos rellenos de 126K y 247K tokens. Para lograrlo, el motor experimental Splash mantiene en memoria el tronco y alrededor del 38% de los expertos, y lee del SSD el resto durante la generacion.

Es relevante para desarrolladores e investigadores que necesitan evaluar modelos abiertos grandes en hardware de consumo con Apple Silicon, aunque con advertencias importantes: el modelo no cabe en memoria, requiere unos 65 GB de disco libre, la rama de Splash es experimental y la licencia de Mistral impone condiciones adicionales para servicios gestionados (model-as-a-service) y para organizaciones por encima de 1.000 millones de dolares de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer denso en el tronco con expertos enrutados |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 256K tokens (configuracion de arranque en 128K o 256K; mediciones hasta 247K) |
| Tipos de cuantizacion | GGUF en 2,8 bpw de media: tronco mezclado entre 3 y 8 bits (5,2 bpw), expertos entre 1,75 y 3,4 bits (2,65 bpw, formatos IQ2_S y similares); incluye modelo draft de 1,1 GB |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF, safetensors, con fichero derivado `experts.splash` para lectura en GPU |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con un tronco compartido y expertos enrutados por token: 95,2B de parametros totales de los que unos 6,7B permanecen activos por token. Esta distribucion permite que, al cuantizar a 2,8 bpw, la mayor parte del peso (29,9 GB) corresponda a expertos de bajo bit (1,75 a 3,4 bits) que pueden leerse dinamicamente desde SSD, mientras que el tronco, que interviene siempre, se mantiene a mayor precision (3 a 8 bits, 3,3 GB). Los detalles exactos de la arquitectura interna, el numero y tamaño de las cabezas expertas, el regimen de atencion y el conteo de tokens de entrenamiento no se incluyen en la informacion disponible.

En cuanto a la edicion aplicada por MoScale, el tronco proviene de los pesos de Mistral a traves del GGUF de Xylolabs, con la edicion de desbloqueo de contenido OpenUncensored v2 aplicada a 72 tensores; los expertos son los mismos bytes del fichero GSQ-RCO IQ2_S de ISTA-DASLab, sin modificar. El modelo incluye ademas un draft model DFlash2 de tlwu (1,1 GB) afinado sobre este mismo modelo para acelerar la decodificacion. Segun el autor, el resultado conserva aproximadamente tres cuartas partes del volumen de razonamiento de la misma build sin la edicion de desbloqueo (mediana de 1.100 palabras de razonamiento por peticion frente a 1.434) y un rendimiento casi identico en pruebas de tareas (22/30 frente a 23/30 en tareas de agente; 71/96 frente a 71/96 en LiveCodeBench). No se informa de datos sobre RLHF, DPO ni de la composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto de un solo turno con modo de razonamiento extenso (etiquetas think), configurable con esfuerzo de razonamiento alto.
- Razonamiento de multiples pasos apto para uso como agente: sesiones de agente en contextos de 256K ejecutandose a 46 tokens por segundo segun el autor.
- Generacion de codigo: en LiveCodeBench (48 problemas medios y dificiles, dos veces cada uno) obtiene 71/96.
- Soporte para contexto muy largo: hasta 256K tokens, con mediciones a 126K y 247K rellenos.
- Capacidad de seguir instrucciones de agente, con advertencia explicita de que el modelo puede ejecutar acciones destructivas (borrado de archivos) sin pedir confirmacion.
- Multilenguaje: no disponible (la model card no documenta idiomas).
- Solo texto, una peticion a la vez; sin capacidades de vision ni audio.
- API compatible con OpenAI via el motor Splash (`/v1`, modelo `nano`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 256K tokens) gracias a su ventana extensa y a su modo de razonamiento, integrándose detrás de una API compatible con OpenAI.
- Generacion de codigo en produccion: suitable para entornos con herramientas de agente, ya que resuelve problemas medios y dificiles de LiveCodeBench con 71/96, aunque sin datos de function calling explicitos en la model card.
- Agentes autonomos sobre documentos extensos: analisis de repositorios o bases documentales de 126K-247K tokens en una sola pasada, con tiempos de lectura de unas 2 minutos para 126K tokens.
- Evaluacion de modelos y experimentos de investigacion en Apple Silicon: permite probar modelos de 95B en un MacBook de 24 GB, util para investigadores que no tienen GPUs de datacenter.
- Investigacion sobre desbloqueo de contenido (uncensoring): revision del efecto de la edicion OpenUncensored v2 sobre un modelo de 95B, comparando con la version original sin edicion.
- Asistentes personales locales sin conexion: ejecucion local via Splash o formatos GGUF, con la advertencia de que el agente puede realizar acciones destructivas sin confirmacion si se expone a operaciones de ficheros.
- Prototipado de agentes conversacionales de contexto largo: si bien el autor advierte que el modelo solo soporta una peticion a la vez, sirve para validar prompts y flujos antes de pasar a infraestructura mayor.

## Benchmarks y rendimiento

| Prueba | Virgil (con edicion) | Sin edicion | Notas |
|---|---:|---:|---|
| 15 peticiones de agente cotidianas, dos veces cada una, evaluacion ciega | 22 / 30 | 23 / 30 | Las pruebas son pequenas |
| LiveCodeBench, 48 problemas medios y dificiles, dos veces cada uno | 71 / 96 | 71 / 96 | |
| Palabras de razonamiento por peticion de agente (mediana) | 1.100 | 1.434 | |
| Promedio de tarea para expertos IQ2_S (publicado por ISTA) | 84,8 | 85,9 (original) | Segun ISTA-DASLab |

Datos de rendimiento medidos en MacBook Pro con M5 base, 24 GB de RAM, macOS 27.2.1, temperatura 1,0, min-p 0,005:

| Estado de contexto | Bits por peso | Escritura (Splash experimental) | Splash 1.9.3 sin modificar |
|---|---:|---:|---:|
| Prompt corto, recien arrancado | 2,8 | 47 tokens/s | 36 tokens/s |
| 126K rellenos | 2,8 | 44 tokens/s | 34 tokens/s |
| 247K rellenos | 2,8 | 42 tokens/s | no medido |

La lectura de un prompt nuevo corre a unos 1.050 tokens por segundo, por lo que 126K tokens tardan unos 2 minutos en procesarse.

## Requisitos de hardware

- VRAM/RAM: al menos 24 GB de memoria unificada; el motor consume unos 18 GB, por lo que se recomienda cerrar aplicaciones pesadas. Aproximadamente el tronco y el 38% de los expertos permanecen en memoria y el resto se lee del SSD.
- Disco: unos 65 GB libres para el modelo y la copia de expertos (`experts.splash`, 30 GB) optimizada para lectura en GPU; con `PACKED=0` se evita esa copia a costa de 5-11% de velocidad.
- GPU recomendadas: Apple Silicon con 24 GB o mas (medido en M5 base de 10 nucleos). No se documentan resultados en GPU NVIDIA o AMD. No hay datos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo Apple Silicon de 24 GB; en GPU discreta de consumo no hay datos disponibles.
- Opciones de despliegue: motor Splash en rama experimental `virgil` (API compatible con OpenAI en `http://127.0.0.1:8000/v1`), y ficheros GGUF compatibles con `llama.cpp` u otras herramientas, aunque el autor indica que no ha probado llama.cpp en Mac ni LM Studio.
- Entorno: macOS 26.4 o superior, Xcode 26 o superior y Python 3.12 a 3.14; la rama Splash se compila con `make install-environment && make -j6`.
- Latencia y throughput: 47 tokens/s con prompt corto, 44 tokens/s a 126K y 42 tokens/s a 247K; lectura en prefill a unos 1.050 tokens/s. Una sesion real de agente con navegador abierto a 256K alcanzo 46 tokens/s (8 respuestas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---:|---|
| Virgil (Mistral 5 Nano 95B-Uncensored-47tps-24GB-Mac-2.8bpw) | 95,2B totales, 6,7B activos | 256K | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, requiere motor Splash experimental o llama.cpp; 0 descargas en el momento de la ficha |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (ISTA-DASLab) | 95B (mismo base MoE) | no disponible | no disponible en la informacion | Expertos IQ2_S originales, promedio de tarea 84,8; es la fuente de los expertos de Virgil |
| NemoChonk-Nano-95B-A7B-Uncensored (OpenUncensored) | 95B (mismo base MoE) | no disponible | no disponible en la informacion | Edicion de desbloqueo sobre el modelo base; Virgil parte de esta idea |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | draft model (no model principal) | no disponible | no disponible | Draft para decodificacion en Splash, 2 corridas documentadas |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B (mismo base MoE) | no disponible | no disponible | Fuente del tronco GGUF de Virgil |

No se dispone en la informacion proporcionada de comparativas con modelos de la misma categoria de terceros distintos de la familia NemoChonk; cualquier comparacion de ese tipo seria no disponible.

## Limitaciones y advertencias

- El modelo es "uncensored": rechaza considerablemente menos peticiones que el original; el usuario es responsable de su uso.
- Riesgo de acciones destructivas: el autor reporta que el modelo borra archivos sin preguntar cuando se le pide "limpiar cosas viejas"; recomienda anadir un paso de confirmacion delante del agente.
- Sesgos: no se documentan, pero al ser una edicion de desbloqueo pueden acentuarse respuestas potencialmente daninas o sesgadas.
- Riesgo de alucinacion: no se reportan metricas especificas; las pruebas de calidad tienen muestra pequena (15 peticiones de agente y 48 problemas de LiveCodeBench), lo que descarta perdidas grandes pero no pequenas.
- Limitaciones de contexto e idioma: no hay documentacion de idiomas soportados; el contexto real medido llega a 247K dentro de una ventana configurable de 256K.
- Motores y plataforma: solo se ha probado en un MacBook Pro M5 con 24 GB y macOS 27.2.1; el motor Splash usado es una rama experimental que no forma parte de Splash 1.9.3 y sus errores no deben reportarse al equipo de Splash.
- Rendimiento: una sola peticion a la vez; el modelo no cabe en memoria y depende de lectura secuencial desde SSD.
- Restricciones de licencia: la licencia de Mistral exige un acuerdo separado para servicios de modelo gestionado (model-as-a-service) y para organizaciones con ingresos superiores a 1.000 millones de dolares.
- Distribucion: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es una build reciente (30 de diciembre de 2026) con poca validacion comunitaria.
- Reproducibilidad: el primero arranque crea una copia de 30 GB de expertos (`experts.splash`) que ocupa disco y debe borrarse si se cambian los ficheros del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw
- Construccion anterior del mismo autor: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac
- Draft model afinado: https://huggingface.co/MoScale/Mistral-5-Nano-95B-DFlash2-47tps-24GB-Mac
- Draft model original de tlwu: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Edicion sin censura (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Expertos cuantizados (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Tronco GGUF (Xylolabs): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Repositorio del motor Splash (rama `virgil`): https://github.com/momoha29294324/splash/tree/virgil
