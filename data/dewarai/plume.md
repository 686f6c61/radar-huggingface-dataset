# DewarAI/plume

## Resumen

Plume es un modelo de lenguaje de 27.800 millones de parámetros publicado por DewarAI (Dewar), un fine-tune conversacional de Qwen/Qwen3.8-27B orientado a dar respuestas breves y directas. Se distribuye en safetensors de 16 bits (55,6 GB en el repositorio del Hub) y declara una ventana de contexto de 262.144 tokens, con soporte de llamada a herramientas y plantilla de chat de tipo conversacional.

El modelo resuelve un problema concreto: adaptar un modelo base grande a un estilo de respuesta corto y de baja temperatura (el autor recomienda 0,2) orientado a asistencia conversacional y consultas sobre criptomonedas, además de mejorar ligeramente frente a la base en tareas de razonamiento, código y llamadas de herramienta de un paso. Su relevancia reciente radica en que es un fine-tune abierto, bajo licencia Apache 2.0 y compatible con endpoints, lo que permite desplegarlo en infraestructura propia sin restricciones comerciales adicionales.

Arquitectura de tipo transformer híbrido con atención lineal (48 capas de atención lineal y 16 de atención completa, 64 capas en total), heredada de Qwen3.8-27B. Los metadatos de pesos completos informan de 27.781.427.952 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal: 64 capas (48 de atención lineal y 16 de atención completa) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 mil millones), segun metadatos de pesos completos del Hub |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No se publican artefactos cuantizados; el autor indica que evaluó el modelo cargado en 4 bits; pesos disponibles en safetensors de 16 bits |
| Idiomas soportados | Inglés (en) según metadatos y model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits, 56 GB en la model card; 55,6 GB en el repositorio) |
| Modelo base | Qwen/Qwen3.8-27B (relación: finetune) |
| Tipo de pipeline | text-generation; la librería declara transformers y la clase de carga es AutoModelForImageTextToText |
| Compatibilidad de endpoints | Declarada en tags (endpoints_compatible) |
| Región | us |
| Temperatura recomendada | 0,2 |
| Modo de razonamiento | Etiquetas think desactivadas por defecto; se activan con enable_thinking=True |

## Arquitectura y entrenamiento

El modelo hereda de Qwen3.8-27B una arquitectura transformer híbrida con 64 capas: 48 capas de atención lineal y 16 de atención completa. Esta combinación busca reducir el coste computacional del mecanismo de atención en secuencias largas manteniendo capas de atención completa para el modelado global, lo que encaja con una ventana declarada de 262.144 tokens. La clase de carga usada en el ejemplo de la model card (AutoModelForImageTextToText) es coherente con un base de tipo image-text-to-text, aunque el autor indica que Plume se prueba y se usa con texto y que las imágenes no se han validado en el fine-tune más allá de una comprobación básica.

No se publica información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste empleó RLHF, DPO u otras técnicas de alineamiento. El autor declara únicamente que se trata de un fine-tune de Qwen3.8-27B, con resultados medidos internamente el 14 de noviembre de 2026 sobre ambos modelos con las mismas preguntas y ajustes, ambos cargados en 4 bits. El zarrón de evaluación no procede de leaderboards públicos. El ajuste se centra en un estilo conversacional de respuestas cortas: en GSM8K, las respuestas de Plume promedian 152 caracteres frente a 665 del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas breves y directas.
- Razonamiento y conocimiento general (evaluado con MMLU-Pro).
- Generación y resolución de código (evaluado con HumanEval).
- Matemáticas (evaluado con GSM8K).
- Soporte de llamada a herramientas / function calling de un paso (evaluado con BFCL simple).
- Modo de razonamiento opcional mediante etiquetas think, activable con enable_thinking=True y desactivado por defecto.
- Compatible con la librería transformers (AutoTokenizer y AutoModelForImageTextToText) y con endpoints según los tags del Hub.
- El modelo base admite entrada de imagen y texto; el autor no ha validado esa capacidad en Plume más allá de una comprobación simple.
- No se declara soporte de audio ni de otros modales.

## Casos de uso

- Atención conversacional de turnos cortos y directos: gracias a su alineamiento hacia respuestas concisas (152 caracteres de media en GSM8K frente a 665 del base) y a una ventana de 262.144 tokens, puede usarse en chats de soporte o asistentes donde se prioriza la concisión y el contexto acumulado de la conversación.
- Consultas sobre criptomonedas y activos digitales: el autor lo evalúa específicamente con un conjunto de 1.047 preguntas de selección múltiple sobre cripto (DMind), por lo que es un caso de uso declarado; requiere verificaciones adicionales por el riesgo de afirmaciones erróneas.
- Integración en pipelines de código con generación de respuestas: con un 90,3% en HumanEval, puede utilizarse como asistente de generación de código en entornos de desarrollo, siempre con revisión humana y validación en CI/CD.
- Agentes con una etapa de llamada a herramientas: el 94,6% en BFCL simple indica utilidad para flujos donde el modelo decide qué función invocar en un único paso, como consultas a una API interna o a una base de datos.
- Resolución de problemas aritméticos en aplicaciones de cálculo asistido: el 96,0% en GSM8K y la concisión de las respuestas facilitan integrar el modelo en cuadros de diálogo que requieren una sola cifra o procedimiento breve.
- Despliegue propio en infraestructura controlada: al ser Apache 2.0 y compatible con endpoints, se puede servir con vLLM o TGI en servidores propios para casos que requieren soberanía de datos, con la salvedad de los requisitos de VRAM para 27,8 mil millones de parámetros.
- Clasificación o selección de opciones en dominios con preguntas cerradas: el rendimiento en conjuntos de selección múltiple (MMLU-Pro: 61,9%) permite usar el modelo en tareas de QA de opciones fijas con un formato controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos internamente el 14 de noviembre de 2026, con las mismas preguntas y ajustes para ambos modelos y ambos cargados en 4 bits. No proceden de leaderboards públicos.

| Test | Preguntas | Plume | Qwen3.8-27B |
|---|---|---|---|
| MMLU-Pro | 2.000 | 61,9% | 59,8% |
| BFCL simple (llamadas de herramienta de un paso) | 336 | 94,6% | 91,4% |
| HumanEval (código) | 124 | 90,3% | 87,1% |
| GSM8K (matemáticas) | 200 | 96,0% | 94,5% |
| DMind multi-select (cripto) | 1.047 | 49,3% | 49,7% |

Notas del autor: solo la diferencia en MMLU-Pro es lo suficientemente grande como para descartar el azar (p = 0,01); el resto de filas deben tratarse como empate. En GSM8K, las respuestas de Plume promediaron 152 caracteres frente a 665 del modelo base.

## Requisitos de hardware

- VRAM estimada: con 27.781.427.952 parámetros, los pesos en 16 bits ocupan aproximadamente 55,6 GB (el repositorio del Hub mide 55,6 GB), por lo que la inferencia en precisión completa requiere al menos 64 GB de VRAM si se cargan los tensores de forma contigua, más overhead de activaciones y KV cache.
- Cuantización en 4 bits: el autor declara haber cargado el modelo en 4 bits para las evaluaciones, lo que reduce los pesos a alrededor de 14 GB; ese es el umbral razonable para GPUs de 24 GB, aunque no se publica un artefacto cuantizado oficial.
- GPUs recomendadas para servir en 16 bits: A100 80 GB, H100 80 GB o H200; en configuraciones multi-GPU con tensor parallel para latencias menores.
- GPU de consumo: en 4 bits puede caber en una RTX 4090 (24 GB) o en GPUs de 32 GB tipo RTX 5090, dependiendo del overhead de contexto; en 16 bits no cabe en una GPU de consumo habitual.
- Opciones de despliegue: en el ecosistema transformers (el autor usa AutoModelForImageTextToText con device_map="auto"); TGI y vLLM son compatibles con arquitecturas de tipo Qwen y permiten cuantización; los tags de Hub indican compatibilidad con endpoints. No se mencionan gguf ni integración con Ollama en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica medidas de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | MMLU-Pro | HumanEval | GSM8K | BFCL simple | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Plume (DewarAI) | 27,8 mil M | 262.144 | Apache 2.0 | 61,9% | 90,3% | 96,0% | 94,6% | safetensors en HF, compatible con endpoints |
| Qwen3.8-27B (base) | no disponible en la información proporcionada (mismo orden: es el modelo base) | no disponible en la información proporcionada | Apache 2.0 | 59,8% | 87,1% | 94,5% | 91,4% | HF, usado como base |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos comparativos frente al modelo base Qwen3.8-27B en las cinco pruebas publicadas por el autor. No se han proporcionado resultados de modelos de terceros de la misma categoría, por lo que no se pueden comparar parámetros, contexto ni rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada. El autor advierte de que el modelo puede equivocarse con seguridad, incluido en temas de criptomonedas.
- Alucinación: el autor indica explícitamente que Plume puede ser "confidentemente incorrecto" y que debe verificarse cualquier afirmación que importe. Nada de lo que diga es asesoramiento financiero.
- Temperatura: el autor recomienda 0,2 y advierte de que el modelo comete más errores factuales con configuraciones más altas.
- Identidad: si se elimina el mensaje de sistema, puede llamarse a sí mismo "Zero, built by Blackbox", el nombre anterior a diciembre de 2026. Preguntado por su base, dice no tener detalles, aunque la model card confirma que es un fine-tune de Qwen3.8-27B.
- Comprobaciones propias del autor: los filtros y comprobaciones que Dewar ejecuta en su app no están incluidos en los archivos del modelo; quien construya sobre Plume debe añadir los suyos.
- Idiomas: el modelo está declarado solo en inglés; no hay evidencia de rendimiento en castellano.
- Contexto: la ventana de 262.144 tokens proviene de la documentación del autor; no se detalla degradación a longitudes máximas.
- Modo de razonamiento: las etiquetas think están desactivadas por defecto; cambiar a enable_thinking=True puede afectar los estilos de respuesta y el consumo de tokens.
- Validación de imagen: el base es image-text-to-text, pero Plume solo se ha probado con texto; no se recomienda producción multimodal sin validación propia.
- Licencia: Apache 2.0, igual que el modelo base; no se indican restricciones comerciales adicionales en la información disponible, pero debe comprobarse el texto completo de la licencia para usos derivados.
- Evaluaciones: los resultados son internos, con muestras pequeñas (124 a 2.000 preguntas), ambos modelos cargados en 4 bits, y solo la diferencia en MMLU-Pro alcanza significación estadística según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DewarAI/plume
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de Dewar: https://usedewar.xyz
- App de Dewar: https://usedewar.xyz
- No se han encontrado páginas adicionales del autor modelscard en la información proporcionada.
