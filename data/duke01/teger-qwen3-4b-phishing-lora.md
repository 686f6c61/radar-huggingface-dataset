# duke01/teger-qwen3-4b-phishing-lora

## Resumen

Teger es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0) por el usuario duke01. Su funcion es clasificar un fragmento de texto —un mensaje, una URL, una salida de herramienta, una alerta de SOC, un registro de inventario o un log de uso— como phishing o ingenieria social frente a benigno, nombrando las tacticas empleadas segun una taxonomia fija y explicando la decision en un objeto JSON breve. En entradas de estilo SOC el adaptador emite ademas campos opcionales `task` y `triage`.

El adaptador se entrena con el framework Halo (`whitehalo==1.3.0`) en la pista ft-hf de la Halo Competition, siguiendo la receta oficial de LoRA para Qwen3-4B: rango r=64, alpha=128, packing y longitud maxima de 4096 tokens. Los pesos por defecto en la rama `main` corresponden a la ronda 6, checkpoint-80, inicializados por calentamiento desde el checkpoint-159 de la ronda 5, que a su vez parte del checkpoint-144 de la ronda 4 y del checkpoint-258 de la ronda 3. Las rondas anteriores se conservan como tags (`r5`, `r4`, `r3`).

El modelo resulta relevante porque combina un modelo base pequeno (4B parametros) con un adaptador especializado de bajo coste computacional para una tarea de seguridad concreta: la deteccion de phishing, ingenieria social e inyeccion de prompts contra agentes de IA. Su utilidad practica es servir como primera senal de triaje antes de la revision humana o del veredicto de una pasarela de correo, con un F1 de 0,9769 en el conjunto de test oficial y una tasa de falsos positivos sobre benignos del 1,08 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base); el adaptador LoRA anade pesos de bajo rango (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Principalmente ingles; el entrenamiento y los tests incluyen frances, espanol, portugues, arabe, suajili, igbo, yoruba, hausa y pidgin nigeriano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La capa LoRA utiliza rango r=64 y alpha=128 sobre el modelo base congelado, con packing de secuencias y longitud maxima de 4096 tokens. El entrenamiento se realizo con el framework Halo (`whitehalo==1.3.0`) en la pista ft-hf de la Halo Competition, en un proceso iterativo de seis rondas con calentamiento progresivo entre checkpoints: R3 (ckpt-258) → R4 (ckpt-144) → R5 (ckpt-159) → R6 (ckpt-80, pesos por defecto).

El dataset de entrenamiento es duke01/teger-phishing-r3, que incluye conjuntos de evaluacion exclusiva `ood_hard`, `soc_agentic` y `realworld_test`. La taxonomia de tacticas comprende 17 slugs originales (nucleo mas extensiones de intrusion de agentes de 2026) y cinco slugs SOC opcionales: `unsanctioned_remote_access`, `coverage_gap`, `unpatched_exposure`, `unmanaged_asset` y `unsanctioned_ai_usage`. El conjunto `ood_hard` emplea ademas `ssrf_metadata_probe`, `credential_harvest_recon` y `sybil_account_rotation`. La salida se estructura como un unico objeto JSON con los campos `label`, `tactics` y `explanation`; bajo el system prompt SOC se anaden `task` y un bloque `triage` con `verdict`, `severity`, `evidence`, `recommended_next_step`, `door` y `needs_human_approval`.

## Capacidades

- Clasificacion binaria de texto como phishing/social engineering (`phish`) o benigno (`benign`), con explicacion breve que cita la senal detectada.
- Etiquetado de tacticas segun una taxonomia fija de 17 slugs mas cinco slugs SOC opcionales; `none` para entradas benignas o sancionadas.
- Procesamiento de entradas multicanal: correo electronico, SMS, chat, web, URL, salida de herramienta, voz, log, alerta, inventario y registro de uso.
- Deteccion de inyeccion de prompts contra agentes de IA.
- Triaje SOC opcional bajo system prompt especifico: veredicto (`malicious`, `false_positive`, `insufficient_evidence`, `sanctioned`, `needs_review`), severidad, lista de evidencias, siguiente paso recomendado, tipo de comunicacion (`two_way` o `one_way`) y necesidad de aprobacion humana.
- Salida JSON valida en el 100 % de los elementos del test oficial (3243/3243).
- Capacidad multilingue limitada: el modelo funciona principalmente en ingles, con soporte parcial para frances, espanol, portugues, arabe, suajili, igbo, yoruba, hausa y pidgin nigeriano, con rendimiento inferior fuera del ingles.
- No se menciona soporte de tool calling, function calling, agentes multi-paso ni vision en la informacion disponible.

## Casos de uso

- Filtrado de correo entrante en pasarelas de seguridad: el adaptador clasifica cada mensaje como `phish` o `benign` y devuelve las tacticas detectadas, lo que permite enrutar los correos sospechosos a cuarentena o a revision humana antes de la entrega.
- Triaje de alertas SOC: bajo el system prompt SOC, el modelo emite un veredicto (`malicious`, `false_positive`, `insufficient_evidence`, `sanctioned`, `needs_review`), severidad y siguiente paso recomendado, lo que acelera la clasificacion inicial de alertas y reduce la carga del analista.
- Deteccion de ingenieria social en SMS y chat: el modelo procesa mensajes con prefijo de canal (`Channel: sms | chat`) y detecta tacticas como suplantacion o urgencia, util para plataformas de mensajeria que necesitan una primera senal automatica.
- Analisis de URLs y salidas de herramientas web: con el canal `url` o `web`, el adaptador evalua si un enlace o un fragmento de pagina constituye un intento de phishing o una sonda de reconocimiento.
- Proteccion de agentes de IA frente a inyeccion de prompts: el modelo identifica intentos de inyeccion en la salida de herramientas o en mensajes dirigidos a un agente, lo que permite bloquear la accion antes de que el agente la ejecute.
- Revision de registros de inventario y uso de IA/acceso remoto: los slugs SOC (`unmanaged_asset`, `unsanctioned_ai_usage`, `unsanctioned_remote_access`) permiten marcar activos no gestionados o usos no sancionados en registros de inventario y logs de uso.
- Primera pasada en pipelines de moderacion de contenido: dado su bajo coste (adaptador LoRA sobre un base de 4B), puede ejecutarse como clasificador de primera linea antes de modelos mayores o de la revision humana, con una FPR del 1,08 % sobre benignos en el test oficial.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`do_sample=False`), `max_new_tokens=768`, intervalos de confianza bootstrap del 95 % con 2.000 remuestreos, semilla 42, sobre 1 GPU H100 (Modal, workspace `stardukeza`).

Test oficial retenido (n=3.243, split congelado de R1):

| Modelo | F1 | FPR benigno | Micro-F1 de tacticas | JSON valido |
|---|---:|---:|---:|---:|
| R6 LoRA (ckpt-80, este repo) | 0,9769 [0,9707; 0,9826] | 0,0108 [0,0063; 0,0156] | 0,701 | 3243/3243 |
| R5 LoRA (ckpt-159, tag `r5`) | 0,9785 [0,9724; 0,9838] | 0,0114 [0,0068; 0,0163] | 0,704 | 1,0 |
| R4 LoRA (ckpt-144, tag `r4`) | 0,9767 [0,9708; 0,9827] | 0,0067 [0,0031; 0,0106] | 0,700 | 1,0 |
| R3 LoRA (ckpt-258, tag `r3`) | 0,9749 [0,9686; 0,9809] | 0,0103 [0,0057; 0,0153] | 0,699 | 1,0 |
| Qwen3-4B-Instruct-2507 zero-shot | 0,856 [0,843; 0,870] | 0,166 | 0,133 | 3231/3243 |

gold_test_r2 (n=132):

| Modelo | F1 | FPR benigno | Micro-F1 de tacticas |
|---|---:|---:|---:|
| R6 | 0,9862 [0,9674; 1,000] | 0,083 [0,000; 0,214] | 0,754 |
| R5 | 0,9863 [0,9677; 1,000] | 0,125 [0,000; 0,286] | 0,779 |
| R4 | 0,9907 [0,9763; 1,000] | 0,0417 [0,000; 0,136] | no disponible |
| R3 | 0,9767 [0,9537; 0,9953] | 0,083 [0,000; 0,211] | 0,789 |

En `ood_hard` no ingles, la FPR mejoro de 0,171 (R5) a 0,100 (R6) y el F1 no ingles se situa en 0,850. En `general_standard` el modelo obtiene 76/90, igual que R5, por debajo del objetivo ideal de ≥79/90.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un base de 4B, la huella corresponde al modelo base mas los pesos LoRA. En fp16 el base de 4B requiere aproximadamente 8 GB de VRAM para los pesos, mas memoria para el contexto (hasta 4096 tokens) y el estado de inferencia.
- GPU recomendadas: la evaluacion se realizo en 1 GPU H100. Para produccion, una GPU con al menos 16 GB de VRAM (por ejemplo, A100, H100, L40S o RTX 4090) permite ejecutar el base en fp16 con holgura; una RTX 3090 o 4090 de 24 GB es suficiente para fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB o mas segun cuantizacion del modelo base (los tipos de cuantizacion no estan documentados en la informacion disponible).
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; para servicio de alto rendimiento puede combinarse con vLLM o TGI cargando el adaptador, o con llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test oficial) | FPR benigno | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Teger R6 (este adaptador) | 4B (base) | 4096 | 0,9769 | 0,0108 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 zero-shot | 4B | no disponible | 0,856 | 0,166 | Apache-2.0 | Hugging Face |
| Teger R5 (tag `r5`) | 4B (base) | 4096 | 0,9785 | 0,0114 | Apache-2.0 | Hugging Face |
| Teger R4 (tag `r4`) | 4B (base) | 4096 | 0,9767 | 0,0067 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros clasificadores de phishing comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta pensado principalmente para ingles; el rendimiento en otros idiomas es inferior (F1 no ingles en `ood_hard` de 0,850 y FPR benigno de 0,100), por lo que no debe asumirse paridad multilingue.
- La salida no incluye campo de puntuacion de confianza; el veredicto es discreto (`phish` o `benign`), lo que limita el umbralizado fino en produccion.
- El juicio oficial de Halo utiliza unicamente el contrato `{label, tactics, explanation}`; los campos `task` y `triage` solo se emiten bajo el system prompt SOC y en entradas de estilo SOC, por lo que su comportamiento fuera de ese contexto no esta garantizado.
- El modelo puede producir falsos positivos (FPR benigno del 1,08 % en el test oficial) y falsos negativos; se recomienda como primera senal antes de la revision humana o de la pasarela de correo, no como veredicto final.
- En `general_standard` el rendimiento es de 76/90, por debajo del objetivo de ≥79/90, lo que indica margen de mejora en casos generales.
- Riesgo de alucinacion en las explicaciones y en la asignacion de tacticas: el micro-F1 de tacticas es de 0,701, por lo que la taxonomia asignada puede ser imprecisa aunque la etiqueta binaria sea correcta.
- Los datos de entrenamiento y evaluacion incluyen conjuntos de evaluacion exclusiva (`ood_hard`, `soc_agentic`, `realworld_test`); no se documenta la composicion completa del dataset ni posibles sesgos de origen.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507, cuyos terminos deben respetarse igualmente.
- No se documentan tipos de cuantizacion ni latencia/throughput, lo que dificulta la planificacion de capacidad en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/duke01/teger-qwen3-4b-phishing-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/duke01/teger-phishing-r3
- Codigo y fork de Halo: https://github.com/dukemawex/halo/tree/competition/teger-ft
- Halo Competition: https://github.com/whitecircle/halo/tree/competition
- Writeup: https://huggingface.co/spaces/duke01/teger-halo-writeup
- Tag r5: https://huggingface.co/duke01/teger-qwen3-4b-phishing-lora/tree/r5
- Tag r4: https://huggingface.co/duke01/teger-qwen3-4b-phishing-lora/tree/r4
- Tag r3: https://huggingface.co/duke01/teger-qwen3-4b-phishing-lora/tree/r3
- Documentacion de PEFT: https://huggingface.co/docs/peft
