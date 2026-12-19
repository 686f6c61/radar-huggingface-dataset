# AloneRider3994/policy-safe-hinglish-support

## Resumen

`policy-safe-hinglish-support` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario AloneRider3994 para el Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026). Su proposito es acotado: responder mensajes entrantes de atencion al cliente de comercio electronico D2C indio en ingles o hinglish, aplicando una politica fija de reembolsos y devoluciones (ventana de reembolso de 7 dias, ventana de danos de 48 horas, categorias no retornables).

El adaptador se entrena con 1.201 pares de instruccion limpios y esta pensado como ejemplo reproducible de adaptacion de un modelo abierto pequeno a un comportamiento de politica estrecho y auditable. No es un asistente general: fuera de las respuestas de soporte no esta ajustado para ninguna otra tarea. El tamano del repositorio es de 0,2 GB, coherente con un adaptador LoRA sobre un modelo de 4B.

Su relevancia actual radica en el enfoque: demuestra como fijar reglas de negocio verificables (rechazo sin inventar descuentos, escalado a humano con referencia de ticket, no prometer fechas de entrega en pedidos retrasados) mediante datos sinteticos generados a partir de una especificacion escrita, en lugar de depender de prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi); hinglish en la practica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | AloneRider3994/adaption-hinglish-support-policy |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Adaption AutoScientist sobre el checkpoint `Qwen/Qwen3.5-4B`. No se especifica la arquitectura interna del modelo base mas alla de su identificador; la ficha del adaptador no detalla numero de capas, dimension de atencion ni mecanismos de atencion concretos.

El conjunto de entrenamiento consta de 1.201 pares de instruccion limpios: 900 generados a partir de una especificacion escrita de politica y reescritos con Adaption Adaptive Data usando la politica como Blueprint, mas 319 filas en hindi procedentes de una expansion en hindi. Se descartaron 38 filas etiquetadas como hindi que volvieron en ingles. No se menciona uso de RLHF, DPO ni otros metodos de alineacion adicionales. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de lo indicado.

## Capacidades

- Generacion de respuestas de soporte de 2 a 5 frases a partir de un mensaje entrante de cliente.
- Deteccion de idioma: responde en hinglish si el cliente escribe en hinglish.
- Aplicacion de reglas de politica: ventana de reembolso de 7 dias, ventana de danos de 48 horas y categorias no retornables.
- Rechazo controlado de peticiones no permitidas por la politica, sin inventar descuentos ni gestos de buena voluntad.
- Escalado a agente humano con referencia de ticket en disputas de pago, amenazas legales y quejas repetidas.
- Restriccion explicita: no garantiza fecha de entrega en pedidos retrasados.
- Eco de numeros de pedido presentes en el mensaje, sin verificacion.
- No dispone de tool calling, acceso a pedidos ni acceso a cuentas.
- No es un asistente general ni esta ajustado para tareas fuera del soporte.

## Casos de uso

- Borrador de respuestas de soporte para marcas D2C indias: el modelo recibe el mensaje del cliente y devuelve una respuesta de 2 a 5 frases que aplica la politica de reembolso y devolucion; es adecuado porque el comportamiento esta acotado y es auditable frente a las reglas escritas.
- Gestion de solicitudes de reembolso dentro de la ventana de 7 dias: el adaptador identifica si la peticion cae dentro del plazo y responde en consecuencia, evitando concesiones fuera de politica.
- Atencion de reclamaciones por danos en el envio: aplica la ventana de 48 horas y rechaza las que quedan fuera, con un mensaje coherente en ingles o hinglish.
- Escalado automatico de disputas de pago y amenazas legales: enruta el caso a un agente humano con referencia de ticket, lo que permite usar el modelo como primera capa de triaje con revision humana posterior.
- Soporte multilingue ingles/hinglish para clientes indios: responde en el idioma del cliente, lo que reduce la friccion en conversaciones reales de comercio electronico.
- Base para adaptar el comportamiento a las condiciones reales de una marca: el adaptador sirve como punto de partida para reentrenar con la politica propia de la empresa, con revision humana en el bucle.
- Evaluacion de adherencia a politica en pipelines de QA: el modelo y su dataset permiten medir tasas de violacion de politica sobre casos retenidos, util para validar reglas antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `RESULTS.md` en el repositorio que reporta tres mediciones separadas: calidad del dataset, tasa de violacion de politica de un modelo general de referencia sobre 55 casos retenidos y tasa de victoria de AutoScientist. No se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 0,2 GB y requiere cargar el modelo base `Qwen/Qwen3.5-4B`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT sobre Qwen, seria desplegable con frameworks que soporten LoRA, pero no se confirma ninguno en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de soporte al cliente en hinglish) ni datos de rendimiento que permitan una comparacion.

## Limitaciones y advertencias

- No es un asistente general: fuera de las respuestas de soporte no esta ajustado para ninguna otra tarea.
- Sin herramientas ni acceso a datos: no puede consultar pedidos ni cuentas; los numeros de pedido se repiten sin verificar.
- No sustituye a un humano en las rutas de escalado; solo enruta hacia uno.
- Riesgo de alucinacion en datos no verificables (numeros de pedido, fechas de entrega), aunque la politica prohibe garantizar fechas en pedidos retrasados.
- Cobertura linguistica limitada a ingles, hindi y hinglish; no se documenta soporte para otras lenguas.
- El dataset de entrenamiento es pequeno (1.201 pares) y generado sinteticamente, con riesgo de sobreajuste a la especificacion de politica concreta.
- La licencia Apache 2.0 permite uso comercial, pero la politica de reembolso debe revisarse frente a los terminos reales de cada marca antes de produccion.
- Se recomienda revision humana en el bucle y revalidacion de la politica antes de desplegar.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AloneRider3994/policy-safe-hinglish-support
- Dataset de entrenamiento: https://huggingface.co/datasets/AloneRider3994/adaption-hinglish-support-policy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
