# ciselor59/Olala-v1.0-mini-7A1B-Ciselor-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje conversacional desarrollado por OVHai LLM (la iniciativa de IA open source de OVHcloud, la empresa francesa de cloud) y publicado bajo licencia Apache 2.0. Se distribuye en formato bf16 con un total de 6.775.272.608 parámetros (aproximadamente 6,78 mil millones), lo que lo sitúa en la categoría de modelos compactos aptos para despliegue en hardware modesto. El nombre "7A1B" sugiere, según la convención habitual, un diseño con aproximadamente 7 mil millones de parámetros totales y alrededor de 1 mil millones activos, aunque la información disponible no confirma explícitamente que se trate de una arquitectura de mezcla de expertos (MoE); el dato debe tratarse con cautela.

La ficha que nos ocupa corresponde a una cuantización GGUF independiente publicada por el usuario ciselor59 bajo la marca "Ciselor", que aplica una receta propia de cuantización por tensor (imatrix) sobre los pesos oficiales del modelo base. El resultado es un archivo de 3,72 GB que, según las mediciones del autor, conserva un 88,8 % de coincidencia en el token top-1 respecto al bf16 original, con una velocidad de generación de 23,3 tokens/s en CPU y una puntuación de 35 aciertos sobre 40 preguntas en un benchmark propio, comparable al Q5_K_M oficial.

La relevancia actual de esta ficha es doble: por un lado, documenta el modelo base Olala de OVHcloud, que representa el esfuerzo de un proveedor cloud europeo por ofrecer un LLM abierto y conversacional; por otro, ilustra una práctica creciente en el ecosistema: cuantizaciones de terceros optimizadas para reducir tamaño y latencia manteniendo fidelidad. Es importante señalar que el archivo requiere un fork específico de llama.cpp (el de OVHai-LLM) porque la arquitectura `olala` aún no está soportada por llama.cpp estándar, LM Studio ni Ollama sin adaptadores adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conversacional (denominación `olala` en llama.cpp); no se detalla si es densa o MoE en la información disponible |
| Parametros totales | 6.775.272.608 (≈6,78 mil millones) |
| Parametros activos | no disponible (el nombre "7A1B" sugiere ~1B activos, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta por tensor (imatrix) de Ciselor; el autor también publica Q5_K_M v4; OVHcloud ofrece q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | no disponible (el benchmark del autor incluye pruebas en francés, lo que sugiere soporte al menos de francés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en bf16 en el repo del modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su denominación `olala` en el ecosistema llama.cpp, lo que implica que se trata de un transformer con una implementación propia dentro del fork de OVHai-LLM. El nombre "7A1B" es consistente con un diseño de mezcla de expertos con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos por token, patrón habitual en modelos eficientes tipo MoE, pero no se confirma en la documentación proporcionada. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí documenta la model card es el proceso de cuantización: Ciselor aplica una receta propia que asigna un formato de cuantización distinto a cada tensor, verificada empíricamente mediante comparación de tokens top-1 contra el bf16 y mediante un benchmark de 40 preguntas. El archivo se construyó con el `llama-quantize` del propio fork de OVHcloud, lo que permite reproducibilidad. La versión v4 del template de chat reduce el "esfuerzo de razonamiento" por defecto de `medium` a `low`, acorta la línea de sistema y genera respuestas un 44 % más cortas en tokens sin aumentar errores, un ajuste de inferencia relevante para latencia y coste.

## Capacidades

- Generación de texto conversacional multi-turno, con template de chat propio que admite parámetros de esfuerzo de razonamiento (`low`, `medium`, `high`).
- Razonamiento verificable en matemáticas, lógica, cultura general e instrucciones, según el benchmark del autor (40 preguntas con respuesta comprobable).
- Generación de código, incluida en el conjunto de evaluación del benchmark v4.
- Capacidad de rechazar inventar información (una de las categorías evaluadas en el benchmark).
- Soporte multilingüe al menos parcial: el benchmark incluye preguntas en francés y el modelo base es de un desarrollador francés.
- Modo de razonamiento configurable mediante `reasoning_effort` en el template de chat.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en CPU: con 3,72 GB y 23,3 tokens/s en un Intel i7-9750H de 6 hilos, el modelo es viable para chatbots de escritorio en equipos sin GPU dedicada, usando el fork de llama.cpp de OVHcloud.
- Despliegue en estaciones de trabajo con poca VRAM: al ocupar menos de 4 GB, cabe en GPUs de gama de entrada (8 GB o menos) y deja margen para contexto y otros procesos, útil para prototipos y demos.
- Evaluación de modelos abiertos europeos: investigadores que quieran comparar el rendimiento de un LLM de un proveedor cloud europeo frente a alternativas estadounidenses o chinas en tareas de razonamiento y francés.
- Generación de código asistida en entornos con restricciones de red: al ejecutarse localmente y bajo Apache 2.0, puede integrarse en flujos de autocompletado o revisión de código sin enviar datos a la nube.
- Procesamiento de texto en francés: el benchmark incluye pruebas específicas en francés (por ejemplo, conjugaciones como "j'irai"), lo que lo hace adecuado para tareas de redacción o corrección en ese idioma.
- Filtrado y clasificación de contenido conversacional: su capacidad de seguir instrucciones y rechazar invenciones permite usarlo como primer nivel de moderación o extracción de intenciones en pipelines de atención al cliente.
- Investigación sobre cuantización: el repo sirve como caso de estudio reproducible de cómo una receta mixta por tensor puede reducir un 38 % el tamaño frente a Q5_K_M manteniendo fidelidad, útil para quienes investigan compresión de modelos.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 40 preguntas con respuesta comprobable (matemáticas, lógica, datos, instrucciones, código, francés y rechazo a inventar), temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, sobre llama.cpp de OVHcloud en CPU (Intel i7-9750H, 6 hilos).

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, template original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, template original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, template original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

| Metrica | Ciselor 3.7G v4 | Referencia |
|---|---|---|
| Tamano | 3,72 GB | Q5_K_M oficial 5,99 GB (−38 %); Q4_K_M de terceros 5,69 GB (−35 %) |
| Fidelidad top-1 vs bf16 | 88,8 % | Q5_K_M oficial 92,2 %; Q4_K_M de terceros 85,2 % |
| Velocidad de generacion | 23,26 ± 0,06 tokens/s | Q5_K_M oficial 22,34 ± 0,14 tokens/s (+4 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son indicaciones de una sola ejecución por pregunta, no estadísticas robustas.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 3,72 GB en disco; en inferencia se recomienda al menos 5-6 GB de VRAM o RAM libre para pesos, caché KV y overhead del runtime.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070) para el archivo completo; en GPUs de 24 GB (RTX 4090, A10G) o 40-80 GB (A100, H100) sobra espacio para contextos largos y batching.
- Cabe en GPU de consumo: sí, en modelos de 8 GB en adelante; también funciona en CPU pura (medido a 23,3 tokens/s en un i7-9750H de 6 hilos).
- Opciones de despliegue: requiere el fork de llama.cpp de OVHai-LLM (`github.com/OVHai-LLM/llama.cpp`); llama.cpp estándar, LM Studio y Ollama no cargan la arquitectura `olala` sin el adaptador Ciselor. Los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- Latencia y throughput: 23,26 tokens/s en generación y procesamiento de prompt equivalente a Q5_K_M en la misma CPU; el template v4 reduce un 44 % los tokens de respuesta, lo que se traduce en un 22 % menos de tiempo total en el benchmark (18 min frente a 23 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B (Ciselor 3.7G v4) | 6,78 mil millones | no disponible | Apache 2.0 | GGUF 3,72 GB; requiere fork de OVHcloud | Cuantización de terceros con receta mixta; 88,8 % fidelidad top-1 |
| Olala v1.0 mini 7A1B (Q5_K_M oficial) | 6,78 mil millones | no disponible | Apache 2.0 | GGUF 5,99 GB; fork de OVHcloud | Referencia oficial; 92,2 % fidelidad top-1, 22,3 tokens/s en CPU |
| Olala v1.0 mini 7A1B (bf16) | 6,78 mil millones | no disponible | Apache 2.0 | Safetensors 13,59 GB | Máxima fidelidad; requiere GPU o mucha RAM; 34/40 en el benchmark del autor |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de otros fabricantes (Llama, Mistral, Qwen) en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp: la arquitectura `olala` no está soportada por llama.cpp estándar, LM Studio ni Ollama sin el adaptador Ciselor; los botones de despliegue automático de Hugging Face no funcionan.
- Fidelidad reducida respecto al bf16: 88,8 % de coincidencia en token top-1, frente al 92,2 % del Q5_K_M oficial; puede afectar a tareas sensibles a la precisión.
- Bucles de repetición con decodificación greedy: el propio bf16 original los presenta a temperatura 0; el autor documenta 3 bucles en 40 preguntas con el template v4.
- Dos errores conocidos en el benchmark: la conjugación francesa "je irai" en lugar de "j'irai" y la pregunta trampa de los meses con 28 días, que ningún archivo acierta.
- Benchmark no estadístico: una sola ejecución por pregunta, 40 preguntas, sin intervalos de confianza; las cifras son indicativas.
- Idiomas no declarados oficialmente: aunque el benchmark incluye francés, no hay lista oficial de idiomas soportados, lo que limita la confianza para despliegues multilingües.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a OVHcloud; conviene verificar la licencia del modelo base y del fork de llama.cpp por separado.
- Sin datos de sesgos, alucinación a escala ni evaluación de seguridad en la información disponible; para producción se recomienda evaluación propia.
- Fecha de creación del repo (2026-11-23) y la nota del autor sobre el estado de LM Studio y Ollama "a diciembre de 2026" indican que el ecosistema de soporte puede cambiar rápidamente.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Ciselor-GGUF
- Modelo base en Hugging Face: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Cuantización Q5_K_M v4 de Ciselor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Adaptador Ciselor para LM Studio y Ollama: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Fork de llama.cpp de OVHai-LLM: https://github.com/OVHai-LLM/llama.cpp
