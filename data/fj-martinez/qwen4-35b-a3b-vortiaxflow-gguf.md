# FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen4-35B-A3B-VortiaxFlow-GGUF es una redistribucion en formato GGUF del modelo Qwen4-35B-A3B de Qwen, cuantizado con el esquema Unsloth Dynamic UD-IQ2_XXS y empaquetado por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que permite la transmision (streaming) de los expertos MoE desde el SSD del dispositivo. El objetivo del proyecto es ejecutar un modelo MoE de aproximadamente 35.000 millones de parametros totales (unos 3.000 millones activos) en un iPhone de forma completamente offline, algo inviable si se intentase cargar todo el modelo en la memoria que iOS concede a una aplicacion.

La relevancia del proyecto radica en la combinacion de tres piezas: una cuantizacion agresiva de 2 bits (UD-IQ2_XXS) que reduce el peso de los expertos, un motor de inferencia que mantiene en GPU solo una fraccion residente (~1,6 GB) y una cache de expertos (~4,4 GB) mientras lee el resto bajo demanda desde el SSD, y una capa de multi-token prediction (MTP) reentrenada para esta cuantizacion concreta que actua como decodificacion especulativa. El autor reporta velocidades de generacion de hasta 53,6 tokens por segundo escribiendo codigo y 45,2 tokens por segundo en chat en un iPhone 18 Pro Max.

El modelo base pertenece a la familia Qwen4, con arquitectura hibrida de 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos con 8 activos mas un experto compartido, y conexiones hiper x4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), MoE con 256 expertos (8 activos + 1 compartido), x4 hyper-connections, capa MTP y tabla n-gram |
| Parametros totales | ~35B (56.807.870.920 parametros en pesos completos segun metadatos del Hub), mas tabla n-gram de 20B y capa MTP de 2B |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (solo se modifica la capa MTP); output head en Q5_K con shortlist q1_0 de 1.024 tokens |
| Idiomas soportados | No disponibles en metadatos; el autor menciona espanol e ingles en las mediciones y en el dataset de entrenamiento de MTP |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos ficheros: parte 1 de 12,17 GB y parte 2 de 11,52 GB (tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina 30 capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con 10 capas de atencion dispersa QSA, dentro de un bloque MoE con 256 expertos por capa, de los cuales se activan 8 mas un experto compartido. Las conexiones hiper x4 conectan las capas. Los pesos de este repositorio son identicos a los del fichero de Unsloth salvo la capa MTP: no se ha recuantizado nada, solo se han reordenado los tensores y se ha anadido una copia podada de la output head junto con 5 predictores pequenos aprendidos.

La capa de multi-token prediction (MTP) de Qwen fue reentrenada parcialmente (52 millones de parametros, todo excepto sus expertos y su indexador de atencion) para que los borradores que propone coincidan con lo que acepta esta cuantizacion concreta. El entrenamiento se realizo sobre los valores cuantizados, encadenando los 4 pasos de borrador tal como ocurre en inferencia, y con unas 10.200 conversaciones en espanol e ingles generadas por el propio modelo cuantizado, incluyendo codigo; parte de las preguntas proviene de OpenAssistant/oasst2 (solo se usaron las preguntas). Las otras 40 capas no se tocaron.

El motor Vortiax Flow lee del SSD los expertos MoE que no caben en memoria. En el iPhone 18 Pro Max se mantienen ~1,6 GB de pesos residentes en GPU y una cache de ~4,4 GB de expertos (131 de los 256 expertos por capa); el resto se lee bajo demanda. La output head se usa en Q5_K con una shortlist q1_0 de 1.024 tokens candidatos por paso, cuyas puntuaciones finales son las exactas de Q5_K.

## Capacidades

- Generacion de texto conversacional multi-turno en espanol e ingles.
- Razonamiento con modo thinking (la capa MTP tambien hace borrador del razonamiento; el autor reporta 46,1 tok/s con thinking activado).
- Generacion de codigo: el autor midio la escritura de una pagina HTML+CSS de ~3.000-4.000 tokens a 53,6 tok/s con MTP.
- Decodificacion especulativa mediante MTP con hasta 4 tokens borrador por paso, con umbrales de probabilidad por paso (0,40, 0,20, 0,75, 0,80) y corte acumulado de la cadena (0,40, 0,25, 0,30, 0,35).
- Ejecucion on-device completamente offline en iOS (iPhone), con streaming de expertos desde SSD.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo gestiona chat multi-turno con contexto de miles de tokens (el autor midio prefill de 801 tok/s con un prompt de 2.357 tokens) sin conexion a red, manteniendo ~45 tok/s con MTP en respuestas largas.
- Generacion de codigo en movil: escribir paginas HTML+CSS o fragmentos de codigo de 3.000-4.000 tokens a 53,6 tok/s con un 89 % de tokens borrador aceptados, adecuado para editores o asistentes de codigo en dispositivo.
- Razonamiento con modo thinking en dispositivo: el modelo puede activar razonamiento extendido (46,1 tok/s con MTP, 33,5 tok/s sin MTP) para tareas que requieren pasos intermedios sin depender de la nube.
- Prototipado y evaluacion de motores de inferencia MoE con streaming: util para desarrolladores que quieran probar tecnicas de expert streaming, decodificacion especulativa con MTP reentrenada y shortlist de output head sobre hardware con memoria limitada.
- Aplicaciones de privacidad estricta: al ejecutarse completamente offline, el modelo es apto para escenarios donde los datos no pueden salir del dispositivo (notas personales, borradores, analisis de texto local).
- Educacion y demos tecnicas: permite demostrar en un telefono la ejecucion de un modelo de ~35B totales / ~3B activos con cuantizacion de 2 bits y tecnicas de streaming, como material de formacion o charlas.
- Integracion en pipelines compatibles con GGUF: al ser un GGUF estandar (salvo el reordenado de tensores y la capa MTP), puede servir como referencia para comparar calidad frente al build Q8_0 (el autor reporta la misma calidad medida por divergencia KL en texto en espanol e ingles).

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en un iPhone 18 Pro Max (12 GB, A20 Pro) con decodificacion greedy y generacion medida sobre los tokens 10-149 de la respuesta. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Prueba | Prefill | Time to first token | Generacion |
|---|---|---|---|
| Prompt de 48 tokens | 81 tok/s | 0,59 s | 31,0 tok/s |
| Prompt de 749 tokens | 437 tok/s | 1,71 s | 31,2 tok/s |
| Prompt de 2.357 tokens | 801 tok/s | 2,94 s | 30,9 tok/s |
| Prompt de 2.815 tokens | 859 tok/s | 3,3 s | no disponible en la misma fila |

| Prueba con MTP | Generacion | Borradores aceptados |
|---|---|---|
| Escritura de codigo (HTML+CSS, ~3.000-4.000 tokens) | 53,6 tok/s | 89 % (4,27 tokens por paso) |
| Chat con chat sampling (media de 3 respuestas largas) | 45,2 tok/s | 56-64 % |
| Thinking activado | 46,1 tok/s | 68 % |

Sin MTP, el autor reporta ~31 tok/s en generacion y 33,5 tok/s en la prueba de thinking. El prefill se procesa en lotes, de modo que prompts mas largos resultan mas rapidos por token porque cada lote lee del SSD los expertos que toca. La calidad se valida frente al build Q8_0 mediante divergencia KL en texto en espanol e ingles, con resultados equivalentes con y sin los kernels rapidos de GPU.

## Requisitos de hardware

- VRAM/RAM residente en iPhone 18 Pro Max: ~1,6 GB de pesos residentes en GPU y ~4,4 GB de cache de expertos (131 de 256 expertos por capa); el resto del modelo (parte 1 de 12,17 GB y parte 2 de 11,52 GB) permanece en SSD y se lee bajo demanda.
- Tamano total del repositorio: 36,1 GB; los dos ficheros GGUF suman 12,17 GB + 11,52 GB = 23,69 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada para escritorio o servidor; el autor solo documenta iPhone 18 Pro Max (A20 Pro, 12 GB).
- Cabida en GPU consumer: no disponible en la informacion proporcionada. El modelo esta pensado para ejecutarse con streaming de expertos desde SSD, no para cargarse completo en VRAM.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD, repositorio https://github.com/FJ-Martinez/vortiax-flow). Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible; al ser un GGUF con tensores reordenados y capa MTP modificada, la compatibilidad con llama.cpp estandar no esta garantizada.
- Latencia y throughput: prefill entre 81 y 859 tok/s segun longitud del prompt; time to first token entre 0,59 s y 3,3 s; generacion entre 31 tok/s sin MTP y hasta 53,6 tok/s con MTP escribiendo codigo.
- Ajustes de despliegue relevantes: `--draft-p-min auto` para la curva de borrador por paso y `LLAMA_HEAD_SHORTLIST=q1_0:1024` para la shortlist de la output head.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortiaxFlow-GGUF (este) | ~35B totales / ~3B activos (+20B n-gram, +2B MTP) | No disponible | 31-53,6 tok/s en iPhone 18 Pro Max; calidad equivalente a Q8_0 por KL | Apache 2.0 | Hugging Face (GGUF, 2 ficheros) |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ2_XXS) | ~35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

El modelo de este repositorio se diferencia de los dos anteriores por el reordenado de tensores, la capa MTP reentrenada para la cuantizacion UD-IQ2_XXS, la output head en Q5_K con shortlist q1_0 y el soporte de streaming de expertos en Vortiax Flow. No se dispone de datos de benchmarks de calidad para establecer una comparativa numerica frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la unica validacion de calidad es la divergencia KL frente al build Q8_0 en texto en espanol e ingles.
- La cuantizacion UD-IQ2_XXS es de 2 bits, lo que implica una perdida de precision frente a cuantizaciones mayores; el autor afirma calidad equivalente al Q8_0 segun KL, pero no se aportan metricas por tarea.
- Los kernels rapidos de GPU que usa el motor en este telefono redondean de forma distinta, por lo que el texto generado puede diferir de la ruta de streaming estandar.
- La capa MTP fue reentrenada con ~10.200 conversaciones en espanol e ingles generadas por el propio modelo cuantizado; el dataset de entrenamiento de MTP es limitado y solo cubre esos dos idiomas.
- Los idiomas soportados no estan declarados en los metadatos del Hub; las mediciones y el entrenamiento de MTP se limitan a espanol e ingles.
- La longitud de contexto no esta disponible en la informacion proporcionada; las mediciones de prefill llegan hasta 2.815 tokens, pero no se especifica el maximo soportado.
- El modelo esta empaquetado para Vortiax Flow, un fork de llama.cpp; no hay garantia de compatibilidad con llama.cpp estandar, Ollama, vLLM o TGI debido al reordenado de tensores y a la capa MTP modificada.
- El rendimiento depende criticamente del almacenamiento: los expertos se leen del SSD bajo demanda, por lo que un SSD lento degradara el throughput y el time to first token.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion de Unsloth deben cumplir sus propias condiciones (ambas Apache 2.0 segun los metadatos).
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de ~3B parametros activos con cuantizacion de 2 bits, es razonable esperar mayor propension a errores factuales que en versiones de mayor precision, aunque no hay datos publicados que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- README en espanol: https://huggingface.co/FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF/blob/main/README.es.md
