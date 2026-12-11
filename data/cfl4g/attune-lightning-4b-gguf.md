# cfl4g/attune-lightning-4b-gguf

## Resumen

Attune Lightning 4B es un ajuste fino mediante LoRA del modelo h2oai/h2o-lightning-4b, desarrollado por el autor cfl4g para alimentar Attune, una aplicación local de grabación de reuniones y transcripción en vivo para macOS. El modelo no está pensado como un asistente conversacional general, sino como un clasificador de decisión de un solo token que responde preguntas cerradas (elección entre opciones y sí/no) sobre transcripciones de llamadas en tiempo real.

La especialización es muy concreta: segmentación y nombrado de temas, detección de bucles abiertos (preguntas, desacuerdos, asuntos aparcados), cierre de bucles, seguimiento de agenda, detección de decisiones y elementos de acción, y alertas en vivo con clasificación de postura del participante en siete categorías. Todo ello en inglés y danés, sobre la arquitectura del modelo base de H2O.ai de aproximadamente 4.200 millones de parámetros.

Su relevancia radica en que demuestra un patrón de despliegue local y ligero para inteligencia de reuniones: cuantizado a Q4_K_M ocupa 2,74 GB y se sirve con llama.cpp a través de un endpoint dedicado (`/v1/systemone`), con métricas de calibración publicadas (Brier 0,1172, ECE 0,0321) que son poco habituales en ajustes finos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de h2oai/h2o-lightning-4b); no se detalla en la informacion disponible |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia de llama-server (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (imatrix) y Q5_K_M (imatrix); pesos fusionados convertidos a F16 GGUF |
| Idiomas soportados | Ingles (en) y danes (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de h2oai/h2o-lightning-4b y se ajusta con LoRA en BF16 con rango 16 y alpha 32. La innovacion clave del entrenamiento es la funcion de perdida: en lugar de generar texto libre, se optimiza el logit de un unico token candidato en la posicion de la etiqueta `Answer:`, con escalado de temperatura para coincidir con el comportamiento de llama-server (0,75 para tareas de eleccion y 0,80 para tareas de si/no) y ponderacion de clase positiva de 2,0 en las clases de evento dispersas. Esto convierte al modelo en un clasificador eficiente en lugar de un generador.

El conjunto de datos de la version v2 cubre 60 reuniones sinteticas en ingles y danes (llamadas de ventas, sincronizaciones de equipo, revisiones con clientes y reuniones uno a uno), divididas a nivel de reunion para evitar fugas de pasajes entre entrenamiento y validacion. Los pesos fusionados se convierten a GGUF F16, se calibran con una matriz de importancia (imatrix) y se cuantizan a Q4_K_M y Q5_K_M. Se preservan los metadatos `qwen35.decision.*` y `tokenizer.chat_template.systemone` del GGUF base, lo que sugiere un linaje tecnico relacionado con la familia Qwen en el modelo original.

## Capacidades

- Clasificacion de decision de un solo token sobre transcripciones: respuestas de eleccion entre opciones y de si/no.
- Segmentacion de temas y asignacion de nombres a los mismos durante una reunion en vivo.
- Deteccion de bucles abiertos: preguntas sin resolver, desacuerdos y asuntos aparcados, asi como su cierre.
- Seguimiento de agenda y deteccion de finalizacion de puntos de agenda.
- Deteccion de decisiones y elementos de accion, incluida la atribucion de responsable (owner).
- Deteccion de cierre o wrap-up de la reunion.
- Alertas personalizadas en vivo y verificacion de recuerdo (recall verification).
- Clasificacion de postura del participante en siete categorias: neutral, supportive, curious, uncertain, skeptical, concerned y frustrated.
- Atribucion de nombres de hablante.
- Bilinguismo ingles-danes.
- No soporta tool calling ni razonamiento multi-paso general; su interfaz es el endpoint `/v1/systemone` de llama-server.

## Casos de uso

- Inteligencia de reuniones en local: la aplicacion Attune usa el modelo para segmentar y nombrar temas en tiempo real sobre la transcripcion, aprovechando su latencia de un solo token y su ventana de 8.192 tokens para mantener contexto de la llamada.
- Deteccion de elementos de accion en llamadas de ventas: el modelo identifica tareas y responsables con un 100% de acierto en la clase `action` del benchmark interno, lo que permite generar listas de tareas automaticas al cerrar la reunion.
- Seguimiento de agenda en sincronizaciones de equipo: marca que puntos de agenda se han tratado y cuales quedan pendientes (`agenda`, `agenda_done`), util para actas automaticas.
- Alertas en vivo para moderadores: condiciones personalizadas con umbrales de 0,50, 0,75 y 0,90 y cero falsos positivos en la evaluacion, adecuado para avisar de desviaciones sin ruido.
- Analisis de clima de la reunion: la clasificacion de postura en siete categorias permite detectar participantes skepticos o frustrados y ajustar la dinamica de la conversacion.
- Actas bilingues para equipos nordicos: al cubrir ingles y danes, sirve para reuniones mixtas y para generar resumenes en el idioma del participante (94,7% de acierto en danes en la validacion).
- Despliegue en portatiles macOS: con 2,74 GB en Q4_K_M y llama.cpp, cabe en equipos de consumo sin GPU dedicada de gran tamano, manteniendo los datos de la reunion en el dispositivo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| `en-sales-call.json` held-out (301 preguntas, Q4_K_M) | 98,0% de acierto (295/301) |
| Clases `action`, `agenda`, `agenda_done`, `closes`, `owner`, `wrap_up` | 100% de acierto |
| Falsas alarmas en alertas (umbrales 0,50 / 0,75 / 0,90) | 0 |
| Validacion 9 reuniones EN + DA (2.392 preguntas, 15 tareas) | 92,7% de acierto (danes 94,7%, ingles 90,9%) |
| Brier score (validacion) | 0,1172 |
| ECE (validacion) | 0,0321 |
| Baseline de referencia (misma validacion) | 73,9% de acierto, Brier 0,4016, ECE 0,1381 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son internas del autor sobre tareas de decision especificas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,74 GB para Q4_K_M y 3,09 GB para Q5_K_M, mas la cache KV (configurada con `-ctk q8_0 -ctv q8_0` y `--kv-unified` en el ejemplo del autor).
- Cabe en GPU de consumo: cualquier tarjeta con 4-6 GB de VRAM o mas (RTX 3060, RTX 4060, Apple Silicon con memoria unificada) es suficiente para Q4_K_M.
- GPU de datacenter (A100, H100) no necesarias; el modelo esta disenado para inferencia local en macOS.
- Despliegue mediante llama.cpp con `llama-server` y el endpoint `/v1/systemone`; configuracion de referencia: `-c 8192 -b 2048 -ub 2048 -np 4 -fa on -ctk q8_0 -ctv q8_0 --kv-unified --cache-ram 256 --ctx-checkpoints 8`.
- Latencia y throughput: no disponibles de forma explicita; al tratarse de una decision de un solo token, la generacion es de un paso por consulta, lo que reduce la latencia frente a modelos generativos.
- Otros runners (vLLM, TGI, Ollama) no estan documentados para este modelo; el autor especifica llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attune Lightning 4B (este) | 4,2 B | 8.192 | Clasificador de decision para reuniones (EN/DA) | Apache 2.0 | GGUF en HF |
| h2oai/h2o-lightning-4b (base) | 4,2 B | no disponible | Modelo generativo general | Apache 2.0 | HF |
| Modelos de resumen de reuniones genericos | variable | variable | Generacion de actas y resumenes | variable | variable |

La comparacion con alternativas de la misma categoria (clasificadores de inteligencia de reuniones) no esta disponible en la informacion proporcionada; el unico comparable directo documentado es su modelo base.

## Limitaciones y advertencias

- No es un modelo de chat general: solo responde preguntas de decision de un token y requiere el endpoint `/v1/systemone` de llama-server; un uso fuera de ese contrato producira resultados invalidos.
- Entrenado exclusivamente con reuniones sinteticas (60 reuniones en v2); el rendimiento en reuniones reales con ruido, acentos o jerga de dominio puede degradarse respecto a las metricas publicadas.
- Cobertura linguistica limitada a ingles y danes; otros idiomas no estan soportados.
- Riesgo de alucinacion en la atribucion de hablantes y responsables de acciones, aunque las metricas internas de `owner` sean del 100% en el conjunto de prueba.
- Las metricas de evaluacion son internas del autor y sobre datos sinteticos; no hay validacion independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base h2oai/h2o-lightning-4b.
- La fecha de creacion del repositorio (2026) y la referencia a metadatos `qwen35` deben tratarse con cautela; conviene verificar la procedencia y los hashes SHA-256 publicados antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfl4g/attune-lightning-4b-gguf
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Repositorio de la aplicacion Attune: https://github.com/cfl4g/attune
