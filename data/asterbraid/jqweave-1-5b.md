# asterbraid/jqweave-1.5b

## Resumen

Jqweave 1.5B es un modelo de generacion de codigo especializado en traducir peticiones en ingles sobre procesamiento de JSON, junto con una muestra representativa de la entrada, a un unico comando `jq`. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para permitir inferencia local y offline sin claves de API.

El modelo aborda un nicho concreto: la sintaxis de `jq` es compacta pero dificil de recordar, y los modelos generalistas suelen producir comandos validos sintacticamente pero incorrectos semanticamente. Jqweave se entrena con datos generados por gramatica y verificados por ejecucion real con jq 1.6 sobre dos entradas distintas, lo que refuerza la correspondencia entre peticion y comando.

Con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), arquitectura transformer densa heredada de Qwen2.5, contexto de 32.768 tokens en el modelo base y licencia Apache-2.0, es relevante para desarrolladores que necesitan automatizar transformaciones de JSON en pipelines locales, herramientas CLI o agentes ligeros sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con fine-tune LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base (no verificado en la model card para este fine-tune) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; BF16 en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (datos de entrenamiento CC-BY-4.0) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y capas MLP con SwiGLU. Sobre esa base se aplico un LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atencion y MLP, que posteriormente se fusiono en los pesos finales. El entrenamiento uso 31.200 filas del dataset asterbraid/jqweave-data (con 3.900 filas de validacion), una sola epoca, decaimiento coseno, learning rate 5e-05, tamano de batch efectivo 64 y longitud maxima de secuencia 1024. La optimizacion se hizo en FP32 con AdamW no fusionado y norma maxima de gradiente 0,5, exportando finalmente en BF16.

La innovacion principal no esta en la arquitectura sino en el pipeline de datos: cada comando de referencia del dataset fue ejecutado con jq 1.6 sobre dos entradas distintas, lo que garantiza que las etiquetas de entrenamiento son ejecutables y semanticamente correctas. El modelo emite un contrato de salida estricto: un unico comando `jq` sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicacion.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y una muestra de JSON de entrada.
- Transformaciones de campos, filtrado, seleccion, agregacion y manipulacion de estructuras JSON dentro del subconjunto cubierto por las 39 familias de tareas del dataset.
- Salida en formato de contrato estricto (comando desnudo, sin adornos), lo que facilita su integracion en pipelines automatizados.
- Inferencia local y offline sin dependencia de API, con builds GGUF para llama.cpp y Ollama.
- Ejecucion opcional verificada mediante `jqweave.execution.run_jq`, que aplica limites de CPU, memoria, tamano de fichero y tiempo de reloj.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de transformaciones JSON en scripts de CI/CD: el modelo genera el comando `jq` que un pipeline aplica sobre artefactos de build o informes de test, eliminando la necesidad de escribir filtros a mano para cada formato.
- Herramientas CLI para desarrolladores: integrado en un wrapper de terminal que acepta una peticion en lenguaje natural y devuelve el comando listo para ejecutar con la guarda de seguridad incluida.
- Procesamiento de respuestas de API en produccion: dado un JSON de respuesta y una peticion como "extrae el campo status", el modelo produce el filtro que alimenta un paso posterior del pipeline.
- Limpieza y normalizacion de datos en tareas ETL ligeras: extraccion de campos anidados, renombrado de claves o filtrado de registros antes de cargarlos en un almacen.
- Asistencia en notebooks y entornos de analisis: el modelo sugiere el comando `jq` adecuado mientras el analista inspecciona un JSON desconocido, reduciendo el tiempo de iteracion.
- Generacion de documentacion tecnica reproducible: a partir de pares peticion/JSON de ejemplo, se generan comandos verificados que se incorporan como ejemplos ejecutables en guias internas.
- Educacion y formacion: sirve como referencia para ensenar la sintaxis de `jq` mostrando la traduccion directa desde una descripcion en ingles a un comando ejecutable.

## Benchmarks y rendimiento

Resultados publicados por el autor. "Valido" significa que `jq` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la secundaria. Generacion greedy, una prediccion por fila.

| Modelo | Test valido | Test correcto | Preguntas reales valido | Preguntas reales correcto |
|---|---:|---:|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 100,0% (3900/3900) | 100,0% (3900/3900) | 62,0% (31/50) | 12,0% (6/50) |

El conjunto de test sintetico procede de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos, por lo que mide comportamiento en distribucion y no competencia general en el mundo real. El conjunto de preguntas reales consta de 50 tareas derivadas de preguntas de Stack Overflow, sin solapamiento de entrada ni de pares peticion/comando con los datos sinteticos, y fue reservado del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada con Q8_0: alrededor de 1,7 GB de pesos; con Q4_K_M, alrededor de 1,0 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 ofrecen margen amplio para batcheo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: Transformers, text-generation-inference, llama.cpp (`llama-server -m jqweave-1.5b.Q4_K_M.gguf`), Ollama (`ollama create jqweave-1.5b -f Modelfile`), vLLM (compatible con pesos safetensors de Qwen2) y el CLI incluido en el repositorio.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. El build Q4_K_M supero una prueba de humo real con `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 1.5B | 1,54 B | 32.768 (base) | Generacion de `jq` verificada por ejecucion | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 | Codigo generalista | Apache-2.0 | Hugging Face |
| Jqweave 0.5B | no disponible | no disponible | Generacion de `jq` (misma familia) | Apache-2.0 | Hugging Face |

La comparacion directa con modelos generalistas en la tarea especifica de `jq` no esta disponible en la informacion proporcionada; el autor solo publica resultados frente a Jqweave 0.5B.

## Limitaciones y advertencias

- Solo ingles: las peticiones deben formularse en ingles.
- Solo entrada unica: no admite nombres de fichero, modulos, acceso al entorno ni entradas adicionales.
- El conjunto de test sintetico esta en distribucion y no establece precision general en el mundo real; en preguntas reales de Stack Overflow el acierto exacto cae al 12%.
- Sensibilidad al fraseo: la salida puede variar con la formulacion de la peticion; conviene ser explicito con operaciones, campos y valores.
- Riesgo de comando valido pero semanticamente incorrecto: la guarda de ejecucion valida la sintaxis y el aislamiento, no la intencion.
- Riesgo de alucinacion en peticiones fuera de las 39 familias de tareas del dataset.
- No soporta tool calling, agentes, vision ni audio.
- La licencia Apache-2.0 permite uso comercial de codigo y pesos; los datos de entrenamiento son CC-BY-4.0 y requieren atribucion a Asterbraid al redistribuirlos.
- Revisar siempre los comandos generados antes de ejecutarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
