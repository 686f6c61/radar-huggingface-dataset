# blinkdotwav/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-Basalt

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-Basalt es una conversion no oficial del finetune abliterado de Kujirachan sobre el modelo base Muse Glimmer 1.5 30B de Meta, empaquetada en el formato propietario del motor de inferencia Basalt. El modelo es denso, de 30.000 millones de parametros y 52 capas, con capacidades multimodales (texto, imagen y video), soporte de herramientas (tools) y decodificacion especulativa mediante el drafter DFlash 2. El trabajo de esta ficha corresponde al usuario de Hugging Face blinkdotwav, que unicamente reorganiza los pesos NVFP4 del GGUF original al layout de Basalt sin recuantizar.

La relevancia practica de esta publicacion es puramente de infraestructura: Basalt es un motor de inferencia local disenado para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic, y el autor reporta aceleraciones de entre 1,9x y 3,8x frente a llama.cpp sobre una RTX 5090 ejecutando la misma cuantizacion NVFP4. El modelo no funciona con llama.cpp ni con otros motores, por lo que su utilidad queda restringida a usuarios con hardware Blackwell.

Conviene subrayar que la model card no aporta datos de calidad ni de evaluacion: solo describe verificacion de integridad de pesos. El propio autor advierte de que el finetune esta abliterado (acepta peticiones que el modelo original rechaza) y puede producir contenido danino o inexacto, por lo que se destina a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (segun model card; detalles internos no disponibles) |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Texto en NVFP4; vision en MXFP8, NVFP4 y BF16; drafter DFlash 2 en NVFP4 y BF16; KV cache INT8 (opcion de ejecucion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, sujeto ademas a la Muse Glimmer 1.5 Usage Policy |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, 19.307.681.219 bytes / 17,98 GiB) |

Datos adicionales del fichero: SHA-256 `d63b3c253296f5ee441ab06d5269a31c27419f54b6882c90b1491d43839fdf39`. El modelo base es `Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF`, finetune de Meta Muse Glimmer 1.5 30B, a su vez publicado en NVFP4 como `meta-models/Muse-Glimmer-1.5-30B-NVFP4`.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 30B parametros y 52 capas, segun declara la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el proceso de alineamiento original de Meta. El finetune CHiPS Abliterated V2 procede de Kujirachan y aplica tecnicas de abliteracion cuyo detalle no se documenta en la informacion disponible; el autor indica unicamente que el resultado acepta peticiones que el modelo original rechaza.

La contribucion tecnica de esta publicacion es la reconversion de pesos, no el entrenamiento. Los pesos NVFP4 del GGUF del finetune se copian exactamente a la disposicion de memoria de Basalt, se reordenan las filas de ciertos pesos de atencion (que GGUF almacena en orden distinto al original) y se rellenan con piezas del checkpoint NVFP4 de Meta: token embedding, vision y el drafter DFlash 2. Este ultimo es un modelo de decodificacion especulativa cuyo drafter aprovecha una ventaja de velocidad, aunque el autor advierte de que fue creado para el modelo base de Meta y puede acertar menos con el finetune (lo que solo afecta a la velocidad, ya que cada token propuesto se verifica). Las normas se convierten de F32 a BF16 de forma exacta. El autor verifica todos los pesos copiados contra su fuente, pero no aporta ninguna medicion de calidad.

## Capacidades

- Generacion de texto, razonamiento con control de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`) y redaccion de prosa.
- Generacion y comprension de codigo.
- Vision: procesamiento de imagenes en formato dinamico (`--vision dynamic`).
- Procesamiento de video, con dependencia de las librerias FFmpeg.
- Soporte de herramientas (tool calling) y de llamadas a funciones (function calling).
- Decodificacion especulativa integrada con el drafter DFlash 2, habilitada por defecto y desactivable con `--spec 0`.
- Ventana de contexto de hasta 1.048.576 tokens con KV cache en INT8.
- Servidor local con API compatible con OpenAI y Anthropic en `http://127.0.0.1:8080/v1`.
- El modelo esta abliterado: reduce los rechazos de seguridad del modelo original.

## Casos de uso

- Atencion al cliente con documentos extensos: la ventana de 1.048.576 tokens permite cargar manuales, contratos o historiales completos sin fragmentacion, y la aceleracion medida de lectura de prompts (14.950 tok/s en un prompt de 8.500 tokens) reduce la latencia de primera respuesta a 0,57 s en una RTX 5090.
- Analisis de codigo asistido en entorno local: el motor expone una API OpenAI-compatible, lo que permite sustituir un endpoint remoto en herramientas como extensiones de IDE o agentes de programacion, con un rendimiento de 624 tok/s salida medido en tareas de codigo.
- Revisión de capturas e interfaces: el modelo acepta imagen y texto, por lo que sirve para describir pantallas, extraer texto de capturas o auditar cambios visuales en flujos de QA, siempre que se incluya `--vision dynamic`.
- Analisis de video tecnico: con FFmpeg instalado, el modelo puede resumir o describir grabaciones de operaciones, delineando eventos sobre frames muestreados, con el matiz de que la card no documenta la calidad de los resultados de vision tras el finetune.
- Generacion de contenido de investigacion sin filtros: al estar abliterado, encaja en estudios sobre comportamiento de modelos, jailbreaks y seguridad, donde interesa observar respuestas que el modelo base rechaza; no debe desplegarse tal cual en productos de cara al usuario.
- Evaluacion comparativa de motores de inferencia: esta publicacion se enmarca en la comparacion Basalt frente a llama.cpp, y proporciona estadisticas concretas de tokens por segundo y latencia para artículos o pruebas internas sobre eficiencia en Blackwell.
- Pipelines de agentes en entorno local con datos sensibles: al ejecutarse completamente en una GPU local y exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes y herramientas internas sin enviar informacion a terceros; el autorico recuerda que las restricciones legales y de licencia siguen aplicando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card unicamente aporta pruebas informales de velocidad ejecutadas en una misma maquina con RTX 5090, un request a la vez, temperatura 0 y hasta 1.000 tokens por respuesta, comparandoBasalt 0.12.0 con el NVFP4 GGUF en llama.cpp, ambos con el drafter DFlash 2:

| Prueba | llama.cpp | Basalt | Aceleracion |
|---|---:|---:|---:|
| Conversacion | 131 tok/s | 253 tok/s | 1,9x |
| Codigo | 292 tok/s | 624 tok/s | 2,1x |
| Prosa | 114 tok/s | 231 tok/s | 2,0x |
| Lectura de prompt de 8.500 tokens | 3.921 tok/s | 14.950 tok/s | 3,8x |
| Tiempo hasta primer token (mismo prompt) | 2,17 s | 0,57 s | 3,8x |

El autor califica la prueba de informal y senala que los resultados varian segun hardware, configuracion y prompts.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria: el motor Basalt solo soporta esta arquitectura y el fichero no funciona en llama.cpp ni en otros motores.
- El unico hardware validado en la informacion disponible es una RTX 5090. No se documentan pruebas con B200, RTX PRO Blackwell ni configuraciones multi-GPU.
- El fichero pesa 17,98 GiB; a eso hay que sumar el drafter DFlash 2 (NVFP4 y BF16), la cache KV (INT8 por opcion) y las activaciones. No se indica un minimo de VRAM oficial.
- No cabe en GPU de consumo de generaciones anteriores (Ampere, Ada) porque el motor no las soporta, con independencia de la capacidad de memoria.
- Despliegue: exclusivamente mediante Basalt, con el comando `basalt serve Muse-Glimmer-1.5-30B-CHiPS-V2-NVFP4.basalt --gpu 0 --kv int8 --max-context 1048576 --vision dynamic`. Opciones relevantes: `--port` para puerto, `--spec 0` para desactivar el drafter, `--vision dynamic` para imagen y video (video requiere FFmpeg).
- Latencia y throughput estimados (RTX 5090, un request secuencial): 253 tok/s en conversacion, 624 tok/s en codigo, 231 tok/s en prosa y 0,57 s de tiempo hasta primer token con un prompt de 8.500 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Motor | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Este modelo (Basalt) | 30B denso | 1.048.576 | NVFP4 | Basalt (Blackwell) | Apache-2.0 | Solo velocidad de inferencia |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | 30B denso | no disponible en esta informacion | GGUF NVFP4 | llama.cpp y compatibles | Apache-2.0 | 131 tok/s en conversacion (medido en la comparacion del autor) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | no disponible en esta informacion | NVFP4 | no disponible | Apache-2.0 | no disponible |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible en esta informacion | GGUF | llama.cpp y compatibles | Apache-2.0 | no disponible |

La principal diferencia frente a las alternativas es el motor: el mismo finetune en GGUF funciona en un ecosistema mucho mas amplio, mientras que esta version solo corre en Basalt y a cambio ofrece mayor velocidad en Blackwell.

## Limitaciones y advertencias

- **Calidad no evaluada:** la model card afirma expresamente que no se han realizado benchmarks; las comprobaciones solo validan la copia de pesos, no la calidad de las respuestas del finetune.
- **Riesgo de contenido danino:** el modelo esta abliterado y produce respuestas que el original rechaza; puede generar contenido danino, ofensivo o inexacto. El autor lo restringe a investigacion y exige anadir salvaguardas antes de cualquier despliegue con usuarios.
- **Alucinacion:** no hay datos de tasa de alucinacion; con 1M de contexto es previsible que la precision decaiga en usos de contexto muy largo, aunque no se aporta evidencia en la información disponible.
- **Idiomas no documentados:** el listado de idiomas soportados no esta disponible, por lo que no se puede asegurar cobertura multilingue del castellano.
- **Drafter suboptimo:** el DFlash 2 procede del modelo base de Meta y podria predecir peor sobre el finetune; afecta solo a la velocidad, no a la exactitud, porque cada token se verifica.
- **Dependencia de hardware y motor:** requiere GPU Blackwell y Basalt; no funciona con llama.cpp, vLLM ni Ollama. La API es compatible con OpenAI y Anthropic, pero el modelo no es portable.
- **Licencia y uso:** Apache-2.0, mas la Muse Glimmer 1.5 Usage Policy (`USAGE_POLICY.md` en el checkpoint de Meta). Es una conversion no oficial, no respaldada por Meta, Basalt ni Kujirachan.
- **Fichero monolitico de 17,98 GiB:** descarga pesada y sin variantes mas pequenas.

## Enlaces

- Hugging Face: https://huggingface.co/blinkdotwav/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-Basalt
- Modelo base finetuneado: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio de Unsloth (drafter): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
