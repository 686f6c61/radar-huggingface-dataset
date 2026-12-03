# asterbraid/jqweave-3b-real

## Resumen

Jqweave 3B Real es un modelo de generacion de codigo especializado en traducir peticiones en ingles sobre procesamiento de JSON, junto con un ejemplo de entrada, a un comando `jq` ejecutable. Lo desarrolla el autor independiente asterbraid y es un ajuste fino LoRA de Qwen/Qwen2.5-Coder-3B-Instruct, fusionado en pesos estandar de Transformers para inferencia local y sin conexion. Resuelve un problema muy concreto: escribir expresiones `jq` correctas es propenso a errores, y este modelo convierte lenguaje natural en el comando exacto, con un contrato de salida estricto (un unico comando sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicacion).

El modelo tiene 3.085.938.688 parametros (aproximadamente 3B) y hereda la arquitectura transformer decoder-only de Qwen2.5-Coder. Se distribuye bajo licencia Apache-2.0, con pesos en safetensors y builds GGUF (Q4_K_M y Q8_0), lo que permite ejecucion en CPU y en GPU de consumo. Su relevancia actual radica en que demuestra un patron de especializacion estrecha con verificacion de ejecucion: cada comando de referencia del dataset se ejecuto con jq 1.6 sobre dos entradas, y la evaluacion mide tanto validez sintactica como igualdad exacta de salida.

La model card reporta un 100% de validez y correccion en su split de test sintetico (3900/3900), aunque el propio autor advierte que mide comportamiento in-distribution. En preguntas reales de Stack Overflow el modelo alcanza un 80% de validez y un 36% de correccion, y en un conjunto congelado independiente, un 67,3% de validez y un 36,7% de correccion. Son cifras honestas que reflejan el salto entre datos generados y uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), ajuste fino LoRA fusionado |
| Parametros totales | 3.085.938.688 (aproximadamente 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con longitud maxima de secuencia de 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en safetensors (BF16 en exportacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de aproximadamente 3B parametros. Sobre esa base se aplico un ajuste fino LoRA de rango 32, alpha 64 y dropout 0.05, dirigido a las proyecciones de atencion y MLP, con el adaptador fusionado posteriormente en los pesos ordinarios. El entrenamiento uso una epoca con decaimiento coseno, tasa de aprendizaje 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia de 1024, con optimizacion en FP32 para estabilidad numerica, exportacion en BF16, AdamW no fusionado y norma maxima de gradiente de 0.5.

Los datos combinan 31.200 filas sinteticas de entrenamiento con 2.580 repeticiones de 215 ejemplos reales que cubren 174 tareas fuente revisadas. Cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de ahi la etiqueta "execution-verified". La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del contrato de salida y en el pipeline de verificacion por ejecucion, que reduce el ruido de etiquetas y permite medir correccion exacta en lugar de solo similitud textual.

## Capacidades

- Generacion de comandos `jq` a partir de una peticion en ingles y un JSON de ejemplo.
- Salida restringida a un unico comando `jq` desnudo, sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicacion.
- Razonamiento sobre estructuras JSON: extraccion de campos, filtrado, transformacion, agregacion y seleccion condicional segun las tareas del dataset.
- Generacion de codigo en el dominio especifico de `jq`; no es un modelo de codigo generalista.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contrato de salida es de un solo comando.
- Capacidades multilingues: solo ingles.
- Capacidad especial: integracion con CLI propia (`jqweave`) y modo `--run` que ejecuta el comando generado con una guarda de seguridad incluida.
- Despliegue en Ollama mediante Modelfile y en llama.cpp con `llama-server`.

## Casos de uso

- Automatizacion de pipelines de datos: dado un JSON de muestra y una peticion como "extrae el campo name", el modelo genera el comando `jq` que se inserta directamente en un script de procesamiento por lotes, sin intervencion manual.
- Asistentes para analistas de datos: un analista sin dominio de `jq` describe lo que quiere hacer con un JSON y obtiene el comando listo para ejecutar, reduciendo la curva de aprendizaje de la herramienta.
- Generacion de transformaciones en ETL: en un pipeline que procesa registros JSON heterogeneos, el modelo produce filtros y proyecciones que se validan antes de aplicarse a produccion.
- Herramientas de desarrollo integradas: un plugin de editor o una CLI que convierte una seleccion de JSON y una instruccion en un comando `jq` ejecutable, con validacion previa mediante ejecucion.
- Soporte y respuesta a preguntas tecnicas: generar el comando `jq` que responde a preguntas frecuentes de foros, partiendo de la pregunta y de un ejemplo de datos, como demuestra su evaluacion sobre Stack Overflow.
- Procesamiento local y sin conexion: al ejecutarse con llama.cpp u Ollama en CPU (Q4_K_M con unos 3,25 GiB de memoria pico), encaja en entornos air-gapped o con requisitos de privacidad donde no se permite enviar datos a una API.
- Automatizacion de tareas de limpieza de JSON: extraer, renombrar o eliminar campos sensibles de registros antes de almacenarlos, usando el modo `--run` con la guarda de seguridad incluida.

## Benchmarks y rendimiento

Resultados de la model card. "Valido" significa que el comando se ejecuta con `jq`; "correcto" exige igualdad exacta de salida en la entrada primaria y en una segunda entrada.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 3B Real | 100,0% (3900/3900) | 100,0% (3900/3900) |

| Modelo | Preguntas reales valido | Preguntas reales correcto |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |
| Jqweave 1.5B Real v2 | 78,0% (39/50) | 38,0% (19/50) |
| Jqweave 3B Real | 80,0% (40/50) | 36,0% (18/50) |

| Modelo | Frozen valido | Frozen correcto |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |
| Jqweave 1.5B Real v2 | 59,2% (29/49) | 28,6% (14/49) |
| Jqweave 3B Real | 67,3% (33/49) | 36,7% (18/49) |

Rendimiento en CPU medido con 8 hilos, cinco generaciones cortas identicas y decodificacion determinista:

| Formato | Total en frio | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 83,22 s | 4,50 s | 18,16 GiB |
| Q4_K_M GGUF / llama.cpp | 9,07 s | 1,23 s | 3,25 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp commit 5b1ba66. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el build Q4_K_M en llama.cpp reporta 3,25 GiB de memoria pico de proceso en CPU, y los pesos completos en Transformers requieren unos 18,16 GiB de RSS en la medicion del autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano (3B), cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo en cuantizacion de 4 bits.
- GPU de consumo: si, cabe en tarjetas consumer con 8 GB o mas en Q4_K_M; en BF16 requiere aproximadamente 6-7 GB solo para pesos, mas overhead de contexto.
- Opciones de despliegue: Transformers (con el paquete `jqweave`), llama.cpp (`llama-server`), Ollama (Modelfile incluido) y text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput: en CPU con 8 hilos, mediana en caliente de 4,50 s con Transformers y 1,23 s con Q4_K_M en llama.cpp para generaciones cortas. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 3B Real | 3,09B | no disponible | Generacion de comandos `jq` verificados por ejecucion | apache-2.0 | Hugging Face, GGUF, Ollama |
| Jqweave 1.5B Real v2 | no disponible | no disponible | Misma tarea, menor tamano | no disponible | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | no disponible | Codigo generalista | apache-2.0 | Hugging Face |
| Jqweave 0.5B | no disponible | no disponible | Misma tarea, minimo tamano | no disponible | Hugging Face |

La comparativa directa con modelos generalistas no es significativa: Jqweave esta especializado en una unica tarea y su base Qwen2.5-Coder-3B-Instruct no esta optimizada para el contrato de salida estricto de `jq`. No se dispone de datos de benchmarks de alternativas generalistas en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El 100% de acierto en test sintetico mide comportamiento in-distribution sobre las mismas 39 familias de tareas que el entrenamiento, no competencia general en el mundo real.
- En preguntas reales de Stack Overflow la correccion exacta baja al 36% (18/50) y en el conjunto congelado al 36,7% (18/49); la validez sintactica es del 80% y 67,3% respectivamente.
- El conjunto de preguntas reales es pequeno (50 tareas) y de alta votacion, por lo que no es representativo de todo el uso de `jq`.
- Solo soporta ingles; las peticiones en otros idiomas no estan cubiertas.
- Riesgo de alucinacion en comandos `jq` fuera de las familias de tareas vistas en entrenamiento; el contrato de salida no repara Markdown ni corrige comandos invalidos.
- El modelo solo emite texto; la ejecucion la realizan la CLI o el Space, que incluyen una guarda de seguridad. Ejecutar comandos generados sin validacion previa es riesgoso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- No hay datos publicados sobre sesgos especificos del ajuste fino.
- El contexto maximo de inferencia no se documenta; el entrenamiento uso secuencias de hasta 1024 tokens, lo que limita entradas JSON largas.
- El modelo no es un generador de codigo generalista: fuera del dominio `jq` su utilidad es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-3b-real
- Dataset sintetico: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset de preguntas congeladas: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Demo en Space: https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
