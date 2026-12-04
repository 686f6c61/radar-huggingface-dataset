# Ethan33X/Tractus-9B

## Resumen

Tractus-9B es un modelo de decisión de doble modo (dual-mode) post-entrenado a partir de Qwen/Qwen3.5-9B-Base por el desarrollador independiente Ethan33X. Su propuesta central es separar el coste computacional del razonamiento: un modo "System 1" puntúa directamente las opciones disponibles en una sola pasada sin generar ningún token, mientras que un modo "System 2" activa deliberación adaptativa solo cuando la confianza de la primera pasada es insuficiente. Ambos modos comparten la misma caché KV in-place, lo que evita recomputar el prefill al escalar.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 8,95 mil millones, aunque la model card cita 9,24B) y está orientado a tareas de clasificación, enrutamiento, calibración y toma de decisiones tipadas, no a generación libre de texto. Según el autor, resuelve el 71,0 % de las consultas de JevBench 231 sin decodificar y alcanza un 90,91 % (210/231) con escalado al modo deliberativo, con un 38,1 % menos de tokens que una cadena de pensamiento sin restricciones.

Es relevante ahora porque propone un patrón alternativo a los modelos de razonamiento puros: en lugar de generar siempre cadenas de pensamiento largas, mide la incertidumbre y decide cuándo merece la pena deliberar. Esto lo hace atractivo para sistemas de enrutamiento y agentes donde la latencia y el coste por decisión son críticos. El modelo se distribuye bajo licencia "modified-mit" y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3.5), con cabecera de decisión tipada y doble modo System 1 / System 2 sobre caché KV compartida |
| Parametros totales | 8.953.803.264 (safetensors); la model card cita 9,24B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (contexto de evaluación declarado en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | modified-mit (licencia "other" con nombre modified-mit) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un transformer decoder-only, y se post-entrena para una tarea distinta a la generación de texto: la puntuación de opciones y la emisión de decisiones tipadas. La innovación principal es el esquema de doble modo. El modo System 1 realiza una puntuación de opciones en una sola pasada con 0 tokens generados, apoyándose en una cabecera de decisión y en calibración de confianza (mecanismo que el autor denomina "Thermostasis"). El modo System 2 activa deliberación adaptativa solo cuando la señal de confianza cae por debajo de un umbral, reutilizando la caché KV in-place para no repetir el prefill.

El enrutamiento entre modos se controla con variantes como "Gap-Only" (GO), que escala si la diferencia de puntuación entre opciones es menor o igual a un margen, y "Dual" con rescates tipo "Ratchet". La model card menciona además evaluación con temperatura guiada y calibración ECE (Expected Calibration Error) sin ajuste de escalares de temperatura sobre validación. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset de post-entrenamiento ni si se usaron RLHF o DPO; solo se indica que se apoya en el dataset Decision Index 0.3 y en JevBench 231 para evaluación.

## Capacidades

- Puntuación de opciones y decisión tipada: emite una elección entre alternativas con una puntuación de confianza asociada, sin generar texto libre.
- Doble modo de razonamiento: System 1 de una sola pasada (0 tokens) y System 2 de deliberación adaptativa con hasta 8.192 tokens nuevos.
- Calibración de confianza: métricas ECE declaradas, pensadas para decidir cuándo escalar a deliberación.
- Enrutamiento y selección: útil para elegir modelo, herramienta o plantilla de prompt según la consulta.
- Clasificación multimodal: la model card incluye tareas de imagen-texto (New Yorker Caption, Mind2Web Multimodal).
- Razonamiento causal: evaluación en JevBench 231 con 90,91 % de acierto en modo dual.
- Capacidades multilingües: limitadas; solo se declara inglés, aunque se reportan resultados en Global-MMLU-Lite no inglés.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Modo "thinking" con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Enrutamiento de consultas en producción: el modo System 1 puntúa en una sola pasada (mediana de 47,4 ms en la suite de 831 tareas) qué modelo, herramienta o plantilla conviene usar, sin coste de decodificación.
- Clasificación de tickets y correos: asignar categoría, prioridad o equipo con una decisión tipada y una confianza calibrada, escalando a deliberación solo en casos ambiguos.
- Moderación y triaje con umbral de confianza: usar la ECE reportada para fijar umbrales de revisión humana y reducir falsos positivos en colas de revisión.
- Agentes con presupuesto de latencia: integrar el modo dual para que el agente decida rápido en el 71 % de los pasos y delibere solo cuando la incertidumbre lo justifique.
- Selección de prompt o plantilla (prompt routing): elegir entre varias plantillas por tarea, escenario que el autor usa en su propia evaluación con selección del mejor de 3 prompts.
- Clasificación multimodal de contenido: tareas de imagen-texto como descripción de viñetas o interpretación de capturas de interfaz (Mind2Web Multimodal).
- Toma de decisiones con múltiples opciones en dominios acotados: selección entre candidatos en sistemas de recomendación o ranking con puntuación calibrada.
- Evaluación de incertidumbre en pipelines médicos o científicos: PubMedQA se usa como referencia, aunque con cautela por las limitaciones de dominio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card y en el model-index. La tabla siguiente recoge los resultados de la suite exploratoria de 831 tareas y de los benchmarks compartidos.

| Benchmark (split / metrica) | Tractus-decision-9B | Tractus-9B (Dual) | Tractus-9B (GO) | Qwen3.5-9B (Think) | Gemini Decision 1 | GPT-6 Luna | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|---|---|---|
| JevBench (public / 231) | 80,52 % | 88,74 % | 92,21 % | 93,07 % | 92,2 % | 90,9 % | 86,6 % |
| Amazon ESCI (Macro-F1, n=100) | 63,12 % | 59,23 % | 55,75 % | 65,23 % | 58,7 % | 54,7 % | 47,2 % |
| New Yorker Caption (n=100) | 78,00 % | 65,00 % | 64,00 % | 68,00 % | 79,7 % | 68,4 % | 73,7 % |
| Mind2Web Multimodal (n=100) | 88,00 % | 85,00 % | 85,00 % | 79,00 % | 86,2 % | 81,8 % | 78,0 % |
| PubMedQA (n=100) | 76,00 % | 70,00 % | 65,00 % | 74,00 % | 79,8 % | 74,4 % | 77,6 % |
| Global-MMLU-Lite (12 no-EN, n=100) | 67,00 % | 77,00 % | 79,00 % | 72,00 % | 86,0 % | 79,6 % | 78,8 % |
| When2Call (n=100) | 75,00 % | 84,00 % | 84,00 % | 84,00 % | 79,9 % | 70,4 % | 60,9 % |
| Pooled Top-1 ECE (7 evals, menor es mejor) | 0,0245 | 0,0528 | 0,0280 | no disponible | 0,0250 | 0,0721 | 0,2104 |
| Fallos de parseo / tokens medios | 0 / 0 | 0 / 352 | 0 / 480 | 44 / 2.925 | no disponible | no disponible | no disponible |
| Latencia mediana secuencial (batch=1, GPU emparejada) | 47,4 ms (0,14 s con 3 plantillas) | 0,69 s | 7,22 s | 26,00 s | no disponible | no disponible | no disponible |

Resultados adicionales del model-index:

| Tarea | Metrica | Valor |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 46,03 |
| Decision Index 0.3 | Balanced Raw Accuracy | 59,32 |
| JevBench 231 | Overall Accuracy (Dual-Mode, 8K) | 90,91 % |

El autor reporta además un 76,18 % de precisión agrupada en 9 tareas ("Pooled 9-Task accuracy") y un 71,0 % de consultas de JevBench 231 resueltas sin decodificar (29,0 % de escalado a System 2). Ninguno de estos resultados está verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,95B parámetros en BF16 hacen falta aproximadamente 18 GB solo para pesos, más caché KV; el repo ocupa 17,9 GB en safetensors. No se publican cuantizaciones GGUF/AWQ/GPTQ, así que la estimación en 8 bits (unos 9 GB) o 4 bits (unos 5-6 GB) es teórica.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens; L40S o RTX 6000 Ada para despliegues con contexto reducido.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y en RTX 3090/4080 en cuantización de 8 bits si se generan pesos compatibles. En 4 bits podría caber en GPUs de 12-16 GB, pero no hay artefactos publicados.
- Opciones de despliegue: transformers (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; el repo incluye un script `quickstart_dual_mode.py` para el modo dual.
- Latencia y throughput: el autor reporta una mediana de 47,4 ms por decisión en modo decision-only (0,14 s con 3 plantillas) y 0,69 s en modo Dual, frente a 26,00 s de Qwen3.5-9B en modo Think, sobre una GPU emparejada no especificada con batch=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench 231 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-9B | 8,95B | 262.144 | 88,74 % (Dual) / 92,21 % (GO) | modified-mit | Hugging Face |
| Qwen3.5-9B (Think) | ~9B | no disponible | 93,07 % | según Qwen | Hugging Face |
| Qwen3.5-4B (Think) | ~4B | no disponible | 89,18 % | según Qwen | Hugging Face |
| Gemini Decision 1 | propietario | no disponible | 92,2 % | propietaria | API comercial |
| GPT-6 Luna (Decisions API) | propietario | no disponible | 90,9 % | propietaria | API comercial |

La comparación directa con Qwen3.5-9B es la más informativa: Tractus pierde entre 1 y 4 puntos en JevBench según el modo, pero reduce la latencia mediana de 26,00 s a 0,69 s (Dual) o 47,4 ms (decision-only) y elimina los fallos de parseo (0 frente a 44). Frente a APIs comerciales, Tractus-decision-9B queda por debajo en JevBench y en la mayoría de tareas individuales, pero su ECE agrupada (0,0245) es competitiva con Gemini Decision 1 (0,0250) y mejor que GPT-6 Luna (0,0721).

## Limitaciones y advertencias

- Resultados no verificados: todas las cifras de benchmarks son declaradas por el autor; no hay evaluación independiente.
- Idioma: solo se declara inglés, aunque se reportan resultados en Global-MMLU-Lite no inglés con rendimiento inferior al de Qwen3.5-9B en modo Dual (77 % frente a 72 % de Qwen, pero por debajo de Gemini Decision 1).
- Sin cuantizaciones publicadas: el repo solo contiene safetensors BF16, lo que limita el despliegue en hardware de consumo.
- Licencia: "modified-mit" con nombre "other"; conviene revisar el archivo LICENSE antes de uso comercial, ya que las modificaciones sobre MIT pueden introducir restricciones adicionales.
- Tarea acotada: el modelo está diseñado para decisión y clasificación, no para generación libre de texto; usarlo como modelo conversacional general probablemente dé resultados pobres.
- Riesgo de alucinación: aunque el modo System 1 no genera texto, la cabecera de decisión puede asignar confianza alta a opciones incorrectas; la ECE reportada ayuda pero no elimina el riesgo.
- Dependencia de plantillas: el autor selecciona el mejor de 3 prompts por tarea en algunos resultados, lo que puede inflar las cifras frente a un uso con una sola plantilla.
- Escalado a System 2: en modo GO la latencia sube a 7,22 s de mediana, muy por encima del modo decision-only; el ahorro depende de que el umbral de escalado esté bien calibrado.
- Sin datos de entrenamiento: no se detalla el corpus de post-entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos y robustez.
- Contexto de 262.144 tokens: no se confirma que el modelo mantenga calidad en todo el rango; las evaluaciones usan ventanas de 8K para System 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-9B
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Referencia de scores comerciales citada por el autor: https://www.datacamp.com/blog/gemini-decision-1
- Licencia: https://huggingface.co/Ethan33X/Tractus-9B/blob/main/LICENSE
