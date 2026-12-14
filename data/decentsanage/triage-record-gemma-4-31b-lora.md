# DecentSanage/triage-record-gemma-4-31b-lora

## Resumen

TriageRecord es un adaptador LoRA para el modelo base `google/gemma-4-31B-it` disenado para una tarea muy concreta: convertir un mensaje de atencion al cliente de banca minorista en un registro de enrutamiento estructurado. El adaptador produce un unico objeto JSON con cuatro campos fijos —intencion, prioridad, cola propietaria y accion canonica— sobre una taxonomia cerrada de 12 intenciones. Lo publica el usuario DecentSanage bajo licencia Apache-2.0 y esta entrenado sobre el dataset BANKING77 (PolyAI, CC-BY-4.0).

El problema que resuelve es la inconsistencia de esquema: segun la propia model card, el modelo base en zero-shot devuelve JSON valido el 100 % de las veces pero inventa un esquema distinto en cada llamada (campos como `queue`, `routing` o `category`), lo que impide escribir el resultado directamente en un sistema de ticketing. El adaptador fija la taxonomia y la politica de enrutamiento para que la salida sea estable y consumible por maquina.

Es relevante ahora por dos motivos: demuestra un patron de especializacion estrecha sobre un modelo grande (31B) mediante LoRA de rango bajo, y documenta de forma inusualmente honesta los intentos fallidos y las metricas reales. El repositorio pesa 0,5 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-31B-it` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) e hinglish (hi) |
| Licencia | Apache-2.0 (pesos del adaptador); datos derivados de BANKING77, CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base por separado |
| Rango LoRA | 16 |
| Alpha LoRA | 16 |
| Modulos adaptados | las siete proyecciones lineales |
| Libreria | peft |
| Tamano del repositorio | 0,5 GB |
| Tarea | text-classification / routing |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer decoder-only de 31 mil millones de parametros. La intervencion LoRA usa rango 16, alpha 16 y adapta las siete proyecciones lineales del modelo base, con 1 epoca, learning rate 3e-5, schedule coseno y weight decay 0.02. El entrenamiento se realizo con AutoScientist (plataforma Adaption) en modo instruction tuning con 2 iteraciones, seleccionando la receta final por win rate frente al modelo base.

Los datos proceden de BANKING77 (10.003 consultas reales de clientes sobre 77 intenciones finas), remapeadas a una taxonomia empresarial de 12 intenciones con prioridad, cola y accion asignadas por una politica fija. Cada completion de entrenamiento se genera desde ese fichero de politica, nunca de forma libre, de modo que las etiquetas reflejan la politica del equipo y no la opinion de un modelo. Se intento una expansion con Adaptive Data (14.003 filas procesadas, 7.000 devueltas), pero 2.030 completions no eran JSON valido y una referia una intencion desconocida, ademas de duplicar prompts ya existentes, por lo que la expansion no se uso para entrenar.

La model card documenta tambien los intentos descartados: objetivos JSON escuetos sin linea conversacional perdian con win rate 0.319 (receta por defecto) y 0.356 (rango 64, 3 epocas, 2e-4); eliminar la taxonomia del prompt colapso el resultado a 0.029 y el experimento se cancelo. El win rate final del adaptador frente al modelo base es 0.5734, un margen modesto segun el propio autor.

## Capacidades

- Clasificacion de mensajes de soporte en 12 intenciones cerradas: `card_issue`, `card_delivery`, `card_security`, `payment_declined`, `payment_dispute`, `refund`, `transfer_status`, `top_up`, `fees_and_rates`, `balance_and_statement`, `kyc_verification`, `account_admin`.
- Asignacion de prioridad segun politica: P1 para fraude y seguridad, P2 para dinero bloqueado, rechazado, disputado o reembolsable, P3 para informacion y gestion de cuenta.
- Asignacion de cola propietaria y accion canonica por intencion.
- Salida estructurada en JSON con esquema fijo y estable entre llamadas.
- Generacion de una linea corta en el tono del equipo de soporte antes del registro JSON.
- Procesamiento bilingue de mensajes en ingles e hinglish.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido de forma declarada; su funcion es el enrutamiento determinista.

## Casos de uso

- Enrutamiento automatico de tickets en banca digital: el adaptador recibe el texto del cliente y devuelve el registro completo (intencion, prioridad, cola, accion) listo para insertarse en el sistema de ticketing sin postprocesado ni re-derivacion humana.
- Triaje de fraude y seguridad: los mensajes clasificados como `card_security` se marcan automaticamente como P1 y se dirigen a `fraud_ops` con la accion de bloqueo de tarjeta o PIN, reduciendo el tiempo hasta la contencion.
- Priorizacion de colas de atencion: al asignar P1/P2/P3 de forma consistente, permite ordenar la bandeja de entrada por impacto economico (dinero bloqueado o disputado antes que consultas informativas).
- Clasificacion de disputas y reembolsos: identifica `payment_dispute` y `refund` para encaminarlos a los equipos correspondientes con la accion canonica ya redactada.
- Soporte en mercados indios con hinglish: al cubrir ingles e hinglish, procesa mensajes mixtos habituales en la banca minorista india sin traduccion previa.
- Generacion de metricas operativas: al producir un esquema fijo, permite agregar volumen por intencion, prioridad y cola para dashboards de operaciones sin limpieza de datos.
- Automatizacion de respuestas de primer nivel: la linea corta en tono del equipo puede usarse como acuse de recibo inmediato mientras el ticket se enruta.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 200 filas del split de test held-out de BANKING77, con prompt y ruta de llamada identicos:

| Metrica | Modelo base (zero-shot) |
|---|---|
| Exact match del registro (cuatro campos) | 0,0 % |
| Precision de intencion | 79,5 % |
| Precision de prioridad | 72,5 % |
| Validez de JSON | 100,0 % |

Sin la taxonomia en el prompt, sobre 60 filas held-out, el modelo base obtuvo 0,0 % en exact match de registro, intencion y prioridad, manteniendo 100 % de validez JSON pero inventando un esquema distinto por llamada.

| Metrica del adaptador | Valor |
|---|---|
| Win rate frente al modelo base (evaluaciones derivadas del dataset) | 0,5734 |
| Iteraciones de entrenamiento | 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son especificas de la tarea de enrutamiento.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base `google/gemma-4-31B-it` completo para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 62 GB solo en pesos, mas overhead de activaciones y cache KV; se recomienda A100 80 GB o H100 80 GB para inferencia comoda.
- En cuantizacion de 8 bits el modelo base ronda los 31 GB, viable en una A100 40 GB o en dos RTX 4090 de 24 GB.
- En cuantizacion de 4 bits ronda los 16-18 GB, lo que permite ejecucion en una unica RTX 4090, RTX 3090 o similar.
- Opciones de despliegue: transformers con PEFT (ruta documentada en la model card), vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriageRecord (este adaptador) | LoRA sobre 31B | no disponible | Enrutamiento fintech cerrado, 12 intenciones | Apache-2.0 | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it` (base) | 31B | no disponible | Modelo generalista | licencia Gemma (segun modelo base) | Hugging Face |
| Clasificador BANKING77 supervisado (p. ej. fine-tuning de BERT) | 0,1-0,3B | 512 tokens | Clasificacion de 77 intenciones | variable | ampliamente disponible |

Frente al modelo base, el adaptador gana en consistencia de esquema y aplicacion de politica, con un win rate de 0,5734. Frente a un clasificador BERT pequeno especializado, el adaptador ofrece salida generativa con accion redactada y mayor robustez ante variacion de fraseo, a cambio de un coste de inferencia mucho mayor (31B frente a cientos de millones de parametros). No se dispone de comparaciones con otros adaptadores LoRA equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura cerrada de 12 intenciones: cualquier mensaje fuera de la taxonomia no tiene una salida correcta definida.
- Solo ingles y hinglish; no cubre castellano ni otros idiomas.
- El campo de accion reproduce la frase canonica de la politica, no compone consejo nuevo: es un enrutador, no un sistema de decision.
- BANKING77 contiene fraseo de banca minorista europea; la taxonomia, prioridades y acciones son propias del autor, no del dataset.
- El win rate de 0,5734 es un margen modesto sobre el modelo base en la evaluacion del organizador; no es una afirmacion de estado del arte.
- Riesgo de alucinacion en los campos de texto libre (la linea corta y la accion) si el prompt se desvia del formato de entrenamiento.
- El adaptador depende por completo de que el prompt incluya la taxonomia y la politica en el bloque de instruccion; sin ellas el rendimiento colapsa (0,029 en el experimento documentado).
- Licencia Apache-2.0 en los pesos del adaptador, pero los datos derivados de BANKING77 (CC-BY-4.0) exigen atribucion a PolyAI.
- El uso comercial del modelo base subyacente queda sujeto a la licencia de `google/gemma-4-31B-it`, independiente de la del adaptador.
- Repositorio con 0 descargas y 0 likes; sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DecentSanage/triage-record-gemma-4-31b-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset BANKING77 (PolyAI): https://huggingface.co/datasets/PolyAI/banking77
- Plataforma Adaption (entrenamiento): no disponible enlace directo en la informacion proporcionada
- Paper de LoRA (referencia tecnica): https://arxiv.org/abs/2106.09685
