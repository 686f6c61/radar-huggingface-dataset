# bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF

## Resumen

bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF es una cuantizacion en formato GGUF de 8 bits (Q8_0) del modelo Qwen4-35B-A3B en su variante "abliterated", un derivado sin censura del modelo base de Qwen. Lo publica el usuario bspar en Hugging Face y esta pensado para su uso con llama.cpp y motores compatibles con GGUF, incluyendo capacidad de imagen-texto a texto mediante un proyector de vision separado en BF16.

El modelo es de arquitectura MoE (mixture of experts) con 35B de parametros en la nomenclatura del nombre (A3B indica aproximadamente 3B activos), y la cuantizacion Q8_0 convierte todas las matrices de pesos del cuerpo a 8 bits, manteniendo en BF16 la tabla de embeddings, la tabla "engram" (n-gramas) y el proyector de vision. El repositorio ocupa 80,6 GB repartidos en dos ficheros GGUF divididos mas el proyector.

Es relevante porque ofrece una version de 8 bits casi sin perdida medible frente a BF16, con evaluacion publicada en tareas como MMLU-Pro, BFCL, IFEval, MuSR, InfiniteBench y BigCodeBench, y porque la variante "abliterated" elimina las restricciones de rechazo del modelo original, algo demandado por desarrolladores que necesitan modelos sin filtros para aplicaciones de investigacion o generacion sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; incluye modulo "engram" (n-gramas) y proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (cuerpo), BF16 (embeddings, tabla engram, proyector de vision) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros divididos + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE, derivado de Qwen4-35B-A3B. La variante "abliterated" procede de orcarouter/Qwen4-35B-A3B-abliterated, que a su vez parte del modelo original de Qwen. La cuantizacion Q8_0 se realizo directamente desde los safetensors BF16 del modelo base mediante llama.cpp v1.1.1, usando convert_hf_to_gguf.py y llama-quantize. Todo el cuerpo de pesos se cuantizo a Q8_0; los embeddings de tokens, la tabla engram (n-gramas, en BF16 sin perdida) y el proyector de vision (BF16) permanecen sin cuantizar. No se uso matriz de importancia ni recuantizacion; ningun peso se almacena por debajo de 8 bits.

La innovacion tecnica destacable es el modulo "engram" (tabla de n-gramas) que se almacena en un fichero GGUF separado y en BF16, y la preservacion del proyector de vision para la tarea image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidad de vision: el pipeline es image-text-to-text y se incluye el proyector mmproj-BF16.gguf.
- Soporte de function calling / tool calling (evaluado en BFCL).
- Razonamiento multi-paso sobre narrativas largas (evaluado en MuSR).
- Seguimiento de instrucciones verificables (evaluado en IFEval).
- Generacion de codigo Python con ejecucion de tests (evaluado en BigCodeBench).
- Escritura y depuracion de codigo en repositorios grandes en contexto (InfiniteBench code debug).
- Preguntas sobre novelas completas en contexto (InfiniteBench longbook choice).
- Variante "abliterated" que elimina los rechazos de seguridad del modelo original.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede gestionar conversaciones multi-turno y function calling para consultar sistemas externos, gracias a su capacidad de tool calling (BFCL 77,8% en Q8_0).
- Generacion de codigo en produccion: soporta tool calling y generacion de Python que pasa tests unitarios (BigCodeBench 59,7%), integrable en pipelines de CI/CD.
- Depuracion de codigo en repositorios grandes: la capacidad de identificar errores inyectados en bases de codigo extensas (InfiniteBench code debug 86%) lo hace util para revisiones automatizadas.
- Analisis de documentos largos: la evaluacion en InfiniteBench longbook choice (87%) indica que puede responder preguntas sobre textos extensos en contexto.
- Asistentes con vision: mediante el proyector mmproj-BF16 puede procesar imagenes junto con texto para tareas de descripcion o extraccion de informacion.
- Investigacion sobre modelos sin censura: la variante abliterated permite estudiar comportamientos del modelo sin los filtros de rechazo, util en entornos de investigacion controlados.
- Razonamiento multi-paso en agentes: la puntuacion en MuSR (71,2%) y su capacidad de function calling lo hacen adecuado para flujos agenticos con varios pasos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentaje de acierto). La ultima columna es la semianchura de muestreo del 95% de la puntuacion BF16.

| Tarea | n | BF16 | BF16 seed 2 | Q8_0 | Q8_XL | MLX 43 GB | +/- |
|---|---|---|---|---|---|---|---|
| MMLU-Pro | 500 | 84,2 | 83,8 | 84,2 | 83,6 | 83,6 | 3,2 |
| BFCL | 400 | 78,0 | 79,0 | 77,8 | 79,5 | 79,5 | 4,1 |
| IFEval | 541 | 92,1 | 91,3 | 92,6 | 92,1 | 93,2 | 2,3 |
| MuSR | 250 | 73,2 | 71,2 | 71,2 | 72,4 | 74,4 | 5,5 |
| Longbook choice | 100 | 84,0 | 86,0 | 87,0 | 83,0 | 84,0 | 7,2 |
| Code debug | 100 | 86,0 | 87,0 | 86,0 | 87,0 | 87,0 | 6,8 |
| BigCodeBench | 300 | 59,0 | 59,7 | 59,7 | 59,7 | 62,3 | 5,6 |

Segun el autor, todas las puntuaciones cuantizadas quedan dentro de 3 puntos de la referencia y dentro de la semianchura de muestreo. El analisis de flips por muestra (test exacto de McNemar) no muestra diferencias significativas frente a BF16.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 80,6 GB (38,7 GB + 41,0 GB + 0,9 GB de proyector). Para cargar el modelo en Q8_0 se necesitan al menos ~80 GB de memoria total (VRAM o combinacion VRAM+RAM).
- GPU recomendadas: A100 80GB o H100 80GB para carga completa en GPU; en consumer GPU no cabe el modelo completo en una sola tarjeta.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y servidores compatibles con API OpenAI como se uso en la evaluacion (oMLX Splash engine). Tambien compatible con herramientas que soporten GGUF dividido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF | 56,4B totales (metadatos), ~3B activos | no disponible | MMLU-Pro 84,2; BFCL 77,8; IFEval 92,6 | Apache 2.0 | GGUF, 80,6 GB |
| bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF | igual | no disponible | MMLU-Pro 83,6; BFCL 79,5; IFEval 92,1 | Apache 2.0 | GGUF (build hermano) |
| orcarouter/Qwen4-35B-A3B-abliterated (MLX 43 GB) | igual | no disponible | MMLU-Pro 83,6; BFCL 79,5; BigCodeBench 62,3 | Apache 2.0 | MLX, ~6,2 bits/peso, solo texto |
| Qwen/Qwen4-35B-A3B (original) | igual | no disponible | no disponible en la informacion | Apache 2.0 | safetensors BF16 |

## Limitaciones y advertencias

- La variante "abliterated" elimina los rechazos de seguridad; puede generar contenido que el modelo original bloquearia. Requiere supervision y politicas de uso adecuadas en produccion.
- Riesgo de alucinacion presente como en cualquier LLM; no hay datos especificos de mitigacion.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado para castellano.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo requiere ~80 GB de almacenamiento y memoria para cargarse completo; no es viable en consumer GPU de una sola tarjeta.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que aplican los terminos de uso del modelo original de Qwen.
- El repositorio incluye dos ficheros GGUF divididos; es necesario cargar el primero y el segundo se detecta como parte 2 del split.
- La evaluacion se realizo con un harness concreto (Inspect, oMLX Splash); el rendimiento puede variar en otros motores.

## Enlaces

- https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF
- https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF
- https://inspect.aisi.org.uk/
