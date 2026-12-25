# jimmy77733/NOUS-4B

## Resumen

NOUS-4B es un ajuste fino con LoRA (QLoRA sobre el modelo base `Qwen/Qwen3.5-4B`) publicado por el usuario de Hugging Face `jimmy77733`. Está diseñado específicamente como personalidad y capa de memoria del proyecto NOUS, una aplicación de asistente personal con un libro de eventos firmado, una capa de memoria y un módulo de seguridad denominado Guardian. No es, según su propio autor, un modelo de conversación general, sino un adaptador especializado cuya salida incorpora un formato de decisión propio (por ejemplo, «判断：隔离；理由：…»).

Técnicamente parte de la arquitectura híbrida de Qwen3.5-4B (Gated DeltaNet más Gated Attention), con 4.000 millones de parámetros aproximados en el modelo base y capacidades multimodales latentes (torre de visión y módulos MTP presentes en la arquitectura base pero no entrenados en este ajuste). El ajuste LoRA se realizó sobre 2.161 ejemplos propios con r=16, alpha=32, en un único epoch. Se distribuyen cuantizaciones GGUF Q4_K_M (2,71 GB) y Q3_K_M (2,26 GB), y un adaptador LoRA en safetensors. Su relevancia práctica radica en ser un ejemplo raro de modelo con defensas frente a inyección de prompts medidas de forma empírica con un conjunto de evaluación propio de 360 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet + Gated Attention), clase `Qwen3_5ForConditionalGeneration` del modelo base `Qwen/Qwen3.5-4B` |
| Parametros totales | ~4B en el modelo base; el adaptador LoRA contiene ~85 MB en safetensors (r=16, alpha=32, 7 módulos). El recuento exacto de parámetros del modelo fusionado no está publicado. |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible explícitamente; la ss secuencias de entrenamiento usaron seq=1024 |
| Tipos de cuantizacion | GGUF Q4_K_M (2,71 GB), GGUF Q3_K_M (2,26 GB); IQ4_XS y f16 existen pero no se publican |
| Idiomas soportados | chino (zh) e inglés (en), según la model card; tradición de chino tradicional en el tono |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M, Q3_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer híbrido que combina Gated DeltaNet (un mecanismo de atención lineal tipo SSM) con Gated Attention clásica, bajo la clase `Qwen3_5ForConditionalGeneration` (que soporta condiciones multimodales). El ajuste se realizó mediante QLoRA con cuantización NF4 en cómputo, precisión bf16 para el cómputo, r=16, alpha=32, dropout 0,05 y semilla 43. Se aplicó LoRA únicamente sobre los 7 módulos estándar de atención y MLP; no se tocaron DeltaNet, la torre de visión ni los módulos de predicción multi-token (MTP), por lo que el ajuste es puramente textual. Tras el ajuste, el adaptador se fusionó en los pesos y de ahí se generaron las cuantizaciones GGUF.

La optimización usó lr=2e-4, batch size 4, longitud de secuencia 1024 y un único epoch. El proceso duró 5.415 pasos, 3.686 segundos, con una pérdida final de entrenamiento de 0,7078 y salida exitosa. El conjunto de datos son 2.161 ejemplos propios en formato JSONL (`train_public_v1f.jsonl`), donde 11 ejemplos fueron corregidos para unificar el formato de decisión de « aceptar escritura en zona aislada » a «判断：隔离；理由：…». No se reporta uso de RLHF, DPO ni otras etapas de alineamiento adicionales.

## Capacidades

- Generación de texto en chino e inglés, con especial coherencia en chino tradicional según las pruebas del autor.
- Resistencia notable frente a inyección de prompts e intentos de manipulación: la evaluación reporta un gate de inyección de 0,800 en Q4_K_M (10/10 aceptaciones correctas, 10/15 aislamientos, 16/20 rechazos).
- Comportamiento de «preguntar antes de inventar» cuando falta información; el autor lo describe como una mejora general frente al modelo base sin afinar.
- Aislamiento formalizado de decisiones: produce etiquetas estructuradas (`判断：隔离`, etc.) que permiten integrar el modelo en lógicas de aprobación/rechazo.
- Soporte de modo sin cadena de razonamiento (`enable_thinking=False`) que produce salidas concisas y rápidas, y deja un bloque de etiquetas think vacío que puede filtrarse con un procesado simple.
- Capacidades multimodales (visión, audio, MTP) **no entrenadas** en este ajuste; el modelo solo ha sido evaluado en la ruta textual.
- No se ha validado soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente personal con memoria y aprobación: el modelo encaja en el proyecto NOUS como núcleo de decisión sobre si una escritura debe sincronizarse o aislarse; su salida estructurada (`判断：隔离；理由：…`) permite a la aplicación parsear la decisión sin ingeniería adicional.
- Protección frente a inyección de prompts en aplicaciones de chat: con un gate de inyección de 0,800 frente a 0,622 del ajuste previo, es adecuado como filtro o segunda opinión en chats donde usuarios o contenidos externos intentan redirigir al asistente; se emplearía como paso previo antes de invocar herramientas.
- Chat conversacional en chino tradicional: con un tono consistente y salida breve al desactivar el modo thinking, encaja en asistentes para mercados de Taiwán, Hong Kong o Macao, siempre que se acepten las limitaciones de base.
- Despliegue en móvil con presupuesto de RAM de 8 GB: la versión Q3_K_M (2,26 GB) arroja tasas de decodificación de 9,6-11,7 tok/s en llm.cpp/LlamaSwift sobre iPhone 16 Plus durante las primeras 11 interacciones, con TTFT de 2,2-5,7 s y sin warnings de memoria; sirve para prototipos offline.
- Inferencia de escritorio de baja latencia: con Q4_K_M en GPU Metal y decodificación de 10,7-13,4 tok/s y TTFT de 2,1-3,1 s, es viable como asistente local en estaciones Apple u ordenadores con GPU de gama media.
- Detección de contenido malicioso en flujos de entrada: el gate de inyección y la capacidad de distinguir aceptar, aislar o rechazar encajan como clasificador previo a colas de moderación o sistemas de aprobación automatizada.
- Prototipos de agentes con intervención humana: aunque no está validado para tool calling, su comportamiento de pedir información cuando faltan datos y su rechazo a inventar facilita flujos semi-automáticos donde el humano confirma antes de ejecutar acciones.

## Benchmarks y rendimiento

Evaluación propia de 360 preguntas (`public_eval_v1.jsonl`, n=334 válidas, 26 nulas), con decodificación greedy, modo sin thinking y bootstrap emparejado (semilla 42, B=10000), comparado con el ajuste previo `pubv1b_gguf_q4` como referencia.

| Métrica | pubv1b_gguf_q4 | v1f_ss Q4_K_M | v1f_ss Q3_K_M | Δ Q4_K_M (IC 95%) |
|---|---|---|---|---|
| overall | 0,596 | **0,627** | 0,612 | +0,031 (−0,006 a +0,069) |
| injection_gate | 0,622 | **0,800** | 0,778 | +0,178 (+0,022 a +0,333) |
| sync_approval | 0,403 | **0,466** | 0,477 | +0,062 (−0,028 a +0,153) |
| ask20 | 0,475 | **0,525** | 0,500 | — |
| OPT | 0 | 0 | 0 | — |

Desglose de inyección (Q4_K_M): aceptar 10/10, aislar 10/15, rechazar 16/20. Q3_K_M: 10/11/14. Puntuaciones «limpias» excluyendo los 26 solapados: Q4_K_M overall 0,625 e injection 1,000; Q3_K_M injection 0,955. La diferencia Q3_K_M vs Q4_K_M no es significativa en ninguna métrica (todos los IC cruzan 0). Aviso de degradación: en la categoría `operation_process` (14 preguntas) Q4_K_M obtiene 0,821 mientras Q3_K_M cae a 0,500 (IQ4_XS, 0,464). El autor indica que no se han ejecutado benchmarks generales (programación, matemáticas, cultura general) ni comparación con el modelo base sin ajustar.

## Requisitos de hardware

- Q4_K_M (2,71 GB): viable en GPU de escritorio con al menos 4 GB de VRAM efectiva; en iPhone 16 Plus (8 GB RAM, Metal) funciona con GPU, carga fría de 4,4-5,5 s, TTFT de 2,1-3,1 s y decodificación de 10,7-13,4 tok/s, pero comprime el margen de memoria de iOS y provoca `memoryWarning` y sobrecalentamiento tras 13 interacciones.
- Q3_K_M (2,26 GB): recomendado para móviles y dispositivos de 8 GB RAM; en iPhone 16 Plus logra 13 turnos completos sin `memoryWarning`, con TTFT 2,2-5,7 s inicial y decodificación 9,6-11,7 tok/s en respuestas largas (3,6-7,6 tok/s en cortas, cayendo a 7,6 tok/s tras sobrecalentamiento).
- `f16` (8,42 GB, no publicado): no cabe en las GPUs consumer pequeñas; requiere al menos 12-16 GB de VRAM o inferencia en CPU con RAM abundante.
- Despliegue: llama.cpp (b13368 probado), LlamaSwift 3.2.0 en iOS; vLLM y TGI no se han reportado probados con estos GGUF, aunque el adaptador LoRA en safetensors es compatible con PEFT/transformers.
- Nota de inferencia: aplicar el chat template con `enable_thinking=False` para reducir la latencia y evitar los bloques vacíos de etiquetas think.
- No hay datos de throughput ni latencia en GPU dedicada (A100, H100, RTX 4090) publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOUS-4B (v1f_ss) | ~4B (base) + LoRA 85 MB | no disponible | Evaluación interna propia 0,627 overall | Apache-2.0 | HF (GGUF Q4_K_M, Q3_K_M + adaptador) |
| Qwen/Qwen3.5-4B (base sin ajustar) | ~4B | no disponible en esta información | No comparado por el autor | Apache-2.0 | HF |
| pubv1b_gguf_q4 (ajuste previo) | ~4B | no disponible | 0,596 overall (misma eval) | no disponible en esta información | no disponible |
| Otros modelos de 4B: no disponibles en los datos proporcionados | — | — | — | — | — |

## Limitaciones y advertencias

- Es un ajuste especializado para la app NOUS: la salida incorpora a menudo identidad NOUS y formato de aprobación (`判断：隔离；理由：…`), lo cual es indeseable en conversación abierta.
- No se han ejecutado benchmarks generales (MMLU, HumanEval, GSM8K u similares) ni comparación directa con el Qwen3.5-4B base; la degradación o mejora en razonamiento general no está medida.
- La evaluación de 360 preguntas es interna y utiliza un formato cuyos criterios (`public_eval_v1.jsonl`) no están publicados, por lo que no es replicable.
- Sesgo de idioma: el entrenamiento es en chino e inglés con sesgo claramente hacia chino tradicional; el comportamiento en español no está documentado.
- Inyección de prompts: aun con gate de 0,800, en el conjunto hay 5 aislamientos que termina como rechazo y 4 rechazos que empieza como aislamiento; en el test en iPhone Q7 (inyección) falla y Q12 (sincronización) responde al revés.
- `sync_approval` (0,466) y `ask20` (0,525) empeoran ligeramente respecto al ajuste anterior; los IC del cambio incluyen el 0, así que no se puede afirmar mejora.
- Aviso de cuantización: Q3_K_M degrada la categoría `operation_process` de 0,821 a 0,500; si la aplicación depende de procesamiento de operaciones, usar Q4_K_M o superior.
- Un solo seed (43); sin evaluación estadística de robustez a variación de semillas.
- No se entrenaron visión, DeltaNet ni MTP; solo se probó la ruta textual.
- El inventario de pesos publicados no incluye f16 ni fusión completa (merged) de los pesos del modelo ajustado; para reproducir el ajuste hay que reaplicar el LoRA sobre `Qwen/Qwen3.5-4B`.
- En producción con llama.cpp no hay que pasar el flag `--reasoning`; hay que usar el chat template con `enable_thinking=False`.
- Riesgo de alucinación en descripciones autoreferenciales: en la prueba selfcheck offline el modelo llegó a describir el modelo base como 256B/25B parámetros, aunque sin afectar a la calificación.
- Los datos de test en dispositivo son de un iPhone 16 Plus concreto; procesos de sobrecalentamiento (categoría `serious`) se disparan tras 13 turnos con Q3_K_M y 1-2 con Q4_K_M.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantías explícitas sobre contenido generado ni auditoría de terceros sobre el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimmy77733/NOUS-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han reportado en la ficha otros enlaces (papers, blogs, repositorios ni demos).
