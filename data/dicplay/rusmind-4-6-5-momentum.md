# DICPlay/RusMind-4.6.5-Momentum

## Resumen

RusMind 4.6.5 · Momentum es un modelo de lenguaje ligero desarrollado por DICPlay, orientado a inferencia en dispositivo (on-device) y funcionamiento completamente offline. Se distribuye principalmente en formato GGUF para su uso con llama.cpp, LM Studio u Ollama, y está afinado específicamente para ruso e inglés. El modelo parte de google/gemma-4-E2B-it y ha sido sometido a un proceso de ajuste y optimización por parte de DICPlay para mejorar su rendimiento en tareas en ruso, especialmente en instrucciones complejas, razonamiento lógico y ortografía.

La propuesta de valor del modelo es ofrecer un rendimiento competitivo en el benchmark ruso MERA v2 con un tamaño reducido: 4.647.450.147 parámetros totales, de los cuales aproximadamente 2.000 millones están activos durante la inferencia, lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base Gemma 4 E2B. Según la model card, el modelo ocupa el primer puesto por puntuación global entre modelos de menos de 5.000 millones de parámetros en MERA v2, superando a alternativas de mayor tamaño en parámetros activos.

El modelo se enmarca en una familia más amplia (RusMind) con variantes como Zernyshko, Malysh, Vspyshka, Sokol y Znanie, y la propia model card recomienda migrar a la versión 4.7 por mejoras adicionales. La licencia es propietaria (rusmind-license), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de google/gemma-4-E2B-it |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | Aproximadamente 2.000 millones (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (cuantizaciones no especificadas en la información disponible) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | rusmind-license (propietaria, basada en "other") |
| Formato de pesos | GGUF (librería gguf); pesos completos no confirmados en el repo |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un transformer con arquitectura de mezcla de expertos (MoE) según se deduce del recuento de parámetros totales (4.647 millones) frente a los aproximadamente 2.000 millones activos declarados en la model card. Esta configuración permite que, pese al tamaño total, el coste computacional por token sea el de un modelo de unos 2.000 millones de parámetros, lo que facilita su ejecución en dispositivos de consumo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. La model card menciona mejoras específicas en la versión 4.6.5 respecto a la 4.5.5: un 8 % más de puntuación en MERA v2, una mejora de 3,3 veces en el seguimiento de instrucciones complejas con múltiples requisitos, y mejoras en razonamiento lógico, invocación de funciones, ortografía y puntuación en ruso, e historia de Rusia. También se cita una evaluación externa del canal japonés Future Craft Lab sobre comprensión del japonés con matices de cortesía, aunque el modelo solo declara soporte oficial para ruso e inglés.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento lógico y resolución de problemas de varios pasos.
- Seguimiento de instrucciones complejas con múltiples requisitos simultáneos (mejorado 3,3 veces respecto a 4.5.5).
- Invocación de funciones y herramientas (tool calling / function calling).
- Generación de código, con rendimiento estable según la evaluación externa citada.
- Corrección de ortografía y puntuación en ruso (puntuación de 0,719 en la prueba correspondiente de MERA v2 según la model card).
- Conocimiento de historia de Rusia: eventos clave, fechas y personalidades.
- Comprensión de matices pragmáticos: personajes, humor y palabras con significados opuestos.
- Ejecución local sin conexión a internet en portátiles, ordenadores de sobremesa y teléfonos.
- No se declara soporte de visión, audio ni modo de razonamiento explícito (thinking mode) para esta variante.

## Casos de uso

- Asistentes conversacionales offline en ruso: el modelo puede gestionar diálogos multi-turno en dispositivos sin conexión, útil en entornos con conectividad limitada o por requisitos de privacidad, gracias a su tamaño reducido y su formato GGUF.
- Corrección y edición de textos en ruso: su buena puntuación en ortografía y puntuación (0,719 en MERA v2) lo hace adecuado para herramientas de revisión lingüística integradas en procesadores de texto o pipelines editoriales.
- Automatización de atención al cliente en ruso: puede gestionar consultas frecuentes y derivar a agentes humanos mediante invocación de funciones, ejecutándose en infraestructura local sin depender de APIs externas.
- Asistente de escritorio integrado en aplicaciones: al ejecutarse con llama.cpp u Ollama, puede incorporarse en herramientas de productividad para generar borradores, resumir o reescribir texto en ruso e inglés.
- Soporte educativo en historia y cultura rusa: el ajuste específico en eventos, fechas y personalidades históricas permite usarlo como apoyo en materiales didácticos o sistemas de preguntas y respuestas.
- Generación de código en entornos de desarrollo locales: su capacidad de tool calling y generación de código permite integrarlo en asistentes de IDE que funcionan sin conexión, con la ventaja de no enviar código a servidores externos.
- Prototipado rápido de agentes multi-paso: la mejora en invocación de funciones y seguimiento de instrucciones complejas facilita la construcción de flujos de agente en pruebas de concepto sobre hardware de consumo.

## Benchmarks y rendimiento

La model card proporciona datos del benchmark MERA v2 (Multimodal Evaluation for Russian-language Architectures), gestionado por la Alianza de IA rusa. Los resultados citados para Momentum 4.6.5 son:

| Métrica | Valor declarado |
|---|---|
| Puesto por puntuación global en MERA v2 (modelos < 5.000 M) | 1.º |
| Mejora respecto a RusMind 4.5.5 | +8 % |
| Mejora respecto al modelo abierto base del mismo tamaño | +30 % |
| Mejora en instrucciones complejas multi-requisito | 3,3 veces |
| Ortografía y puntuación en ruso | 0,719 |

No se han publicado en la información disponible resultados numéricos desglosados de MMLU, HumanEval, GSM8K ni de la puntuación global exacta de Momentum 4.6.5 en MERA v2. Las cifras concretas de la tabla comparativa de la model card corresponden a la variante Vspyshka 4.7, no a Momentum 4.6.5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (4.647 millones de parámetros totales, ~2.000 millones activos), una cuantización Q4 requeriría del orden de 3-4 GB, y Q8 en torno a 5-6 GB, aunque estas cifras son estimaciones no confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, en función de la cuantización.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (según la model card), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. La model card afirma que "vuela" en navegador y teléfono, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

La model card incluye una comparativa de MERA v2, pero corresponde a la variante Vspyshka 4.7, no a Momentum 4.6.5. Se reproduce a título orientativo, advirtiendo que no son datos de este modelo:

| Modelo | Parámetros | Puntuación MERA v2 |
|---|---|---|
| RusMind Vspyshka 4.7 | 7.500 M | 0,191 |
| Qwen3.5-9B (Alibaba) | 9.000 M | 0,186 |
| Gemma 4 E4B (Google) | 8.000 M | 0,170 |
| RuadaptQwen3-32B | 32.000 M | 0,163 |
| Zero-Mistral | 24.000 M | 0,160 |
| T-lite (T-Bank) | 8.000 M | 0,130 |

Para Momentum 4.6.5 no se dispone de una tabla comparativa con cifras propias en la información proporcionada. Los modelos comparables por categoría serían Gemma 4 E2B (modelo base), T-lite de T-Bank y otras variantes ligeras de la familia RusMind, pero no se ofrecen datos numéricos de contraste específicos para esta versión.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar afinado principalmente con datos en ruso, puede presentar sesgos culturales y geográficos propios de ese corpus.
- Riesgo de alucinación: inherente a modelos de este tamaño; la model card no aporta tasas de factualidad ni mecanismos de mitigación.
- Limitaciones de idioma: solo se declaran ruso e inglés; el rendimiento en otros idiomas (incluido el español) no está garantizado ni evaluado.
- Longitud de contexto: no especificada, lo que dificulta planificar casos de uso con documentos largos.
- Licencia: rusmind-license es propietaria y restrictiva; el uso comercial requiere contactar con el autor (se indican contactos de Telegram y MAX en la model card). No es una licencia open source.
- Modelo obsoleto: la propia model card recomienda migrar a RusMind 4.7 · Momentum, lo que sugiere que 4.6.5 no recibirá mejoras.
- Sin datos de benchmarks desglosados ni de requisitos de hardware oficiales, lo que complica la evaluación rigurosa antes de desplegarlo en producción.
- El repositorio tiene 0 likes y 4.720 descargas en el momento de la consulta, con un tamaño de 25,2 GB, lo que sugiere que contiene múltiples cuantizaciones GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-4.6.5-Momentum
- Versión recomendada 4.7 Momentum: https://huggingface.co/DICPlay/RusMind-4.7-Momentum
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo en línea: https://rusmind.ru
- Benchmark MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Familia RusMind Zernyshko: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Familia RusMind Malysh: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Familia RusMind Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Familia RusMind Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Familia RusMind Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
