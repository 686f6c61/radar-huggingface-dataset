# Kalarislabs/Bujji-NVFP4

## Resumen

Bujji-NVFP4 es la exportación cuantizada en NVFP4 de Bujji-26B-A4B-BF16, un modelo de decisión desarrollado por Kalaris Labs. A diferencia de un modelo generativo convencional, Bujji recibe un contexto, una pregunta y una lista de opciones, y devuelve la opción elegida junto con una probabilidad calibrada para cada alternativa en un único pase hacia delante, sin generar texto. Está pensado para actuar como router, puerta de control o clasificador delante de una aplicación, con probabilidades lo bastante fiables como para fijar un umbral y derivar los casos inciertos a un modelo mayor o a una persona.

Arquitectura de mezcla de expertos (MoE) decoder-only sobre base Gemma 4, con 26.000 millones de parámetros totales y aproximadamente 3.800 millones activos por token. Esta versión NVFP4 ocupa 18 GB en disco (16,78 GiB en 11 shards) frente a los 52 GB del checkpoint BF16 y los 29 GB de la variante FP8, lo que la convierte en la opción de menor huella de memoria de la familia, a costa de una pérdida de 0,84 puntos porcentuales de precisión respecto a BF16 en el benchmark interno de 12 suites.

La relevancia actual del modelo reside en su enfoque: no compite en generación de texto general, sino en tomar decisiones rápidas y calibradas con latencia de milisegundos (22,25 ms de mediana con vLLM en FP8 sobre una RTX PRO 6000), lo que lo hace apto para guardarraíles, enrutado y detección de inyección de prompts en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer decoder-only sobre base Gemma 4 |
| Parámetros totales | 26B (14.119.310.926 según safetensors del repo) |
| Parámetros activos | ~3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (e2m1, block size 16), solo pesos; existen variantes FP8 (MXFP8) y BF16 |
| Idiomas soportados | inglés (único idioma evaluado) |
| Licencia | Gemma |
| Formato de pesos | safetensors (11 shards, 18 GB / 16,78 GiB) |

## Arquitectura y entrenamiento

Bujji es un transformer decoder-only con mezcla de expertos: 26.000 millones de parámetros totales con unos 3.800 millones activos por token. La salida no es texto generado, sino una distribución de probabilidad sobre las opciones proporcionadas, derivada de los logits del siguiente token. El modelo se entrenó en varias etapas documentadas en los datasets publicados: Stage1-SFT, Stage1_5-Calibration (calibración de probabilidades) y LiveEval-2026 (evaluación). La temperatura de calibración aplicada es T* = 0,981511, almacenada en `temperature_calibration.json`.

Esta exportación NVFP4 cuantiza 150 pesos con escala por bloques de tamaño 16, mientras que 863 tensores (incluidos el router y las normas) permanecen en BF16; no se omitió ningún tensor. El informe de paridad (`quant_parity_report.json`) declara un error relativo máximo de desquantización de 0,0957 frente a una tolerancia de 0,25, superando la comprobación. La huella SHA-256 de los pesos es `9b5690dfcd8ca355a98c1e62435b6db80116092562c78d9de3815db0c6fd9374`.

## Capacidades

- Toma de decisiones sobre un conjunto cerrado de opciones con probabilidades calibradas por opción en un solo pase.
- Clasificación y enrutado: selección de la opción más probable para dirigir peticiones a modelos, herramientas o flujos distintos.
- Guardarraíles y detección de inyección de prompts (94,83% de precisión en deepset/prompt-injections según el autor).
- Abstención en uso de herramientas: decide cuándo no invocar una herramienta (75% en When2Call, formato MCQ).
- Juicio de preferencias (90,5% en RewardBench según el autor).
- Soporte de tool calling y function calling a través de la decisión de invocar o no.
- Capacidad multimodal declarada por los tags del repo (image-text-to-text), aunque la model card no detalla su alcance.
- Solo inglés; no se declaran capacidades multilingües.

## Casos de uso

- Enrutado de peticiones en producción: dado un contexto y una lista de modelos o endpoints disponibles, Bujji devuelve la opción más probable con su probabilidad, permitiendo derivar consultas sencillas a modelos pequeños y complejas a modelos grandes con un umbral configurable.
- Guardarraíl de seguridad: como clasificador previo a la inferencia, detecta intentos de inyección de prompts (94,83% de precisión reportada) y bloquea o deriva la petición antes de que llegue al modelo principal.
- Decisión de invocación de herramientas en agentes: el modelo decide si una consulta requiere llamar a una herramienta o responder directamente (75% en When2Call), reduciendo llamadas innecesarias en pipelines agénticos.
- Clasificación de tickets y triaje: con contexto y una lista de categorías, asigna cada ticket a un equipo o cola con una probabilidad que permite fijar umbrales de derivación manual.
- Filtro de calidad y juicio de preferencias: evalúa pares de respuestas candidatas y selecciona la preferida (90,5% en RewardBench), útil en pipelines de evaluación automática o selección de salidas.
- Gate de confianza en sistemas RAG: antes de responder, decide si el contexto recuperado basta para contestar o si conviene escalar a búsqueda adicional o a revisión humana, usando la probabilidad calibrada como señal.
- Despliegue en entornos con VRAM limitada: al ocupar 18 GB en NVFP4, puede servirse en una sola GPU consumer de gama alta o en una RTX PRO 6000, integrándose con vLLM para latencias de decenas de milisegundos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Toma de decisiones | DecideBench (258 ítems) | Precisión por ítem | 85,66% |
| Toma de decisiones | OpenDecisions | Precisión | 97,0% |
| Abstención en uso de herramientas | When2Call (MCQ) | Precisión | 75,0% |
| Detección de inyección de prompts | deepset/prompt-injections | Precisión | 94,83% |
| Juicio de preferencias | RewardBench | Precisión | 90,5% |

Comparativa interna de la familia (benchmark propio de 12 suites, 2.260 ítems):

| Versión | Formato | Pesos | Precisión 12 suites | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81,59% | 3,33% | 0,0827 |
| Bujji-26B-A4B-BF16 | BF16 | 52 GB | 81,42% | 5,83% | 0,0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80,58% | 5,00% | 0,0909 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 18 GB para los pesos NVFP4 en precisión nativa; con overhead de KV cache y runtime, se recomienda al menos 24 GB.
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las mediciones de latencia), A100, H100 y L40S.
- GPU consumer: cabe en una RTX 4090 (24 GB) y en tarjetas de 24 GB o más; en 16 GB no cabe sin cuantización adicional.
- Despliegue: vLLM (soportado explícitamente, con serving FP8 medido), transformers; llama.cpp y Ollama no están confirmados para este formato NVFP4.
- Latencia declarada: 22,25 ms de mediana por petición individual con vLLM FP8 y 33,48 ms con BF16 sobre una RTX PRO 6000. No se proporciona latencia específica para NVFP4 ni datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión 12 suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bujji-NVFP4 | 26B totales / ~3,8B activos | no disponible | 80,58% | Gemma | Hugging Face |
| Bujji-FP8 | 26B totales / ~3,8B activos | no disponible | 81,59% | Gemma | Hugging Face |
| Bujji-26B-A4B-BF16 | 26B totales / ~3,8B activos | no disponible | 81,42% | Gemma | Hugging Face |

No se dispone de información sobre modelos de decisión comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- Solo inglés: el autor declara el inglés como único idioma evaluado, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización NVFP4 introduce una pérdida de 0,84 puntos porcentuales frente a BF16 y eleva el ECE a 0,0909 (frente a 0,0827 en FP8), por lo que las probabilidades son ligeramente menos fiables que en las otras variantes.
- El flip-rate de 5,00% indica que el modelo cambia de respuesta en una de cada veinte ordenaciones invertidas de opciones; relevante si el orden de las alternativas puede variar.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- Licencia Gemma: sujeta a los términos de uso de Google para la familia Gemma; es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación en el sentido de asignar alta probabilidad a opciones incorrectas cuando el contexto es ambiguo; la calibración mitiga pero no elimina este riesgo, por lo que se recomienda umbral y derivación.
- No es un modelo generativo: no produce texto libre, solo distribuciones sobre opciones dadas, lo que limita su uso a tareas de clasificación y decisión.
- Longitud de contexto no documentada: no se puede planificar su uso con contextos largos sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Modelo base BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Variante FP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Hub del modelo: https://huggingface.co/Kalarislabs/Bujji
- Web de Kalaris Labs: https://kalarislabs.com
- GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Dataset Stage1-SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset Stage1_5-Calibration: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Dataset LiveEval-2026: https://huggingface.co/datasets/Kalarislabs/Bujji-LiveEval-2026
