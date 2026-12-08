# mliuuu/gpt-oss-20b-gpu-evidence-seed17

## Resumen

El modelo `mliuuu/gpt-oss-20b-gpu-evidence-seed17` es un adaptador LoRA de atencion (attention-LoRA) entrenado sobre el modelo base `openai/gpt-oss-20b` mediante PEFT. Lo desarrolla el usuario mliuuu (equipo liderado por @howdymary) en el contexto de la competicion sintetica "White Circle Halo Competition". Su proposito es muy concreto: dado un conjunto de evidencias ficticias sobre alquiler de GPUs (proveedor, VRAM, region, contrato, unidad de facturacion y elegibilidad temporal), el modelo debe responder citando textualmente los fragmentos aportados o abstenerse cuando la evidencia no permite responder.

Se trata, por tanto, de un experimento de "evidence grounding" y "abstention" sobre datos sinteticos, no de un modelo generalista. El adaptador no predice precios de GPU ni contiene informacion de mercado real; su tarea es preservar y citar los datos suministrados en el prompt y abstenerse cuando no hay base suficiente. La relevancia es metodologica: documenta de forma muy detallada (con intervalos bootstrap, semillas fijas y controles congelados) como un SFT ligero puede reducir afirmaciones no soportadas en un dominio estructurado.

El modelo base `openai/gpt-oss-20b` es un transformer de 20 mil millones de parametros con licencia abierta de OpenAI. El adaptador anade un LoRA de rango 16 y alpha 32 unicamente sobre las capas de atencion. El checkpoint publicado corresponde a la semilla de optimizador 17, fijada antes de observar resultados como adaptador canonico del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `openai/gpt-oss-20b`) + adaptador LoRA de atencion (PEFT) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el base es de 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion (la evaluacion usa 4096 tokens de prompt + 2048 generados) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16 nativo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0-weights-with-halo-template (etiquetada como "other") |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `openai/gpt-oss-20b` (revision `6cee5e81ee83917806bbde320786a8fb61efebee`) con un LoRA de atencion de rango 16 y alpha 32, tasa de aprendizaje 0.0001, una epoca, batch 1, acumulacion de gradientes 8 y 90 actualizaciones por semilla de optimizador. El entrenamiento se ejecuta en una GPU H200 por trabajo, en BF16 nativo, con atencion eager, "live frozen sinks", sin packing, supervision de finalizacion de canal final y prefill Harmony final.

El conjunto de datos es sintetico: 160 preguntas agrupadas en 40 familias ficticias, presentadas en 480 formatos (tres presentaciones por pregunta). La tarea exige preservar proveedor, GPU/VRAM, region, contrato, unidad de facturacion y elegibilidad temporal, y responder con citas textuales de la evidencia aportada o abstenerse. La inferencia es greedy, con 4096 tokens de prompt mas 2048 generados y 120 segundos por peticion, sin reparacion de JSON ni truncado de fuente. Se publican tres semillas de optimizador (17, 29 y 43) con hashes SHA256 de los pesos; la semilla 17 es el adaptador canonico fijado antes de los resultados.

## Capacidades

- Generacion de texto con formato JSON estructurado (esquema, decision y valores) sobre evidencia suministrada.
- Grounding de evidencia: cita fragmentos textuales de las fuentes aportadas en el prompt.
- Abstenerse cuando la evidencia no permite responder (abstention controlada).
- Preservacion de campos estructurados: proveedor, GPU/VRAM, region, contrato, unidad de facturacion y elegibilidad temporal.
- Capacidad multilingue: no disponible (no se documenta).
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (la tarea es de un solo paso).
- Vision, audio y modo thinking: no disponible.

## Casos de uso

- Extraccion de campos estructurados en contratos de alquiler de GPU: el adaptador recibe el texto del contrato y devuelve un JSON con proveedor, VRAM, region y unidad de facturacion, citando el fragmento exacto que respalda cada campo.
- Verificacion de elegibilidad temporal en ofertas de cloud: dado el contrato y una fecha de consulta, el modelo responde si la oferta es elegible citando la clausula correspondiente o se abstiene si no hay evidencia.
- Atencion al cliente sobre catalogo de GPU: el modelo responde a preguntas del usuario citando la ficha del proveedor suministrada, y se abstiene cuando la ficha no cubre la pregunta, reduciendo respuestas inventadas.
- Auditoria de respuestas generadas: se usa como capa de grounding para comprobar que cada afirmacion de un sistema mayor esta respaldada por una cita textual del documento fuente.
- Generacion de informes de comparacion de proveedores: a partir de varias fichas suministradas, produce un resumen estructurado con citas por campo, sin introducir datos de mercado no aportados.
- Filtrado previo en pipelines de datos: descarta respuestas no soportadas por la evidencia antes de publicarlas en un sistema downstream, gracias a su capacidad de abstenerse.
- Prototipado de evaluacion de grounding: sirve como referencia metodologica para construir benchmarks de abstencion y citacion en dominios estructurados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto sintetico controlado (480 presentaciones, 40 familias ficticias):

| Semilla | Base (exitos) | SFT (exitos) | Grounding balanceado SFT | Ganancia pareada |
|---|---:|---:|---:|---:|
| 17 | 374/480 | 458/480 | 95,42 % | +17,50 pp |
| 29 | 374/480 | 469/480 | 97,71 % | +19,79 pp |
| 43 | 374/480 | 453/480 | 94,38 % | +16,46 pp |

Media de los tres checkpoints fijos: 77,92 % antes de SFT y 95,83 % despues; ganancia pareada de 17,92 pp con intervalo bootstrap del 95 % de [11,46; 24,38] pp (40 familias, 10.000 remuestreos, semilla 20261207).

Controles congelados: reglas 100 %, abstenerse siempre 50 %, responder el primer registro 17,5 %, base nativo con two-shot fijo 65,21 %.

Transferencia (semilla 17, 20 familias nuevas y 20 formatos narrativos): 172/240 (71,67 %) antes de SFT y 194/240 (80,83 %) despues; intervalo pareado de [−1,25; 19,17] pp, que incluye cero.

Coste de inferencia realizado (tokens generados base/SFT y segundos de evaluacion base/SFT): semilla 17: 23.092/49.952 y 575,0/1721,5 s; semilla 29: 23.092/50.058 y 502,3/1444,2 s; semilla 43: 23.092/49.947 y 540,7/1646,8 s. Exactitud de todas las citas: 100,00 %/99,38 % (17), 100,00 %/100,00 % (29) y 100,00 %/99,38 % (43). Afirmaciones no soportadas: de 50/480 a 9/480, 10/480 y 12/480; abstenciones falsas: de 16/240 a cero.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador es ligero (LoRA rango 16) pero requiere cargar el modelo base `openai/gpt-oss-20b`, lo que en BF16 implica decenas de GB. El autor entrena en una H200 por trabajo.
- GPU recomendadas: H200 (usada en entrenamiento); para inferencia del base se requiere una GPU con memoria suficiente para 20B en BF16 o cuantizado.
- Cabe en GPU de consumo: no confirmado en la informacion; depende de la cuantizacion del base, no documentada.
- Opciones de despliegue: PEFT sobre el base; vLLM, llama.cpp, Ollama o TGI no se documentan para este adaptador.
- Latencia y throughput: la evaluacion reporta 575-1721 s para 480 peticiones con 4096+2048 tokens y 120 s por peticion como limite; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding/abstencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-gpu-evidence-seed17 | LoRA sobre 20B | no disponible | 95,42 % grounding balanceado (sintetico) | apache-2.0-weights-with-halo-template | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | 77,92 % (mismo benchmark) | abierta de OpenAI | Hugging Face |
| Reglas deterministas | n/a | n/a | 100 % en el benchmark | n/a | n/a |
| Base con two-shot fijo | 20B | no disponible | 65,21 % | abierta de OpenAI | Hugging Face |

No se dispone de comparacion con otros adaptadores de grounding de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark es sintetico y ficticio: no contiene precios de mercado reales ni cuerpos de noticias reales; no es un predictor de precios de GPU.
- Un parser solo-mensaje obtiene el 100 % en la gramatica final estructurada, por lo que los adaptadores no demuestran superioridad frente a reglas ni que un LLM sea necesario.
- La transferencia a familias y formatos nuevos no esta establecida: el intervalo pareado incluye cero.
- Se observaron 13 respuestas entrenadas que no eran objetos JSON validos (frente a cero en el base) en el conjunto de transferencia.
- La exactitud de citas suministradas disminuyo en las semillas 17 y 43 (99,38 % frente a 100 %).
- La cobertura de prueba requerida no equivale a precision sobre citas adicionales.
- El diagnostico general de 24 tareas (20 a 21, 22 y 23 aciertos) no certifica preservacion amplia de capacidades.
- No se documentan sesgos, idiomas soportados ni limites de contexto del adaptador.
- Restricciones de licencia: "apache-2.0-weights-with-halo-template" con aviso de terceros en THIRD_PARTY_NOTICES.md; conviene revisar antes de uso comercial.
- El adaptador esta pensado para un dominio muy estrecho; su uso fuera de tareas de grounding sobre evidencia suministrada no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed17
- Aviso de terceros y licencia: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed17/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador semilla 29: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed29
- Adaptador semilla 43: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed43
