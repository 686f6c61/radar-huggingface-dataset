# crazyizzy/jihaz-1b

## Resumen

JIHĀZ-1B es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario crazyizzy bajo el identificador crazyizzy/jihaz-1b. Se presenta como un "sintetizador de telemetría local-first" especializado en tareas OSINT (inteligencia de fuentes abiertas), diseñado para funcionar dentro de la estación de trabajo JIHĀZ AL-ISTIKHBĀRĀT. El modelo no aspira a competir en capacidades generales, sino a ejecutar una tarea muy acotada: transformar entidades verificadas extraídas de una base de datos SQLite en informes estructurados de tres partes.

La propuesta técnica es deliberadamente minimalista: en lugar de alimentar un LLM en la nube con volcados masivos de HTML o JSON, un script en Python extrae entidades verificadas y las trocea en ventanas de 1.800 caracteres siguiendo un patrón map-reduce. El modelo, cuantizado a Q4_K_M, opera completamente offline sobre CPU de portátil a una velocidad declarada de 50-90 tokens por segundo, con temperature 0.1 y num_ctx 4096.

Es relevante ahora por su enfoque de ejecución determinista y bajo consumo de recursos, orientado a flujos de análisis OSINT que requieren confidencialidad (sin llamadas a APIs externas) y resultados reproducibles. El modelo base aporta 1.235.814.432 parámetros y una licencia MIT declarada en el repositorio, aunque el modelo original de Meta tiene su propia licencia de comunidad que conviene verificar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-1B-Instruct) |
| Parámetros totales | 1.235.814.432 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (num_ctx configurado en el Modelfile); el modelo base soporta hasta 128K |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés y otros idiomas europeos, pero la model card no lo especifica) |
| Licencia | MIT (declarada en el repositorio); el modelo base Meta Llama 3.2 tiene su propia licencia de comunidad |
| Formato de pesos | GGUF (Q4_K_M) y safetensors (repo de 0.8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama-3.2-1B-Instruct, con aproximadamente 1.236 millones de parámetros. No se dispone de información sobre el proceso de entrenamiento: la model card no detalla el número de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o SFT supervisado. La etiqueta "unsloth" en los tags sugiere que el fine-tuning pudo realizarse con la librería Unsloth, pero no se confirma en el texto.

La innovación destacable no está en el modelo en sí, sino en el pipeline que lo rodea: extracción determinista de entidades desde SQLite, troceado en ventanas de 1.800 caracteres y generación de informes estructurados en tres bloques (identificadores clave, exposición y riesgos, siguientes pivotes recomendados). El uso de temperature 0.1 busca minimizar la variabilidad de las respuestas, reforzando el carácter determinista del flujo. No se mencionan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto estructurado en formato de dossier de tres partes (identificadores clave, exposición y riesgos, siguientes pivotes).
- Síntesis de información a partir de fragmentos de texto previamente extraídos y verificados por código Python.
- Ejecución local y offline, sin dependencia de APIs externas.
- Integración con Ollama mediante `ollama run hf.co/crazyizzy/jihaz-1b` o construcción local con Modelfile.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades conversacionales heredadas del modelo base Llama-3.2-1B-Instruct.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Triaje de entidades OSINT: el modelo recibe fragmentos de 1.800 caracteres con entidades verificadas (dominios, correos, identificadores) y genera un dossier estructurado con los identificadores clave y los riesgos asociados, adecuado para analistas que necesitan un primer resumen reproducible.
- Enriquecimiento de bases de datos SQLite: tras la extracción determinista de entidades, el modelo sintetiza la información en los tres bloques definidos, permitiendo poblar tablas de exposición y recomendaciones sin intervención manual.
- Análisis de exposición de infraestructura: a partir de registros DNS, certificados o metadatos, el modelo redacta la sección de "exposición y riesgos" con un lenguaje consistente y temperature baja para evitar variaciones entre ejecuciones.
- Generación de siguientes pivotes en investigaciones: el modelo propone líneas de investigación adicionales (nuevos dominios, correos o identificadores a consultar) como parte del bloque de recomendaciones, útil en flujos de reconocimiento pasivo.
- Despliegue en entornos air-gapped: al ejecutarse completamente offline sobre CPU de portátil a 50-90 tokens por segundo, encaja en estaciones de trabajo aisladas donde no se permite enviar datos a servicios en la nube.
- Automatización de informes periódicos: integrado en un cron o pipeline local, el modelo puede generar dossiers de forma recurrente sobre los mismos conjuntos de entidades, con resultados estables gracias a la temperature 0.1.
- Prototipado de asistentes OSINT de bajo coste: sirve como componente de síntesis en una suite mayor (jihaz-osint), permitiendo iterar sobre el formato de salida sin incurrir en costes de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara un rendimiento de 50-90 tokens por segundo en CPU de portátil estándar mediante Ollama, sin comparaciones con otros modelos ni métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario declarado (ejecución en CPU); para GPU, una cuantización Q4_K_M de 1B requiere aproximadamente 1 GB de VRAM, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: Ollama (método principal documentado), con soporte de GGUF; compatible con llama.cpp por el formato de pesos.
- Latencia y throughput: 50-90 tokens por segundo en CPU de portátil estándar con Ollama (temperature 0.1, num_ctx 4096), según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| crazyizzy/jihaz-1b | 1.236 M | 4096 (configurado) | MIT (repo); base Meta Llama 3.2 | Hugging Face, Ollama | Fine-tuning OSINT local-first |
| meta-llama/Llama-3.2-1B-Instruct | 1.236 M | 128K | Licencia de comunidad Meta Llama 3.2 | Hugging Face, Ollama | Modelo base generalista |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32K | Apache 2.0 | Hugging Face, Ollama | Alternativa generalista con contexto amplio |
| Gemma-2-2B-it | ~2.600 M | 8K | Gemma Terms of Use | Hugging Face, Ollama | Alternativa de Google con mayor tamaño |

No se dispone de datos de rendimiento comparativo para jihaz-1b, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo no ha sido evaluado con benchmarks públicos; no hay evidencia cuantitativa de su calidad frente al modelo base.
- Riesgo de alucinación inherente a un modelo de 1B parámetros, especialmente en la generación de "siguientes pivotes" o identificadores no presentes en el contexto.
- La licencia MIT declarada en el repositorio puede entrar en conflicto con la licencia de comunidad de Meta Llama 3.2 del modelo base; conviene verificar los términos antes de un uso comercial.
- El contexto configurado es de 4096 tokens, muy inferior a los 128K del modelo base, lo que limita el tamaño de los fragmentos procesados.
- No se especifican los idiomas soportados; el modelo base está optimizado para inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- El modelo está especializado en un formato de salida concreto (dossier de tres partes); su uso fuera de ese formato puede degradar la calidad.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en flujos autónomos complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La fecha de creación indicada (2026-12-05) es futura respecto a la información habitual de Hugging Face, lo que puede indicar un error de metadatos o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/crazyizzy/jihaz-1b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio GitHub de la suite OSINT: https://github.com (enlace genérico en la model card, sin ruta concreta verificable)
- Ollama: https://ollama.com
