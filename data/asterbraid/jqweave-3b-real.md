# asterbraid/jqweave-3b-real

## Resumen

Jqweave 3B Real es un modelo de generación de código especializado en traducir peticiones en inglés sobre procesamiento de JSON a comandos `jq`. Lo desarrolla el autor independiente asterbraid como un fine-tune LoRA de Qwen/Qwen2.5-Coder-3B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para permitir inferencia local y offline sin claves de API. El modelo resuelve un problema muy concreto: dada una descripción en lenguaje natural y una muestra representativa del JSON de entrada, producir un único comando `jq` ejecutable, sin nombre de fichero, sin tuberías de shell, sin Markdown ni explicaciones.

Con 3.085.938.688 parámetros (aproximadamente 3B), se posiciona como la opción de bajo consumo de memoria dentro de la familia Jqweave, que también incluye variantes de 0.5B, 1.5B y un modelo superior de 7B. Su relevancia actual radica en que combina un tamaño que cabe en hardware de consumo con un entrenamiento orientado a la verificación de ejecución: cada comando de referencia del dataset fue ejecutado con jq 1.6 sobre dos entradas distintas, lo que permite reportar métricas de validez y corrección exacta en lugar de similitud textual.

La arquitectura subyacente es la de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only, y el modelo hereda su ventana de contexto y su tokenizador. La licencia Apache-2.0 facilita su integración en productos comerciales, y la disponibilidad de pesos en safetensors y GGUF, junto con un Modelfile para Ollama, lo hace desplegable tanto en servidores como en portátiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-3B-Instruct) con fine-tune LoRA fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2.5, y se especializa mediante un fine-tune LoRA de rango 32 y alpha 64, con dropout 0.05, aplicado a las proyecciones de atención y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos base, de modo que el resultado es un checkpoint ordinario de Transformers sin dependencia de PEFT en inferencia. El entrenamiento usó FP32 para estabilidad numérica, exportación final en BF16, AdamW no fusionado y recorte de norma de gradiente a 0.5, con una época, decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024.

Los datos combinan las 31.200 filas sintéticas de entrenamiento con 2.580 repeticiones de 215 ejemplos de entrenamiento real, que cubren 174 tareas fuente revisadas. La innovación técnica principal no está en la arquitectura, sino en el proceso de verificación: cada comando de referencia del dataset se ejecutó con jq 1.6 sobre dos entradas, de manera que las métricas distinguen entre comandos válidos (que jq ejecuta) y comandos correctos (cuya salida coincide exactamente con la esperada en ambas entradas). El contrato de salida es estricto: un único comando `jq` desnudo, sin reparación de Markdown.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y una muestra de JSON de entrada.
- Salida con contrato estricto: un solo comando sin nombre de fichero, sin pipeline de shell, sin Markdown ni explicación.
- Cobertura de 39 familias de tareas sintéticas en el split de test (selección de campos, filtrado, agregación y otras transformaciones sobre JSON).
- Ejecución verificada: los comandos generados pueden ejecutarse directamente con jq, y el repositorio incluye un guardia de seguridad para el modo `--run`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para una única transformación por petición.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: inferencia local y offline sin API key; despliegue vía Transformers, llama.cpp, Ollama y text-generation-inference.

## Casos de uso

- Automatización de pipelines de datos: el modelo traduce una petición como "extrae el campo name" a `jq '.name'`, que se puede insertar en scripts de procesamiento de logs o respuestas de API sin escribir la expresión a mano.
- Herramientas de línea de comandos para desarrolladores: integrado en un CLI que lee JSON por stdin y devuelve el comando `jq`, reduce la curva de aprendizaje de jq para equipos que trabajan con JSON a diario.
- Asistentes de documentación técnica: generar ejemplos de comandos `jq` a partir de descripciones en inglés para guías y tutoriales, con la ventaja de que la salida es ejecutable y verificable.
- Enriquecimiento de editores y plugins: un plugin de IDE podría sugerir el comando `jq` adecuado mientras el usuario describe la transformación que necesita sobre un JSON de ejemplo.
- Procesamiento de datos en entornos air-gapped: al no requerir API key y poder ejecutarse con llama.cpp u Ollama, encaja en infraestructuras sin acceso a internet donde se manipulan ficheros JSON sensibles.
- Formación y onboarding: servir como herramienta de aprendizaje de jq mostrando el comando equivalente a una petición en lenguaje natural, con la posibilidad de ejecutarlo inmediatamente gracias al guardia de seguridad incluido.
- Generación de transformaciones en sistemas de integración: dado un JSON de ejemplo de una API, producir el filtro `jq` que extrae los campos relevantes para un ETL, con validación automática de que el comando se ejecuta correctamente.

## Benchmarks y rendimiento

Resultados de generación greedy, una predicción por fila. "Válido" significa que jq ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en una segunda entrada.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 3B Real | 100,0% (3900/3900) | 100,0% (3900/3900) |

El split de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento in-distribution, no competencia general en el mundo real.

Generalización a preguntas reales (50 tareas revisadas manualmente de preguntas de Stack Overflow, sin solapamiento con los datos sintéticos):

| Modelo | Preguntas reales válidas | Preguntas reales correctas |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |
| Jqweave 1.5B Real v2 | 78,0% (39/50) | 38,0% (19/50) |
| Jqweave 3B Real | 80,0% (40/50) | 36,0% (18/50) |

Validación independiente congelada (49 tareas de preguntas fuente nuevas, disjuntas del entrenamiento y del benchmark de desarrollo):

| Modelo | Frozen válido | Frozen correcto |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |
| Jqweave 1.5B Real v2 | 59,2% (29/49) | 28,6% (14/49) |
| Jqweave 3B Real | 67,3% (33/49) | 36,7% (18/49) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista; la columna fría incluye inicialización del modelo pero no descargas de red; memoria pico es RSS del proceso):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 83,22 s | 4,50 s | 18,16 GiB |
| Q4_K_M GGUF / llama.cpp | 9,07 s | 1,23 s | 3,25 GiB |

Entorno medido: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `5b1ba66b59ef0e53d614ef525e6c1541855d3ca2`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6-7 GB solo para pesos, más overhead de activaciones y caché KV; el proceso en CPU con Transformers reportó 18,16 GiB de RSS pico.
- GGUF Q4_K_M: memoria pico medida de 3,25 GiB en CPU con llama.cpp, lo que lo hace apto para portátiles y equipos sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) para BF16; con Q4_K_M basta con 4-6 GB de VRAM, por lo que también cabe en GPUs de gama de entrada e incluso en iGPU con memoria unificada.
- Cabe en GPU consumer: sí, tanto en BF16 (8 GB o más) como en Q4_K_M (4-6 GB).
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m jqweave-3b-real.Q4_K_M.gguf`), Ollama (`ollama create jqweave-3b-real -f Modelfile`), text-generation-inference y endpoints compatibles.
- Latencia y throughput: en CPU con 8 hilos y Q4_K_M, mediana en caliente de 1,23 s por generación corta; con Transformers en CPU, 4,50 s. No se han publicado medidas en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test válido/correcto | Preguntas reales válido/correcto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jqweave 3B Real | ~3,09B | no disponible | 100,0% / 100,0% | 80,0% / 36,0% | Apache-2.0 | HF, GGUF, Ollama |
| Jqweave 1.5B Real v2 | ~1,5B | no disponible | no disponible | 78,0% / 38,0% | Apache-2.0 | HF |
| Jqweave 0.5B | ~0,5B | no disponible | 100,0% / 100,0% | 54,0% / 10,0% | Apache-2.0 | HF |
| Jqweave 7B Real | ~7B | no disponible | no disponible | no disponible | Apache-2.0 | HF |

El modelo superior de la familia, Jqweave 7B Real, se presenta como la versión de mayor precisión, mientras que el 3B se mantiene como la opción de menor memoria. No se dispone de datos de benchmarks de modelos de propósito general comparables en la información proporcionada.

## Limitaciones y advertencias

- El 100% de acierto en el test sintético mide comportamiento in-distribution sobre 39 familias de tareas generadas por gramática; no implica competencia general en jq ni en el mundo real.
- En preguntas reales de Stack Overflow el modelo acierta el 36,0% de forma exacta (18/50) y produce comandos válidos en el 80,0% de los casos; en la validación congelada, 36,7% correctos (18/49) y 67,3% válidos (33/49). El fallo más frecuente es un comando ejecutable pero con salida incorrecta.
- Las muestras de evaluación son pequeñas (50 y 49 tareas) y de alto voto, por lo que no son representativas de todo el uso de jq.
- El modelo solo entiende peticiones en inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: puede generar comandos `jq` sintácticamente válidos que no producen la salida esperada, especialmente en transformaciones complejas fuera de las familias entrenadas.
- El contrato de salida exige un comando desnudo; el modelo no está pensado para explicar el comando ni para integrarse en pipelines de shell de varios pasos.
- No se han publicado datos sobre sesgos, tool calling, razonamiento multi-paso ni longitud de contexto efectiva.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-3B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; conviene revisar igualmente los términos del modelo base.
- Para producción, es recomendable validar cada comando generado ejecutándolo sobre entradas de prueba antes de aplicarlo a datos reales, y usar el guardia de seguridad incluido en el repositorio en el modo `--run`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-3b-real
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset sintético: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset de validación congelada: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-demo
- Versión superior: https://huggingface.co/asterbraid/jqweave-7b-real
