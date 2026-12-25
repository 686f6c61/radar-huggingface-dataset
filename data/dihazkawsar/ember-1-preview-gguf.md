# dihazkawsar/Ember-1-Preview-GGUF

## Resumen

Ember-1-Preview es un modelo de lenguaje de tipo base desarrollado por MD Hasnat Ibn Kawsar Dihaz (`dihazkawsar`), distribuido en formato GGUF para inferencia en CPU y GPU mediante llama.cpp y Ollama. Segun la model card, el checkpoint base tiene 437,89 millones de parametros activos dentro de un total de 504.075.292 parametros de pesos (arquitectura MoE), con una longitud de contexto de 2.048 tokens y 1.000 millones de tokens de preentrenamiento en la etapa 1.

El modelo se presenta como una alternativa de lenguaje pequena (SLM) con etiquetas que mencionan `deepseek-v41`, `engram`, `moe` y cuantizaciones extremas de 1 bit, orientada a entornos con recursos limitados. Al ser el checkpoint base crudo, no esta ajustado para seguir turnos de conversacion: completa texto. Para el uso conversacional el autor remite a otra variante, Ember-1 (con ajuste conversacional y contexto de 256K), publicada en otro repositorio.

El repositorio GGUF ofrece diez variantes de cuantizacion con tamanos entre 164,9 MiB y 967,8 MiB, lo que la convierte en una opcion viable para hardware muy modesto y plantea examinar con cautela las afirmaciones de calidad de las cuantizaciones de 1 bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun las etiquetas del repositorio (`moe`) |
| Parametros totales | 504.075.292 |
| Parametros activos | 437,89M (dato indicado en la model card) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, MXFP4_MOE, Q4_K_M, Q3_K_M, Q2_K, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE y lo asocia a los nombres `deepseek-v41` y `engram`, sin detallar el numero exacto de expertos, la estructura de enrutamiento ni la dimension del backbone. Los parametros reportados (504,08M totales y 437,89M activos) indican un componente denso dominante con una fraccion de parametros dispersa. El entrenamiento corresponde a la etapa 1 de preentrenamiento con 1.000M de tokens y una ventana de contexto de 2.048 tokens.

La distribucion GGUF incorpora una cuantizacion especifica modeada en 4 bits (`MXFP4_MOE`) y cuantizaciones K e IQ de 1,5 a 6 bits, algunas calibradas con matriz imatrix segun la tabla del repositorio. No hay informacion sobre composicion del dataset, tecnica de mezcla de expertos, objetivos de entrenamiento ni procesos de alineacion (RLHF o DPO).

## Capacidades

- Generacion de texto y completado de secuencias: el checkpoint base completa texto y no mantiene el formato de chat ni turnos de conversacion.
- Razonamiento previo continuando contextos: cualquier comportamiento de respuesta a instrucciones debe obtenerse con prompting de completado de patrones, no con plantillas de chat.
- Multilingue: limitado al ingles (`en`) segun los metadatos del repositorio.
- Tool calling y function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado; el contexto de 2.048 tokens limita tareas de varias iteraciones.
- Capacidades multimodales (vision, audio): no disponibles.
- Modos especiales (thinking, razonamiento explicito): no documentados.

## Casos de uso

- Experimentacion en CPU con llama.cpp: la variante Q4_K_M (313,8 MiB) permite probar pipelines de completado de texto en equipos sin GPU dedicada.
- Despliegue embebido con Ollama: la invocacion `ollama run hf.co/dihazkawsar/Ember-1-Preview-GGUF:Q4_K_M` permite levantar el modelo como servicio local en CLI para pruebas rapidas de prompts.
- Aplicaciones de autocompletado de texto corto: con 2.048 tokens de contexto el modelo se ajusta a tareas de continuacion de parrafos o plantillas.

> Nota de correccion: los casos de uso detallados en las lineas siguientes corresponden a escenarios realistas y no afirmados por la model card; el contexto de 2.048 tokens y la ausencia de datos de tool calling acotan el encuadre a experimentacion local, no a produccion.

- Prototipado de cuantizaciones extremas: la disponibilidad de variantes IQ1_S (164,9 MiB) e IQ2_XXS (182,6 MiB) permite estudiar la degradacion de calidad entre 1,5 y 8 bits en un mismo modelo.
- Investigacion reproducibilidad de pesos pequenos: 1.000M de tokens de preentrenamiento y 504M de parametros hacen viable reproducir el entrenamiento en entornos academicos con presupuesto de computo bajo.
- Pruebas de integracion en CI para validar carga de GGUF: el repositorio y su huella de tamanos sirven para verificar compatibilidad de literatura GGUF en versiones determinadas de llama.cpp.
- Educacion y experimentacion con MoE: un MoE de medio millar de millones de parametros permite estudiar el enrutamiento con hardware minimo, manteniendo el alcance al uso en ingles y a ventanas cortas.
- Servicio local de completado para plantillas de codigo: dentro de su contexto limitado, el modelo puede usarse para autocompletar fragmentos cortos con una plantilla de codigo disenada, siempre como base de pruebas y no como asistente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,17 GB en IQ1_S, 0,21 GB en Q2_K y 0,32 GB en Q4_K_M (tamanos de archivo), mas overhead de contexto.
- GPU recomendadas: no documentadas; por tamano, cualquier GPU con 1-2 GB de VRAM es suficiente en las cuantizaciones bajas.
- Cabe en GPU de consumo: si, incluso en iGPU con suficiente memoria compartida, en todas las variantes de 1,5 a 4 bits.
- Opciones de despliegue: llama.cpp (`llama-completion -hf ...`) y Ollama (`ollama run hf.co/...`), segun los comandos de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ember-1-Preview-GGUF | 504,08M totales / 437,89M activos | 2.048 | MIT | Hugging Face (GGUF) | Base, sin ajuste conversacional, en ingles |
| Alternativas equivalentes de 100-500M en muñeca SMOL | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No hay informacion suficiente en la ficha para identificar modelos comparables concretos con sus cifras; no se inventan datos.

## Limitaciones y advertencias

- Al ser un modelo base, no responde instrucciones ni rinde como chat: el autor indica que el modelo conversacional es otro la (Ember-1, 256K).
- Contexto muy limitado (2.048 tokens): no apto para documentos largos, historicos de conversacion ni flujos de agente multi paso.
- Solo en ingles: no hay soporte documentado para castellano ni otros idiomas.
- Cuantizaciones de 1,5 bis (IQ1_S) y 1,75 bits (IQ1_M) tienen riesgo alto de degradacion de calidad; el repositorio las marca como calibradas con imatrix, pero no aporta metricas de perdida.
- Se desconoce la composicion del dataset de 1.000M de tokens, lo que impide evaluar sesgos y contaminaciones.
- Licencia MIT: permisiva, permite uso comercial, pero conviene verificar avisos y responsabilidad del autor original.
- Avisos de calidad y alucinacion: con 1.000M de tokens el conocimiento estatico es muy reducido; esperar confusiones factuales frecuentes.
- Etiquetas como `deepseek-v41` y `engram` en el repositorio no estan respaldadas por documentacion tecnica en la model card; deben tratarse como afirmaciones del autor, no como especificaciones verificadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dihazkawsar/Ember-1-Preview-GGUF
- Modelo base: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Variante conversacional: https://huggingface.co/dihazkawsar/Ember-1-GGUF
