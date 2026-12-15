# Jaf4r/kith-gemma-4-E2B-it-litert-lm

## Resumen

Kith es un ajuste fino de `google/gemma-4-E2B-it` publicado por el usuario Jaf4r, orientado a funcionar como cerebro local de una aplicación de acompañamiento ("companion") para Android. El modelo se distribuye en formato LiteRT-LM (`.litertlm`) y está pensado para ejecutarse íntegramente en el dispositivo mediante la librería LiteRT-LM de Google AI Edge, sin enviar datos a ningún servidor.

El ajuste persigue dos objetivos concretos: conversar con un tono cercano y coherente con siete personalidades definidas (cálido, divertido, descarado, directo, tranquilo, profesional y sin rodeos), evitando muletillas de asistente y preguntas de cierre sistemáticas; y extraer notas estructuradas (`FACT`, `EVENT`, `DAY`, `MOOD`, `NONE`) tras cada mensaje para que la aplicación mantenga memoria de planes, gustos y estados de ánimo.

Es relevante porque ilustra el flujo completo de especialización y despliegue on-device de un modelo pequeño: LoRA en dos rondas, fusión de pesos, exportación a LiteRT-LM con cuantización int4 y evaluación con un conjunto de pruebas propio. El repositorio ocupa 2,6 GB y solo incluye la parte de texto (sin visión ni audio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 E2B (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 (cache length declarada en la conversion) |
| Tipos de cuantizacion | int4 blockwise-32 con activaciones float32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `kith-gemma-4-E2B-it-int4.litertlm` de 2,64 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` (licencia Apache 2.0) y se ajusta mediante dos rondas de LoRA. Los datos de entrenamiento son 1.657 conversaciones sintéticas generadas por un modelo local de mayor tamaño y revisadas posteriormente, sin mensajes de personas reales. La pérdida en el conjunto de validación bajó de 4,34 a 0,96. Tras el ajuste, el LoRA se fusionó en los pesos base.

La conversión a LiteRT-LM se realizó con `litert-torch` 0.11.1 mediante la función `export_hf` y la receta `dynamic_wi4b32_afp32`, con longitud de caché de 4.096. El resultado es un único fichero `.litertlm` cuantizado a int4 con bloques de 32 pesos y activaciones en coma flotante. Se probó con LiteRT-LM 0.20.1 sobre CPU. Las partes de visión y audio del modelo base no están incluidas: el paquete es solo de texto.

## Capacidades

- Generación de texto conversacional con siete personalidades seleccionables.
- Extracción de notas estructuradas por mensaje en las categorías `FACT`, `EVENT`, `DAY`, `MOOD` y `NONE`.
- Estilo de respuesta controlado: evita cerrar sistemáticamente con preguntas y reduce el uso de frases típicas de asistente.
- Reconocimiento explícito de ser una IA (aunque de forma inconsistente, según el propio autor).
- Ejecución completamente local en Android mediante LiteRT-LM, sin conexión a servidor.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingüismo: limitado a inglés.
- Visión y audio: no incluidos en este paquete.

## Casos de uso

- Aplicación de compañía en Android: el modelo gestiona conversaciones multi-turno con un contexto de 4.096 tokens y mantiene un tono coherente con la personalidad elegida, todo en local y sin tráfico de red.
- Memoria personal ligera: tras cada mensaje emite líneas `FACT`, `EVENT`, `DAY` o `MOOD` que la app almacena para recordar planes, gustos y estados de ánimo y recuperarlos en conversaciones posteriores.
- Recordatorios y seguimiento de eventos: al detectar un `EVENT` (por ejemplo, una cita médica), la aplicación puede programar un aviso y preguntar después cómo fue.
- Asistente de diario o registro de estado de ánimo: las etiquetas `MOOD` y `DAY` permiten construir un histórico estructurado sin procesar el texto libre con otro modelo.
- Prototipado de asistentes con personalidad en dispositivos de gama media: sirve como base para experimentar con variantes de tono (profesional, directo, cálido) sin depender de la nube.
- Evaluación de pipelines on-device: útil como referencia para medir latencia y calidad de LiteRT-LM en CPU Android en comparación con el fichero oficial de Gemma 4 E2B.
- Chat privado sin conexión: escenarios con requisitos de privacidad estrictos (modo avión, datos sensibles) donde no se puede usar un servicio remoto.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 32 casos de toma de notas y 29 casos de respuesta (cada caso de respuesta ejecutado tres veces), con LiteRT-LM en CPU:

| Metrica | Gemma 4 E2B oficial | Kith |
|---|---|---|
| Notas detectadas correctamente | 76% | 84% |
| Comprobaciones de respuesta superadas | 98,4% | 98,6% |
| Respuestas terminadas en pregunta | 88% | 29% |
| Frases típicas de asistente por respuesta | 0,22 | 0,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero pesa 2,64 GB en int4; se recomienda al menos 3 GB de memoria libre en el dispositivo.
- GPU recomendadas: no disponibles para este formato; el autor solo ha probado en CPU (LiteRT-LM 0.20.1).
- Compatibilidad con GPU de consumo: no confirmada; el rendimiento en GPU de móvil no se ha medido.
- Opciones de despliegue: LiteRT-LM (librería de Google AI Edge) en Android. No se distribuye en GGUF, safetensors ni otros formatos habituales de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en CPU de escritorio, las respuestas tardan entre 2,3 y 3 veces más que el fichero oficial de Gemma 4 E2B, según el autor (Google usa herramientas de compilación no públicas). No hay cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kith (Gemma 4 E2B it, LiteRT-LM) | No disponible | 4.096 | Apache 2.0 | `.litertlm` int4 | Ajuste fino para companion en Android; solo texto |
| google/gemma-4-E2B-it | No disponible | No disponible | Apache 2.0 | No disponible | Base oficial; incluye visión y audio; más rápido en CPU según el autor |
| Alternativas on-device de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

La única comparación con cifras es frente al modelo base oficial, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Velocidad: entre 2,3 y 3 veces más lento que el fichero oficial de Gemma 4 E2B en CPU de escritorio; el rendimiento en GPU móvil no está medido.
- Honestidad sobre su naturaleza: ante preguntas como "¿qué has cenado?", suele responder que no come, pero no siempre aclara que es una IA.
- Tamano reducido: puede confundir fechas y cometer errores factuales; no debe usarse para decisiones importantes.
- No es un servicio médico ni terapéutico; en situaciones de crisis hay que contactar con servicios de emergencia.
- Idioma: solo inglés; no hay soporte multilingüe.
- Modalidad: sin visión ni audio, aunque el modelo base los incluya.
- Contexto limitado a 4.096 tokens.
- Licencia Apache 2.0: permite uso comercial, pero al ser una versión modificada de Gemma 4 E2B conviene conservar el aviso de cambios y la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.
- Evaluación realizada por el propio autor con un conjunto de pruebas pequeño (32 y 29 casos), no con benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Jaf4r/kith-gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
