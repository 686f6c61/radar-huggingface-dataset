# jonprompter/rechly-v6-2b

## Resumen
rechly-v6-2b es un modelo de lenguaje pequeno (2B parametros) afinado por el usuario jonprompter a partir de Qwen/Qwen3.5-2B, disenado como asistente local en aleman para el software de facturacion Rechly (web y escritorio). Resuelve tareas acotadas del dominio: convertir una frase en un borrador de factura en JSON, redactar notas y recordatorios de pago, generar textos de lineas de factura y llamar a las 14 herramientas de Rechly (clientes, facturas, productos, gastos, estadisticas) con confirmacion previa antes de cambiar estados.

El modelo se distribuye en safetensors (fusionado para transformers/MLX) y en GGUF para Ollama, con un peso de descarga de unos 2,0 GB y un consumo aproximado de 1,7 GB de memoria en Ollama Q4_K_M. Su relevancia radica en ser un ejemplo de ajuste fino verticalizado sobre un modelo base pequeno con soporte multimodal heredado (pipeline image-text-to-text) y tool calling, orientado a ejecucion local en portatiles.

La licencia es Apache 2.0 y el unico idioma declarado es aleman (de). El autor advierte explicitamente de que no es asesoramiento fiscal, legal ni contable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B); pipeline image-text-to-text |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (usado en las pruebas publicadas); safetensors en precision completa del modelo fusionado |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado para transformers/MLX) y GGUF (para Ollama) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2B parametros con capacidad multimodal de entrada imagen-texto. El ajuste se realizo mediante LoRA (rango 16, escala 2) con MLX sobre hardware Apple, y los pesos resultantes se fusionaron para su publicacion en safetensors. No se especifica la longitud de contexto nativa del modelo base en la informacion disponible.

Los datos de entrenamiento son ejemplos sinteticos generados por el proyecto myaxyo/rechly_llm, con aproximadamente 6.900 prompts distintos distribuidos en varias rondas. El conjunto no contiene datos de clientes y parte de las respuestas generales fue redactada por un modelo Qwen3.5 de mayor tamano. No se menciona uso de RLHF ni DPO. El modelo conserva las etiquetas think del base (activables o desactivables mediante el parametro `think`), y el autor recomienda `"think": false` en llamadas JSON a `/api/generate` para evitar que la respuesta caiga en el campo `thinking`.

## Capacidades
- Generacion de borradores de factura en JSON a partir de una frase en lenguaje natural.
- Redaccion de notas de factura, condiciones de pago, recordatorios de pago y textos de lineas de factura.
- Tool calling sobre 14 herramientas de Rechly: clientes, facturas, productos, gastos y estadisticas.
- Confirmacion previa antes de cambiar estados (pregunta y solo actua tras un "si").
- Aritmetica basica de facturacion: neto a bruto, horas x tarifa + IVA, porcentajes, descuentos y Skonto, sumas y bruto a neto.
- Respuestas de como usar Rechly entrenadas en el dominio.
- Reconocimiento de cuando no sabe algo o cuando un texto no contiene la respuesta.
- Entrada de imagen heredada del modelo base (no entrenada ni probada para esta version).
- Modo de razonamiento con etiquetas think, activable o desactivable.

## Casos de uso
- Creacion asistida de facturas en la app Rechly: el modelo transforma una descripcion en lenguaje natural ("dos horas de consultoria a 80 EUR con IVA del 19%") en un borrador JSON con lineas, importes y plazos, listo para revision humana.
- Gestion conversacional de clientes, productos y gastos: mediante tool calling, el asistente invoca las 14 herramientas de Rechly y pide confirmacion antes de modificar estados, lo que reduce errores en operaciones sensibles.
- Redaccion de comunicaciones de cobro: genera recordatorios de pago, condiciones y textos de lineas con la terminologia habitual del dominio de facturacion aleman.
- Asistencia en escritorio local sin conexion: al ejecutarse en Ollama con ~1,7 GB de memoria, es adecuado para portatiles y equipos de oficina donde no se quiere enviar datos de facturacion a la nube.
- Generacion de datos para XRechnung y comprobaciones GoBD: el modelo produce estructuras y comprobaciones basicas de cumplimiento, siempre sujetas a validacion posterior.
- Onboarding de usuarios de Rechly: responde preguntas frecuentes de uso del software con las que fue entrenado, lo que permite integrar un asistente dentro de la propia aplicacion.
- Prototipado de pipelines de extraccion estructurada: sirve como referencia para afinar modelos de 2B sobre dominios concretos con LoRA y desplegarlos en GGUF.

## Benchmarks y rendimiento
Todas las pruebas se ejecutaron el 18 de diciembre de 2026 en Ollama (Q4_K_M, temperatura 0) sobre un Apple M1 Pro. El autor advierte de que las pruebas de la app provienen del mismo generador sintetico que los datos de entrenamiento y no han sido verificadas por terceros.

| Tarea | rechly-v6-2b |
|---|---|
| Borrador de factura, app web | 43/45 |
| Borrador de factura, app escritorio | 27/30 |
| Llamadas a herramientas | 47/50 |
| Notas de factura | 10/10 |
| Textos de lineas | 12/12 |
| Recordatorios de pago | 12/12 |
| Condiciones de pago | 8/10 |
| Respuestas sobre facturas vencidas | 6/10 |
| Clausulas fiscales | 4/6 |
| Dunning | 6/6 |
| Datos XRechnung | 4/6 |
| Comprobaciones GoBD | 6/6 |
| Total tareas de app | 185/203 (91%) |
| Comprobaciones individuales | 1.768/1.788 (98,9%) |
| Pregunta antes de cambiar estado | 75/75 |

Con `"think": false` el total es 186/203. La version no publicada rechly-v4-2b obtuvo 188/203 y la version anterior rechly-de-1.5b (solo prompt) 29/203.

| Grupo | rechly-v6-2b | rechly-v4-2b | Qwen3.5 2B sin ajustar |
|---|---|---|---|
| Matematicas, total | 102/120 (85%) | 33/120 | 25/120 |
| Neto a bruto | 18/18 | 0/18 | 6/18 |
| Horas x tarifa + IVA | 21/24 | 5/24 | 2/24 |
| Varios items | 21/24 | 18/24 | 6/24 |
| Porcentajes | 7/12 | 4/12 | 1/12 |
| Descuento y Skonto | 16/18 | 0/18 | 5/18 |
| Sumas | 11/12 | 6/12 | 5/12 |
| Bruto a neto | 8/12 | 0/12 | 0/12 |
| Fundamentos fiscales alemanes | 24/31 | 10/31 | 6/31 |
| Como usar Rechly | 18/22 | 3/22 | 2/22 |
| Reconoce cuando no sabe | 8/8 | 2/8 | 3/8 |
| Responde desde un texto dado | 17/20 | 17/20 | 8/20 |
| Detecta que el texto no contiene respuesta | 7/10 | 1/10 | 5/10 |
| Total | 176/211 (83%) | 66/211 | 49/211 |
| Admite temas no entrenados | 9/14 | no probado | no probado |

Rendimiento aproximado de 70 tokens por segundo en un Apple M1 Pro. El autor indica que no se ha probado en equipos poco potentes.

## Requisitos de hardware
- VRAM/memoria estimada: unos 1,7 GB en Ollama con cuantizacion Q4_K_M; descarga de 2,0 GB. El repo completo ocupa 6,5 GB (incluye safetensors y GGUF).
- GPU recomendadas: no disponible; el autor solo documenta ejecucion en Apple M1 Pro mediante MLX/Ollama.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M (2B parametros); no se especifican modelos concretos de GPU.
- Opciones de despliegue: Ollama (`ollama run jonprompter/rechly-v6-2b` o creando el modelo a partir de los GGUF con el Modelfile incluido) y transformers/MLX con los safetensors fusionados.
- Latencia y throughput: unos 70 tokens por segundo en Apple M1 Pro con Q4_K_M; no hay datos para otras plataformas.
- Prompt de sistema recomendado (ya incluido en la version de Ollama): "Du bist Rechly KI, der lokale Assistent der Rechnungssoftware Rechly (Web und Desktop). Antworte auf Deutsch, praezise und genau im verlangten Format. Erfinde keine Angaben: Was in der Eingabe fehlt, bleibt leer (null) oder wird nachgefragt."

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rechly-v6-2b | 2B | no disponible | 185/203 app; 176/211 general | Apache 2.0 | Hugging Face (safetensors + GGUF), Ollama |
| rechly-v4-2b (no publicado) | 2B | no disponible | 188/203 app; 66/211 general | no disponible | no disponible |
| rechly-de-1.5b (solo prompt) | 1,5B | no disponible | 29/203 app | no disponible | no disponible |
| Qwen3.5 2B (base, sin ajustar) | 2B | no disponible | 49/211 general | no disponible | Hugging Face |

## Limitaciones y advertencias
- Aproximadamente 1 de cada 7 calculos es incorrecto; los importes deben calcularse en codigo propio.
- Puede inventar respuestas: lo hizo en 5 de 14 temas no entrenados (por ejemplo, Gewerbesteuer), y las respuestas erroneas suenan igual de seguras que las correctas.
- Los totales en respuestas sobre facturas vencidas son incorrectos en 4 de 10 casos.
- Las reglas fiscales cambian: los fundamentos fiscales se comprobaron en diciembre de 2026 y quedaran obsoletos.
- Responde en aleman, incluso cuando se le pregunta en ingles.
- La entrada de imagen proviene del modelo base y no fue entrenada ni probada para esta version.
- No es asesoramiento fiscal, legal ni contable; el autor recomienda revisar cada factura, importe, tipo de IVA, fecha y texto antes de usarla o enviarla.
- Las pruebas provienen del mismo generador sintetico que los datos de entrenamiento y no han sido verificadas por terceros; 4 de los 203 prompts aparecen en los datos de entrenamiento.
- No se ha probado en equipos poco potentes.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y sin garantia.

## Enlaces
- Hugging Face: https://huggingface.co/jonprompter/rechly-v6-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Software Rechly: https://rechly.de
- Repositorio de datos de entrenamiento: https://github.com/myaxyo/rechly_llm
