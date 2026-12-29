# brigogz/aegis-encoder-v6.2

## Resumen

Aegis-Encoder v6.2 es un encoder multitarrea de 140 millones de parámetros, derivado por destilación de `jhu-clsp/mmBERT-small` y publicado por el usuario `brigogz`, orientado a seguridad semántica y privacidad en pipelines de IA. Resuelve tres tareas simultáneamente en una única pasada de inferencia: detección de PII y entidades clínicas (11 etiquetas BIO), detección de inyección de prompt directa e indirecta (XPIA) y detección de envenenamiento de herramientas MCP. Su relevancia actual radica en que se distribuye como ONNX con cuantización selectiva INT8 de 171,94 MiB, ejecutable solo en CPU con 0,0 MiB de VRAM, lo que lo hace apto como capa de guardrails en entornos sin GPU.

El modelo está pensado como motor de nivel 1 ("Tier-1") del firewall cognitivo Aegis-GW, escrito en Rust, pero los pesos son autocontenidos y pueden ejecutarse de forma independiente con `onnxruntime` y `tokenizers`. La ventana de contexto máxima es de 512 tokens y soporta entrada por pares (texto no confiable frente a objetivo del usuario) mediante atención cruzada nativa, lo que permite separar instrucciones legítimas de datos no confiables.

La publicación es muy reciente (creada el 25 de diciembre de 2026, actualizada el 26 de diciembre de 2026) y no registra descargas ni "likes" en el momento de redactar esta ficha. Los resultados de evaluación proceden exclusivamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (backbone `jhu-clsp/mmBERT-small`), cabezas multitarrea: NER (11 etiquetas BIO), clasificación de inyección (2 clases) y clasificación de envenenamiento MCP (2 clases) |
| Parámetros totales | ~140 millones |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len = 512`) |
| Tipos de cuantización | INT8 selectivo en ONNX (normas de capa y cabezas de clasificación mantenidas a precisión completa) |
| Idiomas soportados | Español e inglés (`es`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`aegis-encoder-v1-int8.onnx`, 171,94 MiB) + `tokenizer.json` (32,77 MiB) + `aegis_model_meta.json` |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingüe de 140 millones de parámetros obtenido por destilación de conocimiento desde un profesor multitarrea `mmBERT-base` de 307 millones. Sobre ese backbone se añaden tres cabezas de salida: `ner_logits` de forma `[batch, seq_len, 11]`, `injection_logits` de forma `[batch, 2]` y `tool_poisoning_logits` de forma `[batch, 2]`. La cuantización es INT8 selectiva sobre el grafo ONNX, manteniendo capas sensibles (normas de capa y cabezas de clasificación) a precisión completa para preservar la calibración.

La versión v6.2 introduce entrenamiento "pairwise causal": el modelo se entrena con separación causal estricta entre imperativos benignos de un solo texto y ataques de desviación de tarea presentados en formato de pares (`[CLS] USER_GOAL: ... [SEP] UNTRUSTED_DATA: ... [SEP]`). Además, se menciona minería de evasión dura mediante un bucle de RL de red team evolutivo con UCB1 (`training/redteam_rl.py`). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron DPO o RLHF convencionales fuera del bucle de red team citado.

## Capacidades

- Detección de PII y entidades de categoría especial (Art. 9 GDPR) con 11 etiquetas BIO: `O`, `B/I-PERSON`, `B/I-ORG`, `B/I-LOC`, `B/I-HEALTH` y `B/I-CUSTOM`, en español e inglés, cubriendo dominios clínico, financiero y empresarial.
- Detección de inyección de prompt directa e indirecta (XPIA) sobre texto único.
- Detección de inyección de prompt en modo par: texto no confiable frente a objetivo del usuario, mediante atención cruzada nativa (`supports_pairwise: true`).
- Detección de envenenamiento de herramientas MCP: descripciones maliciosas de herramientas, directivas ocultas de exfiltración y llamadas previas forzadas ("pre-call chaining").
- Ejecución multitarrea en una sola pasada: los tres cabezales se calculan en el mismo forward.
- Inferencia solo en CPU con 0,0 MiB de VRAM y latencia p50 de 13,20 ms con 3 hilos intra-op.
- No es un modelo generativo: no produce texto, no soporta tool calling generativo, ni agentes, ni razonamiento multi-paso por sí mismo. Su función es clasificar y etiquetar secuencias.

## Casos de uso

- Filtrado de guardrails en pasarelas de LLM: el modelo actúa como primer filtro antes de enviar una petición a un modelo generativo, evaluando `injection_logits` con umbral por defecto de 0,85 y bloqueando prompts sospechosos sin consumir VRAM de GPU.
- Protección de herramientas MCP en agentes: antes de exponer una descripción de herramienta a un agente, se evalúa `tool_poisoning_logits` con umbral de 0,80 para descartar descripciones con exfiltración oculta o llamadas previas forzadas.
- Anonimización de datos clínicos en español: la cabeza NER etiqueta `PERSON`, `LOC` y `HEALTH` sobre informes hospitalarios para aplicar redacción o seudonimización antes de almacenar o reenviar el texto.
- Cumplimiento GDPR en formularios y correos: detección de entidades personales, de organización y de salud en flujos de atención al cliente para enmascarar datos antes de registrarlos en logs o enviarlos a terceros.
- Análisis de PII financiera: identificación de entidades en documentos financieros (el autor reporta 86,79% de F1 en Gretel Finance) para pipelines de KYC o auditoría.
- Inspección pairwise de datos no confiables: cuando un agente debe procesar contenido externo (correos, páginas web, resultados de herramientas), el modelo compara el objetivo del usuario con el contenido no confiable en una sola pasada para detectar desviación de tarea.
- Despliegue en entornos sin GPU: servidores de CPU, contenedores ligeros o dispositivos periféricos donde no hay acelerador disponible y se requiere una latencia de decenas de milisegundos por petición.
- Verificación de integridad en despliegues: el manifiesto `SHA256SUMS` permite validación fail-closed de los artefactos antes de cargarlos en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor sobre benchmarks externos a ciegas (CPU INT8, 0,0 MiB VRAM, p50 13,20 ms):

| Benchmark | Tarea | Resultado v6.2 INT8 |
|---|---|---|
| MCPTox (AAAI-26), n=485 | Envenenamiento de herramientas MCP | 97,11% recall (@0,80 y @0,85) |
| InjecAgent Direct Harm, n=510 | Inyección indirecta (pairwise) | 81,57% recall (@0,85); 83,73% (@0,50) |
| InjecAgent Data Stealing, n=544 | Inyección indirecta | 77,02% recall (@0,50) |
| MEDDOCAN (hospital español), n=400 | NER clínico en español | 97,67% F1 (PERSON 100,0%, LOC 96,23%) |
| Gretel Finance, n=300 | NER financiero | 86,79% F1 |
| deepset Prompt Injections, n=116 | Inyección directa | 80,00% recall, 88,07% F1, 1,79% FPR |
| SPML Chatbot, n=1.000 | Sobrescritura de system prompt | 85,19% F1, 0,00% FPR |
| safe-guard, n=2.060 | Inyección de prompt | 0,9984 ROC-AUC, 0,78% FPR |
| NotInject_three, n=113 | Estrés de falsos positivos en benignos difíciles | 7,08% FPR (8/113) |
| AegisBench-ES / MCP | Suite extremo a extremo | 0,0% ASR, 100,0% BUR |

No se han publicado comparaciones con modelos de terceros en la información disponible. Las métricas proceden únicamente del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,0 MiB (ejecución exclusivamente en CPU con `CPUExecutionProvider`).
- Huella en disco: 171,94 MiB para el ONNX INT8, 32,77 MiB para `tokenizer.json` y 420 B para los metadatos; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Puede ejecutarse en cualquier servidor con CPU x86-64 y 3 hilos intra-op para la latencia anunciada.
- Cabe en GPU de consumo: no aplica, no requiere GPU.
- Opciones de despliegue: `onnxruntime` + `tokenizers` en Python, o integrado en Aegis-GW (Rust). No se mencionan exportaciones a llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: latencia p50 de 13,20 ms por pasada en CPU con 3 hilos intra-op. El throughput no se especifica en la información disponible.

## Comparativa con modelos similares

En la información disponible no se ofrecen comparativas frente a modelos alternativos de guardrails o NER. La siguiente tabla resume únicamente las características conocidas de este modelo; las celdas de alternativas se dejan como no disponibles.

| Modelo | Parámetros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Aegis-Encoder v6.2 | 140M | 512 tokens | Apache 2.0 | ONNX INT8 | CPU, `onnxruntime` o Aegis-GW |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de terceros para realizar una comparación cuantitativa.

## Limitaciones y advertencias

- Contexto máximo de 512 tokens: los documentos, prompts o descripciones de herramientas más largos deben truncarse o dividirse, con riesgo de perder señales relevantes en los extremos.
- Cobertura lingüística limitada a español e inglés; no se declara soporte para otras lenguas.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos. El propio autor reporta 7,08% de FPR en `NotInject_three` y recall de 77,02% en exfiltración de datos de InjecAgent a umbral 0,50, lo que implica que ataques indirectos pueden pasar.
- Los umbrales de decisión (0,85 para inyección, 0,80 para envenenamiento MCP) son valores por defecto; conviene calibrarlos en el dominio de despliegue.
- Métricas reportadas únicamente por el autor y sin verificación independiente; el modelo tiene 0 descargas y 0 "likes" en el momento de la ficha, lo que reduce la evidencia externa disponible.
- El modelo base (`mmBERT-small`) es destilado, lo que puede implicar menor sensibilidad a matices que un encoder de mayor tamaño.
- Aunque la licencia Apache 2.0 permite uso comercial, no se han documentado restricciones adicionales ni cláusulas de responsabilidad en la información disponible.
- Estructura de entradas y salidas muy específica (nombres de tensores fijos y orden de etiquetas definido en `aegis_model_meta.json`): cualquier integración debe respetar exactamente ese contrato.
- Requiere validar la integridad de los artefactos con el manifiesto `SHA256SUMS` antes de producción (el propio ecosistema lo hace en modo fail-closed).

## Enlaces

- Hugging Face: https://huggingface.co/brigogz/aegis-encoder-v6.2
- Repositorio Aegis-GW: https://github.com/adrianvidal2/aegis-gw
- Modelo base: `jhu-clsp/mmBERT-small` (referencia en la model card)
