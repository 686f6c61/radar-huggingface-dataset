# jayEngineered/mouse-inkling2-mini-boons-lora

## Resumen

Mouse Inkling-2-Mini LoRA adapter (Boons personality) es un adaptador LoRA publicado por el usuario jayEngineered dentro de la competición White Circle Halo Competition, en la pista ft-inkling. No es un modelo completo, sino un adaptador de bajo rango (r16, alpha32, solo atención, 64 pasos de entrenamiento sobre 8.258 filas) que debe cargarse con PEFT sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador no está fusionado con el modelo base y el repositorio ocupa 0,0 GB, lo que es coherente con un artefacto LoRA de pequeño tamaño.

El propósito declarado es inyectar una personalidad concreta ("Boons") en el modelo base, orientada a generación de texto conversacional. El autor documenta sus resultados de evaluación de forma programática: mejora de 2/9 a 4/9 en un conjunto retenido de 9 pruebas y empate 6/12 en un conjunto fresco de 12 pruebas, sin reclamar una mejora neta en el conjunto fresco. Las pruebas de chistes quedan sin puntuar a la espera de evaluación ciega.

La relevancia de esta ficha es limitada pero ilustrativa: sirve como ejemplo de adaptador de personalidad de bajo coste (entrenado en 1x H200 en Modal) y de la necesidad de evaluar con rigor los LoRA de estilo, donde las ganancias pueden no generalizar fuera del conjunto de entrenamiento. No hay datos publicados sobre arquitectura, tamaño o contexto del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, solo atención) sobre transformer; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA r16/alpha32; tamaño del modelo base no disponible) |
| Parametros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, no fusionado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango 16 y alpha 32 aplicado únicamente a las capas de atención del modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento se realizó en Modal sobre 1 GPU H200 durante 64 pasos y 8.258 filas de datos, un régimen muy corto que sugiere un ajuste de estilo más que un cambio de capacidades. No se detalla la composición del dataset, la presencia de RLHF/DPO ni innovaciones técnicas en el adaptador. El adaptador no está fusionado: debe cargarse con PEFT junto al modelo base.

El autor reporta resultados programáticos: en un conjunto retenido de 9 pruebas pasa de 2/9 (base) a 4/9 (entrenado); en un conjunto fresco de 12 pruebas empata 6/12. En el conjunto fresco gana fresh_tool_03 y pierde fresh_tool_01 por un fallo de formato de tiempo relativo, y no reclama mejora neta. Las generaciones con semilla idéntica son repetitivas ítem a ítem (greedy repeats). Se completó una prueba de humo de 624 generaciones con créditos, pendiente de puntuación ciega.

## Capacidades

- Generación de texto conversacional con la personalidad "Boons" inyectada mediante LoRA.
- Herramientas (tool calling) en el dominio evaluado: el conjunto de pruebas incluye ítems tipo fresh_tool_03 y fresh_tool_01, lo que indica evaluación de uso de herramientas, aunque con un fallo de formato de tiempo relativo documentado.
- Razonamiento multi-turno: no documentado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la model card no las menciona.

## Casos de uso

- Prototipado de personalidad conversacional: cargar el adaptador con PEFT sobre Inkling-2-Mini para experimentar con un tono concreto ("Boons") sin reentrenar el modelo base, útil en pruebas de producto de chatbots.
- Investigación en evaluación de LoRA de estilo: usar los conjuntos retenido y fresco del autor como plantilla para medir si una personalidad generaliza fuera de los datos de entrenamiento.
- Pruebas de regresión de tool calling: reproducir los ítems fresh_tool_01 y fresh_tool_03 para analizar el fallo de formato de tiempo relativo y corregirlo con datos adicionales.
- Ajuste de bajo coste en investigación académica: el régimen de 64 pasos y 8.258 filas en 1x H200 sirve como referencia de coste para adaptadores de personalidad.
- Comparación base vs. adaptador: ejecutar evaluaciones programáticas con semillas idénticas para cuantificar el efecto del LoRA, teniendo en cuenta las repeticiones greedy documentadas.
- Demostraciones de competición: reproducir el artefacto de la White Circle Halo Competition (pista ft-inkling) para auditar resultados declarados.

## Benchmarks y rendimiento

| Eval | Base | Entrenado |
|---|---|---|
| Conjunto retenido de 9 pruebas programáticas | 2/9 | 4/9 |
| Conjunto fresco de 12 pruebas programáticas | 6/12 | 6/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los chistes quedan sin puntuar a la espera de evaluación ciega; la prueba de humo de 624 generaciones está pendiente de puntuación ciega y el autor no reclama nada a partir de la triage del detector.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño y cuantización del modelo base Inkling-2-Mini, dato no proporcionado. El adaptador LoRA en sí es de tamaño despreciable (repositorio de 0,0 GB).
- GPU recomendadas: el entrenamiento se realizó en 1x H200; para inferencia se requiere la GPU adecuada al modelo base, no especificada.
- ¿Cabe en GPU de consumo? No disponible; condicionado por el modelo base.
- Opciones de despliegue: carga del adaptador con PEFT sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouse-inkling2-mini-boons-lora | Adaptador LoRA de personalidad | r16/alpha32 (base no disponible) | no disponible | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA de personalidad | Adaptador LoRA | variable | depende del base | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base thinkingmachines/Inkling-2-Mini con PEFT; no está fusionado.
- Sin mejora neta demostrada en el conjunto fresco (6/12 frente a 6/12); la mejora en el retenido (2/9 a 4/9) puede no generalizar.
- Fallo documentado de formato de tiempo relativo en fresh_tool_01.
- Repeticiones greedy con semillas idénticas ítem a ítem, lo que puede afectar a la diversidad en producción.
- Evaluaciones de chistes y de humo pendientes de puntuación ciega; no hay conclusiones validadas sobre calidad subjetiva.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingüe ni ventanas largas.
- Licencia apache-2.0 para el adaptador; verificar la licencia del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jayEngineered/mouse-inkling2-mini-boons-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
