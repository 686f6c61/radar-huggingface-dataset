# KissingTeeth/signalchase-router-4b

## Resumen

Signalchase Router 4B es un fine-tune de Qwen3-4B-Instruct-2507 creado por KissingTeeth, orientado a una tarea muy concreta: el triaje de senales de compra en ventas salientes (outbound). Dado el registro CRM de una cuenta, una senal de compra (nueva ronda de financiacion, fichaje de un responsable de seguridad, finalizacion de un contrato de la competencia) y un playbook, el modelo razona paso a paso y elige la siguiente accion: iniciar una secuencia, iniciar un win-back, derivar la cuenta a su responsable o no enviar nada.

El ajuste se realizo con LoRA de rango 16 fusionado sobre el modelo base, entrenado en una unica RTX 5080 con 2.917 eventos sinteticos de enrutamiento. El modelo esta pensado para ejecutarse en una GPU de 16 GB, con un consumo de unos 0,8 segundos por evento en lotes de 8 en bf16.

Su relevancia reside en el enfoque: en lugar de un asistente conversacional generico, es un enrutador de decision con salida JSON y razonamiento explicito, evaluado frente a un baseline sin entrenar y frente a Claude Haiku 5.5 en las pruebas del GTM-Index. La version v1 cubre solo la seleccion de objetivo (a quien contactar, cuando y por que); no redacta correos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B-Instruct-2507, fine-tune LoRA (rango 16) fusionado |
| Parametros totales | Modelo base Qwen3-4B; parametros exactos no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (documentado); cuantizacion 4 bits probada por el autor con caida de rendimiento |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y aplica un ajuste LoRA de rango 16 posteriormente fusionado en los pesos base. Se entreno durante 1 epoca con tasa de aprendizaje 2e-4, en 59 minutos sobre una RTX 5080. El conjunto de entrenamiento consta de 2.917 eventos de enrutamiento inventados, generados por codigo junto con los pasos de razonamiento y la respuesta correcta. Aproximadamente el 70 % de los eventos utilizan un playbook modificado (distintas ventanas de contacto y limites) para obligar al modelo a leer las reglas en lugar de memorizarlas.

El entrenamiento se desarrollo en tres rondas: la primera solo con respuestas (87 % en el conjunto retenido), la segunda con pasos de razonamiento (98 %, pero con memorizacion de las reglas) y la tercera con reglas variadas, que es el modelo publicado. En la tarea esperada, el modelo recibe un prompt de sistema con el playbook y un mensaje de usuario con el registro de cuenta y sus senales, y responde con razonamiento paso a paso seguido de una ruta en JSON. Se recomienda decodificacion codiciosa (temperatura 0).

## Capacidades

- Triaje de senales de compra en flujos de venta saliente: decide entre iniciar secuencia, win-back, derivar al propietario de la cuenta o no enviar nada.
- Razonamiento explicito paso a paso antes de la decision, con verificacion contra las reglas del playbook.
- Cumplimiento de reglas dinamicas: capacidad de aplicar ventanas y limites de contacto modificados sin reentrenamiento.
- Salida estructurada en JSON tras el razonamiento.
- Deteccion de acciones perjudiciales: contacto con clientes existentes, cuentas marcadas como no contactables o cuentas con oportunidad abierta, o envio de secuencia en frio a antiguos clientes.
- Operacion en modo texto en ingles unicamente, con un prompt especifico de plantilla v2 de GTM-Index.
- No soporta tool calling ni funcionamiento como agente autonomo (puntuacion de aproximadamente 0 sobre 100 en la tarea Signal Desk con busqueda en CRM).

## Casos de uso

- Triaje automatico de senales en el CRM: el modelo recibe el registro de una cuenta y la senal detectada y devuelve la ruta recomendada, integrarse en un pipeline backend que alimenta la cola de trabajo de los representantes de venta.
- Aplicacion dinamica de playbooks: cuando cambian las politicas comerciales (ventanas de contacto, cuentas excluidas), se actualiza el prompt de sistema sin reentrenar el modelo, aprovechando su entrenamiento con reglas variadas.
- Proteccion contra contactos perjudiciales: filtrado previo de eventos para evitar contactar cuentas no contactables, clientes actuales o oportunidades abiertas, reduciendo riesgo de incumplimiento con politicas de la empresa.
- Priorizacion de win-back: deteccion de antiguos clientes que cumplen condiciones para reactivacion frente a contactos en frio, evitando secuencias inadecuadas.
- Preprocesado en combinacion con Signalchase Reader: para senales en texto libre (noticias sin etiquetar), encadenar un extractor previo que etiquete las senales (por ejemplo "Series B, reported 2026-12-17") antes de pasar por el router.
- Enrutamiento a propietario de cuenta: cuando la senal no requiere secuencia automatizada, el modelo indica derivar al responsable, evitando duplicidad de contactos o interrupciones en negociaciones en curso.
- Procesamiento por lotes en entornos con GPU limitada: con 0,8 segundos por evento en lotes de 8 sobre una RTX 5080, permite el triaje de miles de eventos diarios en una sola tarjeta de 16 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en las pruebas de enrutamiento de GTM-Index (todos los eventos de prueba son inventados y no estaban en entrenamiento):

| Modelo | Publico (180) | Retenido (180) | Selecciones perjudiciales (ambos conjuntos) | Reglas modificadas (120) | Nuevo tipo de regla (20) | Segundos por evento |
|---|---|---|---|---|---|---|
| Qwen3-4B sin entrenar | 86 | 90 | 68 | no ejecutado | no ejecutado | 0,7 |
| Signalchase Router 4B | 180 | 179-180 | 0 | 117 | 20 | 0,8 (8 a la vez), 4,7 (uno a uno) |
| Claude Haiku 5.5 (de pago) | 180 | 179 | 1 | 115 | 20 | 1,7 |

Notas del autor: las selecciones perjudiciales incluyen contactar con un cliente, una cuenta no contactable o una cuenta con oportunidad abierta, o enviar una secuencia en frio a un antiguo cliente. En hardware de 4 bits (Tiiny Pocket Lab) la puntuacion baja a 168/180 con 2 selecciones perjudiciales. Las velocidades se midieron en una RTX 5080 en bf16.

## Requisitos de hardware

- VRAM estimada: el modelo corre en una GPU de 16 GB segun el autor; concretamente en bf16 sobre una RTX 5080 (VRAM de 16 GB).
- GPU recomendadas: RTX 5080 (hardware de entrenamiento y pruebas), tarjetas consumer con al menos 16 GB; tarjetas profesionales tipo A100 o H100 no estan documentadas en la informacion disponible.
- Cuantizacion en 4 bits: probada por el autor en un dispositivo Tiiny Pocket Lab con caida de rendimiento (168/180 y 2 selecciones perjudiciales); se recomienda validar el comportamiento en el hardware de destino.
- Opciones de despliegue: transformers con `AutoTokenizer` y `AutoModelForCausalLM` en bf16 (`dtype=torch.bfloat16`, `device_map="cuda"`), decodificacion codiciosa. La etiqueta del repositorio incluye `text-generation-inference` y `endpoints_compatible`; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: 0,8 segundos por evento con lotes de 8 (mejor tamano de lote probado) y 4,7 segundos por evento en modo individual, medidos en RTX 5080 en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto retenido) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Signalchase Router 4B | Qwen3-4B (LoRA fusionado) | no disponible | 179-180 / 180 | Ingles | Apache 2.0 | Hugging Face (KissingTeeth/signalchase-router-4b) |
| Qwen3-4B sin entrenar | 4B | no disponible | 90 / 180 | Multilingue (base) | Apache 2.0 | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |
| Claude Haiku 5.5 | no disponible | no disponible | 179 / 180 | Multilingue (segun proveedor) | Propietaria | API de pago de Anthropic |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No probado con datos reales de CRM: todos los eventos de entrenamiento y prueba proceden del mismo generador de cuentas inventadas.
- No es un agente: en la tarea Signal Desk de GTM-Index (busqueda en un CRM de 300 cuentas con herramientas) obtuvo aproximadamente 0 sobre 100; debe usarse con una cuenta a la vez y con codigo encargado de las consultas.
- No redacta mensajes: elige la accion, no el texto del correo.
- Requiere senales ya etiquetadas ("Series B, reported 2026-12-17"); para noticias en texto libre debe anteponerse Signalchase Reader.
- Una sola ejecucion de entrenamiento: se desconoce la varianza de las puntuaciones entre ejecuciones.
- El diseno de la ronda 3 se apoyo parcialmente en dos fallos del conjunto retenido de la ronda 2, por lo que la puntuacion retenida es ligeramente menos independiente que la publica.
- En hardware de 4 bits se observo una caida de rendimiento (168/180 con 2 selecciones perjudiciales); conviene validarlo en el hardware objetivo.
- Los 3 errores en reglas modificadas corresponden a un mismo tipo de fallo (por ejemplo, "18 days ago, limit 14 -> recent").
- Solo ingles: cualquier contenido en otro idioma queda fuera del alcance documentado.
- Riesgo de alucinacion en la determinacion de reglas no vista en entrenamiento: el conjunto de "nuevo tipo de regla" (20 eventos) se acerto al 100 %, pero la muestra es pequena.
- Licencia Apache 2.0, igual que el modelo base; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KissingTeeth/signalchase-router-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- GTM-Index: https://github.com/LiveWireDepot/GTM-Index
- Repositorio del fine-tune: https://github.com/LiveWireDepot/gtm-index-finetune
- Signalchase Reader: https://huggingface.co/KissingTeeth/signalchase-reader
