# ambitionmagician/drbrentallenjensen-fungal-computing

## Resumen

Fungal Computing Specialist es un modelo derivado de HuggingFaceTB/SmolLM3-3B (3.075.098.624 parámetros) especializado en computación fúngica: redes miceliales como sustrato de sensado y computación. Lo publica el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. El objetivo declarado es separar el sensado fúngico demostrado de la especulación, explicar las señales tipo pico observadas en micelio y diseñar pruebas justas de compuertas lógicas biológicas.

Técnicamente es un adaptador especializado fusionado sobre SmolLM3-3B y cuantizado a GGUF Q4_K_M (repositorio de 1,9 GB), pensado para ejecutarse íntegramente en local con llama.cpp u Ollama, sin nube ni cuenta. El autor reporta una mejora de F1 de 0,1717 a 0,2601 (+0,0884) en un examen sellado de temática fúngica, medido antes del entrenamiento sobre datos sintéticos variados.

Su relevancia práctica es acotada pero clara: es un ejemplo de "especialista por tema" de bajo coste, de arquitectura compacta y licencia Apache-2.0, útil para estudiar cómo se comportan los adaptadores de dominio sobre modelos pequeños. El propio autor advierte que el delta de F1 demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivada de SmolLM3-3B), adaptador de especialista fusionado |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decodificador de aproximadamente 3.000 millones de parámetros, y le incorpora un adaptador de especialista centrado en un único tema (el autor indica explícitamente "un tema por modelo"). Tras fusionar el adaptador al modelo base, los pesos se convierten a GGUF con cuantización Q4_K_M, lo que reduce el repositorio a 1,9 GB. No se documentan detalles de capas, cabezas de atención, ni mecanismos como decodificación especulativa o atención lineal en la model card disponible.

El entrenamiento del adaptador se hizo sobre preguntas y respuestas sintéticas variadas, no con ejercicios plantillados. El autor reporta un examen sellado y congelado antes del entrenamiento que midió un F1 medio de conjuntos de tokens de 0,1717 en el modelo base y 0,2601 en el modelo ajustado, con un delta de +0,0884; el criterio de aceptación era delta >= +0,05. No se especifica número de tokens, composición del dataset, ni si hubo RLHF o DPO. El autor cautela que el resultado demuestra aprendizaje sobre esa distribución sintética y no maestría real sobre el tema.

## Capacidades

- Generación de texto conversacional en inglés, orientada a un dominio muy específico (computación fúngica).
- Razónamiento estructurado para separar sensado fúngico demostrado de especulación, explicar señales tipo pico en micelio y proponer experimentos controlados (por ejemplo, pruebas de compuerta lógica fúngica).
- Respuesta a preguntas del tipo "¿Puede el micelio resolver un laberinto?", "¿Qué sienten los hongos a través de sus redes?" o "¿Cómo cablearías un ordenador vivo?".
- Ejecución completamente offline con llama.cpp u Ollama, sin dependencias de nube.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y entrenado en formato conversacional.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, matemáticas avanzadas, código, visión ni audio.

## Casos de uso

- Estudio de literatura sobre micelio como sustrato de computación: el modelo sirve como asistente de primera línea para clasificar afirmaciones del campo según su estado de prueba, ventaja directa de su especialización frente al modelo base.
- Preparación de preguntas de investigación para un laboratorio: permite formular hipótesis contrastables (por ejemplo, si una señal tipo pico es artefacto eléctrico o respuesta biológica) y sugerir controles experimentales.
- Diseño de experimentos educativos de compuerta lógica biológica: el modelo propone condiciones de montaje, controles y criterios de éxito, útil en docencia universitaria con presupuesto reducido.
- Ejecución en portátil o en un equipo de campo sin conectividad: con 1,9 GB en Q4_K_M y Ollama, se usa en estaciones de laboratorio sin acceso a red.
- Prototipado rápido de flujos conversacionales offline en una Raspberry Pi o un sistema embebido, usando llama.cpp como backend.
- Comparación metodológica de adaptadores de dominio: investigadores del área de especialización ligera pueden reproducir el procedimiento de examen sellado y comparar deltas de F1.
- Filtro inicial de textos divulgativos sobre hongos: ayuda a redactar notas críticas que distinguen hecho demostrado de propuesta, siempre con verificación posterior en fuentes primarias.

## Benchmarks y rendimiento

Única métrica publicada en la información disponible: evaluación sellada de temática fúngica (Fungal Computing) con F1 medio de conjuntos de tokens.

| Modelo | F1 (examen sellado) | Delta frente al base |
|---|---|---|
| SmolLM3-3B (base) | 0,1717 | — |
| Fungal Computing Specialist | 0,2601 | +0,0884 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 1,9 GB, por lo que en inferencia necesita del orden de 2,5-3 GB de VRAM o RAM dependiendo del contexto configurado.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, GTX con 6 GB o superior; también en Apple Silicon con memoria unificada de 8 GB o más.
- Ejecución en CPU: viable con llama.cpp y Ollama en cualquier procesador moderno con 4 GB o más de RAM.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-fungal-computing`), llama.cpp, o cualquier runner compatible con GGUF; la etiqueta `endpoints_compatible` indica compatibilidad con infraestructura de inferencia estándar.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fungal Computing Specialist | 3,07 B | No disponible | Especialista en computación fúngica (inglés) | Apache-2.0 | GGUF, Ollama, HF |
| SmolLM3-3B | 3 B | No disponible en esta ficha | Modelo base generalista | Apache-2.0 | HF, formatos originales |
| Otros especialistas por tema de Radis Blueprinting | No disponible | No disponible | Un dominio por modelo | Apache-2.0 (según el autor) | HF, Ollama |

La comparación más útil es con el propio SmolLM3-3B: el especialista añade +0,0884 de F1 en el examen temático a costa de un enfoque mucho más estrecho y de un posible empeoramiento en conocimiento general, efecto no medido en la información disponible.

## Limitaciones y advertencias

- Sesgos: heredados de SmolLM3-3B y del conjunto sintético de entrenamiento; no se han auditado ni publicado análisis de sesgos.
- Alucinación: el autor advierte explícitamente que el modelo "puede ser fluido e incorrecto" y recomienda verificar cualquier afirmación importante en fuentes primarias.
- Limitación temática: está entrenado para un único dominio y en inglés; su uso fuera de ese ámbito degrada.
- El delta de F1 demuestra aprendizaje sobre una distribución sintética, no dominio del campo real, que en gran parte es laboratorio o propuesta.
- Licencia: Apache-2.0 permite uso comercial, pero el propio autor clasifica el modelo como material educativo y de estudio; no se ofrecen garantías sobre exactitud técnica.
- En ausencia de datos sobre longitud de contexto, debe asumirse la del modelo base y no extrapolar conversaciones de contexto largo sin comprobación.
- La model card incluye solicitudes de donación a direcciones de criptomoneda; no provienen de Hugging Face y no deben tratarse como parte del proceso de uso del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-fungal-computing
- Página en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-fungal-computing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Página del autor (pro kits): https://drbrentallenjensen.gumroad.com
