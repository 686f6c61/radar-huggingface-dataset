# ambitionmagician/drbrentallenjensen-physiology

## Resumen

Physiology Specialist (Demo) es un modelo de lenguaje especializado en fisiología humana desarrollado por el Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en Hugging Face bajo el identificador `ambitionmagician/drbrentallenjensen-physiology`. Está construido a partir de SmolLM3-3B de Hugging Face TB, con un adaptador de especialización en fisiología fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo en hardware de consumo sin conexión a la nube.

El modelo responde preguntas sobre procesos cardiovasculares, respiratorios, nerviosos y otros sistemas fisiológicos con el objetivo declarado de servir como herramienta de estudio y consulta offline. Su relevancia radica en su reducido tamaño (3.075.098.624 parámetros) combinado con una especialización declarada, lo que lo hace apto para entornos sin conectividad o con recursos limitados.

La model card lo presenta explícitamente como una demostración gratuita y advierte de sus limitaciones: es un modelo pequeño que puede ser fluido pero incorrecto, y no sustituye el juicio de un profesional licenciado. No se publican datos sobre arquitectura interna, contexto ni benchmarks estándar más allá de una puntuación propia en un examen de fisiología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de HuggingFaceTB/SmolLM3-3B; el autor no detalla la arquitectura interna) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un modelo base de aproximadamente 3.075 millones de parámetros. Según la model card, el autor fusionó sobre el modelo base un adaptador de especialización en fisiología y posteriormente cuantizó el resultado a GGUF Q4_K_M. No se especifica en la información disponible el tipo concreto de adaptador (por ejemplo, LoRA o similar), ni el volumen o composición de datos de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO u otras.

Tampoco se detalla si hubo fases de ajuste fino adicionales, datos sintéticos o datasets concretos de fisiología. La única innovación declarada es el propio proceso de especialización y cuantización para ejecución offline en hardware típico, además de la disponibilidad a través de runners compatibles con llama.cpp y Ollama.

## Capacidades

- Generación de texto conversacional en inglés sobre fisiología humana.
- Explicación de procesos de los sistemas cardiovascular, respiratorio, nervioso y otros.
- Apoyo al estudio: explicaciones simplificadas, comparación de opciones, ejemplos resueltos y preguntas tipo examen.
- Formulación de preguntas para consultar a un experto humano.
- Ejecución completamente offline, sin dependencia de la nube ni de cuentas.
- Compatible con runners llama.cpp y con Ollama.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de "thinking" (etiquetas think).

## Casos de uso

- Estudio individual de fisiología sin conexión: el modelo puede usarse en un portátil o en un dispositivo con hardware modesto para repasar conceptos de sistemas corporales durante viajes, prácticas de campo o vuelos sin conectividad.
- Preparación de exámenes: puede generar preguntas de práctica tipo examen y explicar respuestas, útil para estudiantes que necesitan un compañero de estudio offline.
- Repaso de conceptos básicos en entornos rurales o con conectividad limitada: dado que el GGUF ocupa unos 1,9 GB, puede cargarse en una máquina local para consultas rápidas sobre procesos fisiológicos.
- Primer filtro en lectura de información de salud: el usuario puede pedir explicaciones simplificadas de términos fisiológicos antes de consultar fuentes primarias o profesionales.
- Docencia o divulgación en presentaciones sin red: el modelo puede servir para generar borradores de explicaciones o comparaciones entre sistemas fisiológicos en contextos de aula o talleres.
- Apoyo en la redacción de preguntas para profesionales sanitarios: ayuda a formular preguntas claras y específicas que luego se llevan a un especialista humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta únicamente una métrica propia: un delta de +0,7105 en F1 de conjunto de tokens (mean token-set F1) sobre el modelo base en su examen de fisiología de retención (templated in-distribution drills), medido con el adaptador fusionado. El propio autor advierte que una puntuación en drills no garantiza el rendimiento en campo.

| Metrica | Resultado | Notas |
|---|---|---|
| Mean token-set F1 (examen de fisiologia propio) | Delta +0,7105 sobre el modelo base | Examen de retencion templated in-distribution drills; no comparable con benchmarks publicos |
| MMLU / HumanEval / GSM8K | No disponible | No publicado |

## Requisitos de hardware

- VRAM estimada para inferencia: con GGUF Q4_K_M (aproximadamente 1,9 GB de pesos), la VRAM necesaria rondaría los 2-3 GB en función del tamaño de contexto y del runner. No hay datos oficiales de VRAM publicados por el autor.
- GPU recomendadas: no se especifican. Por tamaño, debería ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, por el tamaño del GGUF (1,9 GB). No se detallan modelos concretos probados.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-physiology`) y cualquier runner compatible con llama.cpp. También aparece la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Physiology Specialist (Demo) | 3.075.098.624 | No disponible | Apache-2.0 | Hugging Face, Ollama (GGUF Q4_K_M) | Especializado en fisiologia; demo |
| HuggingFaceTB/SmolLM3-3B (base) | Aprox. 3.000 millones (modelo base) | No disponible | No disponible en la informacion | Hugging Face | Modelo base generalista del que deriva |
| Alternativas especializadas en fisiologia | No disponible | No disponible | No disponible | No disponible | No se conoce comparativa publicada en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El autor reconoce que es un modelo pequeño y que puede ser fluido pero incorrecto. Riesgo de alucinación relevante en contenidos técnicos o médicos.
- No es sustituto del juicio de un profesional licenciado, de normativas vigentes ni de procedimientos de sitio.
- Solo soporta inglés; no se documentan capacidades multilingües.
- La métrica de rendimiento reportada (+0,7105 de delta en F1 de tokens) procede de un examen propio con drills templated in-distribution, lo que limita su generalización a uso real.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de lo no publicado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia; conviene revisar obligaciones de atribución.
- Uso en contexto clínico o de salud real: no recomendado sin validación adicional; el propio autor recomienda verificar todo dato crítico frente a fuentes primarias.
- Al ser una demo gratuita y con 0 likes y 250 descargas en el momento de la consulta, no hay evidencia comunitaria amplia de uso ni evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-physiology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-physiology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B (referenciado en la model card)
