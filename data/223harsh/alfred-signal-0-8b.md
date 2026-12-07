# 223Harsh/alfred-signal-0.8b

## Resumen

ALFRED Signal Reader 0.8B es un modelo de lenguaje especializado en clasificación de correos electrónicos de clientes bancarios. Desarrollado por 223Harsh en el contexto del hackathon GDG *Agentic AI in companies* (Turín, noviembre de 2026), el modelo lee un correo dirigido a un banco y devuelve una única etiqueta de señal: `hardship`, `dispute`, `deceased_notice`, `complaint`, `payment_promise`, `change_of_details` o `no_signal`. Su propósito es actuar como filtro de seguridad en sistemas automatizados de recordatorio de deudas: si detecta una señal sensible, detiene el piloto automático y deriva el caso a un humano.

Se trata de un ajuste fino por destilación sobre el modelo base Qwen/Qwen3.5-0.8B, con 852.985.920 parámetros totales (0,85B) y arquitectura Qwen3.5. El entrenamiento se realizó en apenas 3,1 minutos y solo se conservaron las salidas del asistente ALFRED de 9B que coincidían con las etiquetas gold, lo que convierte al modelo en un destilado compacto de un sistema mayor.

El modelo es relevante porque demuestra que una tarea de clasificación regulada de alto riesgo puede resolverse con un modelo de menos de 1B de parámetros desplegable on-premise, con licencia Apache 2.0 y un coste de inferencia mínimo, superando ampliamente a su modelo base (85,7% frente a 35,0% en frases retenidas) aunque sin alcanzar al asistente de 9B del que destila (95,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | en, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,7 GB |
| Tarea | Clasificacion de senal en correos de clientes bancarios |
| Etiquetas de salida | hardship, dispute, deceased_notice, complaint, payment_promise, change_of_details, no_signal |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | Destilacion desde asistente ALFRED de 9B (solo salidas coincidentes con etiquetas gold) |
| Tiempo de entrenamiento | 3,1 minutos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,85B de parámetros. No se documenta en la información disponible ninguna modificación estructural sobre el base; el ajuste consiste en un fine-tuning por destilación orientado a una tarea de clasificación con siete etiquetas discretas.

El proceso de destilación partió del asistente ALFRED de 9B: se generaron salidas con dicho asistente y se conservaron únicamente aquellas que coincidían con las etiquetas gold, usando ese subconjunto filtrado como datos de entrenamiento para el modelo pequeño. El entrenamiento completo duró 3,1 minutos. Todos los datos de entrenamiento son sintéticos (clientes ficticios generados con Faker) más conjuntos de datos públicos, sin datos reales de clientes ni información personal. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Clasificación de correos de clientes bancarios en siete categorías de señal: `hardship`, `dispute`, `deceased_notice`, `complaint`, `payment_promise`, `change_of_details` y `no_signal`.
- Generación de texto conversacional (pipeline text-generation), aunque su uso previsto es la clasificación.
- Detección de señales de riesgo que deben interrumpir automatizaciones de cobro (dificultad económica, disputa de deuda, fallecimiento, queja).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para una clasificación de un solo paso.
- Capacidades multilingües limitadas a inglés e italiano.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Filtro de seguridad en pilotos automáticos de recordatorio de deudas: el modelo lee el correo entrante y, si devuelve `hardship`, `dispute` o `deceased_notice`, el sistema detiene el envío automático y deriva el caso a un agente humano, evitando comunicaciones insensibles o legalmente arriesgadas.
- Triaje de bandeja de entrada en atención al cliente bancaria: clasificación previa de correos por señal para enrutarlos al equipo adecuado (cobros, quejas, cambios de datos) antes de la lectura humana.
- Detección de promesas de pago: identificación de correos en los que el cliente se compromete a pagar, para registrarlos y ajustar el calendario de recordatorios sin intervención manual.
- Gestión de notificaciones de fallecimiento: detección de `deceased_notice` para congelar comunicaciones de cobro y activar el protocolo correspondiente, un caso de alto impacto donde un falso negativo es especialmente costoso.
- Clasificación de quejas formales: separar `complaint` del resto para cumplir plazos regulatorios de respuesta y activar el flujo de reclamaciones.
- Actualización de datos de contacto: detección de `change_of_details` para dirigir el correo al equipo de mantenimiento de datos sin pasar por cobros.
- Despliegue on-premise en entornos regulados: al ser un modelo de 0,85B con licencia Apache 2.0 y pesos safetensors, puede ejecutarse en infraestructura propia del banco sin enviar correos de clientes a servicios externos, requisito habitual en el sector financiero.
- Evaluación de calidad de un asistente mayor: servir de referencia barata para comparar el comportamiento de clasificación frente al asistente de 9B en pipelines de validación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 280 frases retenidas (held-out phrasings):

| Modelo | Precision |
|---|---|
| Qwen3.5-0.8B base | 35,0% |
| ALFRED Signal Reader 0.8B (este modelo) | 85,7% |
| Asistente ALFRED 9B (zero-shot, ~11x mayor) | 95,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precisión completa (tamaño del repo en safetensors); en cuantización de 8 bits o 4 bits cabría en menos de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor). El repositorio de GitHub incluye los scripts de evaluación y el prompt de la tarea `signal` en `llm/prompts.py`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño del modelo sugiere latencias de milisegundos por correo en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (frases retenidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALFRED Signal Reader 0.8B | 0,85B | no disponible | 85,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B base | 0,85B | no disponible | 35,0% | no disponible en la informacion | Hugging Face |
| Asistente ALFRED 9B | ~9B | no disponible | 95,4% (zero-shot) | no disponible en la informacion | Uso interno del proyecto ALFRED |

No se dispone de información sobre otros modelos especializados en clasificación de señales en correos bancarios para una comparativa más amplia.

## Limitaciones y advertencias

- Rendimiento inferior al asistente de 9B del que destila: 85,7% frente a 95,4%, una diferencia de casi 10 puntos que en un dominio regulado puede ser significativa.
- El modelo está diseñado para clasificación de una sola etiqueta; no debe usarse como generador conversacional general ni como sustituto de un asistente completo.
- Idiomas limitados a inglés e italiano; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Entrenado exclusivamente con datos sintéticos y conjuntos públicos; puede no generalizar a la distribución real de correos de clientes de un banco concreto.
- Riesgo de alucinación y de clasificación errónea en correos ambiguos o con múltiples señales simultáneas; la model card recomienda enrutar a una persona los correos inciertos o con señal negativa.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a adversarial examples en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en un entorno regulado exige validación propia y cumplimiento normativo (protección de datos, explicabilidad).
- El modelo forma parte de un proyecto de hackathon sobre un banco ficticio (Lumen Bank); no hay evidencia de validación en producción real.
- No se publican cuantizaciones GGUF ni versiones optimizadas para llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/223Harsh/alfred-signal-0.8B
- Repositorio GitHub del proyecto ALFRED (código, scripts de evaluación y arena de red-team): https://github.com/Harsh223/alfred
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
