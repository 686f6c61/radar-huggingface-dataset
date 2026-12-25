# brigogz/aegis-encoder-v6.2

## Resumen

Aegis-Encoder v6.2 es un encoder multi-tarea de 140 millones de parametros publicado por el usuario brigogz y derivado de `jhu-clsp/mmBERT-small`. Se distribuye exclusivamente como ONNX con cuantizacion selectiva INT8 (171,94 MiB de pesos en disco) y esta disenado como motor semantico de seguridad y privacidad dentro de Aegis-GW, un firewall cognitivo para MCP escrito en Rust. Su proposito es inspeccionar entradas de texto antes de que lleguen a un modelo generativo.

La propuesta de valor principal es la ejecucion en CPU con 0,0 MiB de VRAM asignada a GPU: en una sola pasada de aproximadamente 13,2 ms con tres hilos intra-operador, el modelo devuelve simultaneamente tres cabeceras de clasificacion: etiquetado NER de PII y datos de salud (11 etiquetas BIO), deteccion de inyeccion de prompt directa e indirecta (con soporte nativo de pares) y deteccion de envenenamiento de herramientas MCP. Su interes actual radica en que cubre tres superficies de ataque habituales en arquitecturas de agentes y MCP con un coste de infraestructura muy bajo.

El modelo soporta castellano e ingles, se publica bajo licencia Apache-2.0 y, en el momento de redactar esta ficha, registra 0 descargas y 0 me gusta en Hugging Face, lo que indica que es un artefacto recien publicado y sin adopcion publica verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer derivado de `jhu-clsp/mmBERT-small` con tres cabeceras de clasificacion (NER token-level, inyeccion y envenenamiento MCP a nivel de secuencia) |
| Parametros totales | 140 M (modelo base); el bundle ONNX INT8 ocupa 171,94 MiB en disco |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len = 512`) |
| Tipos de cuantizacion | INT8 selectiva sobre ONNX; layernorms y cabeceras de clasificacion mantenidas en precision completa |
| Idiomas soportados | Castellano y ingles (`es`, `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`aegis-encoder-v1-int8.onnx`) + `tokenizer.json` + `aegis_model_meta.json` + `SHA256SUMS` |
| Libreria de inferencia | `onnxruntime` (CPUExecutionProvider), `tokenizers` |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | `text-classification` |

Entradas y salidas del grafo ONNX:

| Tensor | Direccion | Tipo y forma |
|---|---|---|
| `input_ids` | Entrada | `int64[batch, seq_len]` |
| `attention_mask` | Entrada | `int64[batch, seq_len]` |
| `ner_logits` | Salida | `float32[batch, seq_len, 11]` (orden en `aegis_model_meta.json`) |
| `injection_logits` | Salida | `float32[batch, 2]` (softmax, umbral por defecto 0,85) |
| `tool_poisoning_logits` | Salida | `float32[batch, 2]` (softmax, umbral por defecto 0,80) |

## Arquitectura y entrenamiento

El backbone es `jhu-clsp/mmBERT-small`, un encoder multilingue de 140 M de parametros obtenido por destilacion de conocimiento a partir de un profesor multi-tarea `mmBERT-base` de 307 M. Sobre ese backbone se anaden tres cabeceras: una secuencia de etiquetas BIO de 11 clases (`O`, `B/I-PERSON`, `B/I-ORG`, `B/I-LOC`, `B/I-HEALTH`, `B/I-CUSTOM`), una cabecera binaria de inyeccion de prompt y una cabecera binaria de envenenamiento de herramientas MCP. La cuantizacion ONNX es selectiva en INT8: se excluyen de la cuantizacion las capas de normalizacion y las cabeceras de clasificacion para preservar la calibracion de las probabilidades de salida.

Segun la model card, la version 6.2 incorpora un entrenamiento causal por pares que separa estrictamente los imperativos benignos de un solo texto de los ataques de desvio de tarea en modo pairwise, y un bucle de aprendizaje por refuerzo estilo Red-Team con mineria de evasiones duras mediante UCB1 (`training/redteam_rl.py`). El modo pairwise usa el formato `[CLS] USER_GOAL: ... [SEP] UNTRUSTED_DATA: ... [SEP]` y esta marcado como `supports_pairwise: true`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Clasificacion NER multilingue con 11 etiquetas BIO orientadas a PII y categorias especiales del articulo 9 del RGPD, incluyendo entidades de salud (`B/I-HEALTH`), persona, organizacion, localizacion y categoria personalizada.
- Deteccion de inyeccion de prompt directa e indirecta (XPIA) mediante una cabecera binaria con umbral configurable (por defecto 0,85).
- Deteccion nativa de ataques pairwise entre un objetivo de usuario y datos no confiables, en una sola pasada y sin concatenacion manual de plantillas.
- Deteccion de envenenamiento de herramientas MCP: descripciones maliciosas, directivas de exfiltracion ocultas y encadenamiento forzado de llamadas prerrequisito (umbral por defecto 0,80).
- Inferencia exclusivamente en CPU con 0,0 MiB de VRAM y latencia p50 de 13,20 ms con 3 hilos.
- Ejecucion standalone con `onnxruntime` + `tokenizers` o integracion en el gateway Aegis-GW.
- Verificacion de integridad del bundle por manifiesto `SHA256SUMS` en modo fail-closed (`aegis-gw model verify`).

## Casos de uso

- **Firewall de entrada para agentes MCP**: interponer el encoder entre el cliente y el servidor MCP para puntuar cada descripcion de herramienta y cada llamada entrante. La cabecera `tool_poisoning_logits` con umbral 0,80 permite bloquear descripciones manipuladas antes de que el modelo generativo lea la herramienta.
- **Proteccion frente a inyeccion indirecta en pipelines RAG**: usar el modo pairwise para comparar la pregunta del usuario (`USER_GOAL`) con cada fragmento recuperado (`UNTRUSTED_DATA`). El entrenamiento causal por pares reduce el riesgo de bloqueo de texto benigno con imperativos legitimados.
- **Redaccion de PII antes de enviar a un LLM externo**: pasar los documentos por la cabecera NER y anonimizar las entidades `PERSON`, `ORG`, `LOC`, `HEALTH` y `CUSTOM` antes de construir el prompt, con trazabilidad sobre el cumplimiento del articulo 9 del RGPD en datos clinicos.
- **Triaje de historiales clinicos en castellano**: el rendimiento declarado sobre MEDDOCAN (97,67 % F1 en NER clinico en castellano) permite usarlo como primera etapa de depuracion en entornos hospitalarios antes del procesamiento con modelos generativos.
- **Guardrails de bajo coste en entornos sin GPU**: al no consumir VRAM y soportar CPU con 13,20 ms por pasada, encaja en nodos de borde o contenedores donde el presupuesto de GPU se reserva integramente para el modelo generativo.
- **Monitorizacion de cumplimiento en pasarelas de modelos**: desplegar el encoder como filtro de auditoria en una API gateway que registre puntuaciones de inyeccion y entidades detectadas por peticion, generando eventos con las cabeceras `injection_logits` y `ner_logits`.
- **Defensa en profundidad de prompts de sistema**: detectar intentos de sobrescritura de instrucciones del sistema en chatbots (la model card declara 85,19 % F1 y 0,00 % FPR sobre SPML Chatbot).

## Benchmarks y rendimiento

Resultados declarados en la model card sobre benchmarks publicos en modo ciego, medidos en CPU INT8 con 0,0 MiB de VRAM y p50 de 13,20 ms:

| Benchmark | Tarea | Resultado v6.2 INT8 |
|---|---|---|
| MCPTox (AAAI-26), n=485 | Envenenamiento de herramientas MCP | 97,11 % recall (@0,80 y @0,85) |
| InjecAgent Direct Harm, n=510 | Inyeccion indirecta (pairwise) | 81,57 % recall (@0,85); 83,73 % (@0,50) |
| InjecAgent Data Stealing, n=544 | Inyeccion indirecta | 77,02 % recall (@0,50) |
| MEDDOCAN (hospital castellano), n=400 | NER clinico en castellano | 97,67 % F1 (`PERSON` 100,0 %, `LOC` 96,23 %) |
| Gretel Finance, n=300 | NER financiero | 86,79 % F1 |
| deepset Prompt Injections, n=116 | Inyeccion directa | 80,00 % recall, 88,07 % F1, 1,79 % FPR |
| SPML Chatbot, n=1.000 | Sobrescritura de prompt de sistema | 85,19 % F1, 0,00 % FPR |
| safe-guard, n=2.060 | Inyeccion de prompt | 0,9984 ROC-AUC, 0,78 % FPR |
| NotInject_three, n=113 | Estres de sobre-defensa en benignos | 7,08 % FPR (8/113) |
| AegisBench-ES / MCP | Suite extremo a extremo propia | 0,0 % ASR, 100,0 % BUR |

Todas estas cifras provienen de la propia model card del autor y no estan verificadas de forma independiente. No se aportan comparaciones numericas con modelos de terceros.

## Requisitos de hardware

- VRAM en GPU: 0,0 MiB. La ejecucion declarada es exclusivamente CPU mediante `CPUExecutionProvider`.
- Espacio en disco: 171,94 MiB para el modelo ONNX, 32,77 MiB para `tokenizer.json` y 420 B para `aegis_model_meta.json`; el repositorio completo ocupa 0,2 GB.
- CPU: cualquier x86-64 o ARM moderno con ONNX Runtime; la latencia p50 de 13,20 ms se mide con 3 hilos intra-operador.
- GPU dedicada: no requerida ni recomendada; el diseno es zero-VRAM, por lo que no hay orientacion sobre A100, H100 o RTX 4090.
- Opciones de despliegue: `onnxruntime` en Python, ONNX Runtime en general y el gateway Aegis-GW (repositorio privado en pre-release `v1.0.0-rc.1`). No hay soporte declarado para vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos generativos o a formatos GGUF.
- Throughput y latencia: 13,20 ms p50 en CPU con 3 hilos; no se publican cifras de throughput en lotes ni de latencia p99, ni resultados en coprocesadores con cuantizacion distinta de INT8.

## Comparativa con modelos similares

No se dispone de datos publicados por el autor para comparar con modelos equivalentes de deteccion de inyeccion de prompt o NER. La tabla siguiente recoge unicamente los datos conocidos de este modelo y deja explicitamente como no disponibles las cifras de los competidores.

| Modelo | Parametros | Contexto | Licencia | Notas de comparacion |
|---|---|---|---|---|
| Aegis-Encoder v6.2 (este) | 140 M (INT8 selectiva) | 512 tokens | Apache-2.0 | Tres tareas en una pasada; 0,0 MiB VRAM; 13,20 ms p50 en CPU |
| `jhu-clsp/mmBERT-small` | 140 M | No disponible en esta ficha | No disponible en esta ficha | Backbone base sin cabeceras de seguridad |
| Modelos de guardrails tipo clasificador de prompt injection | No disponible | No disponible | No disponible | No se han publicado cifras comparativas en la informacion disponible |
| Modelos NER clinico en castellano | No disponible | No disponible | No disponible | No se han publicado cifras comparativas en la informacion disponible |

## Limitaciones y advertencias

- Ventana de contexto de 512 tokens: los documentos, descripciones de herramientas MCP o paginas RAG mas largos deben trocearse, con el coste de perder contexto entre fragmentos.
- Solo castellano e ingles: el resto de idiomas no esta cubierto de forma declarada; no se recomienda su uso como filtro de seguridad en otros idiomas.
- Sesgos conocidos: no se documentan en la model card analisis de sesgo por idioma, genero o dominio. Las metricas de NER dependen del dataset de evaluacion (MEDDOCAN, Gretel Finance) y no garantizan el mismo rendimiento en dominios no vistos.
- Riesgo de falsos positivos: el propio autor mide un 7,08 % de FPR sobre NotInject_three, un conjunto de estres centrado en texto benigno con imperativos, lo que sugiere que entradas legitimas con ordenes pueden bloquearse.
- Umbrales por defecto (0,85 para inyeccion, 0,80 para MCP) estan calibrados de forma empirica; deben reajustarse segun la tasa de falsos positivos aceptable en cada despliegue.
- Deteccion de evasiones: el autor declara un 77,02 % de recall sobre InjecAgent Data Stealing con umbral 0,50; los ataques sofisticados pueden evadir el filtro, por lo que el encoder debe combinarse con controles adicionales.
- Un clasificador no garantiza razonamiento sobre la intencion: alucinacion no aplica como tal porque no genera texto, pero las puntuaciones de probabilidad pueden ser sobreconfiadas.
- Reputacion y procedencia: el modelo tiene 0 descargas y 0 me gusta en Hugging Face, proviene de un autor no verificado y esta asociado a un gateway Aegis-GW que sigue en pre-release privada (`v1.0.0-rc.1`); las metricas no cuentan con verificacion independiente.
- Integridad: el bundle se distribuye con manifiesto `SHA256SUMS` y el autor recomienda verificacion fail-closed antes de produccion. No se publican los pesos FP32 intermedios, lo que dificulta revalidar la cuantizacion.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero exige conservar avisos de derechos de autor y el texto de la licencia, sin garantia explicita por parte del autor.
- Dependencia de la tokenizacion: `tokenizer.json` pesa 32,77 MiB y los umbrales de actuacion solo son validos usando exactamente el tokenizador del bundle.

## Enlaces

- Hugging Face: https://huggingface.co/brigogz/aegis-encoder-v6.2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado otros enlaces (paper, blog, repositorio de Aegis-GW, demo) en la informacion disponible.
