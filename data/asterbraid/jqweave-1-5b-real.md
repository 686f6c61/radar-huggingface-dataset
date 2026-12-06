# asterbraid/jqweave-1.5b-real

## Resumen

Jqweave 1.5B Real es un modelo de generación de texto especializado en traducir peticiones en inglés sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla el usuario independiente asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para permitir inferencia local y offline sin claves de API.

El modelo resuelve un problema muy acotado: dado un enunciado en lenguaje natural y un JSON de ejemplo, emite un único comando `jq` desnudo, sin nombre de fichero, sin tubería de shell, sin Markdown ni explicación. Con 1.543.714.304 parámetros y una licencia Apache-2.0, se posiciona como la opción de baja memoria frente a su hermano mayor de 7B, y su relevancia actual radica en que ofrece un contrato de salida estricto y verificado por ejecución, algo poco habitual en modelos de este tamaño.

La arquitectura subyacente es la de Qwen2.5-Coder (transformer decoder-only), con una ventana de contexto heredada del modelo base. El entrenamiento se apoya en datos sintéticos y en un pequeño conjunto de ejemplos reales, y el autor publica evaluaciones separadas para comportamiento en distribución, generalización a preguntas reales de Stack Overflow y una validación congelada independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; safetensors BF16 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only, y se ajusta mediante LoRA de rango 32, alpha 64 y dropout 0.05, aplicado a las proyecciones de atención y MLP. Tras el entrenamiento el adaptador se fusiona en los pesos ordinarios. El schedule es de una época con decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024. La optimización se hizo en FP32 por estabilidad numérica con AdamW no fusionado y norma máxima de gradiente 0.5, exportando finalmente en BF16.

Los datos de entrenamiento combinan las 31.200 filas sintéticas del dataset jqweave-data con 996 repeticiones de 83 ejemplos reales provenientes de preguntas de origen disjunto (jqweave-real-train-data). Cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de modo que las etiquetas están verificadas por ejecución. No se menciona RLHF ni DPO en la información disponible; el ajuste es supervisado sobre pares petición/JSON/comando.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON representativo de entrada.
- Contrato de salida estricto: un único comando desnudo, sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicación.
- Generación de código orientada a transformación y consulta de JSON (selección de campos, filtrado, agregación, según las 39 familias de tareas del dataset).
- Ejecución opcional mediante el CLI incluido, que usa `jqweave.execution.run_jq` y acepta solo `jq` sobre stdin/stdout con una guarda de seguridad.
- Inferencia local y offline sin clave de API.
- Soporte de despliegue vía Transformers, llama.cpp y Ollama.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de pipelines de datos JSON: el modelo traduce una petición como "extrae el valor del campo name" a `jq '.name'`, que se puede insertar en un script de procesamiento por lotes sin intervención humana.
- Asistente integrado en herramientas de línea de comandos: un CLI puede invocar el modelo para sugerir el comando `jq` adecuado a partir de una muestra del JSON del usuario, manteniendo la ejecución bajo la guarda de seguridad incluida.
- Generación de transformaciones en ETL: dado un registro de ejemplo, el modelo produce el filtro `jq` que normaliza o selecciona campos antes de cargar en un almacén de datos.
- Soporte a analistas no técnicos: interface web o bot que convierte preguntas en lenguaje natural sobre un JSON en el comando `jq` correspondiente, con validación previa por ejecución.
- Testing y documentación de esquemas JSON: generación automática de comandos de consulta de ejemplo para suites de pruebas o para ejemplos de documentación de APIs.
- Despliegue en entornos con recursos limitados: con el build Q4_K_M, el modelo corre en CPU con un consumo pico de 1,68 GiB y una mediana en caliente de 0,62 s por generación corta, lo que permite usarlo en portátiles o contenedores pequeños.
- Preprocesado en pipelines de CI/CD: validar que un JSON de configuración cumple una condición mediante un comando `jq` generado y ejecutado en el propio job.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Válido" significa que `jq` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la secundaria.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 1.5B Real | 100,0% (3900/3900) | 100,0% (3900/3900) |

El test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución.

Generalización a preguntas reales (50 tareas revisadas manualmente de preguntas únicas de Stack Overflow, sin solapamiento con los datos sintéticos):

| Modelo | Válido | Correcto |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |

Validación congelada independiente (49 tareas de preguntas fuente nuevas):

| Modelo | Válido | Correcto |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |

Rendimiento en CPU con 8 hilos, cinco generaciones cortas idénticas y decodificación determinista:

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 50,90 s | 4,70 s | 9,53 GiB |
| Q4_K_M GGUF / llama.cpp | 9,99 s | 0,62 s | 1,68 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3 GB solo para pesos, más overhead de activaciones y caché KV; el consumo medido en CPU con Transformers fue de 9,53 GiB de RSS.
- Build Q4_K_M GGUF: 1,68 GiB de memoria pico medida, apto para CPU y para GPUs de consumo con 2-4 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; en A100/H100 el modelo queda sobredimensionado para el hardware.
- Cabe en GPU consumer: sí, tanto en BF16 como en cuantización GGUF.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m ... --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-1.5b-real -f Modelfile`) y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia medida en CPU: mediana en caliente de 0,62 s con Q4_K_M frente a 4,70 s con Transformers; no se han publicado cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Correcto en preguntas reales | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Jqweave 1.5B Real | 1,54B | no disponible | 24,0% (12/50) | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Jqweave 1.5B (versión previa) | 1,54B | no disponible | 12,0% (6/50) | Apache-2.0 | Hugging Face |
| Jqweave 0.5B | no disponible | no disponible | 10,0% (5/50) | no disponible | Hugging Face |
| Jqweave 7B Real | 7B (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

La comparación con modelos de propósito general de tamaño similar (por ejemplo, Qwen2.5-Coder-1.5B-Instruct sin ajustar) no está disponible en la información proporcionada; el modelo base no aparece evaluado en las tablas del autor.

## Limitaciones y advertencias

- El 100% de acierto en el test sintético mide comportamiento en distribución sobre 39 familias de tareas; no implica competencia general en `jq`.
- En preguntas reales de Stack Overflow el modelo acierta solo el 24% de los casos (12/50), y en la validación congelada el 20,4% (10/49); el rendimiento fuera de distribución es bajo.
- El conjunto de preguntas reales es pequeño (50 tareas de alta votación) y el propio autor advierte que no es representativo de todo el uso de `jq`.
- El modelo solo declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en comandos `jq` sintácticamente plausibles pero semánticamente incorrectos; por eso el CLI ejecuta con una guarda de seguridad que acepta solo `jq` sobre stdin/stdout.
- El contrato de salida exige un comando desnudo; el modelo no está pensado para explicar, razonar en varios pasos ni mantener conversaciones multi-turno.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de la guarda de ejecución.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la corrección de los comandos generados en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-real
- Dataset sintético: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset de validación congelada: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Modelo hermano de 7B: https://huggingface.co/asterbraid/jqweave-7b-real
- Demo en Spaces: https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
