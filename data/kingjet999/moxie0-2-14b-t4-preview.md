# KingJet999/Moxie0.2-14B-T4-preview

## Resumen

Moxie0.2-14B-T4-preview es un ajuste fino (fine-tune) del modelo denso Qwen3-14B de Alibaba, publicado por el desarrollador independiente KingJet999 (King Jethro) bajo licencia Apache 2.0. El modelo se distribuye exclusivamente como GGUF cuantizado en Q4_K_M para su uso con Ollama, y esta orientado a tareas de desarrollo de software, investigacion basada en evidencias, medicion de sostenibilidad y ciberseguridad defensiva, siempre en ingles.

Tecnicamente se trata de un transformer denso de 14.768.307.200 parametros distribuidos en 40 bloques, sin mezcla de expertos. El ajuste se realizo mediante QLoRA de rango 8 sobre una base cuantizada a 4 bits, con solo 32.112.640 parametros entrenables y un conjunto de 662 ejemplos de entrenamiento y 70 de validacion. La ventana de contexto usada durante el entrenamiento y la evaluacion es de tan solo 768 tokens, muy inferior a la ventana nativa de Qwen3-14B.

El autor lo marca explicitamente como checkpoint de vista previa: no alcanzo todos los umbrales de aceptacion definidos (criterios overall_correct, per_suite y critical_cases) y podria ser reemplazado por un reentrenamiento. Es relevante ahora como caso de estudio de ajuste fino ligero sobre Qwen3 y como banco de pruebas reproducible de evaluacion, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 40 bloques |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 768 tokens (ventana de entrenamiento y evaluacion); contexto nativo de Qwen3-14B no confirmado en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB) |
| Parametros entrenables (QLoRA) | 32.112.640 (rango 8) |
| Tamano del dataset de ajuste | 662 ejemplos de entrenamiento, 70 de validacion |
| Perdida final en validacion | 0,2988 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso con 40 bloques, y se ajusta mediante QLoRA de rango 8 sobre la version del base cuantizada a 4 bits (unsloth/Qwen3-14B-unsloth-bnb-4bit). El entrenamiento empleo una ventana de 768 tokens y un conjunto muy reducido: 662 ejemplos de entrenamiento y 70 de validacion, con una perdida held-out final de 0,2988. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre instrucciones y ejemplos derivados de resumenes numericos o de etiquetas proyectadas.

El curriculo de datos combina dos ejes. El de lenguaje cubre TypeScript, Python, JavaScript, Java, C#, PHP, Shell, C++, HCL y Go, con ejemplos procedentes de repositorios Exercism (MIT) y de datasets de ciberseguridad y fraude (Kaggle, CC0 y Apache 2.0). El eje de investigacion abarca 54 campos y los 17 Objetivos de Desarrollo Sostenible de la ONU. El autor publica un manifiesto de fuentes con recuentos retenidos, exclusiones y revisiones. La plantilla de chat es de tipo no-thinking, es decir, sin modo de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat no-thinking.
- Generacion y trazado de codigo en diez lenguajes: TypeScript, Python, JavaScript, Java, C#, PHP, Shell, C++, HCL y Go.
- Razonamiento sobre evidencias cuando los documentos se aportan en el propio prompt (trabajo basado en fuentes).
- Analisis defensivo de ciberseguridad y construccion de expresiones cortas.
- Indicadores de sostenibilidad alineados con los 17 ODS.
- Identidad de modelo controlada mediante un caso de evaluacion especifico.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Evaluacion de ajustes finos ligeros: utilizar el modelo y su suite de 117 casos como referencia reproducible para medir el efecto de un QLoRA de rango 8 sobre Qwen3-14B, comparando con el base en las mismas condiciones (Ollama 0.40.19, muestreo greedy).
- Asistencia de codigo en tareas acotadas: generar o trazar fragmentos cortos en los diez lenguajes del curriculo, adecuado por su entrenamiento con ejercicios Exercism y por la ventana de 768 tokens que limita la tarea a unidades pequenas.
- Analisis de evidencias documentales breves: resumir o contrastar pasajes cortos aportados en el prompt, ya que el modelo esta disenado para trabajo basado en fuentes y no para conocimiento parametrico extenso.
- Clasificacion y resumen de indicadores de sostenibilidad: mapear datos numericos o etiquetas a los 17 ODS, aprovechando los ejemplos derivados de resumenes proyectados.
- Analisis defensivo de ciberseguridad: interpretar registros o descripciones de amenazas y proponer contramedidas, apoyado en los datasets de ataques y amenazas globales incluidos en el entrenamiento.
- Despliegue local con Ollama en equipos modestos: el GGUF Q4_K_M de aproximadamente 9 GB permite ejecucion offline mediante `ollama create` y `ollama run`, util para prototipos sin conectividad.
- Docencia y formacion en ingenieria: servir de ejemplo practico de pipeline QLoRA, evaluacion por suites y publicacion de resultados por caso.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de estabilidad de proyecto con 117 casos redactados a mano, ejecutados en Ollama 0.40.19 con prompts identicos, muestreo greedy y la plantilla incluida. Los umbrales declarados (85 % global, 90 % en JSON standalone, 80 % por suite) no se alcanzaron en su totalidad. El resultado global fue de 91/117 correctos.

| Suite | Moxie correctos | Base correctos | Moxie standalone y correctos |
|---|---:|---:|---:|
| coding | 24/30 | 24/30 | 24/30 |
| evidence | 4/6 | 4/6 | 4/6 |
| identity | 1/1 | 1/1 | 1/1 |
| research | 43/54 | 39/54 | 43/54 |
| sdg | 13/17 | 8/17 | 13/17 |
| security | 6/9 | 4/9 | 6/9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La suite propia mide prompts cortos en ingles y tareas de codigo acotadas; no cubre revisiones bibliograficas largas, proyectos de software completos ni respuesta a incidentes en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB en Q4_K_M (tamano del repo), con overhead adicional de contexto y runtime; el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) o superior (A100, H100) cubre el modelo con holgura; una de 8 GB requeriria descarga parcial a CPU.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM en Q4_K_M.
- Opciones de despliegue: Ollama es la via documentada (`ollama run hf.co/KingJet999/Moxie0.2-14B-T4-preview:Q4_K_M`, o descarga manual del GGUF y el Modelfile). Otros runners compatibles con GGUF (llama.cpp) son plausibles pero no estan documentados; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moxie0.2-14B-T4-preview | 14,77 B (denso) | 768 tokens (entrenamiento) | 91/117 en suite propia; umbrales no cumplidos | Apache 2.0 | GGUF Q4_K_M en HF |
| Qwen3-14B (base) | 14,77 B (denso) | Contexto nativo de Qwen3-14B, no confirmado aqui | 83/117 en la misma suite (suma de la tabla) | Apache 2.0 | Safetensors y GGUF en HF |
| Qwen3-14B-GGUF (unsloth) | 14,77 B (denso) | Igual que el base | Referencia de cuantizacion upstream | Apache 2.0 | Multiples cuantizaciones GGUF |

La comparativa se limita al linaje Qwen3 porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. Frente al base, Moxie mejora en research (43 frente a 39) y sdg (13 frente a 8), empata en coding, evidence e identity, y sube en security (6 frente a 4), pero incumple sus propios umbrales de aceptacion.

## Limitaciones y advertencias

- Checkpoint de vista previa: el autor declara que no alcanzo todos los umbrales de aceptacion y que podria sustituirse por un reentrenamiento; no es apto para produccion sin validacion propia.
- Ventana de contexto de 768 tokens: extremadamente corta, invalida para documentos largos, conversaciones multi-turno extensas o proyectos de codigo completos.
- Solo ingles: no hay soporte multilingue, lo que excluye su uso en castellano sin degradacion esperada.
- Riesgo de alucinacion: el ajuste se basa en 662 ejemplos, insuficiente para un conocimiento parametrico fiable; el propio autor recomienda aportar documentos en el prompt para trabajo basado en fuentes.
- Sesgos: no documentados por el autor; los datasets de ciberseguridad y fraude pueden introducir sesgos de dominio y de representacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-14B; conviene revisar la model card de Qwen3.
- Evaluacion limitada: la suite de 117 casos mide prompts cortos y tareas acotadas; no cubre literatura larga, proyectos completos ni respuesta a incidentes en vivo.
- Integridad de pesos: el autor publica el SHA-256 (`52723a2c...aef31875`) para verificacion; conviene comprobarlo antes de desplegar.
- Un unico formato de cuantizacion (Q4_K_M) y una unica plantilla (no-thinking): no hay variantes para otros presupuestos de memoria ni modo de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingJet999/Moxie0.2-14B-T4-preview
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Base de entrenamiento a 4 bits (unsloth): https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit/tree/46105e245750aad3be7fd1d81c21cb03a0e438ed
- Cuantizacion de referencia upstream: https://huggingface.co/unsloth/Qwen3-14B-GGUF/tree/a04a82c4739b3ef5fa6da7d10261db2c67dd1985
- Resultados de evaluacion (archivo del repo): ./gguf_evaluation.json
- Dataset cyber-security-attacks: https://www.kaggle.com/datasets/teamincribo/cyber-security-attacks
- Dataset global-cybersecurity-threats-2015-2024: https://www.kaggle.com/datasets/atharvasoundankar/global-cybersecurity-threats-2015-2024
- Dataset credit-card-fraud: https://www.kaggle.com/datasets/dhanushnarayananr/credit-card-fraud
- Dataset precinct6-cybersecurity-100m: https://huggingface.co/datasets/witfoo/precinct6-cybersecurity-100m
- Ejercicios Exercism Python: https://github.com/exercism/python
- Ejercicios Exercism C#: https://github.com/exercism/csharp
- Ejercicios Exercism PHP: https://github.com/exercism/php
- Ejercicios Exercism Bash: https://github.com/exercism/bash
- Ejercicios Exercism C++: https://github.com/exercism/cpp
- Ejercicios Exercism Go: https://github.com/exercism/go
