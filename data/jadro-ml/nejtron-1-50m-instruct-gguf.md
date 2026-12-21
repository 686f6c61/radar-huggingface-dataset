# Jadro-ML/Nejtron-1-50M-Instruct-GGUF

## Resumen

Nejtron-1-50M-Instruct-GGUF es la distribucion en formato GGUF de Nejtron-1-50M-Instruct, un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML. El modelo se entreno desde cero sobre historias infantiles sencillas (TinyStories) y posteriormente se ajusto con aproximadamente 20.000 conversaciones simples en ingles, lo que le permite saludar, responder preguntas basicas, dar consejos sencillos y contar historias cortas.

La relevancia de esta ficha radica en que ofrece el catalogo completo de cuantizaciones de llama.cpp para un modelo extremadamente pequeno: desde F16 (104,1 MB) hasta Q1_0 (10,4 MB), pasando por Q8_0, Q6_K, Q5_K_M, Q4_K_M y toda la familia IQ. Esto lo convierte en un caso de estudio util para medir el impacto real de la cuantizacion en modelos de menos de 100 millones de parametros, donde la tabla de tokens representa una fraccion significativa del peso total.

Al estar en GGUF y con plantilla de chat incluida, es directamente ejecutable en llama.cpp, llama-server, LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp, con requisitos de hardware minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 51.919.360 (51,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py y llama-quantize de llama.cpp) |
| Modelo base | Jadro-ML/Nejtron-1-50M-Instruct |
| Plantilla de chat | Incluida en los archivos; formato `<|user|>...<|end|><|assistant|>`; sin system prompt; sin token `<s>` al inicio |
| Tamano del repo | 0,9 GB |
| Bits por peso (rango) | 1,6 (Q1_0) a 16,0 (F16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de normalizacion ni funcion de activacion). Se sabe que es un modelo de 51,9 millones de parametros entrenado desde cero por Jadro ML sobre el corpus TinyStories, un conjunto de historias infantiles simples en ingles descrito en el paper arXiv:2305.07759 de Ronen Eldan y Yuanzhi Li. Posteriormente se realizo un ajuste fino de instrucciones con aproximadamente 20.000 conversaciones simples en ingles, generadas con Qwen3.5-9B (licencia Apache-2.0).

Las cuantizaciones (excepto F16 y Q8_0, que no usan imatrix) se generaron con una importance matrix calculada sobre 1.500 de las conversaciones de entrenamiento. La model card advierte de un detalle tecnico relevante en modelos tan pequenos: la tabla de tokens se mantiene a mayor precision en todas las cuantizaciones, y en un modelo de este tamano esa tabla constituye una porcion importante de los pesos, por lo que los bits por peso efectivos son superiores a los que sugiere el nombre del tipo de cuantizacion. No se menciona el uso de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles: saludos, respuestas a preguntas sencillas y consejos basicos.
- Narracion de historias cortas, coherente con su entrenamiento sobre TinyStories.
- Chat multi-turno con plantilla `<|user|>...<|end|><|assistant|>` y parada automatica en `<|end|>`.
- Sin system prompt: el modelo no fue entrenado con uno, por lo que no debe esperarse adherencia a instrucciones de sistema.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no disponibles en la informacion proporcionada (y previsiblemente fuera del alcance de un modelo de 51,9 M entrenado con historias infantiles).
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado y pruebas de pipelines de inferencia: por su tamano (10-104 MB segun cuantizacion), es adecuado para validar integraciones con llama.cpp, llama-server o la API compatible con OpenAI antes de pasar a modelos mayores.
- Demostraciones educativas de cuantizacion: el catalogo completo de F16 a Q1_0 permite ilustrar en clase o en articulos tecnicos como degrada la calidad con el numero de bits, con ejemplos concretos como IQ2_XXS (sigue conversando pero mezcla hechos) o Q1_0 (repite una palabra).
- Aplicaciones embebidas o de borde con recursos minimos: los archivos Q4_K_M (32,2 MB) o Q5_K_M (37,3 MB) caben en dispositivos con poca RAM y sin GPU, y pueden ejecutarse en CPU.
- Juguetes conversacionales y chatbots de demostracion: puede saludar, responder preguntas simples y contar historias cortas, lo que sirve para demos ligeras o experiencias interactivas de bajo coste.
- Generacion de historias infantiles breves: su entrenamiento sobre TinyStories le permite producir narraciones simples y coherentes en ingles, utiles como base para juguetes o prototipos creativos.
- Evaluacion de tecnicas de cuantizacion con importance matrix: al haberse generado con imatrix sobre 1.500 conversaciones, sirve para reproducir y comparar el efecto de imatrix frente a cuantizacion estandar en modelos muy pequenos.
- Pruebas de regresion en CI de herramientas GGUF: validar que convertidores, cuantizadores y servidores manejan correctamente plantillas de chat, tokens de parada y archivos de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta observaciones cualitativas sobre la calidad por cuantizacion:

| Cuantizacion | Bits por peso | Tamano | Observacion cualitativa |
|---|---|---|---|
| F16 | 16,0 | 104,1 MB | Recomendada; misma calidad que el original |
| Q8_0 | 8,5 | 55,4 MB | Recomendada; calidad casi identica, mitad de tamano |
| Q5_K_M | 5,8 | 37,3 MB | Recomendada; buen punto intermedio |
| Q4_K_M | 5,0 | 32,2 MB | Recomendada; opcion 4-bit habitual |
| IQ2_XXS | 2,4 | 15,8 MB | Sigue conversando, pero empieza a mezclar hechos pequenos |
| IQ1_M / IQ1_S | 2,2 / 2,0 | 14,2 / 13,3 MB | Escribe frases, pero a menudo olvida quien es |
| Q2_0 | 2,6 | 17,1 MB | Rota: ensalada de palabras |
| Q1_0 | 1,6 | 10,4 MB | Rota: repite una palabra una y otra vez |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos. F16 ocupa 104,1 MB de pesos; Q8_0, 55,4 MB; Q4_K_M, 32,2 MB; Q1_0, 10,4 MB. A esto se suma la memoria del contexto y del runtime de llama.cpp, que en la practica domina el consumo total.
- GPU recomendadas: cualquier GPU consumer o profesional es sobrada; el modelo cabe incluso en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU sin GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp. La model card muestra los comandos `llama-cli -m Nejtron-1-50M-Instruct-Q8_0.gguf --jinja` y `llama-server -m Nejtron-1-50M-Instruct-Q8_0.gguf --jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una generacion muy rapida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, los modelos de la misma categoria (modelos conversacionales de decenas de millones de parametros entrenados sobre TinyStories) comparten un rango de parametros de 10-100 M y licencias permisivas, pero no se aportan cifras de rendimiento para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-1-50M-Instruct-GGUF | 51,9 M | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo muy pequeno (51,9 M) entrenado sobre historias infantiles y conversaciones simples: no es fiable para razonamiento complejo, codigo, matematicas ni conocimiento factual.
- Solo ingles: no se declara soporte de otros idiomas.
- Sin system prompt: no fue entrenado con uno, por lo que no se deben esperar instrucciones de sistema.
- Riesgo de alucinacion y de perdida de coherencia con cuantizaciones bajas: Q2_0 y Q1_0 estan rotas; IQ1_M e IQ1_S escriben frases pero olvidan su identidad; IQ2_XXS mezcla hechos pequenos.
- La tabla de tokens se mantiene a mayor precision, por lo que los bits por peso efectivos son superiores a los nominales; esto afecta a la comparacion entre cuantizaciones.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento TinyStories estan bajo CDLA-Sharing-1.0; conviene revisar las obligaciones de esa licencia si se redistribuyen datos derivados.
- No hay informacion publicada sobre sesgos, longitud de contexto ni resultados de benchmarks; cualquier uso en produccion deberia validarse empiricamente.
- Los archivos no anaden el token `<s>` al inicio del prompt, que es como se entreno el modelo; construir prompts manualmente sin respetar el formato `<|user|>...<|end|><|assistant|>` degrada las respuestas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
