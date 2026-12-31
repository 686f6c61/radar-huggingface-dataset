# ambitionmagician/drbrentallenjensen-sedimentology

## Resumen
`ambitionmagician/drbrentallenjensen-sedimentology` es un modelo especializado en sedimentología, distribuido como adaptación cuantizada en GGUF del modelo base `HuggingFaceTB/SmolLM2-1.7B`. Lo publica el usuario `ambitionmagician` bajo la identidad de Dr. Brent Allen Jensen (Radical Blueprinting Research). Su objetivo es responder preguntas técnicas sobre tamaño de grano, estructuras sedimentarias, transporte y depósito de sedimentos, procesos fluviales y eólicos, estratificación y procedencia, en inglés y con registro especializado.

El modelo se presenta como una demo o versión inicial; el autor anuncia una versión Pro con biblioteca de referencia offline. La relevancia radica en su enfoque de despliegue local (repo de 1,1 GB, cuantización Q4_K_M) y en que el autor publica una evaluación cerrada sobre 55 preguntas de sedimentología con una mejora de F1 de +0,0833 respecto al modelo base, pasando el umbral predefinido de +0,05.

El modelo hereda la arquitectura transformer decoder-only de SmolLM2-1.7B y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parámetros totales | 1,7B (modelo base; no verificado por el alcance del recuento del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (versión principal distribuida) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento
El modelo se basa en `HuggingFaceTB/SmolLM2-1.7B`, un transformer decoder-only de 1,7B parámetros. La model card no detalla el procedimiento de ajuste (fine-tuning) ni la composición exacta del dataset; únicamente indica que el modelo está especializado en sedimentología y que sus fuentes son textos de dominio público y publicaciones del USGS: Grabau (*Principles of Stratigraphy*, 1913), Colby (USGS Bulletin 1181-A, 1963), Guy (USGS TWRI Book 3 Ch. C1, 1970), Langbein y Leopold (USGS Professional Paper 422-L, 1968), McKee (USGS Water-Supply Paper 2326-B) y Simons, Richardson y Nordin (USGS Professional Paper 462-H, 1965).

No se informa del número de tokens de entrenamiento, la presencia de RLHF o DPO, ni de innovaciones técnicas de decodificación. La evaluación reported por el autor usa decodificación greedy y métrica token-set F1 sobre 55 preguntas retenidas, con el mismo scorer para modelo base y especializado.

## Capacidades
- Generación de texto en inglés con registro técnico de sedimentología.
- Respuesta a preguntas sobre tamaño de grano y clasificación (sorting), estructuras sedimentarias, transporte y depósito, procesos fluviales y eólicos, estratificación y procedencia.
- Recuerdo de conceptos de manual y terminología especializada con mejor fidelidad que el modelo base (mejora de +0,0833 en F1 token-set).
- Respuestas breves (unas pocas frases) orientadas a consulta directa.
- Ejecución totalmente offline en hardware convencional mediante GGUF Q4_K_M.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales (visión, audio).

## Casos de uso
- Consulta rápida de conceptos durante estudio de geología o sedimentología: el modelo responde en pocas frases sobre clasificación de grano, sorting o estructuras sedimentarias, sirviendo como apoyo de repaso offline sin conexión.
- Apoyo a la docencia universitaria: como asistente de consulta para estudiantes que necesitan una explicación breve de términos como "poor sorting en una arenisca" o procesos fluviales básicos, desplegado en un portátil con Ollama.
- Referencia de campo sin cobertura: al ejecutarse offline en ~1,1 GB, permite consultar terminología sedimentaria en portátiles o dispositivos con recursos limitados durante trabajo de campo.
- Prototipado de asistentes especializados de dominio: sirve como base cuantizada para integraciones en pipelines de generación de texto en inglés donde se requiere un modelo pequeño y con licencia Apache-2.0.
- Filtrado y primera pasada en pipelines de extracción documental geológica: el modelo puede generar resúmenes cortos o respuestas de clasificación terminológica antes de pasar a un modelo mayor.
- Evaluación comparativa de especialización por dominio: el examen cerrado de 55 preguntas con F1 token-set y baseline SmolLM2-1.7B permite reproducir el protocolo para medir si la especialización aporta mejora frente al base.
- Demostración educativa de fine-tuning y cuantización: el paquete (GGUF Q4_K_M, runner offline y registro del examen) ilustra el flujo completo desde un modelo base de 1,7B hasta un especialista desplegable.

## Benchmarks y rendimiento
Evaluación cerrada sobre 55 preguntas retenidas de sedimentología, métrica token-set F1 con decodificación greedy y el mismo scorer para ambos modelos:

| Modelo | Mean F1 |
|---|---|
| Base (SmolLM2-1.7B) | 0,1443 |
| Sedimentology Specialist | 0,2276 |

Mejora de +0,0833 frente al base, con intervalo de confianza bootstrap pareado al 95 % de [+0,0428, +0,1221] y umbral predefinido de +0,05: PASS. De las 55 filas del examen, 36 mejoraron, 15 empeoraron y 4 empataron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,1 GB para la versión GGUF Q4_K_M (tamaño del repo 1,1 GB); el modelo base en safetensors en fp16 requeriría aproximadamente 3,4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, etc.); también funciona en CPU.
- Cabe en GPU consumer: sí, en modelos con 2-4 GB de VRAM o más; en CPU es viable por el tamaño reducido.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-sedimentology`), llama.cpp (al ser GGUF), y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedimentology Specialist (este) | 1,7B | no disponible | Sedimentología (inglés) | Apache-2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B (base) | 1,7B | no disponible | Generalista | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | Generalista con instrucciones | Apache-2.0 | Hugging Face |
| Modelos 1-2B generalistas (p. ej., Qwen2.5-1.5B-Instruct) | ~1,5B | no disponible | Generalista multilingüe | Apache-2.0 | Hugging Face |

La ventaja frente a SmolLM2-1.7B base está cuantificada en el examen cerrado (+0,0833 F1 en 55 preguntas de sedimentología). Frente a modelos generalistas de tamaño similar, la especialización aporta terminología específica pero no cubre tareas generales ni multilingüismo (solo inglés).

## Limitaciones y advertencias
- Es un modelo demo/starter: el propio autor advierte de que puede ser fluido y estar equivocado; la mejora de +0,08 en F1 es real pero modesta.
- Riesgo de alucinación en terminología y valores numéricos; no debe usarse para decisiones de ingeniería, regulatorias o de seguridad.
- Cobertura sesgada hacia procesos fluviales: las fuentes principales son un texto de 1913 y publicaciones del USGS sobre sedimentos fluviales, por lo que algunos términos e interpretaciones son históricos.
- Solo inglés; no hay soporte documentado de otros idiomas.
- Longitud de contexto no disponible; no se recomienda para tareas que requieran ventanas largas.
- No se documentan capacidades de tool calling, agentes o multimodalidad.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor pide verificar cualquier dato crítico contra publicaciones actuales antes de uso profesional.
- La model card incluye enlaces a kits de pago en Gumroad (starter kit de 9 USD y Pro kit) además de los gratuitos en Hugging Face y Ollama; no son requisitos para usar el modelo.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sedimentology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-sedimentology
- Starter kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/lavsuq
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/sxmps
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
