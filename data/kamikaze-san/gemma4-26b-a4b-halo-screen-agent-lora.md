# kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora

## Resumen

El modelo `gemma4-26b-a4b-halo-screen-agent-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario kamikaze-san sobre el modelo base `google/gemma-4-26B-A4B-it` de Google. Se trata de un ajuste fino orientado a una tarea muy concreta: actuar como agente de navegador que opera exclusivamente a partir de capturas de pantalla, sin acceso al DOM de la pagina. El adaptador fue entrenado con GRPO (Group Relative Policy Optimization) en linea dentro de la plataforma Halo (White Circle), en la categoria ft-gemma de la competicion de post-entrenamiento Halo.

El modelo recibe en cada turno una captura de pantalla, la descripcion de la tarea y el historial de sus propias acciones previas, y responde con una unica accion de navegador en formato JSON, eligiendo entre `click`, `scroll`, `keyboard_type`, `keyboard_press`, `goto` y `send_msg_to_user`. El modo de razonamiento (thinking) esta desactivado, lo que reduce la latencia por turno a costa de eliminar la deliberacion explicita.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de ajuste por refuerzo sobre un modelo multimodal de gran tamano para tareas de computer-use; por otro, expone con honestidad metodologica que las mejoras medidas no alcanzan significacion estadistica, aunque si se observa una reduccion clara de acciones invalidas. El checkpoint publicado corresponde al paso 50 (`wzmix7`), ultimo guardado antes de que el entrenamiento se detuviera por una caida del servidor en el paso 58.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma 4, mezcla de expertos segun el identificador A4B del modelo base) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16; el modelo base es `google/gemma-4-26B-A4B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el procesador multimodal se configura con `max_soft_tokens` de 1120) |
| Tipos de cuantizacion | no disponible para el adaptador; el autor recomienda servir en bf16 sin fusionar el delta LoRA |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4) |
| Licencia | gemma (licencia del modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de autoatencion del lenguaje y las proyecciones MLP del modelo base, con rango r=16 y alpha=32. La linea de entrenamiento es acumulativa: primero un LoRA GRPO solo de atencion durante 685 pasos ejecutado en Hugging Face Jobs, despues 52 pasos adicionales tambien solo de atencion, y finalmente esta ejecucion de 50 pasos que amplia el adaptador a las proyecciones MLP. El objetivo GRPO es on-policy, es decir, las trayectorias se generan con la politica actual durante el entrenamiento.

Los datos de entrenamiento combinan estados de pagina grabados y reproducidos (acciones humanas mas recompensas de progreso del grafo de paginas capturadas con Firecrawl) con sitios de sandbox en vivo. El conjunto de datos y el codigo estan publicados en el repositorio `kamikaze-san/halo-screen-steps-v8`. El autor advierte que el entrenamiento se interrumpio por un fallo del servidor en el paso 58, por lo que el paso 50 es el ultimo checkpoint guardado y no necesariamente el optimo. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento ni sobre la composicion exacta del dataset mas alla de la mezcla descrita.

## Capacidades

- Percepcion visual de capturas de pantalla: interpreta la interfaz renderizada de una pagina web sin acceso al DOM.
- Generacion de acciones de navegador estructuradas en JSON: `click`, `scroll`, `keyboard_type`, `keyboard_press`, `goto` y `send_msg_to_user`.
- Razonamiento multi-turno: mantiene el contexto de la tarea y de sus propias acciones anteriores a lo largo de episodios de hasta 30 turnos.
- Reduccion de acciones invalidas: el autor reporta una bajada de 2,9 a 0 acciones invalidas por episodio tras el ajuste.
- Finalizacion anticipada: el modelo puede emitir `send_msg_to_user` para cerrar la tarea antes de agotar el limite de turnos.
- Modo thinking desactivado: no genera cadenas de razonamiento explicitas, lo que agiliza la respuesta por turno.
- Capacidades del modelo base (lenguaje, vision, posible tool calling) no estan documentadas de forma especifica en la informacion disponible para este adaptador.

## Casos de uso

- Automatizacion de tareas web repetitivas: el agente recibe una captura de la pagina y ejecuta clics, escritura y navegacion para completar formularios o flujos de compra, sin necesidad de integrarse con el DOM ni con APIs internas del sitio.
- Testing de interfaces web: se puede usar como cliente automatico que recorre flujos de usuario sobre entornos de staging, aprovechando que opera solo con pixeles y por tanto es agnostico al framework frontend.
- Extraccion de informacion de portales legacy: en sitios sin API, el agente navega con `goto` y `click` y reporta resultados mediante `send_msg_to_user`, util para scraping asistido donde los selectores CSS son fragiles.
- Agentes de atencion al usuario en entornos controlados: el modelo puede guiar a un usuario por un portal emitiendo mensajes y acciones, aunque su uso en produccion requeriria validacion adicional por las limitaciones estadisticas reportadas.
- Investigacion en computer-use y RL: sirve como referencia reproducible de un pipeline GRPO con recompensas de progreso de grafo de paginas, util para equipos que quieran replicar el metodo con otros modelos base.
- Benchmarking de agentes de navegador: el adaptador puede emplearse como brazo comparativo en evaluaciones tipo WebVoyager u Online-Mind2Web, dado que el autor publica la metodologia y los resultados.
- Automatizacion de tareas de back-office sobre pantallas: entornos de escritorio remoto o aplicaciones web internas donde no hay integracion disponible y la unica via es la vision por captura.

## Benchmarks y rendimiento

Evaluacion en navegador en vivo, 30 turnos, con busqueda Tavily, sobre 174 tareas de WebGym test, WebVoyager y Online-Mind2Web. Solo se consideran tareas donde ningun brazo quedo bloqueado. El juez principal es Muse Ember con 3 votos; el segundo juez es GLM Flash.

| Metrica | Modelo base | Adaptador | Muestra | Significacion |
|---|---|---|---|---|
| Tasa de exito (juez Muse Ember) | 46,4% | 50,4% | n=125 (emparejado +19/-14) | p=0,49 |
| Tasa de exito (juez GLM Flash) | 47,1% | 54,9% | n=102 | p=0,12 |
| Acciones invalidas por episodio | 2,9 | 0 | no disponible | no disponible |
| Episodios que agotan el limite de 30 turnos | 56 de 180 | 23 de 180 | 180 | no disponible |

El autor senala explicitamente que las ganancias de exito no son estadisticamente significativas y que el efecto mas claro es conductual: eliminacion de acciones invalidas y reduccion de episodios que agotan el limite de turnos, a costa de un aumento de respuestas prematuras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base es de 26B parametros con expertos activos de 4B, por lo que en bf16 requeriria del orden de 50-60 GB solo para pesos, mas el coste del procesador de vision.
- GPU recomendadas: A100 80 GB o H100 para servir el modelo base completo en bf16 con vLLM; multiples GPU para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: no de forma directa en bf16; requeriria cuantizacion del modelo base, no documentada para este adaptador.
- Opciones de despliegue: vLLM 0.32.0 con la variable `VLLM_USE_V2_MODEL_RUNNER=0` (el runner V2 gestiona mal la atencion de imagen de Gemma 4 por encima de 1024 tokens de imagen) y carga del adaptador como modulo LoRA con `--enable-lora --max-lora-rank 16`. El autor recomienda no fusionar el delta LoRA en pesos bf16 porque el redondeo pierde parte del ajuste.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara internamente contra su propio modelo base `google/gemma-4-26B-A4B-it` (ver seccion de benchmarks), pero no hay comparaciones publicadas con otros adaptadores de agentes de navegador ni con modelos de computer-use alternativos.

| Modelo | Parametros | Contexto | Tasa de exito (Muse Ember) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma4-26b-a4b-halo-screen-agent-lora | LoRA r=16 sobre 26B-A4B | no disponible | 50,4% (n=125) | gemma | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | 46,4% (n=125) | gemma | Hugging Face |
| Otros adaptadores de agente de navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las mejoras de tasa de exito no son estadisticamente significativas (p=0,49 y p=0,12 segun el juez), por lo que no debe asumirse una superioridad robusta frente al modelo base en produccion.
- Las muestras de evaluacion son pequenas (n=125 y n=102) y los jueces LLM pueden equivocarse en respuestas casi correctas.
- El modelo produce respuestas prematuras con mayor frecuencia tras el ajuste, cerrando tareas antes de completarlas correctamente.
- Entrenado y evaluado exclusivamente con capturas de pantalla, sin DOM; su comportamiento en entornos con interfaces muy distintas a las del entrenamiento no esta caracterizado.
- El checkpoint publicado es el paso 50 de un entrenamiento interrumpido por una caida del servidor en el paso 58; puede no ser el optimo de la ejecucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas en la informacion disponible.
- Riesgo de alucinacion en la interpretacion de capturas ambiguas o de baja resolucion, no cuantificado.
- La licencia es la Gemma del modelo base; deben revisarse sus terminos para uso comercial y redistribucion.
- El despliegue requiere la version concreta de vLLM y la variable de entorno indicada; otras configuraciones pueden degradar la atencion de imagen.
- No fusionar el adaptador en bf16: el autor advierte perdida de parte del delta por redondeo.
- Construido para la competicion WhiteCircle Halo; su mantenimiento y soporte fuera de ese contexto no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamikaze-san/gemma4-26b-a4b-halo-screen-agent-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup del autor: https://huggingface.co/spaces/kamikaze-san/halo-screen-agent-writeup
- Datos y codigo de entrenamiento: https://huggingface.co/datasets/kamikaze-san/halo-screen-steps-v8
