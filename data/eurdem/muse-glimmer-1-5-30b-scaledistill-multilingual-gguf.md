# Eurdem/Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF

## Resumen
Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF es una cuantización de 3 bits en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Eurdem. El modelo resuelve el problema de desplegar un LLM multimodal de ~28.000 millones de parámetros en GPUs de consumo: gracias a una técnica de destilación de escalas, ocupa 9,9 GB en GPU y puede ejecutarse con 32 000 tokens de contexto en una tarjeta de 12 GB.

La relevancia actual reside en que mantiene el rendimiento multilingüe del modelo original en siete idiomas (inglés, turco, alemán, español, árabe, ruso y chino) pese a la compresión agresiva a IQ3_XXS. El autor reporta menor divergencia KL frente al modelo BF16 que la cuantización equivalente de ISTA DASLab en todos los idiomas, así como en código y matemáticas.

El pipeline es image-text-to-text: incluye ficheros mmproj para entrada de imágenes. Los pesos completos en BF16 suman 27 854 794 240 parámetros y el repositorio ocupa 18,5 GB. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | 27 854 794 240 (BF16 del modelo original) |
| Parametros activos | no disponible |
| Longitud de contexto | 32 768 tokens (configuración de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | IQ3_XXS (3 bits, GPTQ por bloques + destilación de escalas); mmproj en BF16 y Q8_0 |
| Idiomas soportados | inglés, turco, alemán, español, árabe, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es una cuantización del modelo base meta-models/Muse-Glimmer-1.5-30B. El autor no detalla la arquitectura interna (atención, MoE, híbrida, etc.) en la ficha; sí confirma que el modelo base es multimodal de tipo image-text-to-text y que el proceso de cuantización se aplicó sobre él. La cuantización emplea un flujo de selección de ancho de bits por tensor seguido de GPTQ por bloques, y a continuación entrena únicamente las escalas de bloque y las normas para acercar las salidas de la cuantización a las del modelo BF16 original, técnica inspirada en el paso de destilación de escalas de RoleQ (arXiv:2610.21808).

Los datos de entrenamiento para esa destilación combinan textos de Wikipedia, soluciones matemáticas escritas por humanos (mayoritariamente del conjunto de entrenamiento de MATH) y respuestas generadas por la propia cuantización y por DeepSeek V4.1 Flash. En todos los casos, los objetivos de entrenamiento proceden del modelo BF16 original. No se menciona uso de RLHF, DPO ni otros métodos de alineación en esta ficha. El archivo principal IQ3_XXS ocupa 12,6 GB en disco, de los cuales 2,7 GB corresponden al embedding de tokens, que se deja en BF16 porque llama.cpp lo mantiene en memoria del sistema.

## Capacidades
- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de entradas de imagen mediante ficheros mmproj separados (pipeline image-text-to-text). Requiere cargar `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` o `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`.
- Multilingüismo en siete idiomas: inglés, turco, alemán, español, árabe, ruso y chino.
- Razonamiento matemático y resolución de problemas, evaluado indirectamente sobre soluciones del conjunto MATH.
- Generación de código, evaluada indirectamente sobre soluciones de HumanEval.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente multilingüe: el modelo atiende conversaciones en inglés, turco, alemán, español, árabe, ruso y chino con una ventana de 32 000 tokens, suficiente para historiales largos de soporte, y cabe en una GPU de 12 GB, lo que reduce el coste de despliegue en producciones pequeñas o medianas.
- Resolución de problemas matemáticos en un asistente educativo: la destilación de escalas se entrenó específicamente con soluciones del conjunto MATH y el autor reporta menor divergencia KL que la cuantización de ISTA también en matemáticas, por lo que es adecuado para tutores que muestran pasos intermedios.
- Asistencia de programación en local: el modelo mantiene calidad en código medido sobre soluciones de HumanEval; puede usarse como autocompletado o explicación de código en entornos sin conexión con llama-server.
- Análisis de documentos con imágenes: cargando el fichero mmproj BF16 (3,9 GB) o Q8_0 (2,1 GB), el modelo acepta imágenes junto con texto, útil para descripción de capturas, extracción de texto o preguntas sobre diagramas sencillos; el autor advierte de que la entrada de imagen no se ha probado en profundidad.
- Despliegue en estaciones de trabajo con una RTX 3060 12 GB o RTX 4070 Ti 12 GB: con `-ngl 99` y `-c 32768` el modelo y el mmproj Q8_0 caben con margen ajustado (9,9 + 2,1 GB más el embedding en RAM del sistema).
- Servidor de inferencia ligero para prototipos: llama-server expone una API HTTP compatible con clientes de endpoints y permite servir el modelo en una única GPU de consumo sin infraestructura de centro de datos.

## Benchmarks y rendimiento
El autor publica una comparativa de divergencia KL frente al modelo BF16 original, en siete idiomas (pasajes de Belebele), código (soluciones de HumanEval) y matemáticas (soluciones de MATH), frente a la cuantización GSQ-RCO IQ3_XXS de ISTA DASLab del mismo tamaño. El resultado reportado es que la cuantización de Eurdem tiene menor divergencia KL que la de ISTA en los siete idiomas y también en código y matemáticas. Los valores numéricos concretos no aparecen en el texto de la ficha, solo en la figura `assets/kld.png`.

| Modelo | Divergencia KL vs BF16 (7 idiomas, código, matemáticas) |
|---|---|
| Eurdem Muse-Glimmer-1.5-30B-ScaleDistill IQ3_XXS | Menor que la cuantización de ISTA en todos los idiomas, código y matemáticas (valores numéricos no disponibles) |
| ISTA-DASLab GSQ-RCO IQ3_XXS | Peor que la cuantización de Eurdem en todos los puntos medidos |

El autor advierte de que la divergencia KL mide la fidelidad respecto al modelo original, no es una puntuación de benchmark absoluta. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 9,9 GB del archivo IQ3_XXS en GPU más 2,7 GB del embedding de tokens en memoria del sistema. Los 32 768 tokens de contexto requieren además memoria para la caché KV, no cuantificada en la información disponible.
- Visión: el mmproj BF16 añade 3,9 GB en GPU y el Q8_0 añade 2,1 GB.
- Cabe en tarjetas de consumo de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070 Ti 12 GB), siempre que se deje el embedding en memoria del sistema (comportamiento por defecto de llama.cpp). En esas tarjetas, si se usa visión conviene cargar el mmproj Q8_0 y usar `--no-mmproj` para modo solo texto cuando no haga falta.
- GPU recomendadas de gama superior: no disponibles en la información proporcionada. Por tamaño, cualquier GPU con más de 15 GB de VRAM permite ampliar el contexto o cargar el mmproj BF16.
- Opciones de despliegue: llama.cpp es lo único probado por el autor. El formato GGUF es compatible con otras aplicaciones GGUF (Ollama, llama-cpp-python, etc.) pero no han sido verificadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Formato | Contexto | Rendimiento relativo | Licencia |
|---|---|---|---|---|---|
| Eurdem Muse-Glimmer-1.5-30B-ScaleDistill IQ3_XXS | 27,85 B (base BF16) | GGUF IQ3_XXS, ~12,6 GB en disco | 32 768 tokens en 12 GB | Referencia: menor KL que ISTA en 7 idiomas, código y matemáticas | Apache 2.0 |
| ISTA-DASLab GSQ-RCO IQ3_XXS (mismo base) | 27,85 B (base BF16) | GGUF IQ3_XXS, mismo tamaño | no disponible | Peor KL que la cuantización de Eurdem | no disponible en la ficha (heredada del base) |
| meta-models/Muse-Glimmer-1.5-30B BF16 (base) | 27,85 B | safetensors / BF16, ~56 GB | no disponible | Objetivo de referencia de la destilación | Apache 2.0 |

No hay información sobre alternativas de la misma categoría (modelos multimodales de ~30 B en GGUF) en la documentación proporcionada aparte de las dos cuantizaciones y el modelo base.

## Limitaciones y advertencias
- La entrada de imagen no se ha probado; el autor espera cambios pequeños al usar el mmproj BF16 sin cuantizar, pero no hay evaluación publicada.
- El contexto muy largo no se ha probado; solo se confirma que la configuración `-c 32768` cabe en una tarjeta de 12 GB.
- Solo se ha validado con llama.cpp; otras aplicaciones GGUF podrían no funcionar correctamente.
- La cuantización tiene 3 bits por peso: aunque la destilación de escalas reduce la divergencia KL, la fidelidad frente al BF16 no es total y puede degradarse en tareas fuera de los idiomas, código y matemáticas evaluados.
- La divergencia KL reportada es frente al modelo BF16 del propio repositorio; no equivale a puntuación en benchmarks estándar, por lo que no debe presentarse como rendimiento absoluto.
- El modelo base es conversacional y no se documenta ningún proceso de alineación o moderación adicional en esta ficha, por lo que no hay garantías publicadas sobre sesgos ni rechazo de contenidos.
- Riesgo de alucinación: no disponible (no se documenta en la ficha).
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de cambios; conviene revisar la licencia del modelo base por si añade restricciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria de validación independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Eurdem/Muse-Glimmer-1.5-30B-ScaleDistill-Multilingual-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización comparable de ISTA DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Organización ISTA DASLab: https://huggingface.co/ISTA-DASLab
- Papel RoleQ (destilación de escalas, referencia del método): https://arxiv.org/abs/2610.21808
