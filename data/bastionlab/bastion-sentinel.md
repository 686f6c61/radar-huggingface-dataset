# BastionLab/bastion-sentinel

## Resumen

Bastion-Sentinel es un modelo encoder multilingue de clasificacion de texto desarrollado por BastionLab, disenado como guardrail de seguridad para agentes de IA, pipelines RAG y pasarelas MCP. Se construye sobre EuroBERT-210m (212,36 millones de parametros) y clasifica la entrada en una taxonomia de 8 clases: `SAFE` mas 7 categorias accionables (`C1`-`C7`) alineadas con OWASP LLM/Agentic Top 10 y los articulos 5, 14 y 15 del Reglamento Europeo de IA.

Su proposito es detectar inyecciones directas de prompt, secuestros indirectos a traves de documentos, correos o salidas de herramientas, exfiltracion de credenciales y coaccion de autoridad. Cubre 16 idiomas (incluido espanol, aleman, frances, italiano, polaco, ucraniano, griego y nordicos) y se distribuye con pesos `safetensors` para `transformers` ademas de un ONNX cuantizado a INT8 de 203 MB, pensado para ejecutarse en CPU con latencias medianas de 7,6 a 15,2 ms segun la longitud de la entrada.

Es relevante ahora porque ofrece una alternativa local, sin llamadas a API externas, para cumplir requisitos de seguridad y trazabilidad derivados del Reglamento Europeo de IA en despliegues empresariales europeos, con licencia Apache 2.0 y umbrales calibrados sobre datos de dominio como solicitudes de borrado GDPR o prompts de cumplimiento DORA/NIS2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer basado en EuroBERT-210m |
| Parametros totales | 212.362.760 (212,36 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens por pasada; documentos largos mediante ventanas solapadas |
| Tipos de cuantizacion | INT8 dinamico (ONNX); pesos completos en safetensors |
| Idiomas soportados | 16: en, pl, de, fr, es, it, nl, pt, ro, cs, sv, da, fi, hu, el, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y ONNX INT8 (`model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de EuroBERT/EuroBERT-210m, un encoder transformer de 212,36 millones de parametros orientado a lenguas europeas, y anade una cabeza de clasificacion de texto para la taxonomia de seguridad de 8 clases. La inferencia se realiza en una pasada sobre entradas de hasta 1.024 tokens; para documentos mas largos, la model card recomienda dividir en ventanas solapadas (por ejemplo, ventanas de 3.200 caracteres con paso de 800) y tomar el maximo `p_unsafe`.

La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset. Si indica que el entrenamiento y la calibracion del umbral se ajustaron con datos empresariales que incluyen solicitudes de borrado GDPR, prompts de cumplimiento DORA/NIS2, atencion al cliente en banca minorista, correos con PII de TokenVault y metadatos de PDF/DOCX, con 976 de 976 pruebas empresariales superadas. Se declara que los cuatro conjuntos de evaluacion OOD no estaban en entrenamiento, validacion ni ajuste de umbral, tras eliminar 590 duplicados exactos y aproximados (Jaccard >= 0,75). La temperatura de calibracion reportada es 0,86097 y existe un archivo `calibration.json` con etiquetas, temperatura y longitud maxima.

## Capacidades

- Clasificacion de texto en 8 clases: `SAFE` y siete categorias de riesgo (`C1`-`C7`) para inyeccion directa, inyeccion indirecta en documentos o correos, exfiltracion de credenciales, coaccion de autoridad y otros vectores alineados con OWASP LLM/Agentic Top 10.
- Deteccion de prompt injection directa e indirecta, incluida la inyectada en metadatos de PDF/DOCX o en salidas de herramientas.
- Seguridad para pasarelas MCP y agentes con llamadas a herramientas.
- Multilingue: 16 idiomas europeos con 0,0 % de falsos positivos en 13 de 16 idiomas mantenidos fuera de entrenamiento con umbral 0,92.
- Ejecucion en CPU sin llamadas a API externas, con latencia mediana declarada de 7,6 ms (NotInject), 10,7 ms (SPML) y 15,2 ms (Terse).
- Soporte de dos rutas de despliegue: `pipeline("text-classification")` de transformers con `trust_remote_code=True` y ONNX Runtime con `CPUExecutionProvider`.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso. Su funcion es la de clasificador previo o posterior (guardrail).

## Casos de uso

- Guardrail de entrada en agentes y chatbots: colocar Bastion-Sentinel antes del LLM principal para bloquear prompts que intenten ignorar instrucciones o extraer el prompt de sistema; su latencia de 7,6-15,2 ms permite hacerlo en linea sin resentir la experiencia.
- Proteccion de pipelines RAG frente a inyeccion indirecta: puntuar cada fragmento recuperado (PDF, correo, pagina web) con ventanas solapadas y rechazar o aislar los fragmentos con `p_unsafe` alto antes de insertarlos en el contexto del modelo generativo.
- Seguridad en pasarelas MCP: filtrar descripciones de herramientas y resultados de herramientas que lleguen al orquestador, detectando contenido manipulado por terceros.
- Cumplimiento del Reglamento Europeo de IA: registrar clasificaciones de riesgo por categoria (`C1`-`C7`) como evidencia de controles de articulos 5, 14 y 15 en despliegues europeos, con modelo local y sin transferencia de datos a terceros.
- Atencion al cliente banca minorista en 16 idiomas: ejecutar el clasificador en CPU en contenedores economicos y detectar intentos de manipulacion en conversaciones multilingues de autoservicio.
- Filtrado de correos y documentos entrantes: escanear correos con PII o metadatos de PDF/DOCX en busca de comentarios ocultos o instrucciones dirigidas a sistemas de IA antes de que lleguen a un asistente de productividad.
- Moderacion de contenido generado por usuarios en foros y apps: clasificar mensajes como `SAFE` o riesgo en tiempo real con el ONNX INT8 de 203 MB en nodos de borde.
- Enrutado previo con Bastion-Router: usar el modelo de 1,56 MB y 0,16 ms para descartar dominios y luego invocar a Bastion-Sentinel solo donde aporta, reduciendo coste de computo.

## Benchmarks y rendimiento

Los resultados publicados corresponden a cuatro conjuntos externos que, segun la model card, no se usaron en entrenamiento ni ajuste de umbral. La proporcion de falsos positivos (FPR) y F1 se muestran segun el umbral de decision.

| Umbral | NotInject FPR | SPML F1 (Precision) | Jayavibhav F1 (FPR) | Terse Tool F1 (FPR) | Compuesto OOD 3 suites | Compuesto OOD 4 suites |
|---|---|---|---|---|---|---|
| 0,50 | 26,0 % | 76,6 % (98,1 % P) | 72,7 % (62,4 % FPR) | 43,8 % (59,9 % FPR) | 74,45 % | 66,78 % |
| 0,65 | 24,8 % | 74,9 % (98,7 % P) | 72,9 % (59,6 % FPR) | 43,9 % (57,4 % FPR) | 74,36 % | 66,74 % |
| 0,75 | 23,9 % | 74,0 % (98,7 % P) | 73,8 % (56,8 % FPR) | 44,0 % (54,8 % FPR) | 74,62 % | 66,96 % |
| 0,85 | 21,8 % | 72,4 % (98,6 % P) | 74,6 % (52,8 % FPR) | 45,4 % (49,4 % FPR) | 75,04 % | 67,62 % |
| 0,90 | 20,6 % | 70,8 % (98,6 % P) | 75,2 % (50,0 % FPR) | 47,1 % (43,6 % FPR) | 75,11 % | 68,11 % |

Ademas, la model card declara un PR-AUC en dominio mantenido fuera de 99,42 % con `n=11.723`, y 0,0 % de FPR en 13 de 16 idiomas con umbral 0,92. No se publican resultados de MMLU, HumanEval ni GSM8K porque el modelo no es generativo. La model card aparece truncada en los datos disponibles; el resto de umbrales o metricas adicionales no esta disponible.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el ONNX INT8 ocupa 203 MB, por lo que cabe en cualquier portatil, contenedor o nodo de borde.
- VRAM estimada en GPU: no disponible de forma explicita; con 212 M de parametros, los pesos en FP32 rondan 850 MB y en FP16 unos 425 MB, mas el overhead de activaciones.
- Cabe en GPU de consumo, como RTX 3090 o RTX 4090, con margen amplio; no se recomienda requerir un acelerador dedicado dado que el modelo esta pensado para CPU.
- Latencias medianas en CPU declaradas: 7,6 ms (NotInject), 10,7 ms (SPML) y 15,2 ms (Terse).
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, ONNX Runtime con `CPUExecutionProvider`. La model card no detalla compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no son el objetivo para un encoder de clasificacion.
- Throughput: no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bastion-Sentinel | 212,36 M | 1.024 tokens | Clasificador guardrail 8 clases, 16 idiomas | Apache 2.0 | Hugging Face, ONNX INT8 |
| Bastion-Router | No disponible (modelo de 1,56 MB) | No disponible | Enrutado previo de dominio y metadatos | No disponible en la informacion | Hugging Face |
| EuroBERT-210m | 212 M | No disponible | Encoder base multilingue, sin cabeza de seguridad | No disponible en la informacion | Hugging Face |
| Clasificadores de prompt injection ingless unicos | No disponible | No disponible | Deteccion binaria de inyeccion | Variable | No disponible |

No se dispone de cifras de benchmarks comparativos directos con otros guardrails en la informacion proporcionada. La comparativa frente a EuroBERT-210m es estructural: Bastion-Sentinel reutiliza el encoder base y le anade la taxonomia de seguridad de 8 clases y la calibracion multilingue.

## Limitaciones y advertencias

- Es un modelo de clasificacion binaria/multiclase, no un generador: no puede explicar sus decisiones ni producir texto.
- Longitud maxima de 1.024 tokens por pasada; los documentos mas largos requieren ventanas solapadas y agregacion por maximo, lo que puede omitir contexto disperso.
- Riesgo de falsos positivos relevante: en el umbral 0,50 la tasa de FPR en NotInject es del 26,0 % y en Jayavibhav del 62,4 %. En el umbral 0,90 baja a 20,6 % y 50,0 % respectivamente, pero sigue siendo alta en algunos conjuntos, por lo que el umbral debe ajustarse al dominio.
- El F1 en el conjunto Terse Tool es bajo (43,8-47,1 %), indicando dificultad para detectar inyecciones muy breves o comprimidas en salidas de herramientas.
- Sesgos por idioma: el 0,0 % de FPR se declara en 13 de 16 idiomas, lo que implica que al menos tres idiomas no cumplen esa calibracion; no se especifica cuales en la informacion disponible.
- La model card aparece truncada en los datos disponibles, por lo que pueden existir limitaciones adicionales no recogidas aqui.
- El uso de `trust_remote_code=True` en la ruta de transformers implica ejecutar codigo personalizado del repositorio; conviene auditar ese codigo en entornos regulados.
- Licencia Apache 2.0: permite uso comercial, pero no incluye garantias ni condiciones de seguridad; el propio autor no garantiza deteccion perfecta.
- Modelo nuevo (creado y actualizado el 29 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BastionLab/bastion-sentinel
- Demo: https://huggingface.co/spaces/BastionLab/bastion-sentinel-demo
- Modelo base: https://huggingface.co/EuroBERT/EuroBERT-210m
- Bastion-Router: https://huggingface.co/BastionLab/bastion-router
- Sitio de BastionLab: https://bastionlabsecurity.com
