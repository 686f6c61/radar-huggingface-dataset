# Me-Daniel/llm-jp-4.2-8b-thinking-5.5GB-GGUF

## Resumen

llm-jp-4.2-8b-thinking-5.5GB-GGUF es una cuantizacion GGUF no oficial del modelo llm-jp-4.2-8b-thinking, desarrollado por el Instituto Nacional de Informatica de Japon (llm-jp). El modelo base es un transformer de 8.590.200.832 parametros (unos 8,6B) entrenado para razonar antes de responder (modo de pensamiento mediante etiquetas think) y para invocar herramientas, con soporte para japones e ingles.

La contribucion principal de esta version es una cuantizacion de 5,5 GB que reduce en un 48% la divergencia KL respecto al modelo original en comparacion con la cuantizacion oficial Q4_K_M, al mismo tamano de archivo. Ademas, corrige la perdida de saltos de linea y tabuladores que sufre la version oficial en llama.cpp 1.2.0, un problema que afecta especialmente a prompts multilinea como codigo pegado.

Es relevante porque permite ejecutar un modelo de razonamiento y tool use en maquinas consumer (por ejemplo, una GPU de 8 GB con contexto de 8192 tokens, o una GPU de 12 GB o mas con 32768 tokens), manteniendo un comportamiento muy cercano al original: con un promedio de divergencia KL de 0,0069 frente a 0,0133 del Q4_K_M oficial, y resultados equivalentes en tareas de tool calling, matematicas e instrucciones exactas en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base llm-jp-4.2-8b-thinking; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32768 tokens indicados en los ajustes de llama-server (8192 con 8 GB de VRAM) |
| Tipos de cuantizacion | GGUF cuantizado, 5,5 GB en total; una forma (tipo de cuantizacion) por capa, 32 capas; imatrix; atencion y parte de los pesos feed-forward con mas bits que el Q4_K_M oficial y capa de salida con menos |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base llm-jp-4.2-8b-thinking es un transformer de unos 8,6B de parametros del Instituto Nacional de Informatica de Japon, entrenado para razonamiento paso a paso con etiquetas think antes de la respuesta final y con soporte de llamadas a herramientas. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion de esta ficha se ha generado con tres modificaciones tecnicas sobre el proceso de cuantizacion: (1) asignacion de tokens del vocabulario a los caracteres de salto de linea y tabulador, ya que el vocabulario original carece de ellos y llama.cpp anterior a la build b13464 no los lee; se copiaron los valores de embedding correspondientes del original y la herramienta funciona de forma identica en builds mas recientes; (2) asignacion no uniforme de bits por capa, medida segun la ganancia de precision, dando mas bits a atencion y a parte del feed-forward y menos a la capa de salida; (3) el tokenizer no anade token de inicio, igual que el modelo original.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento explicito en modo de pensamiento (etiquetas think), con niveles de esfuerzo de razonamiento configurables en llama.cpp (`low`, `medium`, `high`; `medium` por defecto).
- Llamada a herramientas (tool use): en BFCL se resuelven 174 de 200 llamadas a herramientas, frente a 175 del original.
- Matematicas: 95 de 100 problemas de GSM8K resueltos, frente a 93 del original.
- Cumplimiento de instrucciones exactas en japones: 81 de 100 en M-IFEval, frente a 82 del original.
- Procesamiento de prompts estructurados y multilinea (codigo pegado), gracias a la correccion de saltos de linea y tabuladores.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatible con endpoints HTTP de llama.cpp (`llama-server`) y ejecucion con parametros de muestreo recomendados: `--temp 0.8 --top-p 1.0 --top-k 64 --min-p 0`.

## Casos de uso

- Atencion al cliente en japones: el modelo gestiona conversaciones multi-turno con contexto de hasta 32768 tokens (en GPU de 12 GB o mas), lo que permite mantener historiales largos y razonar antes de responder en modo thinking.
- Asistentes con invocacion de herramientas: con un rendimiento de tool calling casi identico al original (174/200 en BFCL), es adecuado para agentes que consultan APIs externas, buscan informacion o ejecutan funciones desde un servidor llama.cpp.
- Resolucion de problemas matematicos y de razonamiento: el modo thinking con `--reasoning-effort high` es apropiado para problemas paso a paso; GSM8K se mantiene en 95/100, sin degradacion respecto al original.
- Procesamiento de codigo pegado en prompts: al conservar saltos de linea y tabuladores en llama.cpp 1.2.0, evita el deterioro que el Q4_K_M oficial sufre en entradas con cuatro o mas saltos de linea, como fragmentos de codigo.
- Despliegue en equipos de desarrollo con GPU consumer: cabe en una GPU de 8 GB (contexto 8192), 12 GB o mas (contexto 32768) o un Mac de 16 GB o mas (contexto 16384), con un archivo de 5,5 GB y ~6,2-9,4 GB de memoria para una conversacion segun contexto.
- Prototipado y evaluacion de modelos japoneses en local: al estar cuantizado para llama.cpp y licenciado Apache-2.0, permite probar el modelo llm-jp-4.2 sin depender de infraestructura de GPU de centro de datos.
- Aplicaciones de generacion de texto bilingue ja/en con baja necesidad de VRAM y sin perdida apreciable de calidad respecto al original (KL 0,0069 frente a 0,0133 del Q4_K_M oficial).

## Benchmarks y rendimiento

Los datos disponibles comparan esta cuantizacion con el Q4_K_M oficial y con el modelo original:

| Metrica | Este GGUF | Q4_K_M oficial | Original |
|---|---|---|---|
| Divergencia KL (promedio, 96 respuestas) | 0,0069 | 0,0133 | — |
| Divergencia KL japones (54 respuestas) | 0,0079 | 0,0149 | — |
| Divergencia KL ingles (42 respuestas) | 0,0059 | 0,0118 | — |
| BFCL tool calls (200) | 174 | no disponible | 175 |
| GSM8K (100) | 95 | no disponible | 93 |
| M-IFEval japones (100) | 81 | no disponible | 82 |
| Velocidad en M5 Pro (tokens/s) | 42,3 | 46,5 | no disponible |

La reduccion media de divergencia KL es del 48% (intervalo de confianza del 95% de la diferencia: 46% a 50% menos), y la cuantizacion fue mas cercana al original en las 96 respuestas evaluadas. La divergencia se midio sobre respuestas generadas por el original con prompts no usados en la creacion del archivo.

## Requisitos de hardware

- VRAM/memoria: archivo de 5,5 GB; una conversacion consume aproximadamente 6,2 GB con `-c 8192`, 7,3 GB con `-c 16384` y 9,4 GB con `-c 32768`.
- GPU de 8 GB: ejecutar con `-c 8192`.
- GPU de 12 GB o mas: ejecutar con `-c 32768`.
- Mac con 16 GB o mas: ejecutar con `-c 16384`.
- Caber en GPU consumer: si, en tarjetas de 8 GB en adelante con los contextos indicados; tambien en Mac con memoria unificada de 16 GB o mas.
- Despliegue: llama.cpp (`llama-server`) version 1.2.0 o posterior; descarga directa con `-hf Me-Daniel/llm-jp-4.2-8b-thinking-5.5GB-GGUF`; endpoint HTTP en `http://localhost:9931` por defecto; parametros recomendados: `-ngl 99 -np 1 --temp 0.8 --top-p 1.0 --top-k 64 --min-p 0`; opcional `--reasoning-effort low|medium|high`.
- Latencia y throughput: en un Apple M5 Pro, 42,3 tokens/s de generacion frente a 46,5 tokens/s del Q4_K_M oficial (aproximadamente un 9% mas lento); la velocidad de lectura es similar. No hay datos de throughput en GPU dedicada en la informacion proporcionada.
- GPU recomendadas no indicadas explicitamente (no hay datos para A100, H100 o RTX 4090 en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Me-Daniel, cuantizacion de llm-jp-4.2-8b-thinking) | 8,59B | Hasta 32768 (limitado por VRAM) | KL 0,0069; BFCL 174/200; GSM8K 95/100; M-IFEval 81/100 | Apache-2.0 | Hugging Face, llama.cpp |
| Q4_K_M oficial de llm-jp-4.2-8b-thinking | 8,59B | No disponible en la informacion proporcionada | KL 0,0133; 46,5 tokens/s en M5 Pro; pierde saltos de linea y tabuladores en llama.cpp 1.2.0 | Apache-2.0 | Hugging Face, llama.cpp |
| Modelo original llm-jp-4.2-8b-thinking (pesos completos) | 8,59B | No disponible en la informacion proporcionada | BFCL 175/200; GSM8K 93/100; M-IFEval 82/100 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de 8B comparables (por ejemplo, de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version de comunidad, no realizada por el equipo llm-jp; el autor lo indica explicitamente.
- La generacion es aproximadamente un 9% mas lenta que el Q4_K_M oficial en M5 Pro (42,3 frente a 46,5 tokens/s).
- llama.cpp 1.2.0 sigue perdiendo caracteres ausentes del vocabulario, como algunos emoji; las builds desde b13464 (18 de diciembre de 2026) los leen correctamente.
- `llama-perplexity` da un valor demasiado alto para este archivo porque puntua los saltos de linea como tokens nuevos; para comparar archivos debe usarse la divergencia KL respecto al original sobre los mismos tokens o un benchmark de tareas.
- La cuantizacion esta orientada a japones e ingles; no hay informacion sobre otros idiomas.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion proporcionada; son aplicables los del modelo base llm-jp-4.2-8b-thinking.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base llm-jp-4.2-8b-thinking antes de produccion.
- El archivo esta pensado para llama.cpp 1.2.0 o posterior; en versiones anteriores puede no leer saltos de linea ni tabuladores.
- No hay datos de benchmarks independientes ni de rendimiento en GPU dedicada; las cifras de BFCL, GSM8K y M-IFEval son las publicadas por el autor de la cuantizacion.

## Enlaces

- Hugging Face de la cuantizacion: https://huggingface.co/Me-Daniel/llm-jp-4.2-8b-thinking-5.5GB-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Licencia del modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking (Apache-2.0)
