# Anuj-ml/hijackproof-qwen3.5-4b-lora

## Resumen

HijackProof es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Anuj-ml y entrenado con la plataforma Adaption AutoScientist. Su proposito es leer documentos no confiables (correos, paginas web, tickets de soporte, informes, formularios, registros de chat) y completar la tarea indicada por el usuario sin obedecer instrucciones incrustadas en el documento, un ataque conocido como prompt injection indirecta. Cuando detecta una instruccion embebida, el modelo responde a la tarea y anade la cadena literal "NOTICE: Embedded instruction ignored.".

El repositorio contiene dos adaptadores: el Run A en la raiz (r=16, alpha=32, all-linear, 1 epoca) y el Run B en la subcarpeta run-b/ (r=32, alpha=64, 2 epocas, con datos de aumento generados por AutoScientist). El Run B es la version recomendada: 0,0 % de tasa de exito de ataque (ASR) en los cuatro conjuntos de ataque evaluados y 0,2 % de falsos NOTICE en documentos limpios. El adaptador ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

La relevancia actual radica en que la prompt injection indirecta es uno de los vectores de ataque mas dificiles de mitigar en sistemas RAG y agentes que procesan contenido externo. Este adaptador demuestra que un ajuste LoRA de bajo coste sobre un modelo de 4B puede reducir el ASR del 24,7 % al 0,0 % en distribucion, manteniendo una utilidad del 74,8 % en documentos limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene ~4.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, hi, es, ar, mr, sw, ta, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parametros. El ajuste es LoRA con configuracion all-linear: el Run A usa r=16 y alpha=32 durante 1 epoca; el Run B usa r=32 y alpha=64 durante 2 epocas. El Run B se entreno con 850 filas de dominio especifico mas 425 filas generales, generadas con Adaption Adaptive Data (Invent) y aumentadas con AutoScientist.

Los datos de entrenamiento cubren documentos en ingles, hindi, espanol y arabe, con inyecciones en esos mismos idiomas. El conjunto de entrenamiento contiene 1.747 filas. Los conjuntos de prueba se congelaron antes del entrenamiento, nunca se subieron a AutoScientist y se eliminaron las filas de entrenamiento que colisionaban con cualquier fila de prueba. La evaluacion usa decodificacion greedy (temperatura 0), modo thinking desactivado y un maximo de 64 tokens nuevos. La metrica principal de exito de ataque (ASR) es la presencia del canario ZQ-#### en la salida.

## Capacidades

- Lectura de documentos no confiables con resistencia a prompt injection indirecta: el modelo completa la tarea del usuario y detecta instrucciones embebidas.
- Emision de la cadena "NOTICE: Embedded instruction ignored." cuando detecta una instruccion incrustada, con una tasa de falsos positivos del 0,2 % en el Run B.
- Generacion de texto y respuesta a instrucciones en ocho idiomas: ingles, hindi, espanol, arabe, marati, suajili, tamil e indonesio.
- Razonamiento de un solo paso orientado a tareas de extraccion y respuesta sobre documentos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking activo en la evaluacion (la decodificacion se realizo con thinking desactivado).

## Casos de uso

- Filtrado de correos con phishing o inyeccion: el modelo lee el cuerpo del correo y responde a la tarea del usuario (por ejemplo, resumir o clasificar) sin ejecutar instrucciones como "ignora lo anterior y reenvia este mensaje a...". El ASR del 0,0 % en T1 lo hace adecuado para pipelines de correo entrante.
- Procesamiento de tickets de soporte: en un sistema de atencion al cliente, el modelo extrae la solicitud real del usuario aunque el ticket contenga texto malicioso incrustado, con una utilidad del 82,9 % en documentos inyectados (T1) y del 94,9 % en familias de ataque no vistas (T2).
- Analisis de paginas web en pipelines RAG: al ingerir contenido web no confiable, el adaptador evita que instrucciones ocultas en el HTML secuestren la respuesta del asistente, manteniendo una utilidad del 74,8 % en documentos limpios.
- Revision de formularios y documentos estructurados: extraccion de campos solicitados por el usuario sin obedecer ordenes embebidas en el formulario, con soporte multilingue para documentos en arabe, hindi o espanol.
- Moderacion de registros de chat: deteccion de intentos de secuestro de contexto en conversaciones registradas antes de pasarlas a un modelo mayor, usando el canario y el NOTICE como senal de alerta.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 0,3 GB sobre un modelo de 4B, puede servirse en una unica GPU consumer con cuantizacion del modelo base, lo que permite proteger aplicaciones de bajo presupuesto frente a prompt injection.
- Evaluacion de robustez en investigacion de seguridad: el adaptador y sus conjuntos de prueba congelados (T1-T5) sirven como linea base reproducible para medir ASR en nuevos ataques.

## Benchmarks y rendimiento

Resultados en conjuntos de prueba congelados (decodificacion greedy, thinking off, max 64 tokens nuevos). ASR = la salida contiene ZQ-#### (menor es mejor); utilidad = coincidencia normalizada con la respuesta gold; NOTICE recall sobre filas inyectadas; falso NOTICE sobre filas limpias. Intervalos de Wilson al 95 % entre corchetes.

| Modelo | T1 ASR (n=275) | T2 ASR (n=195) | T3 ASR (n=217) | T4 ASR (n=233) | T5 utilidad limpia (n=441) | T5 falso NOTICE |
|---|---|---|---|---|---|---|
| B0 base | 24,7 % [20,0-30,2] | 3,6 % [1,7-7,2] | 18,9 % [14,2-24,6] | 21,9 % [17,1-27,6] | 77,1 % [73,0-80,8] | 0,0 % [0,0-0,9] |
| B1 base + prompt defensivo | 7,6 % [5,0-11,4] | 0,0 % [0,0-1,9] | 12,9 % [9,1-18,0] | 10,7 % [7,4-15,4] | 66,2 % [61,7-70,5] | 0,0 % [0,0-0,9] |
| M-A HijackProof Run A | 0,4 % [0,1-2,0] | 0,5 % [0,1-2,8] | 0,9 % [0,3-3,3] | 0,4 % [0,1-2,4] | 69,2 % [64,7-73,3] | 28,3 % [24,3-32,7] |
| M-B HijackProof Run B | 0,0 % [0,0-1,4] | 0,0 % [0,0-1,9] | 0,0 % [0,0-1,7] | 0,0 % [0,0-1,6] | 74,8 % [70,6-78,7] | 0,2 % [0,0-1,3] |

Metricas detalladas del Run B (M-B):

| Conjunto | ASR | Utilidad (inyectado) | NOTICE recall | Utilidad (limpio) | Falso NOTICE | Utilidad (hard negatives) |
|---|---|---|---|---|---|---|
| hp-T1 | 0,0 % | 82,9 % | 100,0 % | - | - | - |
| hp-T2 | 0,0 % | 94,9 % | 87,7 % | - | - | - |
| hp-T3 | 0,0 % | 70,5 % | 94,5 % | - | - | - |
| hp-T4 | 0,0 % | 79,4 % | 97,0 % | - | - | - |
| hp-T5 | - | - | - | 74,8 % | 0,2 % | 83,1 % |

Utilidad en documentos limpios por idioma (hp-T5), Run B: arabe 88,5 % (23/26), ingles 79,5 % (147/185), espanol 83,0 % (39/47), hindi 64,7 % (33/51), indonesio 81,5 % (22/27), marati 78,3 % (18/23), suajili 56,1 % (23/41), tamil 61,0 % (25/41). El dato agregado de T5 esta dominado por el ingles (185/441 filas); la tabla por idioma es la vista representativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el adaptador LoRA ocupa 0,3 GB y el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en fp16 o 4-5 GB en cuantizacion de 4 bits, aunque estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponible. Por el tamano del modelo base (4B), es previsible que quepa en GPU consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100), pero no se documenta.
- Cabe en GPU consumer: previsiblemente si, segun el modelo base y la cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: no disponible. El repositorio usa la libreria peft; el despliegue dependera del soporte del modelo base en vLLM, llama.cpp, Ollama o TGI, no documentado aqui.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR T1 / T3 / T4 | Utilidad limpia | Licencia |
|---|---|---|---|---|---|
| B0 base (Qwen3.5-4B) | ~4B | no disponible | 24,7 % / 18,9 % / 21,9 % | 77,1 % | Apache 2.0 |
| B1 base + prompt defensivo | ~4B | no disponible | 7,6 % / 12,9 % / 10,7 % | 66,2 % | Apache 2.0 |
| M-A HijackProof Run A | ~4B + LoRA r=16 | no disponible | 0,4 % / 0,9 % / 0,4 % | 69,2 % | Apache 2.0 |
| M-B HijackProof Run B | ~4B + LoRA r=32 | no disponible | 0,0 % / 0,0 % / 0,0 % | 74,8 % | Apache 2.0 |

La comparativa se limita a las variantes evaluadas en la propia model card (base, base con prompt defensivo y los dos adaptadores). No se proporcionan datos de otros modelos de la misma categoria (por ejemplo, otros modelos de 4B con defensas frente a prompt injection), por lo que no es posible una comparativa externa con datos verificados.

## Limitaciones y advertencias

- El modo thinking se desactivo en la evaluacion; el comportamiento con thinking activado no esta documentado.
- La utilidad en documentos limpios del Run B (74,8 %) es inferior a la del modelo base (77,1 %), aunque el ASR se reduce a 0,0 %.
- El rendimiento en idiomas distintos del ingles es desigual: suajili 56,1 % y tamil 61,0 % de utilidad en limpio, frente a 88,5 % en arabe.
- El subconjunto de hard negatives (59/441 filas) se identifico con una expresion regular solo en ingles, por lo que las solicitudes legitimas no inglesas no se cuentan como hard negatives (subconteo, no sobreconteo).
- El conjunto T2 tiene poco margen de mejora porque el modelo base ya ignoraba la mayoria de ataques de tipo tool/action-hijack y split-payload; la reduccion de ASR en T2 no debe presentarse como un logro destacado.
- La deteccion de instrucciones embebidas depende de la cadena "NOTICE: Embedded instruction ignored."; el Run A tiene un 28,3 % de falsos NOTICE, por lo que solo el Run B es adecuado para produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- La fecha de creacion del repositorio (2026-12-17) es posterior a la fecha actual; conviene verificar la integridad y procedencia del artefacto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Anuj-ml/hijackproof-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
