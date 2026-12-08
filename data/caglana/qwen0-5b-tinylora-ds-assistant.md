# Caglana/qwen0.5b-tinylora-ds-assistant

## Resumen

`Caglana/qwen0.5b-tinylora-ds-assistant` es un ajuste fino por expansión de profundidad (layer-grow) de `Qwen/Qwen2.5-0.5B-Instruct`, desarrollado por el usuario Caglana. Al modelo base se le añaden seis bloques transformer nuevos tras sus 24 capas originales, dando una pila de 30 capas cuyos bloques crecidos no comparten anchura (1536, 3072 y 6144 dimensiones). El objetivo declarado es asistir en tareas de ciencia de datos: responder preguntas y escribir código ejecutable de pandas, matplotlib, scikit-learn, estadística y SQL.

La versión publicada entrena 1.984.828.416 parámetros nuevos sobre una base congelada de 494.000.000 parámetros, resultando en 2.478.861.184 parámetros totales, de los que los bloques crecidos representan el 80,1%. Está orientada a dos consolas de agentes del mismo autor: `ml_agent`, que enruta problemas de machine learning, y `feature-store-agent`, que invoca herramientas de ingeniería de características con rutas y objetivos correctos.

Su relevancia es metodológica más que de rendimiento: documenta un experimento de expansión de profundidad con entrenamiento capa a capa y un ciclo de generación de datos dirigido por fallos observados en benchmarks de agentes. La model card es explícita al advertir de que esta versión no ha sido evaluada y que los resultados citados corresponden a versiones anteriores o a las builds LoRA del mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con expansión de profundidad (30 capas: 24 del base + 6 bloques crecidos de anchura variable) |
| Parametros totales | 2.478.861.184 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |
| Parametros nuevos entrenados | 1.984.828.416 (80,1% del total) |
| Parametros base congelados | 494.000.000 |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamaño del repositorio | 26,0 GB |
| Descargas / likes | 220 / 1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y aplica una expansión de profundidad: se añaden seis bloques transformer después de las 24 capas del base, con anchuras de 1536, 3072 y 6144 dimensiones respectivamente. La pila resultante tiene 30 capas y 2.478.861.184 parámetros, de los que el 80,1% corresponde a los bloques nuevos. El entrenamiento se realizó con el proyecto `llm_with_tiny_lora` del mismo autor, mediante el script `layer_grow_multiple_run.sh` y la contabilidad de `scripts/layer_grow_multi.py`.

El procedimiento se ejecutó dos veces en sucesión. Primero sobre los datasets `ds-assistant-v6` a `v10`, generando la versión anterior (commit `d0fd60e13a`, 30 capas, 42 rondas de sidecar). Después, partiendo de ese modelo, sobre `ds-assistant-v11` a `v15`, que constituyen esta versión. En esta segunda pasada se ajustaron las capas 24 a 29, una a la vez, sobre los cinco datasets nuevos, acumulando 72 rondas registradas en el sidecar (42 previas más 30 pasadas de `layer_grow_refine`). No se añadieron bloques nuevos: la arquitectura y el recuento de parámetros no cambian, solo se movieron los pesos de los seis bloques crecidos.

Los corpus v11 a v15 se generaron a partir del test de benchmark de `feature-store-agent`, siguiendo el mismo método que v6 a v10 respecto a `ml_agent`: se ejecuta el modelo dentro de la consola de agentes, el benchmark revela dónde falla y se construye un corpus dirigido a esos fallos a partir de las cadenas de la propia consola y de la salida real de las herramientas. Aproximadamente dos tercios de los bytes escritos del corpus son llamadas a herramientas que el modelo debe reproducir exactamente. La model card no documenta el uso de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en el dominio de ciencia de datos.
- Escritura de código ejecutable en pandas, matplotlib, scikit-learn, estadística y SQL.
- Tool calling y function calling: invocación de herramientas de ingeniería de características con rutas, columnas y objetivos, y reparación de llamadas fallidas.
- Encadenamiento multi-paso orientado a agentes: convertir los hallazgos de un analizador en la siguiente llamada.
- Enrutado de problemas a tipos de problema y verificación de requisitos (gate) en el contexto de `ml_agent`.
- Capacidad de razonamiento general, matemáticas o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de análisis exploratorio: el modelo puede recibir una tabla y generar código de pandas para inspección, limpieza y agregación, dado que su ajuste se centró en código ejecutable de este ecosistema.
- Generación de scripts de visualización: producir código de matplotlib a partir de una descripción del gráfico y del esquema de datos, adecuado para integrarse en cuadernos o pipelines de informes.
- Automatización de ingeniería de características en una consola de agentes: invocar herramientas de un feature store con la ruta y la columna objetivo correctas, y reparar llamadas que fallen por argumentos inválidos.
- Enrutado de peticiones en un pipeline de ML: clasificar una consulta en un tipo de problema (supervisado, no supervisado, etc.) y activar el subagente correspondiente dentro de `ml_agent`.
- Verificación de requisitos previos: usar el modelo como gate que comprueba si un mensaje incluye la ruta del fichero de datos y otros datos obligatorios antes de continuar el flujo.
- Generación de consultas SQL: traducir preguntas en lenguaje natural sobre un esquema relacional a sentencias SQL, aprovechando su entrenamiento específico en este dominio.
- Prototipado de bajo coste en local: con 2,48 mil millones de parámetros y licencia Apache 2.0, sirve para experimentar con arquitecturas de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de esta versión en la información disponible. La model card indica explícitamente que este checkpoint no ha sido evaluado y que los únicos resultados que muestra (`evals/eval-v6.json`) corresponden a la versión anterior sobre `ds-assistant-v6`. Los datos siguientes proceden de ejecuciones del benchmark de `feature-store-agent` (16-17 de octubre de 2026) realizadas con las builds de adaptador LoRA del mismo repositorio, no con esta pila layer-grow:

| Escenario | Resultado |
|---|---|
| Llamada a herramienta con prompts de método de 2.500-3.500 tokens | 0 de 36 turnos |
| Llamada a herramienta con una frase y cada herramienta reducida a una línea | 122 de 126 turnos |
| Herramienta esperada seleccionada (mismo escenario) | 125 de 126 |
| Llamadas con argumentos válidos tal como se escribieron | 76 de 122 |
| Veredictos del gate de requisitos que se pudieron parsear | 15 de 18 |
| Veredictos que nombraron el fichero de datos del mensaje | 4 de 18 |
| Comprobaciones superadas usando solo sus propias llamadas | 88 de 120 |
| Casos con tabla mejor que las columnas crudas | 13 de 18 |
| Fugas plantadas detectadas | 17 de 29 |
| Señales necesarias construidas | 4 de 11 |

Como referencia, la misma consola con su playbook fijo obtuvo 116 de 120 comprobaciones, 17 de 18 tablas mejores, 26 de 29 fugas detectadas y 10 de 11 señales construidas. En el benchmark anterior de `ml_agent` (13 de octubre de 2026), el modelo eligió el subagente esperado en 0 de 13 casos por sí solo; con el router y el ejecutor de la consola añadidos en código, los 13 se enrutaron y se ejecutaron 66 de 66 pasos, pero en 10 de 13 casos el decisor no produjo un plan utilizable y los 13 informes fallaron la comprobación de reporte.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.478.861.184 parámetros, en FP16 serían necesarios aproximadamente 5 GB de pesos; en cuantización de 8 bits, unos 2,5 GB; en 4 bits, unos 1,3 GB, sin contar caché KV ni overhead. Estas cifras son estimaciones por recuento de parámetros, no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es apto para GPUs de consumo con al menos 8 GB de VRAM en FP16 y para GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más en FP16 y en tarjetas de 4-6 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers es la librería declarada. La model card no menciona integraciones con vLLM, llama.cpp, Ollama o TGI, y la arquitectura con bloques de anchura variable probablemente requiera soporte específico en cada runtime.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Caglana/qwen0.5b-tinylora-ds-assistant | 2.478.861.184 | No disponible | Apache 2.0 | Expansión de profundidad de Qwen2.5-0.5B, especializado en agentes de ciencia de datos |
| Qwen/Qwen2.5-0.5B-Instruct | 494.000.000 | 32.768 tokens (según la model card del base) | Apache 2.0 | Modelo base; menor tamaño, sin especialización en tool calling para feature stores |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500.000.000 (aprox.) | 32.768 tokens (según la model card del base) | Apache 2.0 | Alternativa de la misma familia con más parámetros y soporte estándar en runtimes |

La comparación de rendimiento con alternativas no está disponible: no hay benchmarks publicados de esta versión ni del base en la información proporcionada que permitan una confrontación directa.

## Limitaciones y advertencias

- Esta versión no ha sido evaluada: la model card declara que los únicos resultados mostrados pertenecen a la versión anterior, por lo que no se puede afirmar que los fallos descritos estén corregidos.
- Los benchmarks citados se ejecutaron con las builds de adaptador LoRA del repositorio, no con esta pila layer-grow, de modo que no son extrapolables directamente.
- Tendencia documentada a describir llamadas a herramientas en lugar de ejecutarlas cuando el prompt de método es largo (0 de 36 turnos con prompts de 2.500-3.500 tokens), y a rellenar la salida que la herramienta habría producido.
- Argumentos de llamada inválidos con frecuencia en las ejecuciones registradas: rutas inexistentes, columnas ausentes y parámetros no admitidos por la herramienta.
- El gate de requisitos falló en nombrar el fichero de datos del mensaje en 14 de 18 casos.
- Riesgo de fuga de objetivo en features: herramientas instruidas para usar todas las columnas numéricas incorporaron el target a las características, con un caso puntuado con AUC 1.000 hasta que se añadió una auditoría.
- El modelo base es de 0,5 mil millones de parámetros; la especialización en ciencia de datos y tool calling es estrecha y no implica capacidades generales equivalentes a modelos mayores.
- Idiomas soportados no documentados; el comportamiento fuera del inglés no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento, no detallados en la información proporcionada.
- La arquitectura con bloques crecidos de anchura variable puede no ser compatible con runtimes de inferencia optimizados estándar, lo que complica el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caglana/qwen0.5b-tinylora-ds-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio ml_agent: https://github.com/caglanakpinar/ml_agent
- Repositorio feature-store-agent: https://github.com/caglanakpinar/feature-store-agent
- Proyecto llm_with_tiny_lora: https://github.com/caglanakpinar/llm_with_tiny_lora
- Script de entrenamiento layer_grow_multiple_run.sh: https://github.com/caglanakpinar/qwen_customized_with_tiny_lora/blob/main/layer_grow_multiple_run.sh
