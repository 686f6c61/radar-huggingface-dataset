# DICPlay/RusMind-Momentum

## Resumen

RusMind-Momentum (RusMind · Моментум) es un modelo de lenguaje afinado por DICPlay a partir de google/gemma-4-E2B-it, orientado a inferencia local y sin conexión en dispositivos de gama alta, portátiles y teléfonos. Se distribuye principalmente en formato GGUF para llama.cpp, LM Studio y Ollama, con un tamaño de descarga desde 2,5 GB según cuantización. El modelo forma parte de una familia más amplia (Zernyshko, Malysh, Momentum, Vspyshka, Sokol, Znanie) y está especializado en ruso e inglés.

La propuesta central es un modelo Mixture-of-Experts (MoE) de 4.647.450.147 parámetros totales, de los cuales aproximadamente 2.000 millones se activan por token, lo que permite ejecución en hardware modesto manteniendo una calidad competitiva en tareas en ruso. Según la model card, Momentum ocupa el primer puesto por puntuación global en MERA v2 entre modelos de hasta 5.000 millones de parámetros, por delante de LFM2.5 de Liquid AI, Gemma 4 E2B de Google y Qwen3.5-4B de Alibaba.

La relevancia actual radica en su posicionamiento como modelo "nacional" ruso de código disponible para uso offline, con licencia propia (rusmind-license) que requiere contacto con el autor para uso organizacional. El repositorio acumula 17.455 descargas y 16 likes, con un tamaño total de 181,4 GB que refleja la inclusión de múltiples versiones y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | ~2.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles; descarga desde 2,5 GB) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (license: other; requiere licencia para organizaciones) |
| Formato de pesos | GGUF (librería gguf); safetensors referenciado en metadatos de parámetros |

## Arquitectura y entrenamiento

El modelo es un fine-tune de google/gemma-4-E2B-it, una arquitectura Mixture-of-Experts en la que solo una fracción de los parámetros totales (aproximadamente 2.000 millones de 4.647 millones) se activa durante la inferencia. Esta configuración reduce el coste computacional por token y permite despliegue en CPU y GPU de consumo, manteniendo una capacidad de representación propia de un modelo de mayor tamaño total. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La información disponible indica que el ajuste se orienta a ruso e inglés y a tareas evaluadas en MERA v2: razonamiento, cultura y regiones de Rusia, comprensión de personas, lógica y corrección ortográfica y de puntuación. La model card menciona mejoras del 5 % en la puntuación global respecto a Momentum 4.6.5 y del 37 % respecto a la "modelo abierto original del mismo tamaño", aunque no se especifican los detalles metodológicos del entrenamiento ni la innovación técnica concreta más allá de la arquitectura MoE heredada del modelo base.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento y resolución de problemas lógicos (la model card afirma el doble de precisión que T-lite en tareas lógicas).
- Comprensión de cultura y regiones de Rusia.
- Tareas "humanocéntricas": comprensión de personajes, humor y palabras con significados opuestos.
- Corrección ortográfica y de puntuación en ruso (0,719 en la métrica correspondiente de MERA v2).
- Seguimiento de instrucciones complejas y llamada a herramientas (tool calling) según la model card.
- Ejecución local y offline en dispositivos, sin conexión a internet.
- Capacidad multilingüe limitada a ruso e inglés.

## Casos de uso

- Asistentes conversacionales offline en ruso: el modelo puede desplegarse en teléfonos y portátiles mediante GGUF y llama.cpp, gestionando conversaciones multi-turno sin conexión y sin enviar datos a servidores externos.
- Corrección y edición de textos en ruso: gracias a su métrica de 0,719 en corrección ortográfica y de puntuación, resulta adecuado para herramientas de escritura integradas en procesadores de texto o correctores locales.
- Atención al cliente en ruso con requisitos de privacidad: al ejecutarse en el dispositivo, permite gestionar consultas sin exponer datos personales a la nube, útil en sectores regulados.
- Generación de contenido cultural y regional: su primer puesto en cultura y regiones de Rusia entre modelos de hasta 5.000 millones lo hace idóneo para aplicaciones de divulgación, turismo o medios centrados en el contexto ruso.
- Prototipado rápido en entornos con hardware limitado: con unos 2.000 millones de parámetros activos, se puede integrar en pipelines de CI/CD o demos interactivas en portátiles sin GPU dedicada.
- Educación y tutoría en ruso: el modelo puede emplearse para explicar conceptos, corregir ejercicios y mantener diálogos de apoyo al estudio en entornos escolares con equipos modestos.
- Integración en agentes con tool calling: la model card menciona soporte de llamada a herramientas, lo que permite construir flujos de automatización que consulten APIs locales o ejecuten acciones en el dispositivo.

## Benchmarks y rendimiento

Datos de MERA v2 citados en la model card (puntuación global):

| Modelo | Parámetros | Puntuación MERA v2 |
|---|---|---|
| RusMind Momentum | 4,6 B totales / ~2 B activos | No especificado en el fragmento disponible |
| RuadaptQwen3-8B | 8 B | inferior a Momentum (según la card) |
| T-lite (T-Bank) | 8 B | inferior a Momentum (según la card) |
| LFM2.5 (Liquid AI) | 2,6 B | inferior a Momentum (según la card) |
| Gemma 4 E2B (Google) | no disponible | inferior a Momentum (según la card) |
| Qwen3.5-4B (Alibaba) | 4 B | inferior a Momentum (según la card) |
| A-Vibe (Avito) | no disponible | inferior a Momentum (según la card) |
| Zero-Mistral-Small | 24 B | inferior a Momentum (según la card) |

La model card afirma que Momentum es el número 1 por puntuación global entre modelos de hasta 5.000 millones de parámetros en MERA v2, y que supera a T-lite, RuadaptQwen3-8B, A-Vibe y Zero-Mistral-Small. Sin embargo, el fragmento disponible no incluye la puntuación numérica concreta de Momentum en la tabla comparativa, por lo que no se reproduce un valor exacto. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de descarga desde 2,5 GB sugiere que las cuantizaciones más bajas caben en GPUs de 4-6 GB y las más altas requieren 8-16 GB.
- GPU recomendadas: no especificadas en la información disponible; por el perfil MoE de ~2 B activos, es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y para CPU.
- Cabe en GPU de consumo: sí, según la model card ("en PCs potentes, portátiles y teléfonos insignia").
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Momentum | 4,6 B totales / ~2 B activos | no disponible | №1 hasta 5 B (según card) | rusmind-license | GGUF en HF |
| LFM2.5 (Liquid AI) | 2,6 B | no disponible | inferior a Momentum | no disponible | no disponible |
| Gemma 4 E2B (Google) | no disponible | no disponible | inferior a Momentum | no disponible | no disponible |
| Qwen3.5-4B (Alibaba) | 4 B | no disponible | inferior a Momentum | no disponible | no disponible |
| T-lite (T-Bank) | 8 B | no disponible | inferior a Momentum | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ruso e inglés; no se garantiza un rendimiento adecuado en castellano u otras lenguas.
- Licencia rusmind-license: el uso organizacional requiere licencia específica contactando con el autor; revisar los términos antes de uso comercial.
- Riesgo de alucinación inherente a modelos de este tamaño; la model card no documenta evaluaciones de factualidad.
- Sesgos potenciales derivados del corpus de entrenamiento, no documentados en la información disponible.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con documentos largos.
- El repositorio de 181,4 GB incluye múltiples versiones y cuantizaciones; es necesario seleccionar el archivo GGUF adecuado al hardware.
- Las afirmaciones de rendimiento proceden de la propia model card y de MERA v2; conviene verificarlas de forma independiente antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-Momentum
- Demo: https://rusmind.ru
- Contacto Telegram: https://t.me/DanKirillin
- Contacto MAX: https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo relacionado (Zernyshko): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo relacionado (Malysh): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo relacionado (Vspyshka): https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo relacionado (Sokol): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo relacionado (Znanie): https://huggingface.co/DICPlay/RusMind-Znanie
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
