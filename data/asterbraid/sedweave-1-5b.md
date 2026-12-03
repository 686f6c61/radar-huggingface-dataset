# asterbraid/sedweave-1.5b

## Resumen

Sedweave 1.5B es un modelo de lenguaje especializado en la generación de comandos `sed` a partir de una petición en inglés y un texto de entrada representativo. Lo desarrolla el autor independiente asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, fusionado en pesos estándar de Transformers para permitir inferencia local y offline sin necesidad de claves de API. El modelo resuelve un problema muy acotado: traducir una instrucción de procesamiento de texto a una única orden `sed` desnuda, sin nombre de fichero, tuberías, Markdown ni explicaciones.

Con 1.543.714.304 parámetros y una ventana de contexto heredada del modelo base, Sedweave 1.5B se posiciona como una herramienta de nicho para automatización de tareas de edición de flujo de texto en entornos Unix. Su relevancia actual radica en que demuestra que un modelo pequeño, entrenado con datos sintéticos verificados por ejecución y un pequeño conjunto de datos reales derivados de Stack Overflow, puede alcanzar una precisión del 100% en el conjunto sintético y un 52,4% de acierto exacto en el conjunto de desarrollo real.

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con licencia Apache-2.0 tanto en código como en pesos fusionados. El modelo está pensado para ejecutarse en CPU o GPU de consumo, con builds GGUF cuantizados que reducen el uso de memoria a 1,68 GiB en formato Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); pesos completos en safetensors/BF16 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros aproximadamente. Sobre esa base se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atención y MLP, con el adaptador fusionado posteriormente en los pesos finales. El entrenamiento usó una época, decaimiento coseno, tasa de aprendizaje 5e-05, tamaño de lote efectivo 64 y longitud máxima de secuencia 1024. La optimización se hizo en FP32 por estabilidad numérica, con exportación en BF16, AdamW no fusionado y norma máxima de gradiente 0,5.

Los datos de entrenamiento consisten en 30.600 filas sintéticas generadas por gramática (pertenecientes a 34 familias de tareas) más 942 repeticiones de 157 ejemplos reales únicos de entrenamiento, procedentes de preguntas de Stack Overflow disjuntas de las de evaluación. Cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas para verificar su corrección. Los datos sintéticos tienen licencia CC-BY-4.0 y los derivados de Stack Overflow, CC-BY-SA-4.0 con atribución. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de comandos `sed` a partir de una petición en inglés y un texto de entrada representativo.
- Salida contractual de una única orden `sed` desnuda, sin nombre de fichero, tuberías, Markdown ni explicaciones.
- Verificación por ejecución: los comandos de referencia del dataset fueron validados con GNU sed sobre dos entradas.
- Soporte de inferencia local y offline mediante Transformers, llama.cpp y Ollama.
- Capacidad de ejecución opcional con guarda de seguridad en la CLI y el Space (solo acepta `sed` sobre stdin/stdout, rechaza ficheros, ediciones in-place, comandos de fichero, tuberías y ejecución de shell).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidades multilingües limitadas al inglés.
- No se mencionan capacidades de generación de código general más allá de `sed`.

## Casos de uso

- Automatización de tareas de edición de texto en pipelines Unix: el modelo traduce una instrucción en lenguaje natural a un comando `sed` que se puede insertar en scripts de procesamiento de logs o ficheros de configuración, gracias a su salida contractual de una única orden sin adornos.
- Asistencia a administradores de sistemas: un operador describe la transformación deseada (por ejemplo, "reemplaza cada aparición de amber por delta") y el modelo genera el comando `sed` correspondiente, que puede revisarse antes de ejecutarse con la guarda de seguridad incluida.
- Generación de comandos en entornos con restricciones de red: al ser un modelo local sin necesidad de API, se puede desplegar en servidores aislados donde no se permite el acceso a servicios en la nube.
- Integración en herramientas de línea de comandos: la CLI incluida permite usar el modelo desde la terminal con `printf ... | sedweave 'instruccion'`, lo que facilita su adopción en flujos de trabajo existentes.
- Educación y formación: el modelo puede servir para mostrar cómo se construyen comandos `sed` a partir de descripciones en inglés, con la ventaja de que la salida es ejecutable y verificable.
- Procesamiento por lotes de ficheros de texto: aunque el modelo no acepta nombres de fichero, el comando generado se puede aplicar sobre stdin en un bucle sobre múltiples ficheros, lo que permite automatizar transformaciones repetitivas.
- Prototipado rápido de transformaciones de texto: un desarrollador puede describir la operación y obtener un comando `sed` listo para probar, reduciendo el tiempo de escritura manual y los errores de sintaxis.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (generación greedy, una predicción por fila; "válido" significa que `sed` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y la segunda):

| Modelo | Sintético válido | Sintético correcto | Dev real válido | Dev real correcto | Real congelado válido | Real congelado correcto |
|---|---:|---:|---:|---:|---:|---:|
| Sedweave 0.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 71,4% (30/42) | 23,8% (10/42) | 89,2% (33/37) | 18,9% (7/37) |
| **Sedweave 1.5B** | **100,0% (1700/1700)** | **100,0% (1700/1700)** | **90,5% (38/42)** | **52,4% (22/42)** | **97,3% (36/37)** | **35,1% (13/37)** |

El conjunto sintético contiene 1.700 filas generadas por gramática de las mismas 34 familias de tareas que el entrenamiento. Los conjuntos reales de desarrollo y congelado contienen 42 y 37 tareas revisadas manualmente de preguntas únicas de Stack Overflow, sin solapamiento de pregunta fuente, entrada ni petición/comando con el entrenamiento. El autor advierte que los conjuntos reales son pequeños y de alta votación, por lo que no constituyen benchmarks representativos.

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 41,73 s | 3,95 s | 9,54 GiB |
| Q4_K_M GGUF / llama.cpp | 3,65 s | 0,74 s | 1,68 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `57577675aaefbc37119e7246f526843af2f44836`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras de VRAM específicas; el consumo de memoria en CPU con Transformers es de 9,54 GiB de RSS pico y con Q4_K_M GGUF de 1,68 GiB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño (1.500 millones de parámetros), el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100, aunque no se confirman datos de VRAM.
- Cabe en GPU de consumo: sí, por el tamaño del modelo y la existencia de builds GGUF Q4_K_M y Q8_0; no se especifican modelos concretos.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (mediante `Modelfile`), y la CLI incluida en el repositorio. También es compatible con text-generation-inference y endpoints según los tags.
- Latencia y throughput estimados: en CPU con 8 hilos, mediana en caliente de 3,95 s con Transformers y 0,74 s con Q4_K_M GGUF para generaciones cortas; no se proporcionan datos de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 1.5B | 1.543.714.304 | No disponible | 100% sintético correcto; 52,4% dev real correcto | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Sedweave 0.5B | No disponible | No disponible | 100% sintético correcto; 23,8% dev real correcto | No disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | ~1.500 millones | No disponible | No evaluado en tareas `sed` en la información disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en generación de comandos `sed` en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas según la model card.
- Solo `sed` de entrada única: no acepta nombres de fichero, ediciones in-place, comandos de fichero, tuberías externas ni ejecución de shell.
- Los conjuntos de evaluación reales son pequeños y de alta votación, por lo que no establecen una precisión amplia en el mundo real.
- Las salidas pueden ser sensibles a la formulación de la petición; se recomienda usar operaciones y patrones explícitos.
- Riesgo de alucinación: un comando válido puede implementar la petición incorrecta; se debe revisar el comando generado antes de usarlo.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento derivados de Stack Overflow tienen CC-BY-SA-4.0 con atribución, lo que puede requerir revisión legal en productos derivados.
- No se mencionan sesgos conocidos en la información disponible.
- El modelo emite solo texto; la ejecución opcional con guarda de seguridad rechaza operaciones peligrosas, pero no sustituye la revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-1.5b
- Dataset sintético: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset real: https://huggingface.co/datasets/asterbraid/sedweave-real-data
- Variante menor: https://huggingface.co/asterbraid/sedweave-0.5b
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
