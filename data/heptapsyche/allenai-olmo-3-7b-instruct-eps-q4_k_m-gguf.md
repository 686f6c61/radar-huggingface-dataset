# HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-Q4_K_M-GGUF

## Resumen

AllenAI Olmo-3-7B-Instruct EPS Q4_K_M GGUF es una cuantizacion de 4 bits del modelo instructivo Olmo-3-7B de Allen Institute for AI, publicada por HeptaPsyche (Every Possible Service) dentro de un proyecto documentado de cuantizacion. El modelo base es un transformer denso de 7.298.011.136 parametros bajo licencia Apache 2.0, y esta version GGUF esta pensada para ejecucion local en llama.cpp y entornos compatibles.

El objetivo declarado de esta ronda de cuantizacion (Round 10) era obtener un fichero que se mantuviera 100% residente en una GPU consumer de 8 GB de VRAM (RTX 4070 Laptop) con margen real para el contexto. El resultado es un GGUF de 4.471.602.016 bytes (aproximadamente 4,5 GB) que, segun las mediciones del autor, ocupa 6.333 MB a 4K de contexto y 7.041 MB a 8K, incluyendo la cache KV.

La relevancia practica es doble: por un lado, demuestra que un modelo de 7B instructivo puede desplegarse integramente en hardware consumer modesto sin deriva medible de perplejidad; por otro, documenta de forma inusual las condiciones de la prueba (velocidad, residencia, bateria funcional), lo que facilita evaluar si encaja en un caso de uso concreto antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Olmo-3-7B-Instruct) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no especificada en la model card; residencia medida hasta 8K con margen y saturacion de la GPU en 16K |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); hermanos de la misma ronda: Q8_0 e IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `olmo-3-7b-instruct-q4_k_m.gguf`, 4.471.602.016 bytes) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que deriva de allenai/Olmo-3-7B-Instruct. El dato tecnico relevante que si se documenta es que Olmo-3 emplea atencion multi-cabeza completa (full-MHA) con 32 cabezas KV, lo que hace que la cache KV, y no los pesos, sea el factor limitante al ampliar el contexto en GPUs de 8 GB.

Respecto al proceso de cuantizacion: se convirtio el maestro en BF16 a GGUF F16 con `convert_hf_to_gguf.py` y despues se cuantizo a Q4_K_M con `llama-quantize` de llama.cpp. El autor reporta una perplejidad de 23,6594 frente a 24,0952 del original F16 sobre un texto mixto fijo, una diferencia dentro de la banda de ruido de ±3,6 de la prueba, por lo que la califica como sin deriva medible. No se detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instructivo, con seguimiento de instrucciones a nivel de linea exacta (probado con resultado palabra por palabra).
- Resumen de pasajes largos con fidelidad factual (prueba P1 superada, 143 palabras).
- Generacion de codigo verificada por ejecucion: la tarea P2 de filtro de ofertas produjo codigo que se ejecuta y devuelve los dos resultados esperados (29,43 $/h y 25,95 $/h).
- Recuperacion de informacion en listas largas (needle-in-list sobre 175 lineas de log).
- Conversacion multi-turno mediante plantilla de chat (con la salvedad tecnica indicada mas abajo).
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama, LM Studio y PocketPal.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido para este modelo base.

## Casos de uso

- Asistente local en portatil con GPU de 8 GB: el modelo se mantiene residente a 4K y 8K de contexto con 1,1-1,9 GB libres, lo que permite un chatbot privado sin conexion en un Dell G16 o equipo equivalente.
- Generacion de codigo en local para tareas acotadas: la prueba de filtro de ofertas demuestra que el codigo generado compila y se ejecuta correctamente, adecuado para scripts de transformacion de datos y utilidades internas.
- Resumen de documentos y actas: la prueba de resumen de pasaje con fidelidad factual lo hace util para condensar correos, informes o transcripciones dentro de la ventana de contexto.
- Extraccion de informacion en registros: la prueba needle-in-list sobre 175 lineas de log respalda su uso para localizar valores concretos en ficheros de trazas o tablas de texto.
- Prototipado rapido con Ollama o LM Studio: al ser un GGUF estandar, un desarrollador puede tener un endpoint compatible con la API de OpenAI en minutos para validar prompts antes de pasar a un modelo mayor.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: al caber en 8 GB, se puede servir en equipos de oficina con tarjetas consumer, reduciendo coste frente a instancias cloud.
- Evaluacion comparativa de cuantizaciones: sirve como referencia Q4_K_M frente a los hermanos Q8_0 (casi sin perdida, 7,9 GB) e IQ2_XXS (mas rapido, 100,16 t/s, con mayor deriva) para elegir el equilibrio adecuado.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Procesamiento de prompt | 3.321 t/s | llama-bench, offload completo a GPU, RTX 4070 Laptop 8 GB |
| Generacion | 53,19 t/s | llama-bench, offload completo a GPU |
| Perplejidad Q4_K_M | 23,6594 | texto mixto fijo |
| Perplejidad F16 original | 24,0952 | mismo texto, banda de ruido ±3,6 |
| Residencia a 4K de contexto | 6.333 MB | llama-server, slot unico, incluye cache KV |
| Residencia a 8K de contexto | 7.041 MB | llama-server, slot unico, incluye cache KV |
| Prueba de instruccion exacta | PASS | temperatura 0 |
| Resumen de pasaje P1 | PASS | 143 palabras, fiel a los hechos |
| Codigo P2 verificado por ejecucion | PASS | devuelve 29,43 $/h y 25,95 $/h |
| Needle-in-list (175 lineas) | PASS | temperatura 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6.333 MB a 4K de contexto y 7.041 MB a 8K, incluyendo cache KV con un solo slot en llama-server.
- GPU recomendadas: RTX 4070 Laptop 8 GB (hardware de referencia de las mediciones); cualquier GPU con 8 GB o mas permite residencia completa a contextos moderados.
- Cabe en GPU consumer: si, en tarjetas de 8 GB como la RTX 4070 Laptop; a 16K de contexto la cache KV (32 cabezas, full-MHA) satura la tarjeta.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench), Ollama, LM Studio, PocketPal; cualquier runtime compatible con GGUF.
- Latencia y throughput: 53,19 t/s de generacion y 3.321 t/s de procesamiento de prompt con offload completo en la RTX 4070 Laptop.
- Nota de arranque: si llama-server falla al cargar por la plantilla de chat de Olmo-3 (filtro `tojson` en la seccion de tools), arrancar con `--chat-template chatml`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct EPS Q4_K_M (esta ficha) | 7,30B | no especificado; residente hasta 8K en 8 GB | 53,19 t/s gen; perplejidad 23,66 | Apache 2.0 | GGUF, 201 descargas |
| Olmo-3-7B-Instruct EPS Q8_0 (misma ronda) | 7,30B | no especificado | Casi sin perdida (+0,84% perplejidad); ~7,9 GB residente | Apache 2.0 | GGUF |
| Olmo-3-7B-Instruct EPS IQ2_XXS (misma ronda) | 7,30B | residente con margen hasta 16K | 100,16 t/s; +5,1% deriva de perplejidad; un fallo de codigo documentado | Apache 2.0 | GGUF |

No se dispone en la informacion proporcionada de datos de benchmarks estandar para comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a un modelo de 7B: las pruebas funcionales superadas son de alcance limitado y no garantizan fidelidad en tareas abiertas.
- La deriva de perplejidad de la cuantizacion Q4_K_M se midio dentro de la banda de ruido de la prueba, pero no se ofrecen evaluaciones de calidad en tareas generativas mas alla de la bateria funcional.
- Limitacion de contexto practica: a 16K la cache KV satura la GPU de 8 GB; el contexto maximo del modelo base no se especifica en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano sin pruebas propias.
- Problema de compatibilidad documentado: algunas builds actuales de llama-server no parsean la plantilla de chat de Olmo-3; requiere `--chat-template chatml` como solucion.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base en su repositorio original.
- El modelo tiene 201 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente; las cifras proceden solo del banco de pruebas del autor.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Cuantizacion hermana IQ2_XXS: https://huggingface.co/HeptaPsyche/AllenAI-Olmo-3-7B-Instruct-EPS-IQ2_XXS-GGUF
- llama.cpp (runtime de referencia): https://github.com/ggml-org/llama.cpp
