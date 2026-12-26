# Convergent-ch/Quasar-3.0-800M

## Resumen

Quasar 3.0-800M es un modelo de lenguaje conversacional en ingles de 805 millones de parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Es el mayor modelo de la compania entrenado desde cero: parte de inicializacion aleatoria, se preentrena con 3,44 mil millones de tokens de texto web educativo (FineWeb-Edu) y despues se ajusta para chat, matematicas paso a paso, razonamiento, codigo y uso de herramienta de busqueda web.

El modelo sigue la arquitectura decoder de estilo Llama con normalizacion SwiGLU y RoPE, y emplea un tokenizador BPE propio de 32.768 tokens heredado de Zynthos-1. Su relevancia actual esta en el nicho de modelos pequenos ejecutables en local y en CPU: con cuantizacion Q8_0 ocupa unos 1 GB y alcanza unos 280 tokens por segundo en una RTX 3060 Ti, lo que lo hace apto para dispositivos con poca memoria.

La ventana de contexto es de 2.048 tokens, lo que limita su uso a conversaciones y tareas cortas. Se distribuye bajo licencia Apache 2.0 en formato safetensors (bf16) y GGUF (Q8_0), con soporte para Transformers, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 30 capas, hidden size 1536, 24 cabezas / 8 cabezas KV, SwiGLU 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings de entrada y salida atados; los metadatos del Hub reportan 855.731.712 al contar la matriz de salida por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF, 911 MB); pesos originales en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo Llama con 30 capas, dimension oculta de 1536, 24 cabezas de atencion con 8 cabezas KV (GQA), capa SwiGLU de 4096 y RoPE. El tokenizador es un BPE de Convergent, entrenado originalmente para Zynthos-1, con un vocabulario de 32.768 tokens. Los embeddings de entrada y salida estan atados, lo que explica la diferencia entre los 805M reales y los ~856M que reportan las herramientas que cuentan la matriz de salida por separado.

El preentrenamiento uso una muestra de FineWeb-Edu (sample-10BT) con 3,44B de tokens en 6.555 pasos de 524.288 tokens cada uno. Se empleo learning rate de 4e-4 con warmup de 500 pasos, mantenimiento constante y decaimiento lineal hasta el 10 % en el ultimo 20 % de los pasos, con AdamW, autocast en bf16 y pesos maestros en fp32. El entrenamiento se ejecuto en una NVIDIA B200 en Modal durante unas 6,7 horas a aproximadamente 146.000 tokens por segundo. La perdida de validacion en FineWeb-Edu retenido bajo de 4,353 (paso 500) a 2,780 al final, frente a 2,935 de Zynthos-1.

El ajuste conversacional actualizo todos los pesos (sin LoRA) durante 2 epocas en una B200 en 30 minutos, con 214.070 ejemplos y 95,6M de tokens por epoca (57,7M supervisados), learning rate de 5e-5 con decaimiento coseno y perdida solo en las respuestas del modelo. La mezcla incluye SmolTalk (49.740 ejemplos), aritmetica sintetica paso a paso (40.000), razonamiento sintetico (25.000), codigo en Python, JavaScript, C++, C y HTML (42.250), uso de herramienta de busqueda web con parrafos de SQuAD como resultados (25.000 + 5.960 respuestas directas), respuestas factuales cortas de NQ-Open (8.000), texto educativo de FineWeb-Edu (12.000) e identidad y persona (6.120). La perdida de validacion de la mezcla paso de 2,381 a 1,219.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla de chat incluida.
- Razonamiento aritmetico paso a paso y operaciones basicas, con la particularidad de que los numeros se repiten de forma intencionada (por eso el Modelfile recomienda `repeat_penalty 1.0`).
- Razonamiento logico sobre secuencias, ordenaciones, dias de la semana, conteo de letras, unidades, edades y decimales.
- Generacion de codigo en Python, JavaScript, C++, C y HTML.
- Uso de herramienta (tool calling) para busqueda web: cuando se ofrece una herramienta `web_search`, el modelo emite la llamada y responde a partir de los resultados.
- Respuestas factuales cortas y concisas.
- Modelo registrado como tool model en Ollama, con formateo de llamada a herramienta configurado en el Modelfile.
- Capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento explicito ni de capacidades de vision o audio.

## Casos de uso

- Asistente local en portatiles y equipos de escritorio: el GGUF Q8_0 ocupa unos 1 GB y funciona sin GPU con 4 GB de RAM, lo que permite conversaciones de chat en entornos sin conexion y con requisitos de privacidad.
- Prototipado rapido en aplicaciones de chat: la integracion via Transformers con `apply_chat_template` permite montar un endpoint de generacion en minutos, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Educacion y tutorizacion de aritmetica: la mezcla de 40.000 ejemplos sinteticos paso a paso produce explicaciones detalladas de operaciones, util para pantallas de refuerzo escolar en local.
- Generacion de codigo asistida en snippets cortos: cubre Python, JavaScript, C++, C y HTML dentro de su ventana de 2.048 tokens, apto para autocompletado o explicaciones de funciones pequenas en IDE sin dependencia de nube.
- Busqueda aumentada ligera: con la herramienta `web_search`, el modelo formula la llamada y sintetiza la respuesta a partir de los fragmentos, util en aplicaciones de preguntas factuales con presupuesto minimo de infraestructura.
- Evaluacion de pipelines de agentes y tool calling: sirve como modelo de referencia economico para probar formatos de llamada a herramientas, enrutamiento y loops multi-paso antes de pasar a modelos de mayor tamano.
- Enrutado y clasificacion de consultas en sistemas tutoriales o de soporte: con respuestas factuales cortas y baja latencia en CPU, puede usarse como primera capa de triage conversacional.
- Despliegue en dispositivos con restricciones de memoria: el modelo recomienda 2 GB de VRAM como minimo, por lo que encaja en GPUs integradas o tarjetas de gama baja para demos presenciales.

## Benchmarks y rendimiento

ConvergentBench 3.0 (benchmark propio de Convergent, mejor de 10 ejecuciones):

| Categoria | Quasar 3.0 | Andromeda-1 (246M) | Zynthos-1 (246M) |
|---|---:|---:|---:|
| QA | 46,2 % | 34,0 % | 32,0 % |
| QA (bonus) | 48,2 % | 30,0 % | 34,0 % |
| Knowledge Work | 23,1 % | 21,8 % | 25,4 % |
| Knowledge Work (bonus) | 26,3 % | 16,8 % | 21,9 % |
| Agentic Coding | 9,7 % | 7,1 % | 0,0 % (1 ejecucion) |
| Agentic Coding (bonus) | 24,5 % | 21,6 % | 0,0 % |
| Math | 11,6 % | 11,1 % | 6,3 % |
| Math (bonus) | 10,6 % | 9,0 % | 5,9 % |
| Humanity's Current Exam | 2,8 % | 1,9 % | 1,8 % |
| HTML Coding | 3,3 % | 1,7 % | 1,2 % |

Una ejecucion unica con temperatura 0 obtuvo: QA 44,0 %, QA (bonus) 40,0 %, Knowledge Work 21,4 %, Knowledge Work (bonus) 18,8 %, Agentic Coding 6,7 %, Agentic Coding (bonus) 8,0 %, Math 7,0 %, Math (bonus) 4,0 %, Humanity's Current Exam 0,66 % y HTML Coding 1,2 %.

Pruebas de Convergent sobre problemas nuevos (fuera de los datos de entrenamiento):

| Test | Quasar 3.0 | Andromeda-1 | Zynthos-1 |
|---|---:|---:|---:|
| Aritmetica, 420 problemas (coincidencia exacta de la linea de respuesta) | 51,9 % | 86,9 % | 0 % |
| Aritmetica fuera del rango de entrenamiento (sumas de 5 digitos, productos de 3x3 digitos), 40 problemas | 0 / 40 | 25 / 40 | no disponible |
| Razonamiento, 100 problemas | 92 | 78 | 0 |

La informacion proporcionada corta la tabla de pruebas en la fila de razonamiento, por lo que no se dispone de los resultados restantes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento medido por el autor: aproximadamente 280 tokens por segundo en una RTX 3060 Ti con GGUF Q8_0 sobre Ollama.

## Requisitos de hardware

- RAM: minimo 4 GB (el modelo Q8_0 necesita aproximadamente 1 GB); recomendado 8 GB o mas.
- Disco: unos 1 GB si solo se usa el GGUF; 3 GB para el repositorio completo.
- GPU: no obligatoria; cualquier GPU con 2 GB de VRAM o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060 Ti y superiores). Tambien funciona en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (Modelfile incluido en el repositorio), text-generation-inference y endpoints compatibles.
- Latencia y throughput: alrededor de 280 tokens por segundo con Q8_0 en una RTX 3060 Ti bajo Ollama. No se ha publicado latencia en CPU.
- Entrenamiento: preentrenamiento de 6,555 horas de una B200 (concretamente, unas 6,7 horas de computo) y fine-tune de 30 minutos en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortaleza medida | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Quasar 3.0-800M | 805M | 2.048 | QA 46,2 % y razonamiento 92/100 en ConvergentBench | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Andromeda-1 | 246M | no disponible | Aritmetica 86,9 % en ConvergentBench; conocimiento 21,8 % | no disponible | referencia interna de Convergent |
| Zynthos-1 | 246M | no disponible | Knowledge Work 25,4 % en ConvergentBench; tokenizador de la misma familia | no disponible | referencia interna de Convergent |
| Modelos pequenos Llama/Qwen de ~0,5-1B | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto de solo 2.048 tokens: no admite documentos largos ni historiales extensos de conversacion.
- Solo ingles: cualquier caso de uso en castellano u otros idiomas queda fuera del alcance del entrenamiento.
- Alta varianza entre ejecuciones: el propio autor reporta oscilaciones notables, por ejemplo Knowledge Work entre 1,8 % y 23,1 %.
- Rendimiento aritmetico fuera del rango de entrenamiento nulo en la prueba especifica (0/40 en sumas de 5 digitos y productos de 3x3 digitos), frente a 25/40 de Andromeda-1.
- Resultados bajos en tareas exigentes: Agentic Coding 9,7 %, Humanity's Current Exam 2,8 % y HTML Coding 3,3 %, insuficientes para tareas complejas sin verificacion.
- Riesgo de alucinacion en preguntas factuales cerradas, dado que los datos de busqueda web del fine-tune se construyeron con parrafos de SQuAD.
- Los numericamente bajos resultados en matematica (Math 11,6 %) frente a la aritmetica sintetica indican sobreajuste a formatos de entrenamiento.
- Problemas de repeticion de numeros en soluciones paso a paso: el Modelfile fuerza `repeat_penalty 1.0` y cualquier configuracion por defecto puede degradar la salida.
- No dispone de modo think ni de vision; las capacidades multitarea son limitadas por tamano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo solo esta entrenado en ingles y no hay garantia de calidad en idioma distinto.
- El benchmark principal (ConvergentBench 3.0) es propio del autor y no es comparable con MMLU, HumanEval o GSM8K; no hay resultados publicados en suites estandar.
- El benchmark y los resultados de evaluacion corresponden a una ejecucion concreta; la varianza inter-ejecucion obliga a reproducir pruebas antes de desplegar en produccion.
- Los enlaces a la web de Convergent y algunos datos del benchmark no aparecen completos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Ficha del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-0-800m
- Guia de ejecucion local: https://convergent-web.vercel.app/run-locally
- Catalogo de modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre el laboratorio: https://convergent-web.vercel.app/about
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu y https://huggingface.co/datasets/HuggingFaceTB/smoltalk
