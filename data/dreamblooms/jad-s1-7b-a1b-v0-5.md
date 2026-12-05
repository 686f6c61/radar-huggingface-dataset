# DreamBlooms/JAD-S1-7B-A1B-v0.5

## Resumen

JAD-S1-7B-A1B v0.5 es un adaptador LoRA desarrollado por DreamBlooms que transforma el modelo base `inclusionAI/LLaDA-MoE-7B-A1B-Instruct` —un modelo de difusión de texto (dLLM) de arquitectura MoE— en un modelo de decisión de opción múltiple. Dado un estado (`state`), una pregunta y una lista de opciones etiquetadas de la A a la Z, el modelo coloca un marcador de máscara en el hueco del asistente y devuelve, en una sola pasada hacia adelante, una distribución normalizada sobre las letras que ofrece la tarea. No genera texto ni requiere parsear salidas: la respuesta es la letra con mayor probabilidad.

JAD significa "Just A Decision" (difusión con enmascaramiento) y S1 hace referencia a "System One", el sistema de decisión rápida e intuitiva. La versión v0.5 mejora la versión anterior v0.2 con ganancias repartidas entre varios conjuntos de evaluación: JevBench se mantiene estable (83,6 %), Kev sube a 75,94 % y VitaminC mejora claramente hasta 84,47 %. Es relevante porque aborda un nicho concreto —decisión directa de bajo coste para agentes y pipelines— con licencia Apache-2.0 de uso comercial pleno.

El repositorio contiene únicamente el adaptador (311 MB); los pesos base deben descargarse por separado. Existe también una versión GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LLaDA-MoE (difusión de texto enmascarada, MoE) |
| Parametros totales | No disponible (los pesos base no están incluidos en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens recomendados; hasta 8.192 soportados |
| Tipos de cuantizacion | GGUF (versión separada: DreamBlooms/JAD-S1-7B-A1B-v0.5-GGUF); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés y chino (evaluados); transferencia evaluada también sobre japonés |
| Licencia | Apache-2.0 (adaptador, código y documentación) |
| Formato de pesos | Safetensors (adaptador PEFT de 311 MB) |

## Arquitectura y entrenamiento

El adaptador LoRA usa `r=8` y `alpha=16`, con proyecciones objetivo en `q/k/v/o/gate/up/down` del modelo base. El modelo base, LLaDA-MoE-7B-A1B-Instruct de inclusionAI, es un modelo de difusión de texto (dLLM) con arquitectura de mezcla de expertos. La innovación central de JAD es el "readout" de una pasada con etiquetas restringidas: en lugar de generar texto de forma iterativa como haría un dLLM convencional, se coloca un único hueco de máscara en la posición del asistente y se lee directamente la distribución de probabilidad sobre las letras de opción múltiple en un solo paso hacia adelante. Esto elimina la generación de texto y el parseo de salida por completo.

Las probabilidades se calibran con un único parámetro de temperatura ajustado sobre datos de validación (T = 1,2576, valor por defecto en `inference.py`), lo que reduce el error de calibración esperado (ECE) de 0,039 a 0,013. La temperatura modifica la confianza reportada, no la letra elegida. El adaptador se entrenó con datos públicos de licencia abierta y datos sintéticos creados para el proyecto; según la model card, no se usaron datos no comerciales o de investigación exclusiva. No se ha publicado información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Decisión de opción múltiple en una sola pasada: dado un estado, una pregunta y de 2 a 26 opciones (etiquetas A–Z; se recomiendan 6), devuelve la distribución normalizada sobre las letras y la letra de mayor probabilidad como respuesta.
- Aplicación de reglas con excepciones (escenarios tipo "si X entonces Y, salvo Z").
- Razonamiento temporal y sobre ventanas de plazos (deadlines).
- Comparación multi-salto (multi-hop) entre entidades o condiciones.
- Puntuación y valoración (scoring y rating) de alternativas.
- Clasificación por tema o etiqueta.
- Verificación de evidencias y afirmaciones (evidence/claim verification).
- Transferencia entre idiomas: evalúa de forma consistente en inglés, chino y japonés (el japonés no se usó en entrenamiento).
- Salida calibrada en probabilidad, útil para umbrales de confianza y enrutado de decisiones.
- No soporta generación de texto libre, tool calling ni agentes multi-paso: su única salida es una decisión sobre opciones.

## Casos de uso

- Enrutado de intenciones en chatbots: clasificar el mensaje del usuario entre un conjunto cerrado de intents (etiquetas A–Z) en una sola pasada hacia adelante, con latencia mínima frente a un LLM generativo que tendría que redactar la intención en texto y parsearla.
- Agentes con decisiones discretas: en pipelines de agentes donde cada paso exige elegir entre acciones predefinidas (llamar a herramienta A, B o C, terminar, pedir aclaración), el adaptador decide en un forward pass sin generar razonamiento en texto, reduciendo coste y variabilidad.
- Moderación y clasificación de contenidos: asignar una etiqueta de un conjunto fijo (seguro, sensible, prohibido, etc.) con probabilidades calibradas que permiten fijar umbrales de confianza y escalar a revisión humana cuando la certeza es baja.
- Verificación de afirmaciones contra evidencia: dada una evidencia y una afirmación, decidir si se sostiene, se refuta o es insuficiente, útil en fact-checking automatizado y validación de documentos.
- Aplicación de políticas con excepciones: comprobar si una solicitud cumple una regla con casos especiales (ventanas temporales, plazos, condiciones anidadas), por ejemplo en flujos de aprobación interna o elegibilidad.
- Comparación multi-criterio de opciones: elegir entre varias alternativas descritas en el estado (proveedores, planes, citas) comparando atributos en múltiples saltos.
- Sistemas de scoring y rating: asignar una puntuación de un conjunto discreto a elementos como reseñas o respuestas, integrable en evaluaciones automáticas de calidad.
- Despliegue en hardware limitado: al existir versión GGUF y no requerir generación iterativa, es viable en dispositivos con recursos ajustados para tareas de decisión de alta cadencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre JevBench v1.2.2 (231 tareas de decisión de opción múltiple), mismo harness y contexto de 4.096 tokens:

| Model | easy | original | hard | all (231) |
|---|---:|---:|---:|---:|
| v0.2 | 48/48 | 68/72 | 76/111 | 192/231 (83,1 %) |
| **v0.5 1x** | 48/48 | 70/72 | 75/111 | **193/231 (83,6 %)** |

Intervalo de confianza del 95 % para 193/231: 78,2 %–87,8 %. El nivel "easy" está saturado; "original" mejora de 68/72 a 70/72; "hard" queda esencialmente sin cambios.

Comparación con otros modelos en las mismas 231 tareas (según la model card):

| Model | all (231) |
|---|---:|
| GPT-5.6 Luna (none) | 206/231 (89,2 %) |
| Jev 1.13.0 | 200/231 (86,6 %) |
| Open-Jev 27B v1.1 | 197/231 (85,3 %) |
| **JAD-S1 v0.5 1x** | **193/231 (83,6 %)** |

Otros resultados de v0.5 frente a v0.2:

| Suite | v0.2 | v0.5 1x |
|---|---:|---:|
| Kev (2.581 decisiones) | 74,00 % | 75,94 % |
| VitaminC-dev (599) | 69,95 % | 84,47 % |
| Temperatura de calibración | 1,2315 | 1,2576 |
| ECE tras calibración | 0,0175 | 0,0130 |

Transferencia entre idiomas en JevBench:

| Language | JevBench (231) |
|---|---:|
| Inglés | 193/231 (83,6 %) |
| Chino | 184/231 (79,7 %) |
| Japonés | 183/231 (79,2 %) |

No hay resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 311 MB; el requisito real de VRAM viene determinado por el modelo base LLaDA-MoE-7B-A1B-Instruct (7B parámetros totales, ~1B activos según la nomenclatura A1B). Estimación no oficial: entre 4 y 8 GB en FP16/BF16, menos con la versión GGUF cuantizada; el propio repositorio no publica cifras de VRAM (no disponible).
- Al ser MoE con ~1B de parámetros activos, la inferencia es ligera en cómputo; una GPU de gama consumer moderna (RTX 3090/4090 con 24 GB) es suficiente con holgura en BF16, y con GGUF cuantizado podría ejecutarse en GPUs de 8 GB o incluso en CPU.
- Cabe en GPUs consumer: sí, especialmente vía GGUF (llama.cpp/Ollama) o con el adaptador cargado sobre el modelo base en BF16.
- Despliegue: el repositorio incluye `inference.py` como implementación de referencia autocontenida (`pip install torch transformers peft`). El adaptador se carga mediante PEFT de forma estándar. La versión GGUF permite su uso con llama.cpp y Ollama. No se menciona soporte directo de vLLM o TGI (no disponible).
- Nota de compatibilidad: `inference.py` reconstruye el embedding rotatorio del modelo base en el dispositivo objetivo, un paso necesario con versiones recientes de transformers; sin él, algunas decisiones ajustadas pueden variar. Se recomienda usar `inference.py` para reproducir las puntuaciones.
- Latencia y throughput: no disponibles como cifras concretas, aunque el diseño de una sola pasada hacia adelante (sin generación iterativa) implica una latencia por decisión baja en comparación con un dLLM generativo completo.

## Comparativa con modelos similares

| Model | Tipo | Parámetros | Contexto | Licencia | JevBench (231) |
|---|---|---|---|---|---|
| JAD-S1-7B-A1B v0.5 | Adaptador LoRA sobre dLLM MoE | 7B totales (~1B activos, base) | 4.096–8.192 | Apache-2.0 | 83,6 % |
| Open-Jev 27B v1.1 | No disponible | 27B | No disponible | No disponible | 85,3 % |
| Jev 1.13.0 | No disponible | No disponible | No disponible | No disponible | 86,6 % |
| GPT-5.6 Luna (none) | Propietario | No disponible | No disponible | Propietaria | 89,2 % |

JAD-S1 queda por detrás de las tres referencias en JevBench, pero es el único modelo abierto con licencia Apache-2.0 de la tabla y su diseño de una pasada lo hace notablemente más barato por decisión que un modelo generativo de tamaño comparable. No hay comparativas disponibles con otros modelos de decisión abiertos de 7B (no disponible).

## Limitaciones y advertencias

- Tarea única: el adaptador solo responde preguntas de opción múltiple con etiquetas A–Z (2–26 opciones, 6 recomendadas). No genera texto, no razona de forma explícita, no soporta tool calling ni uso agéntico multi-paso.
- Sesgos: no se documentan sesgos conocidos en la model card (no disponible). Al entrenarse con datos sintéticos y públicos, conviene validar en el dominio de destino antes de producción.
- Alucinación: el riesgo de alucinación textual es estructuralmente bajo porque no hay generación de texto, pero el modelo puede asignar con confianza la letra equivocada en tareas difíciles; el nivel "hard" de JevBench (75/111) muestra un margen de error relevante.
- Calibración: la temperatura T = 1,2576 está ajustada sobre datos de validación del propio proyecto; la calibración puede no transferir a dominios distintos.
- Idiomas: entrenamiento y evaluación cubren inglés y chino; el japonés solo refleja transferencia del modelo base (79,2 %). Otros idiomas no evaluados.
- Contexto: por encima de los 4.096 tokens recomendados hay que activar `--max-seq-len 8192`; no hay soporte documentado más allá de 8.192.
- Compatibilidad: con versiones recientes de transformers es necesario el paso de reconstrucción del embedding rotatorio que implementa `inference.py`; usar otras rutas de carga puede alterar decisiones cercanas.
- Licencia: Apache-2.0, sin restricciones de uso comercial; el entrenamiento usó solo datos de licencia abierta y sintéticos según el autor (ver archivo `NOTICE` para atribuciones).
- Proyecto de autor independiente con muy poca tracción pública (115 descargas, 0 likes) y versión v0.5: esperar cambios de comportamiento entre versiones y auditar antes de uso crítico.

## Enlaces

- Ficha del adaptador: https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.5
- Versión GGUF: https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.5-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- README en chino: enlazado desde la model card (README.zh.md, ruta relativa en el repositorio)
- Paper, demo y repositorio de código externo: no disponibles
