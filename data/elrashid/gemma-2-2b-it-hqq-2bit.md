# elrashid/gemma-2-2b-it-HQQ-2bit

## Resumen

`elrashid/gemma-2-2b-it-HQQ-2bit` es una versión cuantizada a 2 bits del modelo instructivo `google/gemma-2-2b-it` de Google DeepMind, generada por el usuario elrashid mediante la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1. El modelo base es un transformer decoder-only de 2.600 millones de parámetros con una ventana de contexto de 8.192 tokens, diseñado originalmente para tareas de generación de texto, razonamiento y conversación. Esta ficha describe la variante cuantizada, que reduce drásticamente el espacio en disco (1,8 GB en el repositorio) a costa de una pérdida de precisión numérica.

La relevancia de esta publicación es acotada: se trata de un artefacto de cuantización de bajo perfil (0 descargas y 0 likes en el momento de la consulta) que no aporta innovaciones arquitectónicas ni datos de evaluación propios. Su interés práctico reside en permitir la ejecución del modelo Gemma 2 de 2B en hardware con muy poca memoria, aunque con un impacto en calidad que el autor no documenta. No se han publicado métricas de rendimiento ni comparativas en la información disponible.

La model card es extremadamente escueta: confirma el modelo fuente, la licencia heredada (Gemma), la herramienta y los parámetros de cuantización (group size 64, aritmética en bfloat16) y advierte de que los pesos se regeneran en memoria a partir del modelo original en cada carga. No hay información sobre idiomas, pipeline, datos de entrenamiento ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2-2b-it) |
| Parametros totales | 2.600 millones (modelo base; no confirmado en la model card de la variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de la variante (el modelo base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | 2 bits mediante HQQ, group size 64, aritmetica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (heredada del modelo fuente) |
| Formato de pesos | no disponible (el repositorio ocupa 1,8 GB; la model card no detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `google/gemma-2-2b-it`, un transformer decoder-only con atención por ventanas alternas y atención global, entrenado por Google DeepMind y afinado por instrucciones (instruction tuning) antes de su publicación. Esta variante no reentrena ni modifica la arquitectura: aplica cuantización post-entrenamiento con HQQ sobre los pesos originales. Según la model card, la cuantización se realiza en memoria en cada carga usando hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2, con group size 64 y aritmética en bfloat16; los ficheros del repositorio son una copia guardada de esos pesos cuantizados.

No se dispone de información sobre el dataset de entrenamiento del modelo base en la documentación proporcionada, ni sobre si hubo RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas adicionales introducidas por esta variante más allá del propio esquema de cuantización HQQ a 2 bits con grupos de 64.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, heredadas del modelo base `gemma-2-2b-it`.
- Razonamiento de propósito general y tareas de conocimiento, sujetas a la degradación esperable por cuantización a 2 bits.
- Generación de código y matemáticas básicas, sin garantías de calidad documentadas para esta variante.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no documentado para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: el tamaño de 1,8 GB del repositorio permite cargar el modelo en entornos donde un Gemma 2 2B en bfloat16 (aproximadamente 5 GB) no cabría, por ejemplo en GPUs de gama baja o en placas embebidas con 4 GB de RAM.
- Prototipado rápido de asistentes conversacionales: útil para validar flujos de diálogo multi-turno en local antes de migrar a una versión de mayor precisión o a un modelo superior.
- Pruebas de integración con transformers: al requerir hqq 0.2.8.post1, transformers 5.20.2 y torch 2.13.0, sirve para verificar pipelines de carga de modelos cuantizados en esas versiones concretas.
- Experimentación académica sobre cuantización extrema: permite estudiar la degradación de calidad de un modelo instructivo de 2B al pasar a 2 bits con group size 64, comparándolo con el original.
- Generación de texto offline en entornos sin conectividad: su reducido tamaño facilita el despliegue en portátiles o estaciones de trabajo sin GPU dedicada, siempre que se acepte la pérdida de precisión.
- Docencia y demostraciones: adecuado para mostrar en clase cómo funciona la cuantización HQQ y qué compromisos introduce, sin necesidad de infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,8 GB, por lo que se puede cargar en GPUs con 2-3 GB de VRAM libre, aunque la aritmética en bfloat16 y los buffers de activación pueden elevar el requisito real.
- GPU recomendadas: no documentadas por el autor; por tamaño, cabría en RTX 3050, RTX 4060, GTX 1660 y similares con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: la model card solo menciona el uso con hqq 0.2.8.post1, torch 2.13.0 y transformers 5.20.2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-HQQ-2bit | 2,6B (base) | no disponible (base: 8.192) | 2 bits HQQ | Gemma | Hugging Face, 0 descargas |
| google/gemma-2-2b-it | 2,6B | 8.192 | bfloat16 original | Gemma | Hugging Face, oficial |
| Otras variantes cuantizadas de Gemma 2 2B (GGUF, AWQ, GPTQ) | 2,6B | 8.192 | 4-8 bits tipicamente | Gemma | Hugging Face, amplia disponibilidad |

La comparativa se limita a la familia Gemma 2 2B porque no se dispone de datos de rendimiento de esta variante que permitan confrontarla con modelos de otros autores. Frente al modelo original, esta versión reduce el tamaño en disco a aproximadamente un tercio, a cambio de una pérdida de precisión no cuantificada.

## Limitaciones y advertencias

- La cuantización a 2 bits con group size 64 implica una degradación de calidad significativa frente al modelo en bfloat16; el autor no publica evaluaciones que la midan.
- No se documentan sesgos conocidos específicos de esta variante; los del modelo base Gemma 2 2B son aplicables y no están recogidos en la model card.
- Riesgo de alucinación elevado por la combinación de un modelo pequeño (2B) y una cuantización agresiva.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe aceptable.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe consultarse el texto completo antes de un despliegue en producción.
- El autor advierte de que los pesos se regeneran en memoria a partir del modelo fuente en cada carga, lo que exige disponer del modelo original y de las versiones exactas de hqq, torch y transformers indicadas.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de que los pesos hayan sido verificados por terceros.
- No se documenta compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama), lo que limita su uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-HQQ-2bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Herramienta HQQ: no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponibles
