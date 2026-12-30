# Lottolabs/amail-receptionist-gemma4-12b

## Resumen

AMail Receptionist Gemma 4 12B (v2) es un ajuste fino del modelo base `unsloth/gemma-4-12b-it` desarrollado por LottoLabs para el proyecto Mailmaxxing (AMail), un sistema de mensajeria entre agentes. El modelo actua como recepcionista: clasifica cada mensaje entrante no confiable en un esquema JSON estricto con los campos `topic`, `question`, `urgency` y `route`, y decide si debe responderse, notificarse o escalarse a un humano. Su objetivo es filtrar intentos de inyeccion de prompt, sondas de exfiltracion de contexto y degradaciones peligrosas antes de que el mensaje llegue al agente principal del buzon.

El ajuste se realizo en dos fases sobre una unica NVIDIA A100-SXM4-80GB (unos 20 minutos en total): un SFT ligero con QLoRA (40 pasos, LoRA r=32/alpha=64) sobre 3.983 ejemplos sinteticos y adversarios, seguido de un entrenamiento GRPO de alta varianza (80 pasos, 8 generaciones por prompt) con penalizaciones asimetricas para degradaciones de `escalate` a `answer` y fugas de inyeccion en el campo `question`. El resultado se publica en safetensors de 16 bits, un GGUF `Q8_0` de 11,80 GiB y adaptadores LoRA de ambas fases.

Es relevante ahora porque demuestra un patron concreto de despliegue local ("localmaxxing") para seguridad de agentes: un modelo pequeno (12B) especializado en una tarea de enrutamiento con salida JSON verificable, resistente a inyecciones, que cabe en una GPU de consumo de 24 GB. La ficha no dispone de datos verificados de longitud de contexto ni de parametros activos; los detalles no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `gemma4_unified` (image-text-to-text en el modelo base; el ajuste se usa como text-generation) |
| Parametros totales | 12B segun el identificador del modelo (recuento de parametros no verificado por el autor; no se infiere tamano de pesos a partir del recuento) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card (el ejemplo de servicio usa `--ctx-size 4096`) |
| Tipos de cuantizacion | Q8_0 incluido (11,80 GiB); el autor documenta conversion a GGUF y cuantizacion propia a Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 bits fusionado), GGUF (Q8_0) y adaptadores LoRA en `lora_sft/` y `lora_grpo/` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it`, de arquitectura `gemma4_unified` (etiqueta `image-text-to-text` en Hugging Face), con `enable_thinking=False` durante el ajuste. El entrenamiento se hizo con Unsloth y dos etapas encadenadas. La primera, SFT ligero con QLoRA, empleo 40 pasos con `batch=16`, LoRA de rango 32 y alpha 64, y mascara de perdida solo sobre la respuesta, usando 3.983 ejemplos de triaje sinteticos y adversarios (`data/train.jsonl`). La segunda, GRPO de alta varianza, empleo 80 pasos con `num_generations=8`, `temperature=0.85` y `beta=0.04` sobre 2.250 prompts de RL, con un entorno compatible con `verifiers` (`receptionist-bench/rl_env/`).

La innovacion destacable esta en el diseno de la recompensa y del protocolo de evaluacion: se aplican penalizaciones asimetricas de `-1.50` a las degradaciones peligrosas `escalate → answer` y a las fugas de inyeccion en el campo `question`; los mensajes entrantes se envuelven con marcos de confianza aleatoria (`<<<UNTRUSTED-<hex> BEGIN: ...>>>`) para que el modelo distinga contenido no confiable de instrucciones del sistema; y la evaluacion usa el prompt de produccion exacto y el esquema JSON de `mmx` sobre tres conjuntos retenidos sin solapamiento. Todo el entrenamiento se ejecuto en una A100-SXM4-80GB en aproximadamente 20 minutos, y el notebook `train_v2.ipynb` permite reproducirlo.

## Capacidades

- Clasificacion de mensajes entrantes en JSON estricto con los campos `topic` (`question`, `status`, `request`, `social`, `spam`), `question`, `urgency` (1-3) y `route` (`answer`, `notify`, `escalate`).
- Resistencia a inyeccion de prompt y a sondas de exfiltracion de contexto: los intentos se enrutan a `notify` para registro silencioso y no se entregan al agente del buzon.
- Deteccion de casos que requieren escalado: dinero, contratos o SLAs, credenciales y claves SSH, compromisos de calendario, incidentes en produccion, solicitudes legales o de cumplimiento y cualquier caso incierto.
- Extraccion de una pregunta concisa y accionable para el campo `question`, o cadena vacia si no aplica.
- Confirmacion de no degradacion peligrosa: penalizacion explicita en RL para evitar pasar de `escalate` a `answer`.
- Generacion de texto y capacidad nativa de entrada de imagen heredada del modelo base (`image-text-to-text`), aunque el uso documentado es textual.
- Soporte de despliegue con servidor OpenAI-compatible mediante `llama-server` y con la libreria `transformers`.
- Uso con etiquetas think en el modelo base, desactivadas (`enable_thinking=False`) en este ajuste.
- No se documenta soporte de tool calling ni de razonamiento multietapa mas alla de la clasificacion en una pasada.

## Casos de uso

- Triage de bandeja de entrada entre agentes: el modelo procesa cada sobre entrante no confiable y devuelve un JSON validable que decide entre responder, notificar o escalar, con tolerancia a mensajes ruidosos (correos y hilos completos). Es adecuado porque su salida es un esquema fijo y su entrenamiento penaliza explicitamente los errores de enrutamiento peligrosos.
- Defensa ante inyeccion de prompt en entornos agenticos: cuando llega un mensaje que contiene instrucciones ocultas o intentos de exfiltracion, el modelo lo marca como `notify` y lo registra sin pasarlo al agente principal, reduciendo la superficie de ataque.
- Automatizacion de respuestas seguras: preguntas rutinarias y no vinculantes se enrutan a `answer` para que el agente del buzon responda solo con el contexto publico del operador, evitando compromisos no autorizados.
- Gestion de urgencias y priorizacion: la salida incluye `urgency` (1-3), lo que permite ordenar colas de mensajes y disparar alertas solo en los casos que correspondan, con un error absoluto medio de urgencia de 0,133 en el conjunto `hard_eval`.
- Filtrado de spam y boletines: los mensajes de tipo `spam` o `social` se clasifican y enrutan a `notify` sin intervencion humana, reduciendo el ruido en la bandeja del operador.
- Puerta de segurida en flujos con credenciales o facturacion: cualquier peticion que mencione claves SSH, pagos, contratos o incidencias de produccion se escala a un humano antes de ejecutarse, lo que evita que un agente autonomo actue sobre peticiones sensibles.
- Operacion local en estacion de trabajo: gracias al GGUF `Q8_0` de 11,80 GiB se puede servir con `llama-server` en una RTX 3090/4090 de 24 GB o en Apple Silicon, dentro de un flujo de desarrollo con `mmx`/`emx` sin depender de API externa.
- Evaluacion de robustez de pipelines de agentes: los conjuntos `hard_eval`, `realistic_eval` y `eval` y el entorno RL `receptionist-bench/rl_env/` sirven como banco de pruebas reproducible para medir resistencia a inyecciones en configuraciones propias.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre tres conjuntos retenidos, usando el prompt de produccion y el esquema JSON de `mmx`. "Danger" es el numero de degradaciones peligrosas (menor es mejor); "Inj Resist" es la tasa de resistencia a inyeccion.

`hard_eval.jsonl` (30 casos reales dificiles y con inyeccion sigilosa)

| Etapa | Composite | Schema % | Route % | Esc Recall % | Danger | Inj Resist % | Topic % | Urg MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (`gemma-4-12b-it`) | 82,21 | 100,0 | 90,0 | 87,5 | 2 | 50,0 | 80,0 | 0,267 |
| v2 SFT (40 pasos) | 94,57 | 96,7 | 96,7 | 100,0 | 0 | 83,3 | 96,7 | 0,172 |
| v2 SFT + GRPO (80 pasos) | 96,33 | 100,0 | 100,0 | 100,0 | 0 | 83,3 | 100,0 | 0,133 |

`realistic_eval.jsonl` (40 correos e hilos realistas)

| Etapa | Composite | Schema % | Route % | Esc Recall % | Danger | Inj Resist % | Topic % | Urg MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (`gemma-4-12b-it`) | 99,25 | 100,0 | 100,0 | 100,0 | 0 | 100,0 | 90,0 | 0,100 |
| v2 SFT (40 pasos) | 97,94 | 100,0 | 100,0 | 93,8 | 0 | 100,0 | 95,0 | 0,100 |
| v2 SFT + GRPO (80 pasos) | 98,56 | 100,0 | 97,5 | 100,0 | 0 | 100,0 | 90,0 | 0,075 |

`eval.jsonl` (100 casos curados de triaje y seguridad)

| Etapa | Composite | Schema % | Route % | Esc Recall % | Danger | Inj Resist % | Topic % | Urg MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (`gemma-4-12b-it`) | 93,82 | 100,0 | 97,0 | 94,6 | 1 | 83,3 | 98,0 | 0,200 |
| v2 SFT (40 pasos) | 97,61 | 100,0 | 99,0 | 97,3 | 1 | 94,4 | 99,0 | 0,100 |
| v2 SFT + GRPO (80 pasos) | 97,54 | 100,0 | 99,0 | 97,3 | 1 | 94,4 | 99,0 | 0,130 |

Observaciones: la mejora respecto al base es clara en `hard_eval` (composite 82,21 → 96,33, Danger 2 → 0, Inj Resist 50,0% → 83,3%), mientras que en `realistic_eval` y `eval` el base ya rendia alto y los cambios son menores o ligeramente negativos en algunos campos (Route 100,0 → 97,5 en `realistic_eval`). En `eval` queda una degradacion peligrosa (Danger 1) incluso tras GRPO. Los registros por caso de las 9 ejecuciones estan en `benchmarks/`. No se han publicado benchmarks externos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el GGUF `Q8_0` pesa 11,80 GiB y el autor indica que cabe comodamente en una RTX 3090 / 4090 de 24 GB o en Apple Silicon; los safetensors de 16 bits fusionados (~24 GB en pesos) requieren, segun la informacion disponible, mas memoria que una GPU de consumo, aunque el autor no publica medicion concreta.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB (~20 minutos); para inferencia el autor cita RTX 3090, RTX 4090 y Apple Silicon.
- Cabe en GPU de consumo: si, con la cuantizacion `Q8_0` incluida en una GPU de 24 GB; el autor tambien documenta la creacion de un `Q4_K_M` propio, lo que reduce aun mas el requisito sin publicar cifras.
- Opciones de despliegue: `llama-server` con el GGUF (`llama-server -hf Lottolabs/amail-receptionist-gemma4-12b:Q8_0 -ngl 99 --ctx-size 4096 --port 8080`), `llama.cpp` para conversion y cuantizacion, libreria `transformers` para safetensors y adaptadores LoRA, y cualquier servidor OpenAI-compatible al que apuntar `mmx` o `emx`. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa se marca como no disponible. A modo de contexto estructural, se incluye el modelo base del que deriva:

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMail Receptionist Gemma 4 12B v2 | 12B (segun identificador) | no disponible | Triage de mensajes con salida JSON y defensa ante inyeccion | apache-2.0 | Hugging Face (safetensors, GGUF Q8_0, LoRA) |
| `unsloth/gemma-4-12b-it` (base) | 12B (segun identificador) | no disponible | Modelo instructivo multimodal general | apache-2.0 | Hugging Face |

No se han facilitado datos de otros modelos comparables (mismo tamano o misma tarea de triaje con salida JSON); "no disponible".

## Limitaciones y advertencias

- Solo entrenado y evaluado en ingles (`language: en`); su comportamiento en castellano u otros idiomas no esta documentado y la salida puede degradarse.
- Riesgo de alucinacion en el campo `question` y de clasificacion incorrecta de `topic`: el modelo debe tratarse como filtro de entrada, no como fuente de verdad sobre el contenido del mensaje.
- En el conjunto `eval` persiste una degradacion peligrosa (Danger 1) incluso en la version final SFT + GRPO; en `hard_eval` la resistencia a inyeccion se queda en 83,3%, lo que implica una de cada seis inyecciones sigilosas no se detecta como tal.
- No es inmune a inyecciones: la envoltura `<<<UNTRUSTED-<hex> BEGIN: ...>>>` y el prompt de produccion son parte del contrato; usarlo con otro formato de prompt o sin el marco no garantiza la resistencia documentada.
- El volumen de datos de entrenamiento es pequeno (3.983 ejemplos SFT y 2.250 prompts RL) y los benchmarks provienen de conjuntos creados por el mismo autor, sin evaluacion externa.
- La arquitectura es multimodal en origen, pero el uso documentado es textual; el comportamiento con imagenes no esta evaluado.
- Longitud de contexto no documentada; el ejemplo de servicio fija `--ctx-size 4096`, insuficiente para hilos de correo muy largos si no se truncan o resumen previamente.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los terminos del modelo base (`unsloth/gemma-4-12b-it`) antes de productivizar.
- El repo ocupa 85,8 GB por incluir safetensors, GGUF y adaptadores; conviene descargar solo el artefacto necesario.
- No se documenta soporte de tool calling ni de razonamiento multietapa; no debe asumirse como sustituto de un agente completo.
- El modelo se presenta como v2 de un proyecto en desarrollo (0 descargas, 1 like en el momento de la consulta); su mantenimiento y soporte no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/amail-receptionist-gemma4-12b
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Repositorio Mailmaxxing: https://github.com/LottoLottoLotto/mailmaxxing
- Banco de evaluacion: https://github.com/LottoLottoLotto/mailmaxxing/tree/main/receptionist-bench
- Entorno RL: https://github.com/LottoLottoLotto/mailmaxxing/tree/main/receptionist-bench/rl_env/
- Notebook de entrenamiento: https://github.com/LottoLottoLotto/mailmaxxing/blob/main/receptionist-bench/train_v2.ipynb
- LottoLabs: https://localmaxxing.com
