# ambitionmagician/drbrentallenjensen-meteorology

## Resumen

`drbrentallenjensen-meteorology` es un modelo de lenguaje especializado en meteorología, publicado por el usuario `ambitionmagician` en el marco del proyecto "Meteorology Specialist" de Brent Allen Jensen (Radical Blueprinting Research). Se trata de una adaptación (fine-tuning más cuantización) del modelo base `HuggingFaceTB/SmolLM3-3B-Base` de Hugging Face, con 3.075.098.624 parámetros, orientada a tareas de comprensión y explicación de fenómenos atmosféricos: mapas de superficie, frentes, sistemas de presión, inestabilidad, nubosidad y tiempo severo.

El modelo se distribuye exclusivamente como GGUF Q4_K_M (aproximadamente 1,9 GB), lo que permite ejecutarlo de forma totalmente offline en hardware de consumo mediante `llama.cpp` u Ollama, sin necesidad de conexión a la nube ni cuenta de usuario. El autor documenta un ajuste del adapter especialista fusionado en el modelo base y una mejora medida de F1 de 0,2632 a 0,3683 (delta +0,1051) sobre un examen sintético sellado, aunque advierte explícitamente de que ese delta prueba aprendizaje sobre esa distribución sintética y no dominio real de la materia.

Su relevancia práctica es la de un modelo educativo compacto: no está pensado para decisiones operativas de seguridad meteorológica, sino como asistente de estudio y consulta offline. En el momento de la consulta, el repositorio registra 0 descargas y 0 likes, lo que indica que es un modelo recién publicado y sin adopción conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de HuggingFaceTB/SmolLM3-3B-Base); arquitectura interna exacta no disponible |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`; no se publican safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B-Base`, un modelo de 3,075 millones de parámetros. Según la model card, se ha fusionado un adapter especialista de "Meteorology" en el modelo base y posteriormente se ha cuantizado a GGUF Q4_K_M. No se detallan en la información disponible la arquitectura interna de SmolLM3 (más allá de ser una familia transformer), la longitud de contexto nativa, el número de tokens de entrenamiento ni la composición del dataset.

Sobre el procedimiento de ajuste, el autor indica que los datos son "varied synthetic Q&A" (preguntas y respuestas sintéticas variadas, no plantillas repetitivas) y que el resultado se evaluó con un examen sellado y congelado antes del entrenamiento. El delta reportado es de +0,1051 de F1 medio por conjuntos de tokens (base 0,2632 a afinado 0,3683). No se menciona en la información disponible el uso de RLHF, DPO, decodificación especulativa ni técnicas de atención lineal u otras innovaciones. El autor no publica el dataset ni los hiperparámetros.

## Capacidades

- Explicación de meteorología sinóptica y de mesoescala: interpretación de mapas de superficie, frentes fríos y cálidos, sistemas de presión, estabilidad atmosférica, tipos de nubes y tiempo severo.
- Razón conceptual expresado en preguntas: el autor propone consultas como por qué son más frecuentes las tormentas a última hora de la tarde, qué hace tan persistente una cúpula de calor o cómo expresan incertidumbre los pronósticos de ensamble.
- Generación de texto en inglés con formato de respuesta conversacional.
- Ejecución completamente offline en `llama.cpp` y Ollama, sin llamadas a servicios externos ni autenticación.
- Compatible con endpoints compatibles (tag `endpoints_compatible`) para servirlos con servidores de inferencia habituales.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Capacidad de agentes y razonamiento multietapa: no documentado.
- Capacidades multilingües: limitadas al inglés, según el campo `language`.
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.

## Casos de uso

- Estudio universitario de meteorología sinóptica: el modelo responde preguntas conceptuales sobre frentes, sistemas de presión y estabilidad atmosférica; es adecuado porque está afinado sobre datos de la materia y se ejecuta sin conexión en un portátil.
- Repaso antes de exámenes o ejercicios de climatología: permite lanzar preguntas de repetición ("¿qué ingredientes típicos forman un supercélula?") y obtener explicaciones encadenadas; el autor lo presenta explícitamente como apoyo educativo, no como sustituto de fuentes primarias.
- Despliegue en aulas o laboratorios con hardware limitado y sin red: con 1,9 GB de GGUF Q4_K_M puede ejecutarse en ordenadores convencionales, lo que lo hace útil para talleres presenciales en instituciones con conectividad restringida.
- Asistente educativo integrado en aplicaciones de simulación didáctica: se puede servir vía endpoints compatibles con `llama.cpp` para explicar fenómenos atmosféricos en una herramienta de aprendizaje local, evitando costes de API y datos de usuario saliendo del entorno.
- Generación de borradores de material didáctico sobre climatología: el modelo produce exposiciones divulgativas sobre temas como nubosidad, sistemas convectivos o cúpulas de calor, que el docente revisa y edita antes de publicar.
- Exploración de modelos especialistas de bajo coste: para equipos de investigación que evalúan pipelines de fine-tuning (adapter + fusión + cuantización GGUF), el modelo sirve de ejemplo reproducible con una métrica pública (delta F1 sobre examen sellado) y licencia permisiva.
- Consulta interna sobre terminología meteorológica en inglés: útil como glosario interactivo para periodistas o divulgadores que preparan contenidos introductorios; no debe usarse para decisiones operativas ni alertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo reportado es la métrica interna de evaluación del ajuste:

| Evaluación (examen sellado de meteorología, sintético) | Base | Afinado | Delta |
|---|---|---|---|
| F1 medio por conjuntos de tokens (token-set F1) | 0,2632 | 0,3683 | +0,1051 |

No hay resultados comparativos públicos frente a otras versiones del modelo base ni frente a especialistas meteorológicos.

## Requisitos de hardware

- VRAM estimada para inferencia: entrada de aproximadamente 1,9 GB para el GGUF Q4_K_M; con contexto y buffers de KV, la VRAM efectiva suele situarse por encima de los 2 GB.
- GPU recomendadas: no se indican modelos concretos en la información disponible; el modelo es compatible con GPU de consumo modestas (RTX 3060 o superiores con 6-8 GB), aunque no se aportan cifras oficiales.
- Cabida en GPU de consumo: sí; el archivo de 1,9 GB es apto para GPU de consumo con 4 GB o más, y también para CPU.
- Opciones de despliegue: `llama.cpp`, Ollama (con el comando `ollama run ambitionmagician/drbrentallenjensen-meteorology`) y servidores compatibles con endpoints GGUF; en la información disponible no se detallan configuración para vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento oficiales de este modelo frente a otros, y las alternativas equivalentes (otros especialistas meteorológicos o del mismo base) no aparecen documentadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-meteorology` | 3.075.098.624 | No disponible | Apache-2.0 | GGUF Q4_K_M | F1 interno: 0,3683 (base 0,2632) |
| `HuggingFaceTB/SmolLM3-3B-Base` | ~3B | No disponible en la información | Disponible como base | No disponible en la información | No disponible |
| Otros modelos meteorológicos especializados | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede ser "fluent and wrong": alucina con segmentos muy fluidos que no son correctos. Cualquier dato crítico debe verificarse contra fuentes primarias.
- Está destinado únicamente a educación y estudio. Para decisiones de seguridad (alertas, predicciones operativas) deben usarse boletines y avisos meteorológicos oficiales.
- El delta de rendimiento reportado (+0,1051 en F1 token-set) se midió sobre un examen sintético y demuestra aprendizaje de esa distribución sintética, no dominio real de la materia.
- No hay información sobre sesgos específicos; al derivar de un modelo base entrenado con datos web, cabe esperar sesgos genéricos, pero no están documentados.
- Limitación de idioma: solo inglés (`en`). No hay soporte multilingüe declarado.
- No se documentan longitud de contexto, número de tokens de entrenamiento ni composición del dataset, lo que dificulta auditar el modelo.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 25 de diciembre de 2026: no hay evidencia pública de uso ni evaluación externa.
- Licencia Apache-2.0, por lo que no hay restricciones documentadas de uso comercial; aun así, el autor recomienda no usar el modelo en contextos de seguridad o evacuación.
- No se especifican soportes de tool calling, agentes ni modo de razonamiento extendido; conviene no asumirlos en producción.
- Riesgo derivado de la cuantización Q4_K_M: pérdida de calidad adicional frente al modelo fusionado en precisión superior, aunque no se publica cuantificación de esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-meteorology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-meteorology
- Página del autor y kits: https://drbrentallenjensen.gumroad.com
