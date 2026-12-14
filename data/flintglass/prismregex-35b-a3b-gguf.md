# flintglass/PrismRegex-35B-A3B-GGUF

## Resumen

PrismRegex-35B-A3B es un modelo de lenguaje especializado en la síntesis de expresiones regulares seguras frente a ReDoS (denegación de servicio por retroceso catastrófico), desarrollado por Flintglass Labs. Se distribuye aquí como cuantizaciones GGUF del modelo base `flintglass/PrismRegex-35B-A3B`, pensadas para su uso local en `llama.cpp`, Ollama y agentes integrados en IDE. El modelo parte de una arquitectura de tipo mezcla de expertos (MoE) con 35.505.251.456 parámetros totales según los metadatos del Hub.

La relevancia del modelo reside en su enfoque vertical: en lugar de un asistente generalista, se ha ajustado para producir patrones de expresiones regulares que evitan construcciones vulnerables a retroceso catastrófico, un problema recurrente en validación de entrada y motores de búsqueda. La model card reporta una mejora de 13,20 puntos porcentuales en la métrica All-12 Safe Pass@1 frente a una base sin ajustar de la familia Qwen3.6, lo que sitúa su utilidad en entornos donde la corrección sintáctica y la seguridad del patrón son críticas.

El modelo está publicado bajo licencia Apache-2.0, con soporte declarado únicamente para inglés y un corpus de evaluación propio denominado PrismRegex-Hard. El repositorio GGUF ocupa 50,9 GB e incluye dos cuantizaciones (Q4_K_M y Q6_K) que permiten desplegarlo en hardware de consumo con suficiente memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según metadatos del modelo base; detalles de capas y atención no disponibles |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,22 GB), Q6_K (27,20 GB); evaluación de referencia en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); el modelo base se distribuye presumiblemente en safetensors, no confirmado en la información disponible |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 35.505.251.456 parámetros totales, según los metadatos del Hub. La información proporcionada no detalla el número de parámetros activos por token, el número de capas, la dimensión oculta ni el mecanismo de atención empleado. El ajuste se realizó sobre un modelo base de la familia Qwen3.6-35B-A3B, que aparece en la model card como referencia sin ajustar en la comparativa de benchmarks.

El entrenamiento se orientó a la síntesis de expresiones regulares seguras frente a ReDoS mediante un corpus específico, `flintglass/PrismRegex-Hard-Corpus`, y se evaluó sobre el conjunto PrismRegex-Hard (500 tareas y 6.000 cadenas de prueba). La model card indica que las métricas se midieron sobre el modelo fusionado en BF16 a partir de un ajuste LoRA, y que las cuantizaciones GGUF solo se probaron de forma superficial con `llama-cli`. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de expresiones regulares a partir de descripciones en lenguaje natural, con énfasis en patrones seguros frente a retroceso catastrófico.
- Evaluación implícita de seguridad ReDoS: el modelo está ajustado para evitar construcciones como cuantificadores anidados o alternancias ambiguas que disparan el tiempo de ejecución.
- Generación de texto conversacional orientada a tareas de ingeniería, según la etiqueta `conversational` del repositorio.
- Integración con agentes de IDE y flujos de `llama.cpp` y Ollama, gracias al formato GGUF.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Validación de formularios web: el modelo genera patrones para correo, teléfono o identificadores que evitan retroceso catastrófico, reduciendo el riesgo de denegación de servicio en el backend cuando se aplican sobre entradas controladas por el usuario.
- Revisión de código en CI/CD: integrado como paso de linting, puede proponer sustituciones seguras para expresiones regulares detectadas como vulnerables en un repositorio, con la ventaja de que su ajuste prioriza la seguridad del patrón.
- Asistentes de IDE: al distribuirse en GGUF, puede ejecutarse localmente en el entorno del desarrollador y sugerir expresiones regulares mientras se escribe, sin enviar código a servicios externos.
- Generación de reglas de extracción de logs: útil para construir patrones de parsing de líneas de log con garantías de tiempo lineal, un escenario donde un patrón mal diseñado puede degradar el pipeline de observabilidad.
- Filtrado y enriquecimiento de datos: creación de patrones para clasificar o limpiar corpus de texto en tareas de preprocesamiento, con la ventaja de que el modelo está entrenado sobre un corpus específico de expresiones regulares difíciles.
- Educación y revisión de patrones: explicar por qué un patrón es inseguro y proponer una alternativa, aprovechando su especialización en el dominio y su formato conversacional.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache-2.0 y ejecutable con Ollama o `llama.cpp`, puede usarse en infraestructura propia sin dependencia de API externas.

## Benchmarks y rendimiento

Datos reportados en la model card sobre PrismRegex-Hard (n = 500 tareas, 6.000 cadenas de prueba, evaluación en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Valid Regex Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismRegex-35B-A3B (BF16) | 73,60 % (+13,20 pts) | 81,40 % | 98,00 % | 48,7 (-2,0 %) |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 60,40 % | 68,20 % | 95,60 % | 49,7 |

La model card advierte que estas métricas se midieron sobre el modelo fusionado en BF16 y que las cuantizaciones GGUF solo se probaron con `llama-cli`, por lo que el rendimiento en Q4_K_M y Q6_K puede diferir del reportado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 20,22 GB de pesos más overhead de contexto y KV cache; Q6_K requiere 27,20 GB más overhead. Con contexto largo, conviene reservar varios GB adicionales.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos, aunque el contexto disponible será limitado; para Q6_K se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 24 GB o más; Q6_K requiere 32 GB o más, por lo que queda fuera de la mayoría de GPU consumer salvo modelos como la RTX 5090 si su memoria lo permite.
- Opciones de despliegue: `llama.cpp`, Ollama, y cualquier runtime compatible con GGUF; la model card menciona `llama-cli` para las pruebas de humo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware, de la cuantización y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en PrismRegex-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRegex-35B-A3B | 35,5 B (MoE) | no disponible | 73,60 % All-12 Safe Pass@1 | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.6-35B-A3B (base) | 35 B (MoE) | no disponible | 60,40 % All-12 Safe Pass@1 | según el modelo base, no confirmada | Hugging Face |
| Otros modelos especializados en regex | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base sin ajustar, único punto de referencia publicado en la model card. No se dispone de datos de otros modelos especializados en síntesis de expresiones regulares para establecer una comparación adicional.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; las descripciones de patrones en castellano pueden degradar la calidad de salida.
- Riesgo de alucinación en la semántica del patrón: puede generar expresiones sintácticamente válidas que no capturen exactamente la intención descrita, por lo que se recomienda validación con tests sobre cadenas reales.
- Las métricas de la model card se midieron en BF16 sobre el modelo fusionado; las cuantizaciones GGUF solo se probaron de forma superficial, así que el rendimiento en Q4_K_M y Q6_K no está garantizado.
- La seguridad ReDoS se evalúa sobre un corpus concreto (PrismRegex-Hard); no hay garantía formal de que todos los patrones generados sean lineales en tiempo para cualquier motor de regex (PCRE, RE2, etc.).
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación, lo que dificulta evaluar riesgos de producción.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar la licencia del modelo base Qwen3.6-35B-A3B si se redistribuye o se modifica.
- El tamaño del repositorio (50,9 GB) y de las cuantizaciones implica requisitos de almacenamiento y ancho de banda considerables para despliegues locales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismRegex-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismRegex-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo de referencia sin ajustar: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
