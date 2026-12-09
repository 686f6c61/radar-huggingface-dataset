# DICPlay/RusMind-Momentum

## Resumen

RusMind-Momentum es un modelo de generación de texto en formato GGUF desarrollado por DICPlay dentro de su familia RusMind, orientada a inferencia local y offline en dispositivos de consumo. Se distribuye como un modelo derivado (fine-tune) de google/gemma-4-E2B-it, con 4.647.450.147 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos ligeros con arquitectura de mezcla de expertos (MoE). Su enfoque principal es el ruso y el inglés, y está pensado para ejecutarse en navegador, teléfonos y portátiles sin conexión a internet.

La relevancia del modelo radica en su posicionamiento en el benchmark ruso MERA v2, donde DICPlay reporta un 0,136 de puntuación global, superando a modelos con muchos más parámetros activos como T-lite (8B) o RuadaptQwen3-8B. El repositorio incluye múltiples versiones guardadas del modelo en formato GGUF para llama.cpp, LM Studio y Ollama, con un tamaño total de 304,3 GB en el repo (suma de todas las cuantizaciones y versiones históricas).

La licencia es propietaria (rusmind-license), no open source, con contacto explícito para licencias de organización. El modelo se actualizó por última vez en diciembre de 2026 y acumula 27.134 descargas y 17 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | ~2.000 millones por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples variantes; la model card menciona desde 2,5 GB) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria, license_name: other) |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-4-E2B-it, una arquitectura de mezcla de expertos (MoE) con 4.647 millones de parámetros totales y aproximadamente 2.000 millones activos por token. Esta configuración permite un coste computacional de inferencia comparable a un modelo denso de 2B, manteniendo una capacidad de representación mayor. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que se trata de un derivado ajustado de la base Gemma 4 E2B instruct.

La innovación principal declarada por el autor es la eficiencia en dispositivo: el modelo "vuela directamente en el navegador y en el teléfono" gracias a sus 2B parámetros activos, y se distribuye exclusivamente en GGUF para su uso con llama.cpp, LM Studio y Ollama. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento explícitos en la información disponible.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento y resolución de tareas lógicas (la model card afirma ser "2 veces más preciso que T-lite" en tareas lógicas).
- Comprensión de cultura y regiones de Rusia (primera posición en MERA v2 entre modelos de hasta 5B).
- Tareas "humanocéntricas": comprensión de personajes, humor y palabras con significados opuestos.
- Corrección ortográfica y de puntuación en ruso (0,719 en la prueba de ortografía de MERA v2).
- Seguimiento de instrucciones complejas y llamada a herramientas (tool calling), según la model card.
- Ejecución offline y on-device, sin conexión a internet.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido para este modelo concreto.

## Casos de uso

- Asistentes conversacionales offline en ruso: el modelo puede gestionar diálogos multi-turno en dispositivos sin conexión, gracias a su formato GGUF y su reducido coste de inferencia (~2B activos), adecuado para aplicaciones de escritorio o móviles.
- Corrección y edición de texto en ruso: uso directo para ortografía, puntuación y estilo, aprovechando su puntuación de 0,719 en la prueba correspondiente de MERA v2.
- Atención al cliente en ruso para pymes: despliegue local en un servidor modesto o portátil para responder consultas frecuentes sin depender de APIs en la nube.
- Generación de contenido cultural y regional: redacción de textos adaptados a contextos regionales rusos, donde el modelo lidera entre los modelos de hasta 5B en MERA v2.
- Integración en pipelines de CI/CD para revisión de textos o generación de documentación en ruso, mediante llama.cpp o LM Studio con tool calling.
- Aplicaciones educativas y de tutoría lingüística: explicación de matices, humor y expresiones en ruso, aprovechando sus capacidades "humanocéntricas".
- Prototipado rápido en navegador: demos web que ejecutan el modelo en el cliente sin backend, gracias a su tamaño reducido y formato GGUF.

## Benchmarks y rendimiento

Datos reportados por el autor en MERA v2 (benchmark ruso del AI Alliance, con metodología de SberDevices, MTS AI, Skoltech y HSE):

| Modelo | Parámetros activos | MERA v2 (global) |
|---|---|---|
| RusMind-Momentum | ~2B | 0,136 |
| RuadaptQwen3-8B | 8B | 0,130 |
| T-lite (T-Bank) | 8B | no disponible en el extracto |
| LFM2.5 (Liquid AI) | 2,6B | no disponible en el extracto |
| A-Vibe (Avito) | 8B | no disponible en el extracto |

La model card afirma además que Momentum es nº1 entre modelos de hasta 5B en puntuación global, cultura y regiones de Rusia, y tareas humanocéntricas, y que supera a T-lite, RuadaptQwen3-8B, A-Vibe y Zero-Mistral-Small (24B) en razonamiento. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2,5 GB para la cuantización más pequeña (según la model card), hasta ~5-6 GB para cuantizaciones de mayor precisión (estimación basada en 4,6B parámetros totales).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4/Q5; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con al menos 4-6 GB de VRAM; también en CPU y en dispositivos móviles de gama alta.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y potencialmente navegador vía WebGPU/WASM (la model card menciona ejecución en navegador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | MERA v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind-Momentum | 4,6B / ~2B | no disponible | 0,136 | rusmind-license (propietaria) | GGUF en HF |
| RuadaptQwen3-8B | 8B / 8B | no disponible | 0,130 | no disponible | no disponible |
| T-lite (T-Bank) | 8B / 8B | no disponible | no disponible | no disponible | no disponible |
| LFM2.5 (Liquid AI) | 2,6B / no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemma 4 E2B (Google) | ~2B activos | no disponible | no disponible | Gemma license | no disponible |

Momentum destaca por ofrecer un rendimiento en MERA v2 superior a modelos con el cuádruple de parámetros activos, aunque con una licencia propietaria que limita su uso comercial sin acuerdo.

## Limitaciones y advertencias

- Licencia propietaria (rusmind-license): el uso comercial requiere contacto con el autor; no es open source.
- Idiomas limitados a ruso e inglés; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación inherente a modelos de ~2B activos, especialmente en tareas de conocimiento factual.
- Sesgos potenciales derivados del dataset de ajuste, no documentado, con posible sesgo hacia contextos rusos.
- Longitud de contexto no especificada: puede ser insuficiente para tareas de contexto largo.
- La model card contiene afirmaciones de marketing no verificables de forma independiente (por ejemplo, comparaciones con GigaChat 3.5 Ultra o T-pro) que deben tomarse con cautela.
- El repositorio de 304,3 GB incluye múltiples versiones históricas; conviene seleccionar la cuantización adecuada para evitar descargas innecesarias.
- No se documentan mecanismos de seguridad, moderación ni filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Momentum
- Demo oficial: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo relacionado (Sokol 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo relacionado (Vspyshka 4.7): https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Modelo relacionado (Zernyshko 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo relacionado (Malysh 4.7): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo relacionado (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
