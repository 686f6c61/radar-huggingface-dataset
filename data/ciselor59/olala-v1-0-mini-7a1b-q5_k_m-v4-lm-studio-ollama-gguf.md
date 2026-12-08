# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de generacion de texto desarrollado por OVHai LLM (OVHcloud), distribuido originalmente en precision bf16 y en varias cuantizaciones GGUF. Esta ficha cubre la version Q5_K_M v4 publicada por el usuario ciselor59, que mantiene los pesos oficiales de OVHcloud sin modificar byte a byte y solo altera la plantilla de chat almacenada en la cabecera del GGUF. El modelo base cuenta con 6.775.272.608 parametros (aproximadamente 6,8 mil millones) y esta disenado para generacion conversacional con un modo de razonamiento configurable.

La relevancia de esta publicacion concreta es practica: la plantilla de chat v4 de Ciselor reduce la longitud de las respuestas un 24 % y el tiempo total de generacion un 24 % respecto a la plantilla original, manteniendo el mismo numero de aciertos en un banco de 40 preguntas. Ademas, el autor documenta metricas de fidelidad frente al modelo bf16 (perplejidad, divergencia KL y coincidencia de token top-1), lo que permite evaluar el coste real de la cuantizacion.

Una advertencia importante: el modelo usa una arquitectura propietaria denominada `olala` que requiere el fork de llama.cpp de OVHcloud. Ni llama.cpp estandar, ni LM Studio, ni Ollama, ni vLLM pueden cargar el archivo directamente; el autor proporciona un adaptador (Ciselor Adapter) para LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `olala` (transformer, detalles internos no disponibles); requiere fork de llama.cpp de OVHcloud |
| Parametros totales | 6.775.272.608 (aprox. 6,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el modelo base ofrece q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | no disponible (el benchmark incluye preguntas en frances e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del archivo: 5,99 GB; repo: 6,0 GB) |

## Arquitectura y entrenamiento

La arquitectura exacta no se detalla en la informacion disponible; el modelo se identifica con el identificador `olala` y requiere un fork especifico de llama.cpp mantenido por OVHai LLM, lo que sugiere modificaciones respecto a las arquitecturas estandar soportadas por llama.cpp upstream. El modelo base pesa 13,59 GB en bf16, coherente con los 6,8 mil millones de parametros indicados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si menciona un parametro `reasoning_effort` con valores `low`, `medium`, `high` y `none`, lo que indica un modo de razonamiento con esfuerzo configurable; la plantilla v4 de esta publicacion fija `low` por defecto y desaconseja `none` por generar bucles de repeticion en las pruebas del autor. La unica innovacion documentada en esta publicacion es la plantilla de chat optimizada, que acorta las respuestas sin degradar la precision en el banco de prueba.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low`, `medium`, `high`; `none` desaconsejado).
- Respuestas en frances e ingles segun las preguntas del benchmark publicado (cobertura multilingue completa no disponible).
- Ejecucion en CPU mediante el fork de llama.cpp de OVHcloud, con flags recomendados `-fa 1 -nr`.
- Integracion en LM Studio y Ollama a traves del Ciselor Adapter (descarga y ejecucion del modelo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede ejecutarse en un portatil convencional (probado en un Intel i7-9750H a 6 hilos con 22,34 tokens/s), lo que lo hace adecuado para prototipos de chat sin GPU.
- Despliegue en entornos con GPU limitada o inexistente: al funcionar en CPU con cuantizacion Q5_K_M, encaja en estaciones de trabajo sin acelerador dedicado, aunque OVHcloud advierte de posibles NaN en algunos backends GPU con archivos cuantizados.
- Chat integrado en LM Studio u Ollama: mediante el Ciselor Adapter, un usuario final puede descargar y ejecutar el modelo con doble clic, util para demos internas o evaluaciones rapidas por parte de equipos no tecnicos.
- Evaluacion de cuantizaciones: las metricas de perplejidad (13,91 ± 0,63), divergencia KL (0,0218) y coincidencia top-1 (92,2 %) frente a bf16 permiten usar este archivo como referencia para estudiar el impacto de Q5_K_M en un modelo de 6,8 B.
- Generacion de respuestas breves y controladas: la plantilla v4 reduce un 24 % los tokens generados (17.513 frente a 23.196), adecuada para aplicaciones donde el coste por token o la latencia importan y las respuestas largas no aportan valor.
- Reproduccion de experimentos de razonamiento: el repositorio incluye `benchmark_v4_questions.json` con 40 preguntas y respuestas esperadas, util para comparar configuraciones de plantilla y esfuerzo de razonamiento de forma reproducible.
- Procesamiento por lotes en servidor sin GPU: con `llama-server` y el fork de OVHcloud, puede levantarse un endpoint HTTP local para tareas de generacion por lotes a 22 tokens/s por hilo de CPU.

## Benchmarks y rendimiento

Resultados del banco de 40 preguntas publicado por el autor (temperatura 0, una ejecucion por pregunta, maximo 2.000 tokens, CPU Intel i7-9750H a 6 hilos, `llama-cli` commit `55c22dc`, flags `-fa 1 -nr -ctk q8_0 -ctv q8_0`):

| Configuracion | Aciertos | Fallos | Bucles de repeticion | Tokens generados |
|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 |
| Q5_K_M v4 (esta publicacion) | 35 | 3 | 2 | 17.513 |
| Ciselor 3.7G v4 (referencia) | 35 | 2 | 3 | 16.296 |

Metricas de fidelidad frente a bf16 (wikitext-2 test, 16 chunks de 512 tokens, `llama-perplexity` del fork de OVHcloud, CPU, `-fa on -nr`):

| Archivo | Tamano | Perplejidad | KLD vs bf16 | Coincidencia top-1 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| Q5_K_M v4 (esta publicacion) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 ± 0,5 % |

Rendimiento medido con `llama-bench` (misma CPU, 6 hilos, 5 ejecuciones, 128 tokens): 22,34 ± 0,14 tokens/s. Tiempo total de las 40 preguntas: 18,4 min (frente a 24,2 min de la plantilla original y 17,3 min del archivo de 3,7 GB). Tiempo de reloj incluyendo carga del modelo: 20,2 min frente a 26,0 min. El autor advierte que se trata de una ejecucion por pregunta y que los resultados son indicativos, no estadisticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el autor solo documenta ejecucion en CPU. El archivo ocupa 5,99 GB en disco y debe caber en RAM para inferencia en CPU.
- GPU recomendadas: no disponibles; OVHcloud advierte que los archivos cuantizados de Olala pueden producir NaN en algunos backends GPU.
- Cabe en GPU de consumo: no confirmado; el fabricante desaconseja o advierte sobre el uso en GPU con cuantizaciones.
- CPU de referencia probada: Intel i7-9750H a 6 hilos, con 22,34 tokens/s.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (`llama-cli`, `llama-server`, `llama-bench`, `llama-perplexity`). LM Studio y Ollama solo mediante el Ciselor Adapter. vLLM, TGI y llama.cpp estandar no son compatibles.
- Flags recomendados: `-fa 1` (flash attention) y `-nr` (`--no-repack`) en x86.
- Latencia y throughput: 22,34 tokens/s en la CPU de referencia; 18,4 min para 40 preguntas con la plantilla v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Q5_K_M v4 (esta publicacion) | 6,8 B | no disponible | Q5_K_M (5,99 GB) | Apache 2.0 | Fork de llama.cpp de OVHcloud; LM Studio/Ollama via adaptador |
| Olala v1.0 mini 7A1B bf16 (OVHcloud) | 6,8 B | no disponible | bf16 (13,59 GB) | Apache 2.0 | Fork de llama.cpp de OVHcloud |
| Ciselor 3.7G v4 (misma familia) | no disponible | no disponible | 3,72 GB | Apache 2.0 | Fork de llama.cpp de OVHcloud; LM Studio/Ollama via adaptador |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Mistral, Qwen) en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento entre arquitecturas distintas.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo no carga en llama.cpp estandar, LM Studio, Ollama ni vLLM sin el fork de OVHcloud o el Ciselor Adapter. Los botones "Use this model" de Hugging Face no funcionan con este archivo.
- Riesgo de NaN en GPU: OVHcloud advierte que las cuantizaciones de Olala pueden producir NaN en algunos backends GPU; el autor solo valido la ejecucion en CPU.
- Bucles de repeticion: incluso con la plantilla v4 se observaron 2 bucles de repeticion en 40 preguntas a temperatura 0; el modelo bf16 original presenta 6. El valor `reasoning_effort: none` provoco bucles en las pruebas del autor.
- Errores detectados en el benchmark: respuestas incorrectas en una pregunta trampa sobre meses con 28 dias (ningun archivo acierta), en `len('bonjour')` (respondio 6 en lugar de 7, error atribuido al razonamiento mas corto de la plantilla v4) y en una conjugacion francesa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura de idiomas: no declarada; el benchmark solo cubre frances e ingles, por lo que el rendimiento en castellano no esta verificado.
- Longitud de contexto: no documentada, lo que impide planificar casos de uso con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de atribucion (NOTICE) de OVHcloud debe conservarse.
- Metodologia de benchmark limitada: una sola ejecucion por pregunta, 40 preguntas, sin intervalos de confianza; los resultados son indicativos, no estadisticamente significativos.
- Modelo de nicho: 959 descargas y 0 likes en el momento de la consulta, con ecosistema de herramientas muy reducido.

## Enlaces

- Repositorio Hugging Face de esta publicacion: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Ciselor Adapter para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga directa del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Enlaces de descarga de los modelos oficiales de OVHcloud: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio#models
- Version de 3,7 GB: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
