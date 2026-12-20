# AdityaBhoite/sql-sathi-qwen2.5-1.5b-lora

## Resumen

SQL-Sathi es un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, publicado por AdityaBhoite, que convierte una pregunta en inglés junto a un esquema SQLite en una única consulta SQL. El adaptador se entrenó con las 7.000 preguntas de entrenamiento del conjunto Spider y se evaluó sobre Spider dev (1.034 preguntas, 20 bases de datos no vistas durante el entrenamiento) mediante exactitud de ejecución, alcanzando un 68,6 % frente al 52,0 % del modelo base en zero-shot y el 47,6 % en 3-shot.

El modelo es relevante porque demuestra que un ajuste LoRA de rango 16 sobre un modelo de 1,5B parámetros puede superar en más de 16 puntos porcentuales a su base en una tarea estructurada de generación de SQL, con un coste de entrenamiento de 96 minutos en una única GPU de consumo (AMD Radeon RX 7900 XTX, pico de 9,4 GB). Además, el autor publica versiones GGUF cuantizadas para llama.cpp y Ollama que conservan prácticamente el rendimiento (67,0 % en Q4_K_M con 0,99 GB).

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer decoder-only), a la que se añade un adaptador PEFT entrenado con TRL. La longitud de contexto, los tipos de cuantización soportados por el base y otros detalles no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 1,5B en el modelo base; 18,5M entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M publicados; bf16 de referencia |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 (adaptador); Apache 2.0 (modelo base) |
| Formato de pesos | Safetensors (PEFT) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 en todas las capas lineales, lo que supone 18,5M parámetros entrenables. El entrenamiento consistió en 2 épocas con batch efectivo de 16, tasa de aprendizaje 2e-4 con decaimiento coseno, precisión bf16 y cálculo de pérdida únicamente sobre los tokens de SQL. Se ejecutó en 96 minutos sobre una AMD Radeon RX 7900 XTX con ROCm 7.2.1 en Windows, con un pico de 9,4 GB de memoria.

Los datos de entrenamiento provienen del conjunto Spider (xlangai/spider), con 7.000 preguntas de entrenamiento y 1.034 de validación. La evaluación se realizó por exactitud de ejecución: se ejecutan la consulta predicha y la de referencia sobre la base de datos real y se comparan los resultados. El adaptador se fusiona con el base mediante `merge_and_unload()` y se convirtió a GGUF con llama.cpp (b13418) para su despliegue en llama.cpp y Ollama.

## Capacidades

- Generación de consultas SQL a partir de un esquema SQLite y una pregunta en inglés.
- Formato de prompt conversacional con mensajes de sistema y usuario (chat template de Qwen2.5).
- Salida restringida a una única consulta SQL cuando se usa el prompt de sistema recomendado.
- Razonamiento sobre esquemas con múltiples tablas y relaciones (joins).
- Capacidad multilingüe limitada al inglés en esta tarea.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo recibe el esquema en sentencias `CREATE TABLE` y la pregunta del usuario, y devuelve una consulta SQL lista para ejecutar. Es adecuado porque el adaptador fue entrenado específicamente para este formato y alcanza un 68,6 % de exactitud de ejecución en Spider dev.
- Generación de SQL en herramientas de análisis de datos: integrado en un notebook o pipeline que expone el esquema de la base de datos al modelo y ejecuta la consulta resultante, reduciendo el tiempo de escritura manual de consultas para usuarios no expertos.
- Prototipado de interfaces de lenguaje natural sobre bases de datos: el modelo puede servir como backend de una demo o chatbot interno que traduzca preguntas en inglés a SQL, con validación previa de la consulta antes de ejecutarla.
- Evaluación y benchmarking de text-to-SQL: el adaptador sirve como referencia reproducible (código y predicciones públicas en el repositorio del autor) para comparar estrategias de prompting, cuantización o ajuste en la tarea Spider.
- Despliegue en entornos con recursos limitados: las versiones GGUF (0,99 GB en Q4_K_M, 67,0 % de exactitud) permiten ejecutar el modelo en CPU o en GPUs de consumo mediante llama.cpp u Ollama, manteniendo un rendimiento cercano al de bf16.
- Educación y formación en SQL: el modelo puede generar consultas de ejemplo a partir de esquemas didácticos, siempre que se revise la salida antes de usarla como material de referencia.
- Automatización de informes sobre datos internos: para bases de datos pequeñas y limpias similares a las de Spider, el modelo puede generar consultas de agregación (conteos, filtros, agrupaciones) de forma automática, con revisión humana previa a la ejecución.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Exactitud de ejecución (Spider dev) |
|---|---|
| Qwen2.5-1.5B-Instruct, zero-shot | 52,0 % |
| Qwen2.5-1.5B-Instruct, 3-shot | 47,6 % |
| SQL-Sathi (adaptador LoRA) | 68,6 % |

Desglose por dificultad del adaptador: easy 86,6 %, medium 71,2 %, hard 58,9 %, extra hard 44,6 %.

Rendimiento de las versiones GGUF sobre las mismas 1.034 preguntas de Spider dev, zero-shot y decodificación greedy con llama-server:

| Fichero | Tamano | Exactitud de ejecución |
|---|---|---|
| PyTorch, bf16 (referencia) | 3,1 GB | 68,6 % (709) |
| `sql-sathi-1.5b-Q8_0.gguf` | 1,65 GB | 68,0 % (703) |
| `sql-sathi-1.5b-Q4_K_M.gguf` | 0,99 GB | 67,0 % (693) |

El GGUF bf16 sin cuantizar obtiene un 67,7 %; la pequeña diferencia con PyTorch se atribuye al runtime y a los kernels, no a la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bf16 (referencia del autor), 1,65 GB en Q8_0 y 0,99 GB en Q4_K_M (tamaños de fichero; el consumo real incluye overhead del runtime y del contexto).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; las versiones GGUF cuantizadas permiten ejecución en CPU. El entrenamiento se realizó en una AMD Radeon RX 7900 XTX con pico de 9,4 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para bf16 y en configuraciones aún más modestas con Q4_K_M.
- Opciones de despliegue: Transformers + PEFT (con `merge_and_unload()`), llama.cpp (b13418 o superior), llama-server y Ollama (`ollama run hf.co/AdityaBhoite/sql-sathi-qwen2.5-1.5b-lora:Q4_K_M`). No se documentan opciones como vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de ejecución (Spider dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQL-Sathi (Qwen2.5-1.5B-Instruct + LoRA) | 1,5B base + 18,5M LoRA | No disponible | 68,6 % | CC BY-SA 4.0 (adaptador) / Apache 2.0 (base) | Hugging Face, GGUF para llama.cpp y Ollama |
| Qwen2.5-1.5B-Instruct zero-shot | 1,5B | No disponible | 52,0 % | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct 3-shot | 1,5B | No disponible | 47,6 % | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos ajustados para text-to-SQL en la información proporcionada.

## Limitaciones y advertencias

- Solo admite SQLite y preguntas en inglés; no se ha validado en otros dialectos SQL ni en otros idiomas.
- La mayoría de los errores restantes se deben a la elección de tablas o columnas incorrectas, normalmente por un join a través de la tabla equivocada; conviene revisar las consultas antes de ejecutarlas sobre datos sensibles.
- Las bases de datos de Spider son pequeñas y limpias; los esquemas reales con cientos de columnas son más difíciles y el rendimiento puede degradarse.
- Riesgo de alucinación en nombres de columnas o tablas inexistentes; se recomienda validar la consulta contra el esquema antes de su ejecución.
- La licencia CC BY-SA 4.0 del adaptador impone obligaciones de atribución y compartición bajo la misma licencia; el modelo base es Apache 2.0.
- El resultado de 68,6 % está declarado por el autor y no ha sido verificado de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos específicos ni limitaciones de contexto más allá de las indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaBhoite/sql-sathi-qwen2.5-1.5b-lora
- Repositorio con código, harness de evaluación, análisis de errores y predicciones: https://github.com/FlameBLIZZard/sql-sathi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de datos Spider: https://huggingface.co/datasets/xlangai/spider
