# ITLL/DeepSeek-R1-0528-Qwen3-8B

## Resumen

DeepSeek-R1-0528-Qwen3-8B es un modelo de lenguaje de 8.190 millones de parámetros desarrollado por DeepSeek AI y distribuido en el Hub por el usuario ITLL. Se trata de un modelo destilado: el equipo de DeepSeek tomó el modelo base Qwen3 8B y lo post-entrenó destilando las cadenas de razonamiento (chain-of-thought) del modelo grande DeepSeek-R1-0528. El objetivo es trasladar parte de la capacidad de razonamiento del modelo insignia a un tamaño manejable en hardware de consumo, manteniendo un rendimiento competitivo en matemáticas, código y lógica.

El modelo se apoya en la arquitectura Qwen3 de tipo transformer denso, con 8.190 millones de parámetros totales y pesos en formato safetensors. La model card lo presenta como un modelo de razonamiento con etiquetas think, orientado a tareas que requieren pasos intermedios explícitos: problemas matemáticos de competición, generación y depuración de código, y razonamiento multi-paso. Su relevancia actual radica en que ofrece un equilibrio entre capacidad de razonamiento y requisitos de hardware, al poder ejecutarse en una única GPU de consumo con cuantización adecuada.

La licencia MIT facilita su adopción comercial sin las restricciones habituales de otros modelos abiertos. No obstante, la información publicada es escasa en varios apartados (idiomas, contexto, datos de entrenamiento), por lo que esta ficha marca explícitamente como "no disponible" todo aquello que no consta en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3 8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; compatible con cuantizaciones estándar de transformers (GGUF/AWQ/GPTQ vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del Qwen3 8B Base, un transformer denso de 8.190 millones de parámetros. Sobre esa base, DeepSeek aplicó un post-entrenamiento por destilación: se generaron cadenas de razonamiento con el modelo grande DeepSeek-R1-0528 y se usaron para ajustar el modelo pequeño, de modo que este aprenda a reproducir patrones de razonamiento extendido. La model card no detalla el número de tokens de entrenamiento, la composición del dataset de destilación ni si hubo fases adicionales de RLHF o DPO sobre el modelo destilado.

La innovación principal es precisamente el proceso de destilación de razonamiento: el modelo grande emplea un modo de pensamiento extendido (etiquetas think) que consume muchos tokens por consulta, y el destilado busca heredar esa profundidad de razonamiento en un modelo mucho menor. La model card del modelo original DeepSeek-R1-0528 indica que este incrementó su profundidad de razonamiento respecto a la versión anterior, pasando de unos 12K tokens por pregunta a unos 23K en el conjunto AIME, lo que da una idea del tipo de comportamiento que se intenta transferir. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal para esta variante destilada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Razonamiento matemático de competición: el modelo original destaca en AIME, HMMT y CNMO, capacidades que se busca transferir al destilado.
- Generación y depuración de código, incluyendo tareas de resolución de issues y edición de repositorios en el modelo original.
- Soporte de function calling y tool calling, según la model card del modelo fuente.
- Razonamiento orientado a agentes y flujos multi-turno con herramientas.
- Capacidades multilingües: no disponibles en la documentación.
- No se documentan capacidades de visión ni audio para esta variante.

## Casos de uso

- Resolución de problemas matemáticos paso a paso: el modelo puede emplear el modo de pensamiento para descomponer problemas de álgebra, cálculo o competición, mostrando el razonamiento intermedio antes de la respuesta final. Adecuado por su entrenamiento por destilación de cadenas de razonamiento.
- Asistente de programación en local: con 8.190 millones de parámetros cabe en una GPU de consumo con cuantización de 4 bits, lo que permite integrarlo en editores o terminales para autocompletado, explicación de código y corrección de errores sin depender de la nube.
- Automatización de tareas agénticas con herramientas: su soporte de function calling permite construir agentes que consulten APIs, ejecuten comandos o encadenen pasos, siempre que se validen las salidas por el riesgo de alucinación.
- Generación de documentación técnica y explicaciones: el modo de razonamiento ayuda a estructurar explicaciones largas y a justificar decisiones, útil para documentación de proyectos o tutoriales.
- Prototipado de pipelines de razonamiento en investigación: al ser un destilado pequeño y con licencia MIT, sirve para experimentar con técnicas de prompting de razonamiento, evaluación de cadenas de pensamiento y comparación con el modelo grande.
- Filtrado y clasificación con justificación: el modelo puede razonar sobre por qué un texto cumple o no ciertos criterios, útil en moderación o triaje de tickets, aunque requiere validación humana.
- Educación y tutoría: puede explicar pasos intermedios de problemas, aunque debe supervisarse por el riesgo de errores en cálculos largos.

## Benchmarks y rendimiento

La model card incluye resultados del modelo fuente DeepSeek-R1-0528, no del destilado Qwen3-8B. Se reproducen a continuación como referencia del profesor, no del modelo evaluado:

| Benchmark (métrica) | DeepSeek R1 | DeepSeek-R1-0528 |
|---|---|---|
| MMLU-Redux (EM) | 92,9 | 93,4 |
| MMLU-Pro (EM) | 84,0 | 85,0 |
| GPQA-Diamond (Pass@1) | 71,5 | 81,0 |
| SimpleQA (Correct) | 30,1 | 27,8 |
| FRAMES (Acc.) | 82,5 | 83,0 |
| Humanity's Last Exam (Pass@1) | 8,5 | 17,7 |
| LiveCodeBench 2408-2505 (Pass@1) | 63,5 | 73,3 |
| Codeforces-Div1 (Rating) | 1530 | 1930 |
| SWE Verified (Resolved) | 49,2 | 57,6 |
| Aider-Polyglot (Acc.) | 53,3 | 71,6 |
| AIME 2024 (Pass@1) | 79,8 | 91,4 |
| AIME 2025 (Pass@1) | 70,0 | 87,5 |
| HMMT 2025 (Pass@1) | 41,7 | 79,4 |
| CNMO 2024 (Pass@1) | 78,8 | 86,9 |
| BFCL_v3_MultiTurn (Acc.) | - | 37,0 |
| Tau-Bench (Pass@1) | - | 53,5 (Airline) / 63,9 (Retail) |

La model card afirma que el destilado DeepSeek-R1-0528-Qwen3-8B alcanza un rendimiento de estado del arte entre modelos abiertos en AIME 2025, pero el texto proporcionado se interrumpe antes de dar la cifra concreta. No se han publicado en la información disponible resultados de benchmarks propios del modelo destilado.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 16,4 GB de pesos, por lo que requiere unos 18-20 GB de VRAM con overhead. En cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 sin compromisos. En consumer, RTX 4090 (24 GB) ejecuta fp16 con margen; RTX 3090 (24 GB) también; RTX 4080/4070 Ti Super (16 GB) requiere cuantización de 8 bits; RTX 4060 Ti 16 GB o GPUs de 8 GB requieren 4 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 u 8 bits en GPUs de 8-16 GB; en fp16 en GPUs de 24 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI (tag text-generation-inference), llama.cpp/Ollama mediante conversión a GGUF, y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada. El modo de pensamiento extendido incrementa el número de tokens generados por consulta, lo que reduce el throughput efectivo frente a modelos sin razonamiento explícito.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B | 8,19B | no disponible | MIT | Destilado de razonamiento sobre Qwen3 8B |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6B | no disponible | MIT (según versión) | Destilado previo de R1 sobre Qwen; referencia directa de la familia |
| Qwen3 8B | ~8,2B | no disponible | Apache 2.0 (según versión) | Modelo base sin destilación de razonamiento de R1 |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | Alternativa generalista de tamaño similar, sin modo de razonamiento extendido |

La comparación se basa en características públicas de la familia; no se dispone de resultados de benchmarks del destilado en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un destilado de un modelo entrenado con datos web, es previsible que herede sesgos del modelo fuente, pero no hay datos concretos.
- Riesgo de alucinación: el modelo fuente muestra un descenso en SimpleQA (de 30,1 a 27,8), lo que sugiere que el aumento de razonamiento no elimina los errores factuales; el destilado puede alucinar en tareas de conocimiento.
- El modo de pensamiento genera muchos tokens por consulta (el modelo fuente promedia 23K tokens en AIME), lo que encarece la inferencia y aumenta la latencia.
- Longitud de contexto e idiomas no documentados: no se puede garantizar un rendimiento adecuado en contextos largos ni en castellano sin evaluación previa.
- Licencia MIT: permite uso comercial y modificación, pero no exime de cumplir las licencias de los datos de entrenamiento subyacentes; conviene revisar la procedencia del modelo base Qwen3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la subida (ITLL) no es el desarrollador original (DeepSeek AI); conviene verificar la integridad de los pesos antes de usarlos en producción.
- No se documentan resultados de benchmarks propios del destilado, por lo que las cifras de la model card corresponden al modelo grande y no deben atribuirse a este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/DeepSeek-R1-0528-Qwen3-8B
- Paper de DeepSeek-R1: https://arxiv.org/pdf/2501.12948
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio GitHub de DeepSeek-V2 (recursos gráficos): https://github.com/deepseek-ai/DeepSeek-V2
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
