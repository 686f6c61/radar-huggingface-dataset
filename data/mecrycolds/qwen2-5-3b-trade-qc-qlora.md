# mecrycolds/qwen2.5-3b-trade-qc-qlora

## Resumen

Qwen2.5-3B Trade WhatsApp Reply QC es un adaptador LoRA (QLoRA) publicado por el usuario mecrycolds sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No es un modelo de propósito general, sino un ajuste fino especializado en una tarea muy concreta: la evaluación de calidad (QC) de respuestas individuales en conversaciones de WhatsApp entre comerciales de comercio exterior y clientes. Recibe como entrada un contexto de conversación generado por la herramienta `qc_steps.render()` y devuelve un JSON estructurado con cinco puntuaciones dimensionales, una puntuación total, un veredicto por respuesta (good/ok/bad), un comentario en chino y, cuando procede, una respuesta sugerida en el idioma del cliente.

El adaptador se entrenó con 240 muestras sintéticas (de un total de 300, con 60 reservadas para test) generadas y etiquetadas por DeepSeek siguiendo una rúbrica denominada `score-v5`, y posteriormente filtradas con validación estricta de esquema. El resultado es un adaptador pequeño (repositorio de 0,1 GB, 1,73 % de parámetros entrenables) que mejora de forma notable la adherencia al contrato JSON y la precisión de las puntuaciones respecto al modelo base, especialmente cuando se usa el prompt compacto.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: adaptadores LoRA de bajo coste (401,8 s de entrenamiento, 9,52 GB de pico) que convierten un modelo generalista de 3B en un componente de producción fiable para una tarea acotada con salida estructurada. Su utilidad práctica está en pipelines de control de calidad asistido, no en sustituir la decisión humana en pedidos de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (QLoRA) |
| Parametros totales | No disponible (modelo base Qwen2.5-3B-Instruct; adaptador con 1,73 % de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantizacion y computo en bf16; el adaptador se distribuye en safetensors y se puede fusionar en bf16 |
| Idiomas soportados | en, zh, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base para inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only, mediante LoRA con rango r=16, alpha=32 y dropout de 0,05. El entrenamiento usó cuantizacion 4-bit NF4 con doble cuantizacion para el modelo base y computo en bf16, un esquema QLoRA clasico que reduce el coste de memoria. Se entrenaron 240 muestras sinteticas durante 4 epochs, lo que supone 120 pasos de optimizador, con un tiempo total de 401,8 s, un pico de 9,52 GB de VRAM y una loss final de 0,4873. Solo el 1,73 % de los parametros fueron entrenables.

Los datos de entrenamiento proceden del dataset `trade-qc-whatsapp-300`: 300 conversaciones sinteticas de WhatsApp de comercio exterior, repartidas en 10 escenarios con 30 conversaciones cada uno, con particion estratificada de 240 train / 60 test y semilla 42. Las etiquetas fueron generadas por DeepSeek siguiendo la rubrica `score-v5` y filtradas con `qc_steps.validate()`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre salidas estructuradas. La innovacion tecnica principal no esta en la arquitectura sino en el contrato de salida: el adaptador aprende a producir un JSON con esquema fijo (puntuaciones, total, lista de respuestas con veredicto, comentario y respuesta sugerida) y a cubrir cada respuesta `【我方#n】` del contexto.

## Capacidades

- Generacion de JSON estructurado con esquema fijo: cinco dimensiones de puntuacion (responsiveness, discovery, negotiation, risk_handling, professionalism), total y lista de veredictos por respuesta.
- Evaluacion por respuesta individual: clasifica cada respuesta del comercial como good, ok o bad, con un comentario breve en chino.
- Generacion de respuesta sugerida en el idioma del cliente cuando el veredicto es bad u ok, acompanada de su traduccion al chino.
- Comprension de contexto conversacional multi-turno en formato de dialogo con marcas `【客户】` y `【我方#n】`, incluyendo notas de cliente y base de conocimiento de la empresa.
- Capacidades multilingues limitadas a los idiomas declarados: ingles, chino y espanol.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la evaluacion secuencial de respuestas dentro de una conversacion.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Control de calidad asistido en equipos comerciales de exportacion: el adaptador recibe el historial de WhatsApp y devuelve un veredicto por respuesta, lo que permite revisar de forma sistematica cientos de conversaciones y detectar respuestas flojas o de riesgo antes de que escalen.
- Formacion de comerciales noveles: al generar una respuesta sugerida en el idioma del cliente para las respuestas marcadas como bad u ok, sirve como ejemplo de mejora en tiempo real dentro de una herramienta interna de coaching.
- Revision en modo drawer (revision humana final): integrado en un panel donde el agente humano revisa los veredictos y las sugerencias, reduce el tiempo de auditoria sin sustituir la decision final en pedidos de alto valor.
- Monitorizacion de calidad por escenario: al puntuar dimensiones como negotiation o risk_handling, permite agregar metricas por equipo, por tipo de cliente o por fase del embudo y detectar carencias formativas.
- Pre-envio de respuestas en produccion: colocado como paso previo al envio de un mensaje, puede marcar respuestas con riesgo antes de que salgan al cliente, usando la validacion de esquema de `qc_steps.validate()` como red de seguridad.
- Analisis de conversaciones historicas: procesar en lote exportaciones de WhatsApp para generar un informe de calidad con JSON parseable, integrable en un dashboard o en un pipeline de BI.
- Generacion de respuestas multilingues de borrador: para clientes que escriben en ingles o espanol, el adaptador produce un borrador en el idioma del cliente que el comercial puede revisar y enviar.

## Benchmarks y rendimiento

Evaluacion sobre 60 muestras sinteticas no vistas y 130 respuestas del comercial, decodificacion greedy, `max_new_tokens=768`, batch 8, BF16 + SDPA, adaptador fusionado. Metricas calculadas con `qc_steps.validate()`.

| Modo | Tokens de entrada medios | JSON parse rate | Strict pass rate | Verdict acc | Scores MAE | Total MAE | Bad reply len OK rate | Latencia media (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| base_compact | 620,8 | 0,750 | 0,117 | 0,223 | 2,724 | 23,578 | 1,000 | 1714,5 |
| base_full | 2847,8 | 1,000 | 0,333 | 0,308 | 2,460 | 14,217 | 1,000 | 2448,4 |
| qlora_compact | 620,8 | 1,000 | 0,917 | 0,754 | 0,680 | 6,400 | 1,000 | 1851,7 |

MAE por dimension:

| Modo | Responsiveness | Discovery | Negotiation | Risk handling | Professionalism |
|---|---:|---:|---:|---:|---:|
| base_compact | 1,889 | 2,800 | 3,133 | 3,267 | 2,533 |
| base_full | 1,183 | 1,233 | 2,533 | 4,617 | 2,733 |
| qlora_compact | 0,600 | 0,867 | 0,433 | 0,683 | 0,817 |

Rendimiento en una RTX 4090 con el adaptador fusionado (`max_new_tokens=256`, media de 3 mediciones):

| Batch | Output tok/s | Total tok/s | Latencia media (ms/muestra) | VRAM pico (GB) |
|---:|---:|---:|---:|---:|
| 1 | 33,91 | 113,28 | 7194,6 | 5,82 |
| 8 | 213,42 | 815,15 | 1090,0 | 6,53 |
| 32 | 668,65 | 2679,34 | 316,1 | 8,85 |
| 64 | 1127,25 | 4517,57 | 184,4 | 11,95 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 5,82 GB en batch 1 con el adaptador fusionado en bf16 y `max_new_tokens=256`; sube a 6,53 GB en batch 8, 8,85 GB en batch 32 y 11,95 GB en batch 64.
- GPU recomendadas: RTX 4090 para desarrollo y produccion de pequeno volumen (datos medidos); A100 o H100 para mayor throughput y contextos mas largos.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para batch pequeno o moderado; con 8 GB puede requerir cuantizacion adicional del modelo base.
- Opciones de despliegue: transformers + PEFT (patron documentado por el autor), vLLM o TGI tras fusionar el adaptador, llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: 7,2 s por muestra en batch 1, 1,09 s en batch 8, 0,32 s en batch 32 y 0,18 s en batch 64 en una RTX 4090, con `max_new_tokens=256`. En la evaluacion con `max_new_tokens=768`, la latencia media fue de 1851,7 ms por muestra en batch 8.
- Entrenamiento: 401,8 s y 9,52 GB de pico para 240 muestras y 4 epochs, asequible en una sola GPU de consumo alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-trade-qc-qlora (este) | Base 3B + adaptador LoRA | No disponible | QC de respuestas de WhatsApp con JSON estructurado | Apache-2.0 | Hugging Face, 16 descargas |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | No disponible | Instruccion general, multilingue | Apache-2.0 | Hugging Face |
| Adaptadores LoRA especializados en tareas de QC o extraccion estructurada | Variable (1B-7B) | Variable | Salida JSON sobre dominio concreto | Variable | Hugging Face |

No se dispone de datos publicados de benchmarks de otros adaptadores comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la tabla de evaluacion frente al modelo base incluida en la seccion anterior.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos y destilados de DeepSeek: la `verdict_acc` mide la concordancia con el Teacher, no la precision frente a un estandar humano de referencia.
- Las 60 muestras de test pertenecen a la misma distribucion que el entrenamiento; no se ha validado la extrapolacion a otros clientes, categorias de producto o idiomas distintos de los declarados.
- Un modelo de 3B tiene techo en negociaciones complejas con multiples temas, cadenas largas de reclamaciones y combinaciones de cumplimiento normativo; el adaptador aun registra 5 de 60 fallos estrictos.
- El Teacher presenta 6 etiquetas ligeramente desviadas en escenarios de comunicacion interna (marca como good coordinaciones internas); el adaptador hereda ese ruido.
- Uso previsto como apoyo a la revision humana, no como sustituto de la decision final en pedidos de alto riesgo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere el modelo base y el prompt `prompt_compact.txt` del repositorio del autor; usar el prompt completo `score-v5.txt` degrada el rendimiento (ver base_full en la tabla).
- Riesgo de alucinacion en la respuesta sugerida y en los comentarios: se recomienda validar el JSON con `qc_steps.validate()` antes de consumirlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mecrycolds/qwen2.5-3b-trade-qc-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/mecrycolds/trade-qc-whatsapp-300
- Repositorio complementario con `prompt_compact.txt`, `qc_steps.py` y `outputs/eval_summary.json`: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo: no disponible
