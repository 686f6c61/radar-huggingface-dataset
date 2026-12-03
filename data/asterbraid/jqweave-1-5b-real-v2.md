# asterbraid/jqweave-1.5b-real-v2

## Resumen

Jqweave 1.5B Real v2 es un modelo de generacion de texto especializado en traducir peticiones en ingles sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla el autor independiente asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para permitir inferencia local y offline sin necesidad de clave de API. Resuelve un problema muy concreto: escribir la expresion `jq` correcta para una tarea de manipulacion de JSON es propenso a errores, y este modelo genera directamente un unico comando sin nombre de fichero, sin pipeline de shell y sin explicaciones.

El modelo tiene 1.543.714.304 parametros (aproximadamente 1,5B) y hereda la arquitectura transformer decoder-only de la familia Qwen2.5. Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y builds GGUF (Q4_K_M y Q8_0) para llama.cpp y Ollama. El entrenamiento combina 31.200 filas sinteticas con 2.580 repeticiones de 215 ejemplos reales revisados, y todas las comandos de referencia del dataset fueron ejecutados sobre dos entradas con jq 1.6, lo que da al modelo un sesgo fuerte hacia la correccion ejecutable.

Su relevancia actual radica en el nicho: es un modelo pequeno, ejecutable en CPU, con contrato de salida estricto y un conjunto de evaluacion que distingue entre validez de ejecucion y correccion exacta, incluyendo benchmarks sobre preguntas reales de Stack Overflow y un conjunto congelado independiente. No compite como modelo generalista, sino como herramienta de un solo proposito para pipelines de automatizacion con JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tune LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud maxima de secuencia 1024) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; pesos completos en safetensors (BF16 de exportacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion causal estandar de la familia Qwen2.5, y aplica un fine-tune LoRA con rango 32, alpha 64 y dropout 0.05 sobre las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos base, de modo que el resultado es un modelo Transformers ordinario sin dependencias de PEFT en inferencia. El entrenamiento uso una epoca con decaimiento coseno, learning rate 5e-05, tamano de batch efectivo 64 y longitud maxima de secuencia 1024, con optimizacion en FP32 para estabilidad numerica y exportacion en BF16, AdamW no fusionado y norma maxima de gradiente 0.5.

Los datos combinan 31.200 filas sinteticas del dataset jqweave-data con 2.580 repeticiones de 215 ejemplos reales de jqweave-real-train-data, que cubren 174 tareas fuente unicas revisadas. La innovacion tecnica clave no esta en la arquitectura sino en el pipeline de datos: cada comando de referencia del dataset se ejecuto sobre dos entradas con jq 1.6, de modo que el modelo aprende de pares verificados por ejecucion en lugar de solo por texto. El contrato de salida es estricto: un unico comando `jq` desnudo, sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicacion.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de entrada representativo.
- Generacion de codigo especializada en manipulacion y consulta de JSON.
- Salida con contrato estricto: un unico comando ejecutable, sin texto adicional.
- Capacidad conversacional heredada del modelo base, aunque el uso previsto es de un solo turno.
- Ejecucion opcional mediante el CLI incluido y la funcion `jqweave.execution.run_jq`, con guarda de seguridad que acepta solo `jq` sobre stdin/stdout.
- Inferencia local y offline sin clave de API.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de pipelines de datos JSON: el modelo traduce una peticion en lenguaje natural a un comando `jq` que se puede insertar en un script de procesamiento por lotes, reduciendo el tiempo de escritura manual de filtros y transformaciones.
- Asistente integrado en herramientas de linea de comandos: el CLI del repositorio permite invocar `jqweave "peticion"` con el JSON por stdin y obtener el comando listo para ejecutar, util para desarrolladores que trabajan habitualmente con `jq`.
- Generacion de transformaciones en entornos de solo CPU: con el build Q4_K_M y llama.cpp, el modelo responde en una mediana en caliente de 0,63 s con 8 hilos de CPU y un pico de memoria de 1,69 GiB, lo que lo hace viable en servidores sin GPU.
- Ensenanza y documentacion de `jq`: dado un ejemplo de JSON y una peticion, el modelo produce el comando canonico, util para generar ejemplos en tutoriales o documentacion tecnica.
- Preprocesamiento en pipelines de integracion de datos: extraer campos, filtrar registros o transformar estructuras JSON antes de cargarlas en un almacen, con la ventaja de que el comando generado es verificable por ejecucion.
- Integracion en flujos de CI/CD: el modelo puede generar comandos de validacion o extraccion sobre artefactos JSON (informes, manifiestos, configuraciones) y el resultado se puede ejecutar y comprobar automaticamente antes de aplicarlo.
- Herramienta de escritorio o extension de editor: al caber en consumer GPU y en CPU, se puede empaquetar como asistente local de `jq` sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Greedy, una prediccion por fila. "Valid" significa que `jq` ejecuta el comando sobre la entrada principal; "Correct" exige igualdad exacta de salida en la entrada principal y en una segunda.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 1.5B Real v2 | 100,0% (3900/3900) | 100,0% (3900/3900) |

Preguntas reales (50 tareas de Stack Overflow, sin solapamiento con el entrenamiento):

| Modelo | Real-question valid | Real-question correct |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |
| Jqweave 1.5B Real v2 | 78,0% (39/50) | 38,0% (19/50) |

Validacion congelada independiente (49 tareas):

| Modelo | Frozen valid | Frozen correct |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |
| Jqweave 1.5B Real v2 | 59,2% (29/49) | 28,6% (14/49) |

Rendimiento en CPU (8 hilos, decodificacion determinista, generaciones cortas):

| Formato | Cold total | Warm median | Peak memory |
|---|---:|---:|---:|
| Transformers | 46,53 s | 2,72 s | 9,54 GiB |
| Q4_K_M GGUF / llama.cpp | 10,88 s | 0,63 s | 1,69 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el build Q4_K_M en llama.cpp reporta un pico de memoria de proceso de 1,69 GiB en CPU, y Transformers reporta 9,54 GiB de RSS.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano (1,5B), cabe en GPUs consumer con suficiente VRAM, aunque no se publican medidas en GPU.
- Cabe en consumer GPU: si, por tamano del modelo, aunque no se aportan cifras concretas de VRAM por GPU.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (mediante `Modelfile`), text-generation-inference (tag del repo) y endpoints compatibles.
- Latencia y throughput: en CPU con 8 hilos, mediana en caliente de 2,72 s con Transformers y 0,63 s con Q4_K_M en llama.cpp para peticiones cortas; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 1.5B Real v2 | 1,54B | no disponible | Generacion de `jq` verificada por ejecucion | apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | Generacion de codigo generalista | apache-2.0 | Hugging Face |
| Jqweave 0.5B | no disponible | no disponible | Generacion de `jq` (version menor) | no disponible | Hugging Face |

La comparacion directa con modelos generalistas no es significativa en tareas de `jq`: el modelo base Qwen2.5-Coder-1.5B-Instruct no se evalua en los conjuntos del autor, y Jqweave 0.5B es una variante anterior del mismo proyecto. No se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test sintetico (3900 filas) mide comportamiento en distribucion, no competencia general en el mundo real; el propio autor lo advierte.
- El conjunto de preguntas reales es pequeno (50 tareas) y de alta votacion en Stack Overflow, por lo que no es representativo de todo el uso de `jq`.
- La correccion exacta en preguntas reales es del 38,0% y en el conjunto congelado del 28,6%: el modelo falla con frecuencia fuera de distribucion.
- Solo soporta ingles como idioma de entrada.
- El contrato de salida es estricto (un comando desnudo); no se reparan Markdown ni explicaciones, lo que puede requerir postprocesado si el modelo se desvia.
- Riesgo de alucinacion en comandos `jq` no vistos en entrenamiento; la validez de ejecucion no garantiza la correccion semantica.
- La ejecucion automatica de comandos generados requiere la guarda de seguridad incluida; el modelo emite texto y no ejecuta nada por si mismo.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- No se publican datos sobre sesgos; al ser un modelo especializado en codigo, los sesgos relevantes serian los heredados del corpus de Qwen2.5-Coder.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-real-v2
- Dataset sintetico: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset real de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset congelado de validacion: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Demo en Spaces: https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
