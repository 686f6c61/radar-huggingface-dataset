# DICPlay/RusMind-Zernyshko-1.9

## Resumen

RusMind Зёрнышко 1.9 (Zernyshko, "semilla" en ruso) es un modelo de lenguaje de 83 millones de parámetros desarrollado por DICPlay, entrenado desde cero con tokenizador propio y orientado exclusivamente al ruso. Forma parte de la familia RusMind, una línea de modelos de distintos tamaños (desde este Зёрнышко hasta Знание) que el autor presenta como "IA nacional" rusa. Su propuesta central es la eficiencia extrema: el modelo ocupa unos 167 MB en pesos originales y está pensado para ejecutarse completamente offline en portátiles e incluso teléfonos.

La arquitectura es un transformer decoder-only de 10 capas y dimensión oculta 768, con una ventana de contexto de 1024 tokens y formato de diálogo ChatML. El entrenamiento se realizó en tres fases: primero 310 millones de tokens de web en ruso filtrados con un pipeline propio anti-publicidad y anti-spam, después una fase de diálogos y finalmente una fase de refuerzo de conocimiento sobre Rusia. La versión 1.9 se centra en mejorar la puntuación y la corrección ortográfica respecto a la 1.6.

El modelo es relevante para quienes necesitan un generador de texto ruso ultraligero, desplegable en hardware muy modesto, con memoria conversacional básica y conocimiento factual sobre cultura e historia rusas. No compite en capacidades generales con modelos de miles de millones de parámetros, pero su huella y su coste de inferencia son mínimos. La licencia es propia (RusMind License) y restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura propia RusMind AI, requiere `trust_remote_code`) |
| Parametros totales | 83.083.008 (10 capas x 768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; cuantizaciones concretas no disponibles |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay), licencia propia tipo "other" |
| Formato de pesos | safetensors (transformers); GGUF en `DICPlay/RusMind-Zernyshko-1.9-GGUF` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con dimensión 768, entrenado íntegramente desde cero (no es un fine-tuning de un modelo existente) y con tokenizador propio. Emplea el formato de conversación ChatML y una arquitectura personalizada de RusMind AI, lo que obliga a cargarlo con `trust_remote_code=True`. El tamaño del repositorio es de 0,2 GB y los pesos originales rondan los 167 MB.

El entrenamiento se estructuró en tres etapas: (1) 310 millones de tokens de web en ruso, procesados con un filtro propio de publicidad y spam; (2) una etapa de diálogo conversacional; y (3) una etapa específica de consolidación de conocimiento sobre Rusia (historia, cultura, símbolos). No se documentan en la información disponible detalles sobre uso de RLHF, DPO, número total de tokens de las fases 2 y 3, ni composición exacta del dataset. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso, con formato ChatML y soporte de plantilla de chat vía `apply_chat_template`.
- Memoria conversacional de datos personales: retiene nombre (incluidos nombres poco comunes como Evlampia o Feofán), ciudad, edad y nombre de mascota; el autor reporta 8 de 8 en su test de memoria.
- Conocimiento factual sobre Rusia: historia, cultura y símbolos; el autor reporta 12 de 12 en su batería de 12 preguntas (por ejemplo, el águila bicéfala del escudo o la Maslenitsa).
- Corrección ortográfica y puntuación en ruso: mejora medible en tareas SAGE de puntuación y ortografía.
- Razonamiento básico y comprensión de situaciones cotidianas y chistes (métricas NewReasoning y LIMUR de MERA 2.0).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional offline en dispositivos de gama baja: con 83 M de parámetros y ~167 MB, puede ejecutarse en un portátil o teléfono sin conexión, gestionando diálogos multi-turno dentro de su ventana de 1024 tokens.
- Corrección ortográfica y de puntuación en ruso: útil como paso de post-procesado en pipelines de redacción o en editores de texto, dado su rendimiento en las tareas SAGE de puntuación y ortografía.
- Chatbot de atención al cliente en ruso para dominios acotados: su memoria de datos del usuario (nombre, ciudad, edad) permite conversaciones personalizadas breves en entornos con recursos de cómputo mínimos.
- Tutor o asistente educativo sobre cultura e historia rusas: su fase de entrenamiento específica sobre Rusia lo hace adecuado para preguntas factuales básicas en contextos educativos.
- Prototipado rápido y pruebas de concepto: al ser tan ligero, sirve para validar pipelines de generación de texto, plantillas ChatML o integraciones con llama.cpp/Ollama antes de escalar a modelos mayores.
- Generación de texto ruso en entornos embebidos o con restricciones de privacidad: al funcionar totalmente offline, permite procesar texto sin enviar datos a servicios externos.
- Filtrado y clasificación de texto ruso conversacional: su comprensión de situaciones cotidianas (LIMUR) puede aprovecharse para tareas ligeras de moderación o etiquetado.

## Benchmarks y rendimiento

Datos reportados por el autor según la metodología MERA 2.0:

| Tarea | Zernyshko 1.9 | Zernyshko 1.6 |
|---|---|---|
| Puntuación (SAGE, comas) | 0,34 | 0,27 |
| Corrección ortográfica (SAGE) | 0,10–0,15 | 0,06 |
| Puntuación global MERA 2.0 | 0,048 | no disponible |
| Lógica (NewReasoning) | 0,12–0,13 | no disponible |
| Comprensión de chistes y situaciones (LIMUR) | 0,21–0,22 | no disponible |

El autor afirma que el 0,048 global de MERA 2.0 está "al nivel de SmolLM-3B, un modelo 36 veces mayor". No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~332 MB de pesos más overhead de activaciones); en cuantización GGUF de 4 bits, del orden de 50–100 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo está diseñado para CPU. Una RTX 4090 o A100 lo ejecutarían con latencia despreciable, pero no son necesarias.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o inferior, y en iGPU; también en CPU y en teléfonos según el autor.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera generación en tiempo real en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| RusMind Zernyshko 1.9 | 83 M | 1024 | Ruso | RusMind License (no comercial sin acuerdo) | Entrenado desde cero; arquitectura propia; GGUF disponible |
| SmolLM-3B | 3 000 M | no disponible | Multilingüe | Apache 2.0 (según información pública) | Citado por el autor como referencia de rendimiento MERA 2.0 |
| Qwen2.5-0.5B | ~500 M | 32 768 (según información pública) | Multilingüe | Apache 2.0 (según información pública) | Alternativa multilingüe de tamaño pequeño; no especializada en ruso |

La comparación directa es limitada: no se dispone de datos de benchmarks comunes entre estos modelos en la información proporcionada. La ventaja diferencial de Zernyshko 1.9 es su tamaño mínimo y su especialización en ruso; su desventaja es la licencia restrictiva y la falta de capacidades multilingües o de tool calling.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo ruso: no se documenta competencia en otros idiomas.
- Riesgo elevado de alucinación en conocimiento factual fuera del dominio ruso entrenado; los benchmarks globales (MERA 2.0 = 0,048) indican capacidades generales muy bajas.
- Sesgos potenciales derivados de la fase de "consolidación de conocimiento sobre Rusia", que puede introducir una perspectiva sesgada en temas históricos y culturales.
- Licencia RusMind License: uso comercial, reventa, distribución de versiones modificadas e integración en productos requieren contrato escrito con DICPlay; el modelo se ofrece "tal cual", sin garantías.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- No se documentan capacidades de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines complejos.
- No hay información sobre el proceso de alineación (RLHF/DPO) ni sobre evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9
- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9-GGUF
- Versión posterior de la familia: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
