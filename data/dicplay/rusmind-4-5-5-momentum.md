# DICPlay/RusMind-4.5.5-Momentum

## Resumen

RusMind 4.5.5 · Моментум es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DICPlay, orientado a inferencia en dispositivo (on-device) y uso sin conexión. Se presenta como parte de la línea "RusMind", una familia de modelos "nacionales" rusos con especial énfasis en el idioma ruso, la cultura y las regiones de Rusia, y en tareas humanocéntricas. El modelo es un fine-tune de `google/gemma-4-E2B-it` y se distribuye principalmente en formato GGUF para llama.cpp, LM Studio y Ollama.

El modelo cuenta con 4.647.450.147 parámetros totales según los pesos reales en safetensors, aunque la model card indica 4,6 mil millones de parámetros totales y 2 mil millones activos durante la generación, lo que confirma su naturaleza MoE. Está diseñado para ejecutarse en portátiles, ordenadores convencionales y teléfonos móviles, incluyendo el navegador, lo que lo posiciona como una opción de despliegue ligero para aplicaciones en ruso y en inglés.

La relevancia actual del modelo radica en su posicionamiento dentro del benchmark independiente MERA v2 (Multimodal Evaluation for Russian-language Architectures), donde la familia RusMind reporta buenos resultados en la categoría de modelos de menos de 5 mil millones de parámetros, especialmente en cultura y regiones de Rusia y en tareas humanocéntricas. No obstante, la model card recomienda migrar a la versión 4.7, lo que sugiere que esta 4.5.5 es una versión intermedia dentro de una línea en rápida evolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), fine-tune de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 (4,6 mil millones) |
| Parametros activos | 2 mil millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas en la información disponible) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia, marcada como "other") |
| Formato de pesos | GGUF (librería gguf); repo de 9,3 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) heredada de `google/gemma-4-E2B-it`, con 4,6 mil millones de parámetros totales y aproximadamente 2 mil millones activos por token durante la inferencia. Esta configuración permite un cómputo reducido en comparación con un modelo denso del mismo tamaño total, lo que explica su viabilidad para ejecución en dispositivo y en navegador. El fine-tune se ha orientado específicamente al ruso, incluyendo lógica, acertijos, habla coloquial rusa, comprensión de personajes y corrección de puntuación.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La model card menciona mejoras en la versión 4.5.5 respecto a versiones anteriores en lógica, acertijos, habla coloquial rusa, comprensión de a quién va dirigida la pregunta y puntuación gramatical, así como un formato de respuesta estricto y cuidado en tareas de examen. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento lógico y resolución de acertijos y tareas de lógica (mejorado en 4.5.5).
- Comprensión de habla coloquial rusa y de personajes, incluyendo humor y palabras con significados opuestos.
- Corrección ortográfica y de puntuación en ruso (reportada una puntuación de 0,719 en la tarea de corrección de ortografía y puntuación de MERA, según la model card de la familia).
- Seguimiento de instrucciones complejas y formato estricto de respuestas en tareas de examen.
- Llamada a herramientas (tool calling / function calling), mencionado en la model card de la familia RusMind.
- Capacidades humanocéntricas (comprensión de personas), destacadas como punto fuerte en MERA.
- Conocimiento de cultura y regiones de Rusia.
- Ejecución en dispositivo y sin conexión (on-device, offline).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) para esta versión concreta.

## Casos de uso

- Asistentes conversacionales en ruso sin conexión: el modelo puede gestionar conversaciones multi-turno en portátiles y teléfonos sin depender de la nube, lo que resulta adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Corrección y edición de textos en ruso: gracias a sus mejoras en ortografía y puntuación, puede integrarse en herramientas de escritura para revisar y pulir textos de usuarios.
- Atención al cliente en ruso: su capacidad de seguir instrucciones complejas y su enfoque humanocéntrico lo hacen apto para gestionar consultas de soporte con un tono adecuado.
- Aplicaciones educativas y de examen: su formato de respuesta estricto y cuidado en tareas de examen permite usarlo en plataformas de evaluación y tutoría.
- Procesamiento de lenguaje natural en el navegador: al ejecutarse en el navegador y en dispositivos móviles, puede emplearse en demos interactivas y aplicaciones web ligeras sin backend de GPU.
- Integración en pipelines de agentes con tool calling: puede invocar funciones y herramientas en flujos de automatización, aunque su ventana de contexto no está documentada y conviene validarla antes de producción.
- Filtrado y clasificación de contenido en ruso: su conocimiento de cultura y regiones de Rusia puede aprovecharse para tareas de moderación o etiquetado con matices locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para RusMind 4.5.5 · Моментум en la información disponible. La model card incluye datos de la familia RusMind en MERA v2, pero corresponden a otras versiones (4.7 · Вспышка, 4.7 · Сокол) y no a esta 4.5.5. Los datos citados de la familia se recogen a continuación solo como contexto, no como resultados de este modelo:

| Modelo (familia RusMind) | Parametros | MERA v2 (general) |
|---|---|---|
| RusMind Вспышка 4.7 | 7,5 mil millones | 0,191 |
| Qwen3.5-9B (Alibaba) | 9 mil millones | 0,186 |
| Gemma 4 E4B (Google) | 8 mil millones | 0,170 |
| RuadaptQwen3-32B | 32 mil millones | 0,163 |
| Zero-Mistral | 24 mil millones | 0,160 |
| T-lite (T-Bank) | 8 mil millones | 0,130 |

Para RusMind 4.5.5 · Моментум no se dispone de puntuación MERA v2 publicada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 4,6 mil millones de parámetros totales y 2 mil millones activos, las cuantizaciones GGUF de 4 bits deberían situarse en torno a 3-4 GB, aunque no se confirma en la información.
- GPU recomendadas: no disponible. Por su orientación on-device, está pensado para CPU y GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado su tamaño y formato GGUF, aunque no se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y entornos compatibles con GGUF; la model card menciona ejecución en navegador y teléfono.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RusMind 4.5.5 · Моментум | 4,6 mil millones totales / 2 mil millones activos | no disponible | rusmind-license (propia) | GGUF en Hugging Face |
| Gemma 4 E2B-it (Google) | 2 mil millones (modelo base) | no disponible | licencia de Google (no disponible en detalle) | pesos abiertos |
| T-lite (T-Bank) | 8 mil millones | no disponible | no disponible | no disponible |
| Qwen3.5-9B (Alibaba) | 9 mil millones | no disponible | no disponible | no disponible |

La comparación de rendimiento entre estos modelos no está disponible para RusMind 4.5.5 en la información proporcionada; los datos MERA citados en la model card corresponden a otras versiones de la familia.

## Limitaciones y advertencias

- La model card recomienda explícitamente migrar a RusMind 4.7 · Моментум, lo que indica que esta versión 4.5.5 puede quedar desactualizada.
- La licencia es propia (rusmind-license), marcada como "other"; es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la información disponible.
- El modelo está orientado principalmente al ruso y al inglés; su rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está disponible, lo que limita la planificación de aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Al ser un fine-tune de un modelo base de Google, pueden aplicarse restricciones adicionales derivadas de la licencia del modelo base.
- No se especifican cuantizaciones GGUF concretas ni sus tamaños, lo que dificulta estimar con precisión los requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.5.5-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Versión recomendada 4.7 · Моментум: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- RusMind 4.7 · Сокол: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind 4.7 · Вспышка: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- RusMind Малыш 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- RusMind Зёрнышко 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- RusMind Вспышка: https://huggingface.co/DICPlay/RusMind-Vspyshka
- RusMind Сокол: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind Знание: https://huggingface.co/DICPlay/RusMind-Znanie
- Demo: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
