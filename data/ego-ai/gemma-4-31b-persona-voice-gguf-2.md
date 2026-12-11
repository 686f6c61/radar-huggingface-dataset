# ego-ai/Gemma-4-31B-Persona-Voice-GGUF

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino (fine-tune) del modelo Gemma 4 de 31B de parámetros, desarrollado por ego-ai, orientado específicamente a conversación de voz humana en llamadas telefónicas. El modelo no es un sistema de voz completo por sí mismo: es el componente de generación de respuestas de texto dentro de un pipeline de speech-to-speech que el autor distribuye como proyecto separado llamado open-cascade, que combina LiveKit para la sala, NVIDIA Parakeet para reconocimiento de voz, este modelo para generar respuestas y Breeze TTS 2 para síntesis de voz. El objetivo declarado es ofrecer una alternativa local y de código abierto a servicios propietarios de conversación en tiempo real como GPT-Live.

La arquitectura subyacente es un transformer denso de 30.697.345.596 parámetros (unos 30,7 millardos), con licencia Apache 2.0 y publicado únicamente en inglés. El repositorio distribuido es una cuantización GGUF del modelo original en BF16, con un tamaño total de 115,1 GB y variantes que van desde Q4_K_M (18,7 GB) hasta formatos de mayor precisión. La versión Q4_K_M cabe en una GPU de consumo de 24 GB, lo que sitúa al modelo en un rango de despliegue accesible para hardware local.

La relevancia del modelo radica en su enfoque: no compite en benchmarks académicos de razonamiento o código, sino en naturalidad conversacional medida mediante jueces automáticos y llamadas ciegas con humanos. El autor reporta que un juez automático prefirió sus respuestas sobre las de GPT-Live en el 72% de los casos y sobre el Gemma 4 31B base en el 68%, y que en llamadas ciegas los usuarios eligieron el pipeline con este modelo frente a GPT-Live por 17 a 9.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4) |
| Parámetros totales | 30.697.345.596 (~30,7 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantización | GGUF en varias precisiones; se menciona explícitamente Q4_K_M (18,7 GB) y el repositorio completo de 115,1 GB sugiere múltiples variantes |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye también en BF16, vLLM y MLX según la model card |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 31B base, un transformer denso de aproximadamente 30,7 millardos de parámetros. La model card no detalla la composición exacta del dataset de ajuste fino ni el número de tokens utilizados, pero sí describe el objetivo: respuestas naturales para conversación hablada en llamadas telefónicas, con énfasis en réplicas cortas, coloquiales y contextualmente apropiadas. El ajuste se realizó con el modo de razonamiento (thinking) desactivado, y el autor recomienda explícitamente usar `--reasoning off` en llama.cpp porque el modelo fue entrenado sin thinking.

La innovación principal no está en la arquitectura, sino en el pipeline de evaluación y despliegue. El autor construyó open-cascade, un motor de voz completo y modular donde cada componente (STT, LLM, TTS) es sustituible mediante variables de entorno. La evaluación se hizo con un juez automático que compara respuestas del modelo con líneas reales de llamadas telefónicas grabadas, y con llamadas ciegas entre humanos. El autor reporta que el 82% de las respuestas del modelo pasaron como turnos de una persona real, frente al 32% de GPT-Live. No se especifican detalles sobre RLHF, DPO ni la composición del corpus de ajuste.

## Capacidades

- Generación de texto conversacional en inglés, optimizada para turnos cortos y naturales propios de una llamada telefónica.
- Interpretación de personajes (roleplay) a partir de un prompt de sistema de una línea, con respuestas coherentes con la persona definida (por ejemplo, un tendero pirata o un amigo cercano).
- Respuestas coloquiales y emocionalmente adecuadas: el modelo está ajustado para sonar como una persona real, no como un asistente.
- Integración en pipelines de speech-to-speech mediante API compatible con OpenAI (llama-server expone `/v1/chat/completions`).
- Compatibilidad con LiveKit a través de open-cascade para llamadas en tiempo real.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio nativo ni matemáticas avanzadas; el enfoque es exclusivamente conversacional.
- Soporte multilingüe limitado al inglés.
- Modo thinking desactivado por diseño; el autor recomienda no activarlo.

## Casos de uso

- Agentes de voz para atención al cliente: el modelo puede gestionar conversaciones multi-turno en una llamada telefónica con respuestas naturales y breves, integrándose con LiveKit y un TTS para producir audio en tiempo real. Su latencia mediana de 1,83 s en A100 lo hace viable para interacción conversacional.
- Personajes interactivos y entretenimiento: con un prompt de sistema de una línea se define una persona (por ejemplo, un tendero pirata) y el modelo mantiene el rol de forma consistente durante la llamada, como muestran los ejemplos de la model card.
- Simulaciones de llamadas para entrenamiento: equipos de ventas o soporte pueden practicar llamadas con un interlocutor sintético realista, desplegando el modelo en local con llama.cpp y un TTS.
- Sustituto local de servicios propietarios de voz: organizaciones que no quieren enviar audio a la nube pueden montar el pipeline completo (Parakeet + este modelo + Breeze TTS) en una GPU de 24 GB o en un Mac con 48 GB o más.
- Investigación en naturalidad conversacional: el modelo sirve como referencia open source para estudiar qué hace que una respuesta suene humana en una llamada, con evaluación mediante jueces automáticos y comparación con líneas reales.
- Prototipado rápido de asistentes telefónicos: con `llama-server` y la API compatible con OpenAI, un desarrollador puede tener un endpoint conversacional funcionando en minutos y conectarlo a cualquier cliente de voz.
- Evaluación de pipelines de voz modulares: open-cascade permite intercambiar STT, LLM y TTS por separado, útil para comparar componentes en un mismo escenario de llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas propias de evaluación conversacional:

| Métrica | Resultado | Referencia |
|---|---|---|
| Preferencia de juez automático vs GPT-Live | 72% (77 respuestas, 10 llamadas) | Respuestas del modelo preferidas |
| Preferencia de juez automático vs Gemma 4 31B base | 68% (193 respuestas, 21 llamadas) | Respuestas del modelo preferidas |
| Respuestas que pasan como turno humano real | 82% | GPT-Live: 32% |
| Llamadas ciegas con humanos | 17 a 9 a favor | Frente a GPT-Live |
| Puntuación de naturalidad en llamadas ciegas | 4,00 | GPT-Live: 3,68 |
| Latencia mediana de respuesta (A100 80 GB) | 1,83 s | GPT-Live: 1,79 s |
| Latencia mediana de respuesta (Mac Studio, local) | 2,02 s | — |
| Latencia mediana de respuesta (A40 48 GB) | 2,17 s | — |

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_M ocupa 18,7 GB y cabe en una GPU de 24 GB; el repositorio completo en GGUF suma 115,1 GB, por lo que las variantes de mayor precisión requieren más memoria.
- GPU recomendadas: NVIDIA A100 80 GB (1,83 s de latencia mediana), NVIDIA A40 48 GB (2,17 s). Una RTX 4090 de 24 GB debería poder ejecutar la Q4_K_M, aunque el autor no reporta latencias para esa tarjeta.
- En consumer GPU: sí, la Q4_K_M en 24 GB; en Mac, el autor indica que 48 GB o más permiten ejecutar la llamada completa en local (Mac Studio con 2,02 s de latencia).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off -ngl 999 -fa on -c 16384`), vLLM, MLX y BF16 según la model card; open-cascade como motor de voz completo.
- Throughput: no disponible; solo se reporta latencia de respuesta por turno.
- El servidor expone una API compatible con OpenAI en `http://127.0.0.1:8090/v1` y el autor recomienda temperatura 0,9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice | ~30,7 B | No disponible | Conversación de voz en llamadas | Apache 2.0 | GGUF, BF16, vLLM, MLX |
| Gemma 4 31B (base) | ~30,7 B | No disponible | Propósito general | Apache 2.0 (según familia Gemma) | Pesos originales |
| GPT-Live | No disponible | No disponible | Conversación de voz propietaria | Propietaria | Solo servicio |
| GPT-Live (referencia de latencia) | No disponible | No disponible | Conversación en tiempo real | Propietaria | API |

La comparación con GPT-Live es la que aporta el propio autor: en llamadas ciegas con humanos, el pipeline con este modelo ganó 17 a 9 y obtuvo 4,00 frente a 3,68 en naturalidad, con latencias casi idénticas (1,83 s frente a 1,79 s). Frente al Gemma 4 31B base, el juez automático prefirió el fine-tune en el 68% de los casos, lo que cuantifica la mejora del ajuste conversacional.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- El modelo está ajustado para conversación telefónica; su rendimiento en tareas de razonamiento, código o matemáticas no se documenta y probablemente sea inferior al del Gemma 4 base en esos dominios.
- Riesgo de alucinación inherente a los modelos de lenguaje: en un contexto de llamada, puede inventar datos personales o hechos si el prompt no lo restringe.
- El modo thinking está desactivado por diseño; activarlo puede degradar la calidad de las respuestas conversacionales.
- La evaluación presentada es del propio autor, con muestras pequeñas (10 y 21 llamadas) y un juez automático no auditado de forma independiente; los resultados deben tomarse como indicativos, no como evidencia definitiva.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a los términos de la familia Gemma; conviene verificar la licencia del modelo base antes de desplegar en producción.
- El pipeline completo requiere componentes adicionales (LiveKit, Parakeet, Breeze TTS) cuyas licencias y requisitos deben comprobarse por separado.
- Las llamadas en la página de prueba del autor se graban y se conservan (audio, palabras y tiempos); no es un servicio privado por defecto.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; no se documenta la degradación exacta en calidad conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Modelo base: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Instrucciones para conectar cliente propio: https://oc.egoai.com/#connect
- Vídeo de ejemplo de llamada: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice/resolve/main/video/one-call.mp4
