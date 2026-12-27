# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit es una conversion al formato MLX de un ajuste fino del modelo Qwen4-35B-A3B de Qwen, especializado en tareas de programacion y depuracion mediante trazas destiladas de un flujo de trabajo denominado "Fable 5". El modelo resultante mantiene la arquitectura MoE del base, con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora el conocimiento del conjunto de datos DSFFGFG456/fable-5-coding-and-debugging-traces mediante un LoRA nativo BF16 de una epoca (r=32, alfa=32) fusionado en los pesos originales.

La variante publicada por kane-mar aplica cuantizacion de 3 bits en modo afín con group_size=64, lo que da un promedio real de 3,505 bits por peso y un tamano de 23 GB en safetensors MLX. Esta pensada para ejecutarse en Apple Silicon con 36 GB de memoria unificada, como un Mac Studio o MacBook Pro con M4 Max. La relevancia actual reside en que permite desplegar localmente un modelo de codigo de 35B con 3B activos en hardware de consumo Apple, algo imposible con las variantes de 4 y 8 bits, que requieren 48 GB y 64 GB respectivamente.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base y del ajuste fino original, y su uso esta orientado a generacion de texto y asistencia en programacion dentro del ecosistema mlx-lm. No cuenta con descargas ni "likes" en el momento de la consulta y su creador es un tercero que solo realiza la conversion de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (attention + GatedDeltaNet + shared expert) |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (se recomienda ventana de 8k tokens para 36 GB) |
| Tipos de cuantizacion | 3-bit, group_size=64, bits=3, mode=affine (3,505 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura combina attention con GatedDeltaNet y un shared expert, e incluye una tabla PLE n-gram de 20.500 millones de valores que MLX carga de forma eager en memoria unificada, lo que condiciona los requisitos de RAM. Sobre esa base se aplico un LoRA nativo BF16 de una epoca (r=32, alfa=32) entrenado con el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que posteriormente se fusiono en los pesos originales. La conversion final solo modifica el formato de serializacion, de safetensors BF16 a safetensors cuantizados MLX, sin reentrenar pesos adicionales.

El procedimiento completo de construccion (fusion LoRA, conversion a MLX y cuantizacion) esta documentado en el repositorio de la variante de 4 bits. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y asistencia en programacion, con enfasis en escritura y depuracion de codigo segun las trazas de destilacion.
- Razonamiento en multiples pasos para tareas de debugging y analisis de errores.
- Integracion en flujos de trabajo locales via mlx-lm, tanto por linea de comandos como mediante el servidor compatible con la API de OpenAI (mlx_lm.server).
- Ejecucion en Apple Silicon con optimizacion MoE de 3B activos por token.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, modo thinking y capacidades de vision o audio: no se documentan en la informacion disponible.

## Casos de uso

- Asistente local de programacion en Mac: el modelo puede generar y revisar codigo directamente en un Mac con 36 GB de memoria unificada, sin depender de servicios en la nube, usando la ventana recomendada de 8k tokens para mantener suficiente margen.
- Depuracion guiada de errores: aprovecha las trazas de debugging del dataset de destilacion para proponer diagnosticos y parches sobre fallos reportados en proyectos locales.
- Revision de codigo en pipelines offline: integrado mediante mlx_lm.server, puede exponerse como endpoint OpenAI-compatible para herramientas de analisis estatico o revision automatica en entornos sin conexion.
- Prototipado rapido en entornos de desarrollo: la API de Python de mlx-lm permite invocar generaciones dentro de notebooks y scripts de desarrollo para asistencia en tareas de codificacion.
- Aprendizaje y docencia: al ejecutarse en hardware de consumo Apple, sirve como entorno didactico para experimentar con modelos MoE y cuantizacion 3-bit sin infraestructura GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: las variantes de 3, 4 y 8 bits del mismo ajuste permiten comparar calidad y requisitos de memoria en el mismo hardware, con la 3-bit como punto extremo.
- Generacion de pruebas unitarias y refactorizaciones locales: con un prompt acotado a 8k tokens, puede generar tests y sugerir simplificaciones sobre funciones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 23 GB de pesos en formato MLX safetensors; se recomienda 36 GB de memoria unificada en Apple Silicon. En carga real se observan aproximadamente 9 GB de swap en un M4 Max de 36 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB (Mac Studio o MacBook Pro con M4 Max verificado). Para la variante de 4 bits se requieren 48 GB o mas; para la de 8 bits, 64 GB o mas.
- GPU de consumo: cabe en Apple Silicon de 36 GB con poco margen; no esta pensado para GPUs NVIDIA discretas por su formato MLX.
- Opciones de despliegue: mlx-lm (reciente desde git main, incluye el modulo de arquitectura qwen4_exp) y mlx_lm.server para endpoint compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles. Se recomienda limitar el contexto a 8k tokens para evitar presion de memoria.
- Nota de memoria: la tabla PLE n-gram de 20.500 millones de valores se carga de forma eager en memoria unificada, a diferencia de llama.cpp, que puede descargarla a RAM del sistema con la opcion --ple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Requisitos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit (este) | 35B totales, 3B activos | no disponible (recomendado 8k) | MLX safetensors 3-bit | Apache 2.0 | ~36 GB Apple Silicon |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit | 35B totales, 3B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | ~48 GB+ |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit | 35B totales, 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | ~64 GB+ |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales, 3B activos | no disponible | GGUF | Apache 2.0 | no disponible (GGUF con soporte --ple) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits puede degradar la calidad frente a las variantes de 4 y 8 bits; es la opcion menos precisa del conjunto.
- La memoria es muy ajustada en 36 GB: se observan unos 9 GB de swap bajo carga, lo que implica riesgo de lentitud y de fallos con contextos largos.
- La tabla PLE n-gram se carga eager en memoria unificada en MLX, lo que incrementa el consumo frente a soluciones GGUF con offload.
- No se documentan idiomas soportados ni evaluaciones multilingues; no se puede asumir buen rendimiento fuera del ingles o del castellano sin verificar.
- No hay benchmarks publicados, por lo que no es posible comparar su calidad de codigo con metricas objetivas.
- Riesgo de alucinacion y sesgos: no se documenta informacion especifica, pero son riesgos generales de los modelos de lenguaje; verificar el codigo generado antes de llevarlo a produccion.
- Requiere una version reciente de mlx-lm desde git main con el modulo qwen4_exp; versiones estables anteriores pueden no cargar el modelo.
- Aunque la licencia Apache 2.0 permite uso comercial, el origen del ajuste fino y del dataset es un tercero; conviene revisar las condiciones de esas fuentes antes de un despliegue comercial.
- Modelo sin adopcion registrada (0 descargas y 0 likes) en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste fino original (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Variante 4-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit
- Variante 8-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit
- Receta de construccion (BUILD.md): https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit/blob/main/BUILD.md
- Dataset de destilacion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
