# mervinpraison/Qwen4-35B-A3B-ticket-router-lora

## Resumen

Qwen4-35B-A3B-ticket-router-lora es un adaptador LoRA de 16 bits publicado por mervinpraison sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.500 millones de parametros totales. El adaptador no pretende ser un modelo generalista: ha sido entrenado con un unico objetivo, clasificar tickets de soporte al cliente en cinco equipos (billing, technical, account, shipping y general) y decidir si el ticket requiere atencion humana, devolviendo exclusivamente una respuesta JSON con la forma `{"team": "...", "escalate": true|false, "reason": "..."}`.

El entrenamiento se realizo con PraisonAI Train (que internamente usa Unsloth) sobre una NVIDIA B300 en Runpod, con creditos de GPU patrocinados por Runpod. La run final (run4) se completo en 362 pasos y 541,8 segundos, es decir, unos 9 minutos. Solo se entrenaron 32.580.096 de parametros de un total de 35.516.758.384 (un 0,09 %), exclusivamente en las capas de atencion, con LoRA r=16, alpha=16 y precision bf16.

La relevancia de esta ficha es doble: por un lado, demuestra un flujo de trabajo de ajuste fino muy economico sobre un modelo MoE grande para una tarea de enrutamiento acotada; por otro, sirve como referencia practica de que un adaptador pequeno puede mejorar de forma medible la deteccion de escalado (de 110 a 129 tickets detectados sobre 129 posibles en el conjunto de test por plantilla) sin degradar el enrutamiento. El repositorio ocupa 0,5 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35.516.758.384 (modelo base); 32.580.096 entrenables en el adaptador (0,09 %) |
| Parametros activos | no disponible (el modelo base es MoE A3B, pero la model card no detalla el reparto de expertos) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `max_seq_length=1024` |
| Tipos de cuantizacion | adaptador en bf16 (16 bits); el modelo base admite las cuantizaciones habituales de su ecosistema, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Rango y alpha de LoRA | r=16, alpha=16 |
| Capas entrenadas | solo capas de atencion |
| Tamano del repositorio | 0,5 GB |
| Carpeta recomendada | `run4/` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.500 millones de parametros totales. El ajuste fino es un SFT con LoRA de rango 16 y alpha 16 en precision bf16, restringido a las capas de atencion, lo que explica que solo se actualice el 0,09 % de los parametros. El entrenamiento se ejecuto con PraisonAI Train, que encapsula Unsloth, sobre una unica GPU NVIDIA B300 en Runpod; la run final completo 362 pasos en 541,8 segundos.

Los datos de entrenamiento son tickets sinteticos. La carpeta `run4/`, la recomendada por el autor, combina 4.800 tickets generados por plantilla mas 329 tickets escritos por IA, estos ultimos replicados tres veces. Las carpetas anteriores corresponden a iteraciones con subconjuntos distintos: `run2/` solo con los 4.800 tickets de plantilla, `run3/` solo con los 329 tickets de IA durante 2 epocas, y la raiz con 2.400 tickets de plantilla de la primera run. No se documenta el uso de RLHF ni DPO, ni la composicion detallada del dataset mas alla de esa descripcion. Una innovacion practica destacable es la restriccion de la salida a JSON estricto: en todas las runs el numero de respuestas JSON invalidas fue 0.

## Capacidades

- Clasificacion de tickets de soporte en cinco categorias cerradas: billing, technical, account, shipping y general.
- Decision binaria de escalado a humano (`escalate`) acompanada de una justificacion textual breve (`reason`).
- Salida estrictamente en JSON con el esquema `{"team": "...", "escalate": true|false, "reason": "..."}`.
- Generacion de texto conversacional heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no documentado en la model card para este adaptador.
- Razonamiento multi-paso y comportamiento agentico: no documentado para este adaptador.
- Capacidades multilingues: no disponibles; los datos de entrenamiento son tickets sinteticos sin idioma declarado.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Enrutamiento automatico de tickets en mesas de ayuda: el adaptador recibe el texto del ticket y devuelve el equipo destino en JSON, listo para consumirse por un sistema de ticketing como Zendesk o Jira Service Management sin postprocesado.
- Triaje previo al escalado humano: la bandera `escalate` permite derivar a un agente humano los tickets que el modelo considera delicados, reduciendo la carga del primer nivel de soporte.
- Clasificacion por lotes en pipelines ETL: al devolver JSON estricto y no haber producido respuestas invalidas en los tests, se puede insertar en un flujo de procesamiento por lotes sin capa de validacion adicional.
- Enrutamiento en un asistente interno con PraisonAI: el adaptador encaja como primer paso de un agente que, tras clasificar el ticket, invoca herramientas especificas del equipo correspondiente.
- Prototipado rapido de clasificadores de dominio: sirve como plantilla reproducible (script de entrenamiento, carpetas por run, guia paso a paso) para equipos que quieran replicar el flujo con sus propias categorias.
- Evaluacion de tecnicas de ajuste eficiente: con 9 minutos de entrenamiento en una B300 y un adaptador de 0,5 GB, es un caso de referencia para comparar LoRA sobre MoE frente a alternativas de prompt engineering o modelos mas pequenos.
- Filtrado de ruido en bandejas de entrada compartidas: la categoria `general` y la justificacion permiten separar tickets que no encajan en ningun equipo antes de asignarlos manualmente.

## Benchmarks y rendimiento

Resultados medidos por el autor. Test por plantilla: 600 tickets no vistos, 129 requieren humano. Test dificil: 300 tickets escritos por IA, 75 requieren humano. Mismo system prompt en todos los modelos.

| Modelo | Plantilla: detectados / falsas alarmas / equipo correcto | Dificil: detectados / falsas alarmas / equipo correcto | MMLU (300) |
|---|---|---|---|
| Qwen4-35B-A3B sin adaptador | 110 / 7 / 90,2 % | 75 / 6 / 82,7 % | 74,0 % |
| Run 1 (raiz) | 123 / 2 / 96,5 % | 75 / 5 / 82 % | 77,0 % |
| Run 2 | 129 / 0 / 98 % | 75 / 0 / 82 % | no medido localmente |
| Run 3 | 116 / 4 / 93 % | 75 / 6 / 85 % | no ejecutado |
| Run 4 (`run4/`) | 129 / 1 / 96,8 % | 75 / 0 / 84,3 % | 75,7 % |

Datos de entrenamiento de la run 4: 362 pasos en 541,8 s, 32.580.096 parametros entrenables de 35.516.758.384 (0,09 %), LoRA r=16, alpha=16, bf16, solo capas de atencion. Respuestas JSON invalidas: 0 en todas las runs.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero la inferencia requiere cargar el modelo base Qwen4-35B-A3B completo.
- VRAM estimada: no disponible en la model card. Con 35.500 millones de parametros, la inferencia en bf16 excede con holgura una GPU de consumo; el ejemplo oficial usa `load_in_4bit=False`, es decir, sin cuantizacion.
- GPU recomendadas: el autor entreno en una NVIDIA B300; para inferencia se necesitan aceleradores de clase数据中心 (A100, H100, B200/B300) o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bf16; requeriria cuantizacion agresiva del modelo base, no documentada para este adaptador.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastModel.from_pretrained` sobre la carpeta `run4/`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Nota de compatibilidad: es necesario fijar `output_router_logits = False` en la configuracion del modelo antes de `generate` con Qwen 4 MoE en transformers 5.27.
- Latencia y throughput: no disponibles; solo se publica el tiempo de entrenamiento (541,8 s para 362 pasos en una B300).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ticket-router-lora (run4) | 35,5 B totales, 32,6 M entrenables | no disponible (ejemplo con 1024) | 96,8 % equipo correcto en plantilla; 84,3 % en test dificil | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B sin adaptador | 35,5 B | no disponible | 90,2 % equipo correcto en plantilla; 82,7 % en test dificil | la del modelo base | Hugging Face |
| Clasificador dedicado de tickets (BERT o similar) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores de enrutamiento de tickets comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los tickets de entrenamiento y de test son sinteticos (generados por script mas un pequeno conjunto escrito por IA); el propio autor recomienda probar con tickets reales antes de confiar en el modelo.
- El adaptador esta especializado en cinco categorias cerradas; no generaliza a otras taxonomias sin reentrenamiento.
- Riesgo de alucinacion en el campo `reason`: la justificacion es texto generado y no esta verificada contra el ticket.
- En el test por plantilla de la run 4 se produjo 1 falsa alarma de escalado; en el test dificil, 0. El rendimiento en produccion puede diferir.
- El MMLU de la run 4 (75,7 %) es ligeramente superior al del modelo base (74,0 %) pero inferior al de la run 1 (77,0 %), lo que sugiere cierta perdida de capacidades generales en funcion de la mezcla de datos.
- Idiomas soportados no declarados; no hay garantia de comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; el ejemplo oficial limita a 1024 tokens, insuficiente para tickets largos con historial.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que deben verificarse por separado.
- Requiere transformers 5.27 y el ajuste `output_router_logits = False`; versiones distintas pueden fallar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mervinpraison/Qwen4-35B-A3B-ticket-router-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Video: https://youtu.be/VC47BpF_GM4
- Guia paso a paso: https://mer.vin/news/how-to-fine-tune-qwen-4-step-by-step-on-an-nvidia-b300/
- PraisonAI Train: https://praison.ai/docs/train/
