# asterbraid/jqweave-1.5b-real-v2

## Resumen

Jqweave 1.5B Real v2 es un modelo de generación de texto especializado en traducir peticiones en inglés sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla el usuario independiente asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local sin conexión. El modelo resuelve un problema muy acotado: dado un JSON de ejemplo y una instrucción en lenguaje natural, devuelve un único comando `jq` sin explicaciones, Markdown ni nombre de fichero.

La relevancia de esta versión radica en que combina un tamaño reducido (1.543.714.304 parámetros, aproximadamente 1,5B) con un contrato de salida estricto y verificación de ejecución en el dataset de entrenamiento. Frente a la versión 1.5B original, la variante Real v2 incorpora ejemplos reales revisados procedentes de preguntas de Stack Overflow, lo que mejora sustancialmente la generalización fuera de la distribución sintética: pasa del 24,0% al 38,0% de acierto exacto en el conjunto de preguntas reales y del 20,4% al 28,6% en el conjunto congelado independiente.

El modelo se distribuye con licencia Apache-2.0, admite únicamente inglés y se ofrece tanto en safetensors como en GGUF cuantizado (Q4_K_M y Q8_0), lo que permite ejecutarlo en CPU con un consumo de memoria en torno a 1,69 GiB en el formato Q4_K_M. Es, por tanto, una herramienta de nicho para automatizar la construcción de filtros `jq` en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso una longitud maxima de secuencia de 1024 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en safetensors (BF16) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1,5B parámetros. Sobre esa base se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atención y MLP, y el adaptador se fusionó posteriormente en los pesos ordinarios de Transformers. El entrenamiento consistió en una única época con decaimiento coseno, tasa de aprendizaje 5e-05, tamaño de lote efectivo 64 y longitud máxima de secuencia 1024. La optimización se realizó en FP32 con AdamW no fusionado y norma máxima de gradiente 0,5, exportando finalmente en BF16.

Los datos combinan las 31.200 filas sintéticas de entrenamiento con 2.580 repeticiones de 215 ejemplos reales que cubren 174 tareas fuente revisadas. Cada comando de referencia del dataset fue ejecutado sobre dos entradas con jq 1.6, de modo que el entrenamiento está verificado por ejecución. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares petición/JSON/comando. La innovación principal no es arquitectónica sino de contrato de salida: el modelo debe emitir un único comando `jq` desnudo, sin nombre de fichero, tubería de shell, Markdown ni explicación, lo que simplifica su integración en pipelines automatizados.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON de entrada representativo.
- Salida con contrato estricto: un único comando `jq` sin Markdown, sin nombre de fichero y sin explicación.
- Verificación por ejecución: los comandos de referencia del dataset se validaron con jq 1.6 sobre dos entradas.
- Generación greedy determinista, adecuada para reproducibilidad en producción.
- Ejecución local y sin conexión, sin necesidad de clave de API para inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para una única transformación por petición.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Automatización de filtros en pipelines de datos: el modelo traduce una instrucción como "extrae el campo name" a `jq '.name'`, que se puede insertar directamente en scripts de procesamiento de JSON sin intervención manual.
- Asistentes para desarrolladores en editores o terminales: integrado en una CLI o extensión, convierte una petición en lenguaje natural en el comando `jq` que el usuario necesita, con la ventaja de que el contrato de salida evita tener que limpiar Markdown o explicaciones.
- Enriquecimiento de herramientas de observabilidad de logs: dado un registro JSON de ejemplo, el modelo genera el filtro `jq` para extraer o transformar campos concretos, lo que acelera la creación de consultas sobre logs estructurados.
- Generación de transformaciones en procesos ETL ligeros: en entornos donde no se quiere desplegar un motor completo, el modelo produce comandos `jq` que se ejecutan con la herramienta estándar y su guarda de seguridad incluida.
- Formación y documentación técnica: sirve para ilustrar cómo se construyen expresiones `jq` a partir de descripciones en inglés, con la ventaja de que cada salida es ejecutable y verificable.
- Despliegue en dispositivos con recursos limitados: con el GGUF Q4_K_M y un consumo pico de 1,69 GiB en CPU, puede ejecutarse en portátiles o servidores modestos para tareas puntuales de conversión de peticiones a comandos.
- Prototipado rápido de interfaces de consulta sobre JSON: permite construir un front-end que acepte lenguaje natural y devuelva un comando `jq` listo para ejecutar, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de generación greedy, una predicción por fila. "Válido" significa que `jq` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en la segunda.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 1.5B Real v2 | 100,0% (3900/3900) | 100,0% (3900/3900) |

| Modelo | Preguntas reales válido | Preguntas reales correcto |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |
| Jqweave 1.5B Real v2 | 78,0% (39/50) | 38,0% (19/50) |

| Modelo | Frozen válido | Frozen correcto |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |
| Jqweave 1.5B Real v2 | 59,2% (29/49) | 28,6% (14/49) |

Rendimiento en CPU con 8 hilos, cinco generaciones cortas idénticas y decodificación determinista:

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 46,53 s | 2,72 s | 9,54 GiB |
| Q4_K_M GGUF / llama.cpp | 10,88 s | 0,63 s | 1,69 GiB |

El conjunto de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, por lo que mide comportamiento en distribución y no competencia general en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la memoria pico medida en CPU es de 9,54 GiB con Transformers y de 1,69 GiB con Q4_K_M GGUF.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamaño (1,5B) cabe en GPU de consumo como RTX 4090, aunque no hay datos de rendimiento en GPU publicados.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en cuantización Q4_K_M; no se aportan cifras verificadas.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (`ollama create ... -f Modelfile`) y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: en CPU con 8 hilos, mediana en caliente de 2,72 s con Transformers y 0,63 s con Q4_K_M GGUF; son medidas de peticiones cortas, no un benchmark de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Jqweave 1.5B Real v2 | 1,54B | no disponible (entrenado a 1024) | Apache-2.0 | Hugging Face, GGUF, Ollama | Especializado en `jq`, 38,0% correcto en preguntas reales |
| Jqweave 1.5B Real | 1,54B | no disponible | Apache-2.0 | Hugging Face | Versión previa; 24,0% correcto en preguntas reales |
| Jqweave 0.5B | no disponible | no disponible | no disponible | Hugging Face | Menor tamaño; 10,0% correcto en preguntas reales |
| Jqweave 7B Real | no disponible | no disponible | no disponible | Hugging Face | Versión de mayor precisión y mayor memoria, según la model card |

No se dispone de datos de benchmarks de modelos generalistas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de test sintético mide comportamiento en distribución: 100% de acierto no implica competencia general en `jq` del mundo real.
- En preguntas reales de Stack Overflow el acierto exacto es del 38,0% y en el conjunto congelado del 28,6%, por lo que sigue fallando en más de la mitad de los casos fuera de distribución.
- La muestra de preguntas reales es pequeña (50 tareas) y de alto voto, y no es representativa de todo el uso de `jq`.
- Solo admite inglés; las peticiones en otros idiomas no están cubiertas.
- El contrato de salida exige un único comando `jq` sin Markdown ni explicación; no se reparan salidas con Markdown.
- Riesgo de alucinación en comandos `jq` no vistos durante el entrenamiento; se recomienda validar la ejecución antes de usar en producción.
- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Licencia Apache-2.0, que permite uso comercial; conviene revisar las condiciones de la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct, también Apache-2.0.
- El modelo está pensado para ejecución local y sin conexión; no se documentan garantías de seguridad más allá de la guarda incluida en la CLI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-real-v2
- Dataset sintético: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset congelado de validación: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Versión 7B: https://huggingface.co/asterbraid/jqweave-7b-real
- Demo: https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
