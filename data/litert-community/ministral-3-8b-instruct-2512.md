# litert-community/Ministral-3-8B-Instruct-2512

## Resumen

Ministral-3-8B-Instruct-2512 (LiteRT-LM) es la version convertida al formato `.litertlm` del modelo instructivo de 8.400 millones de parametros de Mistral AI, publicada por la comunidad `litert-community` para su ejecucion en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo base es un transformer decoder-only denso disenado por Mistral AI para despliegue en el borde, y esta conversion elimina el codificador de vision del lanzamiento original: los ficheros distribuidos son exclusivamente de texto.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados listos para consumir en movil, portatil y CPU de escritorio sin necesidad de compilar el grafo: un fichero int8 de 8,64 GB, un fichero int4 de 5,04 GB y una variante int4 especifica para GPU de Mac (5,03 GB) con menos operaciones por token. En un Mac Studio M4 Max el fichero int4 decodifica a 61,7 tok/s en GPU y en un Galaxy S26 alcanza 5,6-5,7 tok/s tambien en GPU.

El contexto efectivo de los ficheros es de 4.096 tokens, muy por debajo de los 256K que soporta la arquitectura original, y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 34 capas, hidden size 4096, 32 cabezas de atencion y 8 cabezas KV, embeddings no atados |
| Parametros totales | 8.489.553.920 en los tensores de origen (8,4B lenguaje + 0,4B codificador de vision en el lanzamiento original; el codificador no esta incluido en estos ficheros) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en estos ficheros; 256K en la arquitectura del modelo base |
| Tipos de cuantizacion | int8 dinamico en lineales con activaciones en float; int4 blockwise-32 + OCTAV en lineales con embedding int8 |
| Idiomas soportados | 11 idiomas segun Mistral AI (de ingles a arabe); la lista completa no esta detallada en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), grafo GPU-composite; pesos de origen derivados del repo BF16 |
| Vocabulario | 131.072 tokens con embeddings no atados |
| Tamano de los ficheros | int8: 8,64 GB; int4: 5,04 GB; int4 Mac GPU: 5,03 GB |
| Herramienta de conversion | litert-torch 0.9.4 |
| Runtime probado | litert-lm 0.18.0 (base), 0.20/0.21 (fichero Mac) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 34 capas con hidden size 4096, 32 cabezas de atencion y 8 cabezas KV (atencion agrupada con ratio 4:1), vocabulario de 131.072 tokens y embeddings no atados. Mistral AI lo describe como el modelo equilibrado de la familia Ministral 3 y como su version post-entrenada para chat e instrucciones. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las innovaciones tecnicas relevantes estan en la capa de conversion y despliegue, no en el entrenamiento: los ficheros incorporan un grafo GPU-composite con las 7 firmas del decoder delegadas por completo en la GPU. El fichero int4 usa cuantizacion blockwise de tamano 32 combinada con OCTAV para los lineales y mantiene la tabla de embedding en int8 como seccion separada. La variante Mac (`_int4_mac_gpu_v0200`) copia numero a numero las matrices del fichero int4 y solo cambia el grafo, reduciendo el numero de pasos por token; segun la model card, sobre un Apple M5 Max con LiteRT-LM 0.21.0 y contexto de 4.096 tokens, genera respuestas 1,09 veces mas rapido y procesa un prompt de 1.024 tokens 1,10 veces mas rapido que el fichero int4 estandar. Con prompts largos (entre 2.300 y 3.600 tokens) la diferencia es cualitativa: el fichero int4 estandar copio correctamente un numero de 48 digitos 0 veces de 9, mientras que el fichero Mac lo consiguio 9 veces de 9.

## Capacidades

- Generacion de texto en modo chat e instrucciones, con prompt de sistema por defecto de 524 tokens.
- Razonamiento y matematicas basicas: 96 sobre 100 en GSM8K (n=100) para los ficheros int8 e int4 en GPU de Mac, frente a 95 del modelo bf16 de referencia.
- Conversaciones multi-turno: verificada una conversacion de tres turnos en ambos ficheros y ambos backends (CPU y GPU), con arrastre correcto del contenido del primer turno.
- Copia y manipulacion de cadenas largas: con el fichero Mac, copia correcta de numeros de 48 digitos en 9 de 9 intentos con prompts de 2.300 a 3.600 tokens.
- Capacidades multilingues: 11 idiomas declarados por Mistral AI, del ingles al arabe.
- Recomendacion del autor: temperatura inferior a 0,1 para uso diario y produccion.
- Vision: no disponible en estos ficheros (el codificador de vision del lanzamiento original fue excluido de la conversion).
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de chat en movil Android: el fichero int4 (5,04 GB) se ejecuta en el Galaxy S26 a 5,6-5,7 tok/s en GPU, lo que permite integrar un asistente local sin conexion en una aplicacion nativa mediante LiteRT-LM.
- Procesamiento de documentos en portatil Apple Silicon: con el fichero Mac y LiteRT-LM 0.20 o 0.21, la decodificacion a 61,7 tok/s en un M4 Max hace viable resumir y reescribir textos de hasta 4.096 tokens de forma interactiva.
- Extraccion y verificacion de datos estructurados: la fiabilidad del fichero Mac copiando numeros de 48 digitos (9/9 con prompts de hasta 3.600 tokens) lo hace apto para tareas de transcripcion de identificadores, importes o referencias largas.
- Clasificacion y enrutado de tickets en CPU de escritorio: el fichero int8 (8,64 GB) procesa 1.024 tokens de prefill mas 256 de decodificacion en 30,5 s en la CPU de un M4 Max, suficiente para lotes nocturnos o colas de baja concurrencia.
- Aprendizaje y prototipado de IA en el borde: el runtime LiteRT-LM y los ficheros `.litertlm` permiten reproducir un pipeline completo de inferencia local (tokenizacion, prefill, decodificacion, delegacion GPU) sin infraestructura en la nube.
- Asistente de redaccion con requisitos de privacidad: al ejecutarse integramente en el dispositivo y recomendar temperatura inferior a 0,1, encaja en entornos donde no se pueden enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: los tres ficheros (int8, int4 e int4 Mac) permiten medir el impacto de la cuantizacion en calidad (GSM8K 96 frente a 95 en bf16) y velocidad dentro de un mismo pipeline.

## Benchmarks y rendimiento

| Metrica | bf16 (transformers) | int8 | int4 |
|---|---|---|---|
| GSM8K (n=100) | 95 | 96 | 96 |
| Verificacion de 8 preguntas (temperatura 0) | 8/8 | 8/8 (CPU y GPU) | 8/8 (CPU y GPU) |
| Prefill 1.024 tokens + 256 decodificados, Mac M4 Max GPU (s) | no disponible | 6,79 | 5,45 |
| Prefill 1.024 tokens + 256 decodificados, Mac M4 Max CPU (s) | no disponible | 30,5 | 38,3 |
| Prefill 1.024 tokens + 256 decodificados, Galaxy S26 GPU (s) | no disponible | no ejecutado | 55,0 y 56,4 |
| Prefill 1.024 tokens + 256 decodificados, Pixel 8a | no disponible | no ejecutado (supera la RAM) | detenido por la regla de memoria |

Mediciones adicionales de la model card: el fichero int4 decodifica a 61,7 tok/s en la GPU de un Mac Studio M4 Max con litert-lm 0.18.0, y a 5,6-5,7 tok/s en la GPU de un Galaxy S26 con el binario Android precompilado. El fichero int4 es un 41,7 % mas pequeno que el int8. En la GPU del Galaxy S26 las 7 firmas del decoder se delegaron en OpenCL (1.586, 1.417 y 1.448 operaciones segun la firma). No se realizaron mediciones en iOS ni en GPU de PC.

## Requisitos de hardware

- VRAM/RAM necesaria para inferencia: 8,64 GB con el fichero int8; 5,04 GB con el fichero int4; 5,03 GB con el fichero Mac. El Pixel 8a no puede cargar el int8 porque supera su RAM; con el int4 la ejecucion fue detenida por la regla de memoria del autor.
- Mac Apple Silicon: fichero Mac (`_int4_mac_gpu_v0200`) con LiteRT-LM 0.20 o 0.21 para GPU; probado en Mac Studio M4 Max y M5 Max. Con versiones anteriores del runtime, usar el fichero int4 estandar (probado con 0.18.0).
- Android: fichero int4 con binario Android precompilado; probado en Galaxy S26.
- CPU de escritorio: fichero int8, que en la CPU del Mac M4 Max es mas rapido que el int4 (30,5 s frente a 38,3 s en la prueba de prefill y decodificacion) porque su prefill es el doble de rapido.
- GPU de PC e iPhone: no probados segun la model card; el autor recomienda empezar por el fichero int4 en GPU de PC.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm`) versiones 0.17.1, 0.18.0, 0.20 y 0.21; conversion con litert-torch 0.9.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver la tabla de benchmarks (61,7 tok/s en M4 Max GPU con int4; 5,6-5,7 tok/s en Galaxy S26 GPU; 5,45 s en M4 Max GPU para 1.024 de prefill y 256 decodificados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento conocido |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512 (LiteRT-LM, este repo) | 8,4B lenguaje | 4.096 en estos ficheros (256K en la arquitectura) | `.litertlm` (int8, int4, int4 Mac) | Apache 2.0 | GSM8K 96 (int8 e int4); 61,7 tok/s en M4 Max GPU |
| mistralai/Ministral-3-8B-Instruct-2512 (original) | 8,4B lenguaje + 0,4B vision | 256K | FP8 (repo estandar) y BF16 (repo BF16) | Apache 2.0 | GSM8K 95 en bf16; sin tasas de decodificacion en la informacion disponible |
| Ministral 3 8B (familia, otros tamanos) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se han proporcionado datos suficientes para comparar con alternativas de otros fabricantes del mismo rango de parametros y formato on-device.

## Limitaciones y advertencias

- Solo texto: el codificador de vision del lanzamiento original no esta incluido en estos ficheros, por lo que cualquier caso de uso con imagenes requiere el modelo base en otro formato.
- Contexto reducido a 4.096 tokens frente a los 256K de la arquitectura original; los prompts largos deben recortarse o fragmentarse.
- El fichero int4 estandar muestra degradacion severa en tareas de copia con prompts largos (0 de 9 copias correctas de un numero de 48 digitos con prompts de 2.300 a 3.600 tokens), mientras que el fichero Mac resuelve 9 de 9. Elegir el fichero en funcion de la tarea y la plataforma.
- El fichero Mac solo se valido en Mac; no hay pruebas en iPhone ni en GPU de PC. Si se usa LiteRT-LM con version posterior a la probada, conviene medir ambos ficheros antes de decidir.
- Los ficheros no se han medido en iOS y el int8 no cabe en dispositivos con poca RAM, como el Pixel 8a.
- Riesgo de alucinacion: no se reportan tasas especificas; la recomendacion de temperatura inferior a 0,1 sugiere que el autor prioriza salidas deterministas para produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado conserva las obligaciones de atribucion y de copia del aviso de licencia.
- El modelo tiene 8,4B parametros densos, por lo que el coste de memoria es significativo para despliegue en moviles de gama media.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ministral-3-8B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Modelo base en BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
