# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo transformer con arquitectura propia denominada `olala`, desarrollado por OVHai LLM (la división de IA de OVHcloud). El archivo aquí descrito no es el modelo original, sino una cuantización GGUF independiente de 3,72 GB realizada por el usuario ciselor59 bajo la marca Ciselor, que empaqueta los pesos del modelo base bf16 (13,59 GB) en un formato mixto por tensor para reducir el tamaño un 73 % manteniendo una fidelidad del 88,8 % en top-1 token respecto al original.

El modelo base tiene 6.775.272.608 parámetros totales según los safetensors publicados, lo que corresponde a la nomenclatura 7A1B (aproximadamente 7 mil millones de parámetros, con 1 mil millones activos, lo que sugiere una arquitectura de mezcla de expertos, aunque la información disponible no lo confirma explícitamente). La relevancia de esta ficha radica en que la cuantización de Ciselor logra un tamaño de 3,72 GB con un rendimiento en perplexity (14,29) y fidelidad (88,8 %) superiores a recetas más grandes como el Q4_K_M de terceros (5,69 GB, 85,2 %) y comparable al Q5_K_M oficial de OVHcloud (5,99 GB, 92,2 %).

La principal advertencia es que este archivo requiere el fork de llama.cpp de OVHcloud y no es compatible con llama.cpp estándar, LM Studio, Ollama ni vLLM. La licencia es Apache 2.0, lo que permite uso comercial, pero la dependencia de un fork específico limita seriamente su despliegue en producción sin trabajo de integración adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con arquitectura propia `olala` (posible MoE, no confirmado) |
| Parametros totales | 6.775.272.608 |
| Parametros activos | no disponible (la nomenclatura 7A1B sugiere ~1B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto por tensor (receta Ciselor 3.7G); el repo incluye variantes v4 y original; existe un Q5_K_M v4 separado |
| Idiomas soportados | no disponible (la benchmark incluye preguntas en francés, lo que sugiere soporte al menos de francés e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único de 3,72 GB); el modelo base en safetensors bf16 pesa 13,59 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `olala` y la nomenclatura 7A1B, que sugiere una configuración de mezcla de expertos con aproximadamente 7 mil millones de parámetros totales y 1 mil millones activos por token. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La model card del archivo cuantizado menciona un modo de razonamiento configurable mediante el parámetro `reasoning_effort` (valores `low`, `medium`, `high`, y `none` que el autor desaconseja por provocar bucles), lo que indica que el modelo base incorpora algún mecanismo de razonamiento extendido, probablemente con etiquetas think en la plantilla de chat.

La innovación técnica destacable de este archivo no está en el modelo sino en la cuantización: Ciselor aplica una receta de un formato de cuantización por tensor (mezcla de tipos Q4, Q5, Q6 y Q8 según la sensibilidad de cada capa) construida con el propio `llama-quantize` de OVHcloud, lo que permite reproducibilidad. La plantilla v4 modifica únicamente el header del GGUF (no los pesos, que son idénticos byte a byte) para reducir el esfuerzo de razonamiento por defecto a `low` y acortar las respuestas un 44 % en tokens generados sin aumentar errores en la benchmark de 40 preguntas.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat que soporta system prompt y modo de razonamiento configurable.
- Razonamiento matemático y lógico: la benchmark de 40 preguntas incluye ejercicios de matemáticas, lógica y hechos verificables, con 35 aciertos en la configuración v4.
- Generación de código: la benchmark incluye preguntas de código, aunque no se detallan resultados específicos por categoría.
- Capacidad de rechazar inventar información: una de las categorías evaluadas es "refusing to invent", lo que indica cierto entrenamiento para admitir incertidumbre.
- Soporte multilingüe: al menos francés e inglés, según las preguntas de la benchmark (incluye pruebas explícitas de francés como "je irai" frente a "j'irai").
- Modo de razonamiento ajustable mediante `reasoning_effort` (`low`, `medium`, `high`); el valor `none` provocó bucles en las pruebas del autor.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, visión, audio ni otras modalidades.

## Casos de uso

- Despliegue en CPU con recursos limitados: el archivo de 3,72 GB cabe en memoria RAM de equipos modestos y alcanza 23,3 tokens/s en un Intel i7-9750H con 6 hilos, lo que lo hace adecuado para prototipos locales y entornos sin GPU.
- Asistente conversacional en francés: la benchmark incluye pruebas específicas de gramática francesa y el modelo base parece entrenado con datos en francés, por lo que encaja en aplicaciones de atención al cliente o asistencia en ese idioma.
- Generación de respuestas cortas y directas: la plantilla v4 reduce la longitud de respuesta un 44 % (16.296 tokens frente a 28.980 en la plantilla original para las mismas 40 preguntas), lo que es útil en aplicaciones donde la brevedad es un requisito, como chatbots de soporte o resúmenes.
- Evaluación y experimentación con cuantizaciones: el archivo incluye métricas reproducibles (perplexity, KLD, top-1 match) y el script de benchmark, por lo que sirve como caso de estudio para investigadores que comparan recetas de cuantización.
- Razonamiento de un solo paso con verificación: las 40 preguntas de benchmark tienen respuesta comprobable, lo que permite usar el modelo en tareas de respuesta factual con validación automática, como sistemas de preguntas y respuestas sobre dominios acotados.
- Entornos de investigación sin GPU: al requerir solo el fork de OVHcloud de llama.cpp y ejecutarse en CPU, es viable en laboratorios o aulas con hardware convencional para experimentos de NLP.
- No se recomienda para producción con tool calling, agentes multi-paso ni integración en pipelines estándar (vLLM, TGI, Ollama) sin trabajo de adaptación, dado que la arquitectura `olala` no es compatible con esas herramientas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del archivo cuantizado y se midieron con el fork de llama.cpp de OVHcloud en CPU (Intel i7-9750H, 6 hilos), temperatura 0, una ejecución por pregunta, máximo 2.000 tokens.

Perplexity y fidelidad (wikitext-2 test, 16 chunks × 512 tokens, `-fa on -nr`, KLD contra bf16 oficial):

| Archivo | Tamano | Perplexity | KLD vs bf16 | Top-1 igual a bf16 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| OVHcloud Q5_K_M (oficial) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| OVHcloud receta compacta documentada | 4,27 GB | 14,26 ± 0,64 | 0,0702 ± 0,0034 | 85,2 ± 0,6 % |
| Q4_K_M de terceros (abliterated) | 5,69 GB | 14,57 ± 0,66 | 0,0889 ± 0,0034 | 85,2 ± 0,6 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 % |

Benchmark de 40 preguntas con respuesta comprobable (matemáticas, lógica, hechos, instrucciones, código, francés, rechazo a inventar):

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Velocidad (`llama-bench`, misma CPU, 6 hilos, 5 ejecuciones, generación de 128 tokens): Ciselor 3.7G 23,26 ± 0,06 tokens/s; OVHcloud Q5_K_M 22,34 ± 0,14 tokens/s (+4 %). El procesamiento de prompt es igual entre ambos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,72 GB para el archivo de pesos, más overhead de contexto (la benchmark usó `-ctk q8_0 -ctv q8_0` para reducir memoria de caché KV). En CPU se ejecutó con éxito en un Intel i7-9750H con 6 hilos.
- GPU recomendadas: no se especifican en la información disponible; el archivo está pensado y medido para CPU. Al requerir el fork de OVHcloud de llama.cpp, el soporte GPU dependerá de dicho fork, no confirmado.
- Cabe en GPU de consumo: no confirmado; el tamaño de 3,72 GB cabría en GPUs con 6-8 GB de VRAM si el fork lo soportara, pero no hay datos de que lo haga.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (github.com/OVHai-LLM/llama.cpp), con `llama-cli` y `llama-bench`. No funciona con llama.cpp estándar, LM Studio, Ollama ni vLLM.
- Latencia y throughput: 23,26 tokens/s en generación y procesamiento de prompt equivalente al Q5_K_M oficial en la CPU de referencia. Tiempo de 18 minutos para 40 preguntas con 16.296 tokens generados en la configuración v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | Fidelidad vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciselor 3.7G v4 (este) | 6.775 M totales | no disponible | 3,72 GB | 88,8 % top-1 | Apache 2.0 | requiere fork OVHcloud |
| OVHcloud Q5_K_M oficial | 6.775 M totales | no disponible | 5,99 GB | 92,2 % top-1 | Apache 2.0 | fork OVHcloud |
| OVHcloud receta compacta | 6.775 M totales | no disponible | 4,27 GB | 85,2 % top-1 | Apache 2.0 | fork OVHcloud |
| Q4_K_M de terceros (abliterated) | 6.775 M totales | no disponible | 5,69 GB | 85,2 % top-1 | no disponible | fork OVHcloud |

No se dispone de información sobre modelos comparables de otros desarrolladores con la misma arquitectura `olala`, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Incompatibilidad con herramientas estándar: el archivo requiere el fork de llama.cpp de OVHcloud; los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo. Esto es un bloqueo importante para producción.
- Bucles de repetición con decodificación greedy: el modelo se repite hasta el límite de tokens en temperatura 0, incluso en bf16 original; no es un defecto de la cuantización pero afecta a la fiabilidad en producción.
- El valor `reasoning_effort: none` provocó bucles en las pruebas del autor y se desaconseja.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la benchmark incluye una categoría de rechazo a inventar, pero con solo 40 preguntas no es concluyente.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte multilingüe solo está evidenciado para francés e inglés en las pruebas.
- La benchmark de 40 preguntas es una ejecución por pregunta y el propio autor la califica de indicativa, no estadística; los márgenes de error no se detallan para todas las métricas.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork de OVHcloud puede implicar costes de integración y mantenimiento no cubiertos por la licencia.
- El autor declara no estar afiliado a OVHcloud; la cuantización es independiente y no cuenta con soporte oficial.

## Enlaces

- Hugging Face del archivo cuantizado: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante Q5_K_M v4 de Ciselor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
