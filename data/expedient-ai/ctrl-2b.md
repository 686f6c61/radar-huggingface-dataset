# expedient-ai/CTRL-2B

## Resumen

CTRL-2B es un adaptador QLoRA publicado por expedient-ai sobre el modelo base openbmb/MiniCPM5-2B, orientado a responder preguntas de soporte sobre la infraestructura cloud de Expedient. No es un modelo de propósito general: es un ajuste fino especializado en un corpus documental concreto (documentación de Nutanix, VMware VCF9, Zerto, Cohesity y la base de conocimiento interna de Expedient) que se usa junto a un runtime de recuperación y un mecanismo de abstención. El repositorio contiene los pesos del adaptador PEFT (596.049.920 parámetros reportados en safetensors) y una exportación GGUF Q8_0, con licencia Apache 2.0.

La propuesta técnica es un pipeline retrieval-grounded: ante una pregunta, el runtime recupera y reordena pasajes de la base de conocimiento, entrega los tres mejores al modelo y aplica una compuerta de confianza antes de responder o abstenerse. El autor reporta 94,3 % de recuperación de cifras de referencia con 94,5 % de precisión sobre una evaluación de 94 preguntas contra 939 pasajes, y una compuerta que detecta 15 de 15 preguntas fuera de dominio.

Su relevancia práctica está en el tamaño: el adaptador se entrenó en unos 54 minutos sobre una RTX 4050 Laptop de 6 GB y el modelo final cabe en hardware de consumo, lo que lo convierte en una alternativa viable para despliegues de soporte técnico con requisitos de privacidad y coste bajos. El autor descarta explícitamente una variante de 4B por no aportar ganancia clara de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MiniCPM5-2B) con adaptador QLoRA (PEFT) |
| Parametros totales | 596.049.920 (pesos safetensors del adaptador); tamano nominal del base 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 double-quant en entrenamiento; exportacion GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 y alpha 32 sobre MiniCPM5-2B, con base cuantizada en NF4 double-quant y cómputo en bf16. El entrenamiento usó learning rate 2e-4 con schedule coseno, batch efectivo de 16, 4 épocas y 211 pasos, en aproximadamente 54 minutos sobre una RTX 4050 Laptop de 6 GB. La supervisión se aplica solo a los turnos del asistente mediante enmascaramiento por prefijo de cadena con fallo ruidoso (fail-loud), de modo que el modelo aprende a responder y no a reproducir el contexto recuperado.

El corpus v2 consta de 939 filas (845 de entrenamiento, 94 de validación) tras revisión y deduplicación, derivadas de cinco conjuntos fuente: Nutanix (522 filas), VMware VCF9 (504), base de conocimiento de Expedient (218), Zerto (71) y Cohesity (62), con 1.377 filas brutas antes de la revisión. De las 1.005 filas de proveedor no revisadas, 682 se aceptaron, 207 se rechazaron y 116 quedaron pendientes de revisión humana. El autor reporta un control con un modelo de 4B que no aportó ganancia clara de calidad a cambio del doble de tamaño (19,9 s por paso frente a 15,4 s). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional orientada a preguntas y respuestas de soporte técnico sobre infraestructura cloud.
- Respuesta anclada a contexto recuperado (retrieval-grounded): el runtime inyecta los tres mejores pasajes y el modelo responde sobre ellos.
- Recuperación de cifras y versiones exactas (RPO, footprint de centros de datos, vCPUs por nodo, etc.) con métricas de recall y precisión reportadas por el autor.
- Abstención ante preguntas fuera de dominio mediante una compuerta de confianza compuesta (umbral de lente 0,74), no solo por instrucción en el prompt.
- Robustez ante parafraseo de preguntas: recall 0,962 y precisión 0,962 con hit@3 26/26 en el conjunto parafraseado a mano.
- Exportación GGUF Q8_0 con paridad de comportamiento verificada en llama-server (open-book 1,000 / 0,981 en 26 filas).
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Mesa de soporte de primer nivel sobre infraestructura cloud: el modelo responde consultas sobre Nutanix, VMware VCF9, Zerto y Cohesity usando los pasajes recuperados de la base de conocimiento, con abstención cuando la pregunta cae fuera del corpus.
- Asistente interno para ingenieros de preventa: consultas sobre RPO recomendado en DR de Nutanix (Async 1 hora, NearSync 1-15 min, síncrono no soportado) o sobre el footprint agregado de centros de datos (35 MW, 472K pies cuadrados, 247K de suelo elevado), con cifras verificables.
- Automatización de triaje de tickets: el modelo puede clasificar y responder consultas frecuentes y derivar al humano cuando la compuerta de confianza no supera el umbral, reduciendo falsas respuestas.
- Despliegue en entorno privado: al caber en una GPU de consumo y publicarse con licencia Apache 2.0, permite ejecutar el asistente en infraestructura propia sin enviar documentación sensible a terceros.
- Generación de documentación de soporte asistida: redactar borradores de respuestas a partir de pasajes verificados y marcar los que requieren revisión humana.
- Demo en navegador o entorno embebido: la variante hermana CTRL-0.6B en GGUF Q4_K_M (378 MB) permite inferencia cliente con llama.cpp WASM para demos, mientras CTRL-2B se reserva para producción donde prima la calidad.
- Evaluación de pipelines RAG: sirve como componente de referencia para medir recall y precisión de recuperación con una compuerta de abstención calibrada.

## Benchmarks y rendimiento

Datos reportados por el autor en MEASUREMENTS.md y LINEAGE.json. Las métricas son recall de cifras (números de referencia presentes en la respuesta) y precisión (números de la respuesta presentes en la referencia, usada como señal de alucinación).

Closed-book, preguntas retenidas (26 filas):

| Arm | Recall | Precision |
|---|---|---|
| MiniCPM5-2B base | 0,692 | no disponible |
| Este adaptador | 0,772 | 0,865 |

Open-book (adaptador + extractos recuperados):

| Eval | Filas | Índice | Hit@3 | Recall | Precision |
|---|---|---|---|---|---|
| Validación retenida | 26 | 257 | 26/26 (rank 0,0) | 0,962 | 0,962 |
| Forma de producción | 94 | 939 | 94/94 (rank 0,0) | 0,943 | 0,945 |

Otros resultados: paridad GGUF Q8_0 en llama-server (26 filas) con open-book 1,000 / 0,981 y global 0,889; preguntas parafraseadas con recall 0,962, precisión 0,962 y hit@3 26/26; compuerta de abstención con 15/15 preguntas fuera de dominio detectadas (máximo OOD 0,723, umbral 0,740, percentil 25 de paráfrasis 0,748). La abstención solo por prompt alcanza el 20 %, por lo que el autor considera la compuerta imprescindible. Comparación con la variante 0.6B: 0,772 / 0,865 frente a 0,692 / 0,846 en closed-book; ambas alcanzan ~0,96 de recall con recuperación.

## Requisitos de hardware

- VRAM estimada: el adaptador se entrenó con base NF4 en una GPU de 6 GB; la inferencia del adaptador sobre el base en bf16 requiere del orden de 4-6 GB, y la exportación GGUF Q8_0 ocupa aproximadamente 2 GB de pesos más overhead de contexto.
- GPU recomendadas: RTX 4050 Laptop (6 GB) validada por el autor para entrenamiento; RTX 3060/4060/4090, A100 y H100 son sobredimensionadas para este tamaño y quedan limitadas por latencia, no por memoria.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con cuantización; la variante 0.6B en Q4_K_M (378 MB) cabe incluso en inferencia WASM en navegador.
- Opciones de despliegue: llama.cpp / llama-server (paridad Q8_0 verificada), PEFT sobre transformers para el adaptador, y presumiblemente vLLM y TGI con el base y el adaptador, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (15,4 s por paso para 2B y 19,9 s para el control de 4B en una RTX 4050 Laptop).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-2B | 596 M (adaptador sobre base 2B) | no disponible | Closed-book 0,772 / 0,865; open-book 0,943 / 0,945 | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| CTRL-0.6B | ~0,6B (adaptador sobre Qwen3-0.6B) | no disponible | Closed-book 0,692 / 0,846; open-book ~0,96 recall | Apache 2.0 (presumible, no confirmado) | Hugging Face (GGUF Q4_K_M, 378 MB) |
| MiniCPM5-2B base | 2B | no disponible | Closed-book 0,692 recall | no disponible | Hugging Face |

La comparación con modelos de propósito general de tamaño similar no está disponible en la información proporcionada, ya que las métricas del autor son específicas de su corpus y su instrumento de evaluación.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para el corpus de soporte de Expedient; fuera de ese dominio su utilidad es limitada y el autor exige una compuerta de abstención externa.
- La abstención solo por prompt falla (20 % de detección), por lo que en producción es obligatorio implementar la compuerta de confianza con umbral calibrado (0,74) para este vehículo concreto.
- Riesgo de alucinación de cifras: la precisión se mide como señal de números inventados; en closed-book la precisión es 0,865, lo que implica que una fracción no trivial de respuestas contiene cifras no respaldadas.
- Las métricas provienen de evaluaciones internas del autor con instrumentos fijados por hash; no hay validación independiente ni comparación con benchmarks estándar (MMLU, HumanEval, GSM8K).
- Idiomas soportados no documentados; el corpus es en inglés y no se garantiza calidad en castellano.
- La licencia Apache 2.0 cubre el adaptador, pero conviene verificar la licencia del modelo base MiniCPM5-2B antes de uso comercial.
- El repositorio tiene 487 descargas y 1 like en el momento de la consulta, con adopción comunitaria muy baja.
- El contexto máximo no está documentado, lo que impide planificar el tamaño de los pasajes recuperados con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Model card interactiva: https://huggingface.co/spaces/expedient-ai/ctrl-2b-info
- Demo en navegador de la variante 0.6B: https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
- Modelo hermano CTRL-0.6B: https://huggingface.co/expedient-ai/CTRL-0.6B
- LINEAGE.json: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/LINEAGE.json
- MEASUREMENTS.md: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/MEASUREMENTS.md
- INSTRUMENTS.sha256: https://huggingface.co/expedient-ai/CTRL-2B/blob/main/INSTRUMENTS.sha256
