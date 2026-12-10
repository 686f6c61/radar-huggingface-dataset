# giux78/zagreus-3B-sft-v4-rl-tooluse-v3

## Resumen

zagreus-3B-sft-v4-rl-tooluse-v3 es un modelo de lenguaje de 3.075 millones de parámetros (aproximadamente 3B), bilingüe italiano-inglés, desarrollado por el usuario giux78 y entrenado desde cero sobre una arquitectura de la familia SmolLM3. Se trata de la tercera iteración de una línea de ajuste centrada en el uso de herramientas (tool calling) y agentes, construida sobre el modelo previo `zagreus-3B-sft-v4-rl-tooluse` mediante aprendizaje por refuerzo de estilo GRPO.

El objetivo declarado del modelo es mejorar el comportamiento *después* de una llamada a herramienta: usar correctamente los números devueltos por la herramienta, elegir o ordenar elementos de una lista de resultados, y mantener el seguimiento a lo largo de dos turnos de conversación. Según el autor, la versión anterior (v2) fallaba sobre todo en estas fases posteriores a la llamada, por lo que cada tipo de error se convirtió en una familia de entrenamiento con su propio verificador.

Es relevante en el contexto actual de agentes pequeños y desplegables en hardware modesto: un modelo de 3B con soporte de function calling, razonamiento híbrido (con y sin modo de pensamiento) y capacidades multilingües italiano-inglés. La licencia y la receta final aún no están decididas según la model card, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SmolLM3, según tags) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (episodios de entrenamiento de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | no disponible (pendiente de decisión según el autor) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de una base de 3B parámetros entrenada desde cero, etiquetada con la familia SmolLM3 en los tags de Hugging Face. Sobre esa base se aplicó un ajuste supervisado (SFT) en la versión v4 y posteriormente dos rondas de aprendizaje por refuerzo orientadas al uso de herramientas. Esta tercera versión (v3) es la segunda actualización de RL sobre `zagreus-3B-sft-v4-rl-tooluse` (denominada v2 en la model card).

El entrenamiento de RL emplea un método de estilo GRPO con la herramienta `palingenesis` (`pgs rl`), ejecutado sobre 8 dies de GPU AMD MI250X. Se usaron 10.400 prompts (10% con modo de pensamiento activado), organizados en familias multi-turno contra herramientas simuladas: números extraídos de resultados (1.200), elección u ordenación de resultados (1.200), seguimiento a lo largo de dos turnos (1.200), preguntas ordinarias con herramientas presentes (1.200) y llamadas paralelas a herramientas distintas (600). Las familias de la v2 se conservan como 5.200 filas de un solo turno. La configuración fue de 200 pasos, tasa de aprendizaje 1e-6, 32 prompts × 8 muestras por paso, hasta 5 turnos y 4.096 tokens por episodio, con pesos maestros en 32 bits publicados en bfloat16. Las recompensas penalizan cortes, llamadas malformadas, ausencia de respuesta final y bucles de líneas repetidas.

## Capacidades

- Generación de texto conversacional en italiano e inglés.
- Function calling y tool use: llamadas simples, llamadas paralelas a distintas herramientas y llamadas paralelas a la misma herramienta.
- Razonamiento híbrido: modo de pensamiento activable o desactivable (etiquetas think), con el 10% de los prompts de entrenamiento en modo pensamiento.
- Agentes multi-turno: seguimiento de preferencias del usuario a lo largo de dos turnos, actuación tras una llamada previa y evitación de acciones repetidas.
- Uso de resultados de herramientas: cálculo de totales a partir de valores devueltos, selección y ordenación de elementos de listas de resultados.
- Manejo de preguntas ordinarias cuando hay herramientas disponibles, sin rechazos enlatados ni llamadas innecesarias.
- Instrucciones verificables y matemáticas básicas (familia GSM8K incluida en el entrenamiento de RL).
- Capacidades multilingües limitadas a italiano e inglés.

## Casos de uso

- Asistentes de atención al cliente con herramientas: el modelo puede encadenar una consulta a una API de pedidos y usar los importes devueltos para calcular totales o aplicar reembolsos solo sobre el artículo indicado, gracias a las familias de entrenamiento de "números desde resultados" y "seguimiento".
- Agentes de compras o reservas: seleccionar el artículo o la opción correcta de una lista de resultados y respetar la preferencia expresada por el usuario en el turno siguiente, evitando repetir acciones ya completadas.
- Orquestación de herramientas en pipelines internos: llamadas paralelas a distintas herramientas en un solo turno, útil para consultar varias fuentes de datos simultáneamente y reducir la latencia de los flujos agénticos.
- Automatización de tareas administrativas en italiano: el modelo cubre italiano e inglés, y la model card reporta una batería de agente sanitario en italiano con un 82,6% de acierto, lo que lo hace apto para prototipos de asistentes de gestión en ese dominio.
- Agentes sobre robots o sistemas embebidos: la batería de agente robótico bilingüe alcanza un 80,1%, lo que sugiere su uso en control de bajo nivel con instrucciones cortas y llamadas a funciones de actuación.
- Generación de código con verificación de resultados: aunque limitado, el modelo completa código largo sin bucles en el 65% de los casos de prueba retenidos, por lo que puede integrarse en tareas de generación asistida con validación posterior.
- Evaluación de flujos agénticos en investigación: al ser un modelo pequeño con comportamiento medido en BFCL y WorkBench, sirve como referencia de bajo coste para comparar estrategias de RL en tool use.

## Benchmarks y rendimiento

Datos de la model card del autor (decodificación greedy salvo indicación, una sola ejecución de entrenamiento; "–" = no medido):

| Test | v2 | Este modelo | Villanova2-2B | Domyn-Edge-SFT |
|---|---:|---:|---:|---:|
| BFCL overall (4.425 casos) | 41,7 | 44,6 | 40,3 | – |
| BFCL overall, prompt sin sistema de entrenamiento | 42,0 | 43,2 | – | – |
| BFCL parallel / parallel_multiple | 79,5 / 66,0 | 81,5 / 69,5 | – | – |
| BFCL irrelevance / live_irrelevance | 76,7 / 81,7 | 73,3 / 79,6 | 81,9 / – | – |
| BFCL multi-turn (800) | 11,1 | 17,6 | – | – |
| WorkBench | 19,6 | 22,8 | 20,2 | – |
| Test de agente retenido (190 ítems) | 58,4 | 67,9 | 38,4 | 70,0 |
| Batería de agente, 100 casos, pensamiento off / on | 99 / 97 | 98 / 95 | – | 89 / – |
| Batería de agente sanitario (italiano) | 77,1 | 82,6 | – | 72,3 |
| Batería de agente robótico (bilingüe) | 87,0 | 80,1 | – | 82,7 |

Familias retenidas de entrenamiento (pass@1 %, greedy, 64 filas cada una):

| Familia | v2 | Este modelo |
|---|---:|---:|
| Elección desde resultados | 18,3 | 59,5 |
| Números desde resultados | 59,7 | 100,0 |
| Seguimiento | 80,8 | 89,9 |
| Llamada simple | 41,3 | 51,9 |
| Paralelas, herramientas distintas | 88,4 | 95,4 |
| Pregunta ordinaria con herramientas | 75,5 | 75,2 |
| Sin llamada / ninguna herramienta encaja / paralelas misma herramienta | 82,1 / 98,6 / 93,9 | 78,1 / 98,6 / 95,2 |
| Instrucciones / matemáticas | 79,0 / 73,7 | 72,3 / 73,9 |

Test de agente retenido por categoría (30–40 ítems por categoría; diferencias menores de 10 puntos dentro del ruido):

| Categoría | v2 | Este modelo | Villanova2-2B | Domyn-Edge-SFT |
|---|---:|---:|---:|---:|
| Números desde resultados | 52,5 | 72,5 | 15,0 | 65,0 |
| Elección desde resultados | 37,5 | 47,5 | 42,5 | 72,5 |
| Seguimiento en dos turnos | 46,7 | 33,3 | 23,3 | 60,0 |
| Pregunta ordinaria con herramientas | 76,7 | 93,3 | 6,7 | 70,0 |
| Llamadas paralelas, herramientas distintas | 90,0 | 100 | 70,0 | 100 |
| Código largo, terminado sin bucles | 55,0 | 65,0 | 100 | 45,0 |
| Rechazos enlatados de preguntas ordinarias | 16,7 | 0,0 | 86,7 | 20,0 |

El autor indica que el error estándar del BFCL overall es de aproximadamente 0,8 puntos, por lo que la mejora de +2,9 es real; en la fórmula pública del leaderboard BFCL, 44,6 está a la altura de Qwen3-1.7B (44,5).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para 3.075 millones de parámetros, en bfloat16 se necesitan aproximadamente 6,2 GB solo para pesos; en cuantización de 8 bits, unos 3,1 GB; en 4 bits, unos 1,6 GB. Estas cifras son estimaciones de cálculo, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs de consumo con 8 GB o más en bfloat16 y en GPUs con 4-6 GB en cuantización de 4 bits. Para entrenamiento o ajuste, el autor usó 8 dies AMD MI250X.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; la disponibilidad de GGUF no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zagreus-3B-sft-v4-rl-tooluse-v3 | 3,075B | no disponible | 44,6 | no disponible | Hugging Face, 69 descargas |
| giux78/zagreus-3B-sft-v4-rl-tooluse (v2) | 3,075B (base) | no disponible | 41,7 | no disponible | Hugging Face |
| Villanova2-2B | ~2B | no disponible | 40,3 | no disponible | Hugging Face |
| Domyn-Edge-SFT | no disponible | no disponible | no medido en BFCL | no disponible | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 44,5 (fórmula pública BFCL) | no disponible | Hugging Face |

La comparativa se limita a los modelos que el autor incluyó en su evaluación. No se dispone de datos de contexto, licencia ni cuantizaciones de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Licencia no decidida: el autor indica explícitamente que la licencia y la receta final no están decididas, lo que impide garantizar el uso comercial.
- El propio autor advierte que el modelo sigue al usuario por encima del system prompt con más frecuencia que la v2, un riesgo de seguridad en despliegues con instrucciones de sistema críticas.
- El seguimiento en dos turnos empeora en el test retenido (46,7 en v2 frente a 33,3 en esta versión), a pesar de la mejora en las familias de entrenamiento; es una regresión a vigilar.
- Las familias retenidas de entrenamiento proceden de los mismos generadores que los datos de entrenamiento, por lo que muestran aprendizaje, no mejora general.
- El test de agente retenido tiene 30–40 ítems por categoría: diferencias inferiores a unos 10 puntos están dentro del ruido estadístico.
- BFCL multi-turn es bajo (17,6), lo que limita su uso en conversaciones agénticas largas.
- Idiomas limitados a italiano e inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación y de bucles: el entrenamiento penaliza bloques de líneas repetidas, lo que sugiere que el modelo tiende a ellos sin ese refuerzo.
- Longitud de contexto no documentada; los episodios de entrenamiento se limitaron a 4.096 tokens, por lo que no hay garantía de comportamiento correcto más allá de esa longitud.
- Sin datos publicados de cuantizaciones ni de formatos GGUF; el despliegue eficiente en hardware modesto requeriría conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse-v3
- Modelo base (v2): https://huggingface.co/giux78/zagreus-3B-sft-v4-rl-tooluse
- Herramienta de RL palingenesis: https://github.com/mii-llm/palingenesis
