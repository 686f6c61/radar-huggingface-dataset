# erskine/RadioThink

## Resumen

RadioThink es un modelo multimodal de lenguaje de gran tamano especializado en percepcion y recuperacion de senales de radiofrecuencia (RF) en escenarios ciegos, es decir, sin conocimiento previo de los parametros de la senal. Lo desarrollan Xingzong Zhang, Di Lu, Qin Zeng, Yaqi Chen, Hao Zhang, Tong Niu y Dan Qu, y se distribuye bajo licencia Apache 2.0 en el repositorio `erskine/RadioThink` de Hugging Face.

El modelo combina un backbone Qwen3-4B-Instruct-2507 con vocabulario extendido (`eye1patch/merlin`) con un codificador especifico de senales I/Q denominado RadioMind Encoder, un modulo de alineacion cruzada multimodal llamado RadioBridge y cabezales LoRA entrenados mediante SFT seguido de GRPO. El objetivo es que el modelo estime parametros fisicos de senales RF y recupere subbandas coherentes a partir de ventanas I/Q capturadas con radios definidas por software como el USRP B210.

Su relevancia radica en que aborda una tarea tradicionalmente resuelta con procesamiento digital de senales clasico mediante un enfoque de observacion activa con conciencia de coste, integrando razonamiento en lenguaje natural con anclajes de factibilidad fisica. El repositorio ocupa aproximadamente 1,9 GB e incluye checkpoints para dos tareas (T3 y T4), estimadores de factibilidad fisica y modelos de control sellados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM multimodal (Qwen3-4B con vocabulario extendido) + codificador RF RadioMind + proyector RadioBridge |
| Parametros totales | No disponible (backbone base Qwen3-4B; encoder RF de 32,5M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), mas `pytorch_model.bin` del backbone base |

## Arquitectura y entrenamiento

RadioThink se construye sobre el backbone Qwen3-4B-Instruct-2507 con vocabulario extendido (`eye1patch/merlin`, revision `6e4e02bef1793bef80705e1bd25bcb27a2594de5`). Sobre el se anaden tres componentes principales: el RadioMind Encoder, un codificador de senales I/Q con estandarizacion RMS ciega y destilacion de latentes enmascarados entrenado con 32,5 millones de ventanas I/Q sin etiquetar (145,9 MB); el RadioBridge, un proyector multimodal compartido y checkpoint de alineacion LoRA (447,9 MB); y cabezales LoRA especificos para cada tarea.

El entrenamiento sigue un esquema en dos fases: SFT y posteriormente GRPO (Group Relative Policy Optimization), con checkpoints primarios y replicas emparejadas para dos tareas. La tarea T3 realiza estimacion ciega de parametros finos (checkpoints `t3_lora4103` y `t3_lora4407`, 264,7 MB cada uno, con politicas 5203 y 5507). La tarea T4 realiza localizacion ciega de subbandas y recuperacion coherente de forma de onda (checkpoints `t4_lora4231` y `t4_lora4537`, 268,6 MB cada uno, con politicas 5331 y 5637). Ademas, el modelo incorpora estimadores de factibilidad fisica (redes de anclaje fisico gruesas y refinadas, 17,5 MB) y controles sellados con estadisticas de calibracion (`stats3.npz`, `stats4.npz`).

La innovacion tecnica destacable es el mecanismo de observacion activa con conciencia de coste, que permite al modelo decidir que observaciones adicionales realizar sobre la senal RF, junto con los anclajes de factibilidad fisica que restringen las salidas a regiones fisicamente plausibles.

## Capacidades

- Percepcion ciega de senales RF a partir de ventanas I/Q capturadas con radios definidas por software (USRP B210).
- Estimacion de parametros finos de senal (tarea T3) sin conocimiento previo de los mismos.
- Localizacion de subbandas y recuperacion coherente de forma de onda (tarea T4).
- Procesamiento por streaming de multiples ventanas I/Q consecutivas (`run.py stream`).
- Razonamiento multimodal que combina representaciones de senal con lenguaje natural.
- Observacion activa con conciencia de coste para decidir que medidas adicionales tomar.
- Integracion con anclajes de factibilidad fisica para filtrar estimaciones no plausibles.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Monitorizacion de espectro en entornos no cooperativos: el modelo puede estimar parametros de senales desconocidas a partir de capturas I/Q de un USRP B210, util en escenarios de vigilancia espectral donde no se dispone de informacion previa de la emisora.
- Recuperacion de senales interferidas: la tarea T4 permite localizar subbandas ocupadas y recuperar formas de onda coherentes, aplicable en sistemas de comunicacion con interferencia co-canal.
- Procesamiento en streaming de capturas OTA: el comando `run.py stream` procesa flujos de multiples ventanas I/Q, adecuado para aplicaciones de monitorizacion continua en tiempo casi real.
- Investigacion en procesamiento de senales asistido por LLM: sirve como banco de pruebas para estudiar como los modelos multimodales pueden combinar razonamiento simbolico con procesamiento digital de senales clasico.
- Validacion de pipelines SDR: los checkpoints y estadisticas de calibracion permiten reproducir experimentos sobre el mini-dataset de validacion con ventanas I/Q reales del USRP B210.
- Deteccion de anomalias fisicas: los estimadores de factibilidad fisica pueden emplearse como filtro para descartar estimaciones incompatibles con restricciones fisicas conocidas del canal.
- Formacion e investigacion academica: el codigo, los checkpoints replicados y los controles sellados facilitan la reproduccion de resultados en un contexto de publicacion cientifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,9 GB y el backbone base es Qwen3-4B, por lo que en precision completa se situaria en torno a 8-10 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del backbone (4B) es plausible en GPUs de consumo con 16 GB o mas, pero no se especifica.
- Opciones de despliegue: el flujo oficial es el repositorio de GitHub `MetrixJaxon/RadioThink` con `download_weights.py`, `requirements.txt` y los comandos `run.py estimate`, `run.py recover` y `run.py stream`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LLM multimodal especializado en senales RF).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta explicitamente, aunque el modelo incorpora estimadores de factibilidad fisica y controles sellados disenados precisamente para mitigar salidas fisicamente invalidas.
- Limitaciones de contexto o idioma: no disponibles; el modelo esta orientado a tareas de RF y no se documenta su comportamiento en otros dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone base (`eye1patch/merlin`) tiene su propia licencia derivada de Qwen3-4B-Instruct-2507, que conviene revisar antes de un despliegue comercial.
- El repositorio incluye checkpoints con sellos SHA-256 que se verifican durante la descarga; saltarse esa verificacion puede provocar el uso de pesos corruptos o no oficiales.
- La documentacion advierte de que los pesos deben colocarse en el directorio `./model/` del repositorio de GitHub para funcionar correctamente.
- No hay informacion sobre cuantizacion, lo que limita las opciones de despliegue en entornos con recursos reducidos.
- El modelo esta disenado para senales capturadas con USRP B210; su generalizacion a otros SDR no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/erskine/RadioThink
- Repositorio de codigo: https://github.com/MetrixJaxon/RadioThink
- Mini-dataset de validacion: https://huggingface.co/datasets/erskine/RadioThink
- Backbone base: https://huggingface.co/eye1patch/merlin (revision `6e4e02bef1793bef80705e1bd25bcb27a2594de5`)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
