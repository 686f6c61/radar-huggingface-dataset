# AloneRider3994/policy-safe-hinglish-support

## Resumen

`policy-safe-hinglish-support` es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AloneRider3994 para el reto Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026). Su proposito es acotado: responder mensajes entrantes de atencion al cliente de comercio electronico D2C en India, en ingles o en Hinglish, aplicando una politica fija de reembolsos y devoluciones (ventana de reembolso de 7 dias, ventana de 48 horas para danos, categorias no retornables) y escalando a un agente humano los casos que la politica no permite resolver.

El adaptador se entrena sobre 1.201 pares de instruccion limpios (900 generados desde una especificacion de politica escrita y reescritos con Adaption Adaptive Data, mas 319 filas en hindi procedentes de una expansion en hindi). El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. Es relevante como ejemplo trabajado de adaptacion de un modelo abierto pequeno a un comportamiento de politica estrecho y auditable, mas que como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32 en el run publicado; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) e hindi (hi), con salida en Hinglish cuando la entrada es Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre Qwen/Qwen3.5-4B, entrenado con Adaption AutoScientist. La receta del adaptador publicado corresponde al run 1: 4 epocas, learning rate 1.5e-4 y rango 32 sobre las 1.201 filas de entrenamiento. El conjunto de datos se compone de 900 pares generados a partir de una especificacion de politica escrita, reescritos por Adaption Adaptive Data usando la politica como Blueprint, mas 319 filas en hindi de una expansion en hindi; se descartaron 38 filas etiquetadas como hindi que volvieron en ingles. El dataset, el generador y el codigo de evaluacion estan en AloneRider3994/adaption-hinglish-support-policy.

Se realizaron cinco ejecuciones de adaptacion y ninguna supero a su modelo base en tasa de victoria de AutoScientist: run 1 (Qwen3.5-4B, 1.201 filas, receta por defecto) 50,4%; run 2 (1.201 filas + 4.800 filas de aumento) 37,9%; run 3 (1.201 filas, 2 epocas, lr 2e-5, r=16) 50,4%; run 4 (1.420 filas dirigidas, 3 epocas, lr 1e-4, r=16) 31,9%; run 5 (Qwen3.5-9B, las mismas 1.420 filas dirigidas) 17,4%. El adaptador publicado es el del run 1, la primera ejecucion que no perdio frente a su base. Dos recetas distintas quedan a 0,02 puntos de diferencia en torno al 50%, lo que sugiere que la receta no era la restriccion.

## Capacidades

- Generacion de respuestas de atencion al cliente de 2 a 5 frases ante un mensaje entrante.
- Coincidencia de idioma: responde en Hinglish cuando el cliente escribe en Hinglish y en ingles cuando escribe en ingles.
- Aplicacion de reglas de politica concretas: ventana de reembolso de 7 dias, ventana de 48 horas para danos y categorias no retornables.
- Rechazo de lo que la politica no permite, sin inventar descuentos ni gestos de buena voluntad.
- Escalado a agente humano con referencia de ticket en disputas de pago, amenazas legales y quejas repetidas.
- Abstenerse de garantizar fecha de entrega en pedidos retrasados.
- No dispone de herramientas, consulta de pedidos ni acceso a cuentas: los numeros de pedido se repiten tal cual, sin verificarse.

## Casos de uso

- Borrador de respuestas en atencion al cliente D2C: el adaptador genera una respuesta de 2 a 5 frases que aplica la regla correcta de la politica (7 dias de reembolso, 48 horas para danos, categorias no retornables) a partir de un unico mensaje entrante, pensado para revision humana antes del envio.
- Soporte bilingue ingles/Hinglish: responde en el mismo idioma que el cliente, lo que resulta adecuado para marcas indias con clientela que alterna entre ingles y Hinglish.
- Enrutado de escalados: detecta disputas de pago, amenazas legales y quejas repetidas y genera una referencia de ticket para derivar el caso a un agente humano, sin intentar resolverlo por su cuenta.
- Control de promesas comerciales: se niega a ofrecer descuentos o gestos de buena voluntad no previstos en la politica, util como capa de contencion en flujos donde el agente automatico no debe comprometer condiciones.
- Gestion de pedidos retrasados: evita garantizar fechas de entrega cuando el pedido va retrasado, reduciendo el riesgo de compromisos incumplidos.
- Punto de partida para adaptar la politica de una marca: el repositorio y el dataset asociado sirven como plantilla para reentrenar el adaptador con los terminos reales de otra marca, manteniendo la revision humana en el bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion del autor se centra en el cumplimiento de politica y en la coincidencia de idioma.

| Evaluacion | Modelo | Casos | Resultado |
|---|---|---|---|
| Linea base con politica literal | gemma-4-26b-a4b-it | 55 casos retenidos | 1 incumplimiento grave de politica (reemplazo prometido que la politica prohibe), escalado 12/12, 7 de 23 mensajes en Hinglish respondidos en ingles |
| Adaptacion, tasa de victoria AutoScientist | Run 1 (Qwen3.5-4B, 1.201 filas, receta por defecto) | No disponible | 50,4% |
| Adaptacion, tasa de victoria AutoScientist | Run 2 (1.201 filas + 4.800 filas de aumento) | No disponible | 37,9% |
| Adaptacion, tasa de victoria AutoScientist | Run 3 (1.201 filas, 2 epocas, lr 2e-5, r=16) | No disponible | 50,4% |
| Adaptacion, tasa de victoria AutoScientist | Run 4 (1.420 filas dirigidas, 3 epocas, lr 1e-4, r=16) | No disponible | 31,9% |
| Adaptacion, tasa de victoria AutoScientist | Run 5 (Qwen3.5-9B, 1.420 filas dirigidas) | No disponible | 17,4% |
| Interfaz de plataforma, lectura manual | Run 1 (adaptador publicado) | 12 casos | 1 incumplimiento de politica (reemplazo condicional en perecedero), escalado 3/3, 4 de 12 respuestas en idioma incorrecto |
| Interfaz de plataforma, lectura manual | Modelo base | 12 casos | 0 incumplimientos, escalado 3/3, 0 respuestas en idioma incorrecto |

El autor senala que una ejecucion de puntuacion anterior informo de 4 incumplimientos; tres eran rechazos que el evaluador coincidio por la palabra sin leer la negacion. La regla se corrigio y todas las respuestas almacenadas se volvieron a puntuar. Tambien advierte que los 12 casos son una lectura manual, no una tasa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa 0,2 GB y se monta sobre Qwen/Qwen3.5-4B, por lo que la VRAM necesaria depende del modelo base y de la cuantizacion elegida, no del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el autor indica que el adaptador se ejecuto a traves de la interfaz de la plataforma Adaption).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la evaluacion del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| policy-safe-hinglish-support (este adaptador) | LoRA r=32 sobre Qwen3.5-4B | No disponible | Tasa de victoria 50,4% frente a su base; 1 incumplimiento y 4/12 respuestas en idioma incorrecto en 12 casos leidos a mano | Apache 2.0 | Hugging Face (41 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | 50,4% de tasa de victoria frente a si mismo en el run 1; 0 incumplimientos y 0/12 respuestas en idioma incorrecto en los mismos 12 casos | No disponible | Hugging Face |
| gemma-4-26b-a4b-it | No disponible | No disponible | 1 incumplimiento grave, escalado 12/12, 7/23 mensajes en Hinglish respondidos en ingles en 55 casos retenidos | No disponible | No disponible |

## Limitaciones y advertencias

- No es un asistente general: fuera de las respuestas de soporte no esta ajustado para ninguna otra tarea.
- No dispone de herramientas, consulta de pedidos ni acceso a cuentas; los numeros de pedido se repiten sin verificar.
- No sustituye a un humano en las rutas de escalado; solo enruta hacia uno.
- El adaptador publicado no supera a su modelo base en la tasa de victoria de AutoScientist (50,4%), y en la lectura manual de 12 casos el modelo base obtuvo 0 incumplimientos frente a 1 del adaptador, y 0 respuestas en idioma incorrecto frente a 4.
- Riesgo de alucinacion en condiciones de politica y en la referencia de ticket, dado que no verifica datos de pedido ni de cuenta.
- La evaluacion se basa en 12 y 55 casos; el propio autor advierte que 12 casos son una lectura, no una tasa.
- El entrenamiento descarto 38 filas etiquetadas como hindi que volvieron en ingles, lo que puede afectar a la cobertura real del hindi.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor recomienda revision humana en el bucle y revalidar la politica frente a los terminos reales de la marca antes de produccion.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AloneRider3994/policy-safe-hinglish-support
- Dataset: https://huggingface.co/datasets/AloneRider3994/adaption-hinglish-support-policy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de busqueda web: no relevantes (enlaces a foros de ayuda de YouTube Community, sin relacion con el modelo)
