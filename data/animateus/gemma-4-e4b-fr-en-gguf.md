# Animateus/gemma-4-E4B-fr-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-fr-en-GGUF` es una distribucion en formato GGUF del checkpoint base `google/gemma-4-E4B` de Google, modificada por el usuario Animateus para reducir drasticamente el vocabulario del tokenizador. El modelo original cuenta con 262.144 tokens en su vocabulario; esta version conserva unicamente 88.756, correspondientes a los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) en frances e ingles americano, ademas de todos los tokens de control, byte y ASCII imprimibles. El resultado es un archivo Q6_K de 4,31 GB frente a los 6,22 GB de la version completa.

La motivacion declarada es el despliegue en dispositivo (on-device) para el sistema de sugerencias de texto TypeSeer, donde el tamano del vocabulario impacta directamente en el consumo de memoria y en la latencia de decodificacion. El modelo conserva la misma arquitectura, capas y pesos que el checkpoint original; solo se eliminan filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizador, con renumeracion de los identificadores de token.

Es relevante ahora porque demuestra una tecnica practica de compresion de vocabulario para modelos pequenos orientados a inferencia local, con mediciones concretas de impacto en calidad por idioma. No es una release oficial de Google y no incluye los codificadores de audio ni de vision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), pesos base `google/gemma-4-E4B` |
| Parametros totales | 5.209.928.234 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unica variante publicada |
| Idiomas soportados | Frances e ingles americano (vocabulario optimizado); otros idiomas funcionan con peor rendimiento |
| Licencia | Apache 2.0, con restricciones de uso adicionales de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Gemma 4, distribuido como checkpoint base (no ajustado por instrucciones). Esta version no reentrena ni modifica los pesos del modelo: parte de la conversion a bf16 mediante `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorta las filas del vocabulario y cuantiza a Q6_K con la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. Las capas y los pesos restantes son identicos al original.

La innovacion tecnica principal es el recorte de vocabulario: se mantienen los 88.756 tokens que superan el umbral de frecuencia en el corpus bilingue, los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges del tokenizador, renumerando los identificadores y remapeando los tokens especiales. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin formato de chat).
- Sugerencia de texto en tiempo real: el caso de uso declarado por el autor, con mediciones de continuacion a temperatura 0.
- Prediccion de siguiente token con vocabulario reducido, optimizada para frances e ingles americano.
- Funcionamiento degradado en otros idiomas: las palabras fuera del vocabulario se representan con tokens mas cortos o bytes.
- Soporte de tool calling: no disponible (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no incluidos en esta distribucion (los codificadores fueron eliminados).
- Capacidades multilingues: limitadas al frances e ingles; el resto de idiomas pierde calidad de forma notable.

## Casos de uso

- Sugerencia de texto en dispositivo: integracion en teclados o editores para autocompletar en frances e ingles, con un pico de memoria de 422 MB y 0,6 s de CPU en la prueba de 120 pulsaciones, adecuado para moviles y equipos sin GPU dedicada.
- Autocompletado en aplicaciones de escritorio: el archivo Q6_K de 4,31 GB cabe en equipos de consumo y permite inferencia local con llama.cpp sin conexion.
- Prototipado de interfaces de escritura asistida: el modelo base sirve para experimentar con continuacion de texto sin las restricciones de un modelo ajustado por instrucciones.
- Investigacion sobre compresion de vocabularios: las mediciones por idioma (frances, ingles, polaco) permiten estudiar el impacto del recorte de vocabulario en la calidad de prediccion.
- Filtrado y clasificacion de texto bilingue: la reduccion de vocabulario acelera la decodificacion en tareas de continuacion y puntuacion de frases en frances e ingles.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para comparar Q6_K con imatrix frente a otras variantes del mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones propias de continuacion de texto:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| fr | si | 100,0% | 94,4% | 2,07 → 2,08 | 49,7% → 49,9% |
| en | si | 97,6% | 72,0% | 2,36 → 2,38 | 56,6% → 56,4% |
| pl | no | 0,0% | 14,6% | 1,84 → 0,43 | 42,8% → 16,8% |

Prueba de rendimiento con 120 pulsaciones: version completa 3,0 s (1,0 s de CPU, pico de 536 MB); version recortada 3,3 s (0,6 s de CPU, pico de 422 MB).

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 4,31 GB; se recomienda al menos 5-6 GB de VRAM o memoria unificada para cargarlo con margen.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (probado con build b11115), llama-cli con descarga directa desde Hugging Face (`llama-cli -hf Animateus/gemma-4-E4B-fr-en-GGUF:Q6_K`), y servidores compatibles con GGUF como Ollama o llama-server.
- Latencia y throughput: en la prueba del autor, 0,6 s de CPU y 422 MB de pico de memoria para 120 pulsaciones; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-fr-en-GGUF | 5.209.928.234 | no disponible | 88.756 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 5.209.928.234 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E4B | 5.209.928.234 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors |

La diferencia principal frente a las otras dos variantes es el tamano del vocabulario y, en consecuencia, el tamano del archivo (4,31 GB frente a 6,22 GB) y el consumo de memoria en inferencia. No se dispone de datos de rendimiento frente a modelos de otras familias.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse con formato de chat; hay que alimentarlo con texto sin formato para continuar.
- Rendimiento degradado fuera del frances y el ingles: en polaco la tasa de primera palabra correcta cae del 42,8% al 16,8% y los caracteres ahorrados bajan de 1,84 a 0,43.
- En ingles, aunque el vocabulario esta optimizado, la coincidencia de sugerencia exacta baja al 72,0% frente al modelo completo.
- Riesgo de alucinacion inherente a un modelo base de 5.200 millones de parametros; no se han publicado evaluaciones de sesgo.
- Restricciones de licencia: aunque el repositorio declara Apache 2.0, Google mantiene los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto, que siguen aplicando a estos pesos.
- No incluye los codificadores de vision ni de audio del modelo original.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- Sin resultados de benchmarks estandar publicados; las unicas metricas disponibles son las del autor en su tarea de continuacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Variante completa GGUF: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
