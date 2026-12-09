# DICPlay/RusMind-4.7-Momentum

## Resumen

RusMind 4.7 · Моментум (Momentum) es un modelo de lenguaje ligero desarrollado por DICPlay, orientado a inferencia local y sin conexión en dispositivos de consumo (portátiles, equipos de sobremesa convencionales y teléfonos). Se distribuye exclusivamente en formato GGUF para llama.cpp y ecosistemas compatibles (LM Studio, Ollama), con soporte nativo de ruso e inglés. El modelo declara 4.647.450.147 parámetros totales y, según la model card, activa aproximadamente 2.000 millones durante la inferencia, lo que lo sitúa en la categoría de modelos eficientes para ejecución on-device.

El modelo se presenta como parte de una familia más amplia (RusMind 4.7) con variantes como Zérnyshko, Malysh, Vspyshka, Sokol y Znanie. La model card lo posiciona como el eslabón intermedio de la gama, con especial énfasis en razonamiento, conocimiento de la cultura y regiones de Rusia, corrección ortográfica y seguimiento de instrucciones complejas. El autor reporta un resultado de 0,136 en el benchmark MERA v2, superior a T-lite (T-Bank) y a LFM2.5 (Liquid AI) según sus propias cifras.

La relevancia actual del modelo radica en su propuesta de ejecución totalmente offline en hardware modesto, con licencia propia (rusmind-license) que requiere contacto con el autor para uso organizacional. Está construido sobre google/gemma-4-E2B-it como modelo base, según los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it); no se detalla si emplea MoE u otra variante |
| Parametros totales | 4.647.450.147 |
| Parametros activos | aproximadamente 2.000 millones (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye múltiples cuantizaciones; no se detallan los niveles exactos) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | rusmind-license (licencia propia; uso organizacional requiere contacto con el autor) |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de google/gemma-4-E2B-it, un transformer de la familia Gemma 4. La model card menciona 4.647 millones de parámetros totales con aproximadamente 2.000 millones activos durante la inferencia, lo que sugiere una arquitectura con activación selectiva de parámetros (posiblemente Mixture of Experts o una variante de activación condicional), aunque el autor no especifica el mecanismo exacto. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

La model card destaca mejoras respecto a la versión base en razonamiento, comprensión de matices humanos (personajes, humor, antónimos), seguimiento de instrucciones con múltiples requisitos, conocimiento de la cultura e historia de Rusia, y corrección ortográfica y de puntuación en ruso. También menciona que un canal independiente japonés (Future Craft Lab) evaluó el modelo en comprensión del japonés con matices de cortesía, razonamiento estable y generación de código, aunque esta capacidad no figura en los idiomas oficialmente soportados. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento multi-paso (la model card lo describe como el mejor de la línea Momentum en razonamiento).
- Seguimiento de instrucciones complejas con múltiples restricciones simultáneas.
- Conocimiento de cultura, regiones e historia de Rusia (eventos, fechas, personalidades).
- Corrección ortográfica y de puntuación en ruso (0,719 en la tarea de ortografía de MERA v2 según el autor).
- Comprensión de matices humanos: personajes, humor y palabras con significados opuestos.
- Generación de código y razonamiento estable (evaluado por un canal independiente japonés, según la model card).
- Comprensión del japonés con matices de cortesía (reportado por terceros, no listado como idioma oficial).
- Invocación de herramientas (tool calling), mencionada explícitamente en la model card.
- Ejecución offline y on-device, sin conexión a internet.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito para esta variante.

## Casos de uso

- Asistentes locales sin conexión: el modelo puede desplegarse en portátiles y teléfonos mediante llama.cpp u Ollama, ofreciendo respuestas conversacionales sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad limitada.
- Atención al cliente en ruso: su entrenamiento específico en ruso, corrección ortográfica y seguimiento de instrucciones complejas lo hacen apto para gestionar conversaciones multi-turno en centros de soporte con procesamiento local.
- Procesamiento de documentación administrativa rusa: la corrección de puntuación y ortografía y el conocimiento de cultura y regiones facilitan tareas de normalización, resumen y revisión de textos en organismos o empresas que operan en ruso.
- Educación y tutoría: el modelo puede explicar conceptos de historia y cultura de Rusia y mantener diálogos de razonamiento paso a paso, útil en aplicaciones educativas offline para dispositivos de bajo consumo.
- Automatización de tareas con tool calling: su soporte de invocación de herramientas permite integrarlo en asistentes que consulten APIs locales o ejecuten acciones estructuradas en pipelines de automatización.
- Desarrollo de prototipos y demos: al ejecutarse en hardware de consumo y en el navegador (según el autor), sirve para validar ideas de producto basadas en LLM sin costes de infraestructura cloud.
- Asistencia en programación ligera: aunque no es su foco principal, la model card reporta generación de código estable, lo que permite usarlo como autocompletado o asistente en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y se refieren al benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), gestionado por la Alianza en el ámbito de la IA (Sber, Yandex, MTS, VK, Gazprom Neft y RFDI). Según el autor, Momentum obtiene un total de 0,136, superior a T-lite (T-Bank) y a LFM2.5 (Liquid AI), y un 37 % por encima del modelo base abierto del mismo tamaño. También se afirma que es el número 1 entre modelos de hasta 5.000 millones de parámetros en cultura y regiones de Rusia. No se han publicado resultados detallados por tarea ni comparativas numéricas completas en la información disponible.

| Benchmark | RusMind Momentum 4.7 | Referencia citada | Nota |
|---|---|---|---|
| MERA v2 (total) | 0,136 | T-lite (T-Bank), LFM2.5 (Liquid AI) | Superior según el autor; sin cifras exactas de los rivales en esta ficha |
| MERA v2 (ortografía/puntuación) | 0,719 | no disponible | Dato reportado en la model card |
| MERA v2 (cultura y regiones de Rusia) | no disponible (número 1 hasta 5B según el autor) | no disponible | Afirmación cualitativa del autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 4,65 mil millones de parámetros en GGUF, las cuantizaciones típicas de 4 bits rondarían los 2,5-3 GB, y las de 8 bits en torno a 5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamaño, debería ejecutarse en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores, así como en Apple Silicon (M1/M2/M3) con memoria unificada.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 6 GB o más de VRAM en cuantización de 4 bits.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mencionados en la model card); también compatible con endpoints según los tags de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MERA v2 (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind 4.7 · Momentum | 4,65B (≈2B activos) | no disponible | 0,136 (según autor) | rusmind-license | GGUF en Hugging Face |
| T-lite (T-Bank) | 8B | no disponible | inferior a Momentum según el autor | no disponible | no disponible |
| LFM2.5 (Liquid AI) | no disponible | no disponible | inferior a Momentum según el autor | no disponible | no disponible |
| Gemma 4 E2B (Google) | ≈2B | no disponible | inferior a Momentum según el autor (categoría hasta 5B) | Gemma license | pesos abiertos |

La comparativa se basa exclusivamente en las afirmaciones de la model card; no se dispone de cifras independientes verificadas para el resto de modelos en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar especializado en ruso y en la cultura de Rusia, puede presentar sesgos culturales y geográficos en sus respuestas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se reportan evaluaciones específicas de factualidad.
- Limitaciones de contexto e idioma: solo ruso e inglés están oficialmente soportados; la longitud de contexto no está especificada, lo que impide planificar casos de uso con documentos largos.
- Restricciones de licencia: la rusmind-license es una licencia propia; el uso organizacional requiere contactar con el autor (Telegram o MAX), lo que puede limitar la adopción comercial sin acuerdo previo.
- Caveats para producción: la ausencia de datos sobre contexto, cuantizaciones exactas y latencia dificulta el dimensionamiento de infraestructura; las afirmaciones de rendimiento proceden del propio autor y no se han verificado de forma independiente en esta ficha.
- El modelo se distribuye solo en GGUF, lo que limita su uso con frameworks que requieren safetensors (vLLM, TGI) sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Demo oficial: https://rusmind.ru
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Variante Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Variante Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- Variante Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Variante Zérnyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Variante Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
