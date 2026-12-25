# Nanthasit/sakthai-context-3b-merged-v8.1

## Resumen

SakThai Context 3B merged v8.1 es un modelo de 3.000 millones de parámetros afinado por el usuario Nanthasit (proyecto House of Sak) a partir de Qwen2.5-3B-Instruct, orientado específicamente a llamadas a funciones (tool calling) y a la decisión de cuándo no debe invocarse ninguna herramienta. El problema que aborda es uno de los fallos más habituales en modelos pequeños de agentes: invocar una herramienta aunque la consulta no requiera ninguna, o ignorar parámetros y unidades indicados por el usuario.

La versión v8.1 se obtiene por fusión de los pesos de SakThai v8 con un conjunto adicional de 1.850 ejemplos de entrenamiento centrados en respetar la configuración del usuario, formatear lugares y unidades según el esquema de la herramienta y contar correctamente los elementos implicados, sobre un total de 4.095 conversaciones. Se distribuye en float16 (safetensors) y en dos cuantizaciones GGUF para equipos portátiles.

Es relevante porque demuestra que un modelo de 3B puede alcanzar 86,5 en BFCL v3 Non-Live AST con un formato de salida JSON estandarizado compatible con el chat template de Qwen, a costa de una licencia de investigación no comercial que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-3B-Instruct) |
| Parametros totales | Aproximadamente 3.000 millones (modelo base Qwen2.5-3B-Instruct; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en las pruebas publicadas con GGUF; no se declara el máximo oficial del modelo |
| Tipos de cuantizacion | Float16 (pesos completos, 6,2 GB), GGUF Q6_K (2,5 GB) y GGUF Q4_K_M (1,9 GB) |
| Idiomas soportados | Inglés únicamente (entrenado y evaluado solo en inglés) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors y GGUF |
| Libreria | transformers (probado con 4.51.3 y 5.24.1), llama.cpp |
| Tamano del repositorio | 10,6 GB |
| Datos de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con grupo de consultas agrupadas (GQA) y tokenizador propio de Qwen. La personalización se realiza mediante ajuste fino con QLoRA sobre el checkpoint final de SakThai v8 y posterior fusión de pesos (merged), de modo que el resultado es un modelo denso estándar sin adaptadores separados y cargable directamente con `AutoModelForCausalLM`.

El conjunto de entrenamiento combinó 4.095 conversaciones previas con 1.850 ejemplos nuevos dirigidos a corregir hábitos concretos observados en los errores de BFCL de la versión v8: usar los parámetros y unidades que indica el usuario, escribir los lugares en el formato que exige la herramienta, convertir unidades correctamente y contar el número correcto de entidades. No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales fuera de ese conjunto. El autor advierte explícitamente que los ejemplos nuevos se redactaron tras analizar errores de BFCL de v8, por lo que BFCL no constituye un test completamente independiente para v8.1.

Las salidas de llamada a herramienta se emiten como JSON dentro de etiquetas tool_call, usando el chat template nativo de Qwen que se incluye en el repositorio; no es necesario el antiguo system prompt de SakThai.

## Capacidades

- Generación de texto conversacional en inglés con el chat template de Qwen.
- Tool calling y function calling con esquemas JSON de parámetros, incluyendo enums y campos obligatorios.
- Emisión de varias llamadas a la misma herramienta en una sola respuesta (Same tool, several calls: 81,5 en BFCL v3).
- Selección entre varias herramientas distintas (Several tools: 81,5) y elección de una sola herramienta (Pick a tool: 90,5).
- Detección de irrelevancia: decide no invocar herramientas cuando ninguna encaja (78,75 en BFCL v3, frente a 64,6 del Qwen base).
- Respeto de parámetros explícitos del usuario: unidades, formato de nombres de lugar y número de elementos a contar.
- Soporte de razonamiento multi-paso a nivel de agente mediante encadenamiento de llamadas, aunque el modelo no incluye modo de pensamiento explícito.
- Cuantizaciones GGUF para ejecución en CPU con llama.cpp.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni código general más allá de lo heredado del modelo base.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona turnos de usuario en inglés y decide si debe consultar una herramienta (estado de pedido, devolución) o responder directamente, con una tasa de falsos positivos de invocación notablemente inferior a la del Qwen base (78,8 frente a 64,6 en irrelevancia).
- Orquestación de agentes en pipelines de desarrollo: el JSON emitido en las etiquetas tool_call puede parsearse en un router de funciones; el modelo sirve como planificador de bajo coste en arquitecturas multiagente donde un modelo mayor valida el resultado.
- Automatización de operaciones con herramientas internas: 92,5 de acierto en el tipo "una herramienta" lo hace adecuado para invocaciones únicas con esquemas estables, por ejemplo consultas a una API de inventario o de estado de servicio.
- Asistentes de conversión de unidades y formatos: los 1.850 ejemplos nuevos se centraron en convertir unidades y escribir lugares según el esquema de la herramienta, lo que lo hace útil en flujos de logística o viajes donde el usuario indica grados, monedas o ciudad y país.
- Despliegue en portátil para prototipado de agentes: las versiones GGUF Q6_K (2,5 GB) y Q4_K_M (1,9 GB) se ejecutan en CPU con `llama-server -m ... -c 4096 --jinja`, consumiendo entre 3,5 y 4,2 GB de memoria, con 53 y 51 aciertos de 62 en el conjunto de validación duro.
- Evaluación comparativa de fine-tuning de tool calling: sirve como referencia reproducible de un 3B ajustado con QLoRA sobre BFCL v3 en Python (1.240 filas), junto con el script de evaluación y el scorer de SakThai.
- Enrutado de consultas con varias herramientas: 81,5 en "varias herramientas" permite usarlo como clasificador previo que elige qué función externa invocar antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados) y en la model card. Evaluación sobre BFCL v3, solo preguntas de Python, 1.240 filas, plantilla de chat propia de cada modelo, decodificación greedy y float16. La media AST se calcula con el scorer de SakThai; el checker oficial de BFCL da 87,1 para v8.1 y 84,7 para el Qwen base. No son comparables con el leaderboard público de BFCL, que incluye más categorías.

| Modelo | Llamada a herramienta (AST) | Sin llamada necesaria (irrelevancia) |
|---|---:|---:|
| sakthai-context-3b-merged-v8.1 | 86,5 | 78,8 |
| SakThai v8 | 83,6 | 80,4 |
| Qwen2.5-3B-Instruct | 84,1 | 64,6 |
| SakThai v6 | 78,1 | 76,3 |
| xLAM-2-3b | 87,0 | 67,5 |

Desglose por tipo de pregunta:

| Modelo | Una herramienta | Elegir herramienta | Misma herramienta, varias llamadas | Varias herramientas |
|---|---:|---:|---:|---:|
| v8.1 | 92,5 | 90,5 | 81,5 | 81,5 |
| SakThai v8 | 90,5 | 87,5 | 78,5 | 78,0 |
| Qwen2.5-3B-Instruct | 94,0 | 90,0 | 72,5 | 80,0 |

Con el mecanismo de penalización por repetición desactivado: v8.1 obtiene 87,6 y 75,8; v8, 84,7 y 77,5; Qwen base, 85,0 y 67,5.

Conjunto adicional de 62 preguntas escritas a mano con herramientas ausentes en el entrenamiento, usado una sola vez tras el entrenamiento y diseñado para favorecer al modelo:

| Modelo | Llamadas correctas (46) | Sin llamada correcta (16) |
|---|---:|---:|
| v8.1 | 38 | 15 |
| SakThai v8 | 24 | 15 |
| Qwen2.5-3B-Instruct | 25 | 14 |

| Fichero GGUF | Tamaño | Aciertos sobre 62 preguntas duras de validación | Memoria usada |
|---|---:|---:|---:|
| Pesos completos (float16) | 6,2 GB | 54 | No disponible |
| Q6_K | 2,5 GB | 53 | Aprox. 3,5 a 4,2 GB |
| Q4_K_M | 1,9 GB | 51 | Aprox. 3,5 a 4,2 GB |

Pregunta por pregunta en llamadas a herramienta frente a Qwen base: solo v8.1 acertó en 58 y solo Qwen en 42 (probabilidad de azar 0,13). Frente a v8: 42 y 15 (probabilidad de azar 0,0005). En preguntas sin llamada, solo v8.1 acertó en 43 y solo Qwen en 9. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K); el autor indica que v8.1 no ha sido ejecutado sobre sakthai-bench-v2.

## Requisitos de hardware

- Pesos completos en float16: 6,2 GB de pesos; el repositorio ocupa 10,6 GB. Se requiere aproximadamente 8 a 10 GB de VRAM o de memoria unificada para inferencia con contexto de 4.096 tokens.
- GGUF Q6_K: 2,5 GB de pesos y entre 3,5 y 4,2 GB de memoria total medida en CPU con llama.cpp y contexto de 4.096 tokens. Es la opción recomendada por el autor si hay margen de memoria.
- GGUF Q4_K_M: 1,9 GB de pesos y entre 3,5 y 4,2 GB de memoria total medida en las mismas condiciones.
- GPU: cabe en GPUs de consumo como una RTX 4090 (24 GB) sin problemas; en modelos con 8 GB de VRAM la cuantización Q4_K_M o Q6_K es suficiente. No se especifican modelos de datacenter como A100 o H100 en la documentación, aunque son compatibles con el checkpoint float16.
- Despliegue: transformers (4.51.3 y 5.24.1), llama.cpp con `llama-server -m sakthai-3b-v8.1-Q6_K.gguf -c 4096 --jinja`, además de soporte declarado para text-generation-inference y endpoints compatibles. No se menciona vLLM ni Ollama.
- Latencia y throughput: no disponibles. Las pruebas de GGUF se hicieron en CPU con contexto de 4.096 tokens sin dar cifras de tokens por segundo.
- En las pruebas con GGUF no se observó ninguna llamada rota o truncada, pero no se ejecutó el conjunto completo de BFCL sobre las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | BFCL v3 Irrelevancia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B | 4.096 (probado en GGUF; máximo no declarado) | 86,5 | 78,8 | Qwen Research (no comercial) | HF, safetensors y GGUF |
| Qwen2.5-3B-Instruct | 3B | No indicado en la informacion | 84,1 | 64,6 | Apache 2.0 (modelo base) | HF, safetensors |
| SakThai v8 | 3B | No indicado en la informacion | 83,6 | 80,4 | Qwen Research | HF |
| SakThai v6 | 3B | No indicado en la informacion | 78,1 | 76,3 | Qwen Research | HF |
| xLAM-2-3b | 3B | No indicado en la informacion | 87,0 | 67,5 | No disponible | HF |

Frente a xLAM-2-3b, v8.1 pierde 0,5 puntos en llamadas (86,5 frente a 87,0) y gana 11,3 puntos en detección de irrelevancia (78,8 frente a 67,5). Frente al Qwen base gana 2,4 puntos en llamadas y 14,2 en irrelevancia. En el conjunto de 62 preguntas nuevas, v8.1 amplía la ventaja hasta 38 aciertos frente a 25 del Qwen base y 24 de v8.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial. Cualquier despliegue en producción requiere revisar y negociar la licencia directamente con el titular de Qwen.
- Idioma: entrenado y evaluado únicamente en inglés; el rendimiento en otras lenguas, incluido el castellano, no está documentado.
- Tasa de error: falla aproximadamente 1 de cada 8 preguntas de llamada a herramienta y 1 de cada 5 preguntas en las que no debe llamarse a ninguna. El autor recomienda verificar los valores antes de ejecutar acciones que impliquen gasto, envío de mensajes o borrado de datos.
- Independencia de la evaluación: los ejemplos de entrenamiento se redactaron tras revisar errores de BFCL de v8; aunque no se usó ninguna pregunta de BFCL, la métrica no es un test completamente independiente. El conjunto de 62 preguntas nuevas está sesgado a favor de v8.1 por diseño.
- Significación estadística: la diferencia de 2,4 puntos frente a Qwen2.5-3B-Instruct en BFCL presenta una probabilidad de azar de aproximadamente 0,13 según el análisis por pregunta del autor.
- Conversaciones largas: probado solo en peticiones individuales; los chats multi-turno se validaron únicamente con los datos propios del proyecto.
- Cuantizaciones: los GGUF no se han evaluado con el test completo de BFCL y su rendimiento se ha medido sobre 62 preguntas de validación.
- Tamaño del modelo y ventana: 3B de parámetros y contexto validado de 4.096 tokens limitan tareas de razonamiento complejo y contextos extensos.
- Riesgo de alucinación inherente a un modelo de 3B en generación libre; no se han publicado evaluaciones de sesgo ni de robustez adversarial.
- Recuento de parámetros sin verificar por parte de la plataforma y repositorio creado y actualizado el mismo día de la consulta, sin adopción registrada (0 descargas, 0 likes): el ecosistema de evaluación externo es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Licencia Qwen Research: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1/blob/main/LICENSE
