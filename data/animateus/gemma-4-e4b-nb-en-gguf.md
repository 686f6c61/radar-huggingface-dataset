# Animateus/gemma-4-E4B-nb-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-nb-en-GGUF` es una derivacion del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus en formato GGUF para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y poda del vocabulario original: se conservan unicamente los tokens relevantes para noruego bokmal (nb) e ingles estadounidense (en), reduciendo el vocabulario de 262.144 a 85.819 entradas. El resultado es un fichero Q6_K de 4,28 GB frente a los 6,22 GB de la version completa, pensado para sugerencias de texto en dispositivo dentro del producto TypeSeer.

El modelo conserva la arquitectura y los pesos del checkpoint base de Google; solo se eliminan filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizer, con renumeracion de los identificadores de token y remapeo de los tokens especiales. El resto de capas y pesos permanece intacto. Los codificadores de audio y vision no estan incluidos en este fichero, por lo que se trata de un modelo exclusivamente de texto.

Es relevante porque demuestra una tecnica de compresion agresiva orientada a despliegue en dispositivo: al recortar el vocabulario se reduce el tamano del fichero y el uso de CPU y memoria, a costa de degradar el rendimiento en idiomas no contemplados. El checkpoint base tiene 5.170.830.890 parametros totales. La licencia declarada es Apache 2.0, aunque el autor advierte de que las restricciones de uso de la familia Gemma de Google siguen aplicandose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint base Gemma 4 E4B; detalles de capas no disponibles) |
| Parametros totales | 5.170.830.890 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted, con imatrix) |
| Idiomas soportados | Noruego bokmal (nb) e ingles estadounidense (en) de forma optima; otros idiomas funcionan con degradacion notable |
| Licencia | Apache 2.0, con restricciones de uso de Gemma aplicables |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El fichero deriva del checkpoint base `google/gemma-4-E4B`, de arquitectura transformer, sin que la model card proporcione detalles sobre numero de capas, dimensiones ocultas, regimen de atencion ni composicion del dataset de entrenamiento original. No se ha realizado ningun ajuste fino adicional: los pesos de las capas son identicos a los del modelo base, convertidos a bf16 mediante `convert_hf_to_gguf.py` (build b11115) y posteriormente cuantizados a Q6_K con la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`.

La innovacion tecnica reside en la poda del vocabulario. Se conservan los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de embeddings y las entradas y merges correspondientes del tokenizer, renumerando los identificadores. El recorte se realizo con scripts propios de TypeSeer. No se incluyen los codificadores de audio ni de vision.

## Capacidades

- Generacion de texto autoregresiva como modelo base: continuacion de texto sin formato de chat ni instrucciones.
- Sugerencia de texto en dispositivo (text continuation) optimizada para noruego bokmal e ingles estadounidense.
- Manejo correcto del vocabulario recortado: 100,0% de coincidencia de tokens en nb y 97,6% en en respecto al modelo completo.
- Soporte de otros idiomas de forma degradada: el texto se representa con tokens mas cortos o bytes, con peor prediccion.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en este fichero (es un checkpoint base y no incluye codificadores multimodal).
- Capacidades multilingues: limitadas a nb y en de forma efectiva.

## Casos de uso

- Sugerencias de texto en teclados moviles: el modelo esta disenado para continuacion de texto en dispositivo con bajo consumo de CPU (0,6 s de CPU y 418 MB de pico en la prueba de 120 pulsaciones), lo que lo hace adecuado para autocompletado en tiempo real en noruego e ingles.
- Autocompletado en editores y campos de formulario: al mantener el 78,1% de sugerencias identicas en nb y el 72,0% en en respecto al modelo completo, sirve para prediccion de siguiente palabra en aplicaciones de escritura.
- Asistentes de escritura offline: su tamano de 4,28 GB y su ejecucion via llama.cpp permiten desplegarlo en equipos de sobremesa o portatiles sin GPU dedicada para correccion y continuacion de frases.
- Prototipado de pipelines de generacion de texto en llama.cpp: util como checkpoint base ligero para experimentar con decodificacion y cuantizacion antes de pasar a modelos mayores.
- Aplicaciones de nicho noruego-ingles: traduccion asistida o generacion de borradores bilingues donde el vocabulario recortado cubre la mayor parte del texto real.
- Evaluacion de tecnicas de poda de vocabulario: sirve como referencia para medir el impacto de recortar embeddings en calidad por idioma (comparativa nb/en frente a pl en la model card).

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Proporciona mediciones propias de continuacion de texto comparando el modelo recortado con el completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nb | si | 100,0% | 78,1% | 1,67 → 1,67 | 43,3% → 43,1% |
| en | si | 97,6% | 72,0% | 2,36 → 2,38 | 56,6% → 56,4% |
| pl | no | 0,0% | 15,6% | 1,84 → 0,43 | 42,8% → 17,0% |

Medicion de rendimiento en 120 pulsaciones: modelo completo 3,5 s, 1,1 s de CPU, 536 MB de pico; modelo recortado 3,1 s, 0,6 s de CPU, 418 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un fichero Q6_K de 4,28 GB, requiere aproximadamente 4,5-5 GB de memoria para cargar los pesos; con overhead de contexto puede situarse en torno a 5-6 GB.
- GPU recomendadas: no especificadas en la model card; por tamano, cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100) puede alojarlo.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (probado con build b11115); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput: en la prueba de 120 pulsaciones, 3,1 s de tiempo total y 0,6 s de CPU con 418 MB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-nb-en-GGUF | 5.170.830.890 | no disponible | GGUF Q6_K, 4,28 GB | Apache 2.0 + restricciones Gemma | Vocabulario recortado a nb/en (85.819 tokens) |
| Animateus/gemma-4-E4B-GGUF | 5.170.830.890 | no disponible | GGUF Q6_K, 6,22 GB | Apache 2.0 + restricciones Gemma | Vocabulario completo (262.144 tokens) |
| google/gemma-4-E4B | 5.170.830.890 | no disponible | safetensors (bf16) | Apache 2.0 + restricciones Gemma | Checkpoint base original de Google |

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni como asistente conversacional sin ajuste adicional.
- El recorte de vocabulario degrada gravemente idiomas no contemplados: en polaco la primera palabra correcta cae del 42,8% al 17,0% y los caracteres ahorrados de 1,84 a 0,43.
- No incluye codificadores de audio ni de vision; no soporta entradas multimodales.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto; no se han publicado evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma de Google (Terminos de uso, Politica de usos prohibidos y Declaracion de uso previsto), que siguen aplicandose a estos pesos.
- No es una publicacion oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni patrocinado por Google.
- Longitud de contexto y composicion del dataset de entrenamiento original no disponibles; conviene verificar el contexto real antes de usarlo en produccion con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-nb-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version con vocabulario completo: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
