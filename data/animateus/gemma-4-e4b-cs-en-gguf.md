# Animateus/gemma-4-E4B-cs-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-cs-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y orientada especificamente al motor de sugerencias de texto en dispositivo TypeSeer. La modificacion principal no es la cuantizacion en si, sino el recorte del vocabulario: de los 262.144 tokens originales se conservan 86.248, seleccionados por frecuencia de aparicion en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para checo e ingles estadounidense.

El modelo base es un Gemma de cuarta generacion con 5.176.541.738 parametros totales, distribuidos en capas transformer con tablas de embedding por token y una tabla `per_layer_token_embd`. Al eliminar las filas de embedding de tokens no usados, el fichero pasa de 6,22 GB (version completa de Animateus) a 4,29 GB, manteniendo intactas el resto de capas y pesos. Los identificadores de token se renumeran y los identificadores especiales se remapean.

Es relevante para desarrolladores que necesiten un modelo de continuacion de texto muy ligero, ejecutable en CPU, con huella de memoria reducida y latencia baja: en una prueba de 120 pulsaciones de teclado el modelo recortado tarda 2,9 s (0,7 s de CPU) con un pico de 419 MB, frente a 3,6 s y 535 MB del completo. No es un modelo de chat ni de instrucciones: es un checkpoint base pensado para continuar texto en crudo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), con tablas de embedding por token y `per_layer_token_embd` |
| Parametros totales | 5.176.541.738 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); conversion intermedia a bf16 |
| Idiomas soportados | Checo e ingles estadounidense (vocabulario recortado); otros idiomas funcionan con peor prediccion |
| Licencia | Apache 2.0, con terminos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint deriva de `google/gemma-4-E4B`, un modelo transformer de Gemma 4 con 5.176.541.738 parametros. La model card no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; solo indica que es un checkpoint base, no ajustado a instrucciones. La innovacion tecnica de esta publicacion es el recorte de vocabulario: se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizador y las fusiones (merges) asociadas.

El proceso de conversion se hizo con `convert_hf_to_gguf.py` de llama.cpp (build b11115) a bf16, seguido del recorte y de la cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. Los codificadores de audio y vision no estan incluidos en este fichero. El resto de capas y pesos es identico al modelo original.

## Capacidades

- Generacion y continuacion de texto en crudo (modelo base, sin formato de chat).
- Prediccion de siguiente token optimizada para checo e ingles estadounidense.
- Sugerencias de texto en dispositivo con latencia baja en CPU.
- Manejo de otros idiomas mediante tokens mas cortos o bytes, con calidad notablemente inferior.
- No soporta tool calling ni function calling de forma nativa (es un checkpoint base).
- No esta pensado para razonamiento multi-paso ni para agentes.
- Sin capacidades de vision ni audio (los codificadores no se incluyen).
- Sin modo thinking ni etiquetas think.

## Casos de uso

- Sugerencias de texto en teclados moviles: el modelo continuia la frase del usuario en checo o ingles con latencia de milisegundos y huella de memoria inferior a 500 MB, adecuado para ejecucion en dispositivo.
- Autocompletado en editores de codigo o texto para hablantes de checo: el vocabulario recortado cubre el 100% de los tokens de las lineas de prueba en checo, con un 91,2% de sugerencias identicas al modelo completo.
- Correccion ortografica y completado de palabras en aplicaciones de escritorio: el modelo predice el siguiente fragmento de texto con un 45,3% de acierto en la primera palabra en checo y un 56,4% en ingles.
- Procesamiento de texto por lotes en CPU: al ser un GGUF Q6_K de 4,29 GB, puede ejecutarse en servidores sin GPU para tareas de continuacion de texto a gran escala.
- Investigacion sobre recorte de vocabulario: sirve como caso de estudio reproducible de como afecta la poda de embeddings a la calidad por idioma (checo, ingles y polaco como control).
- Prototipado de modelos de lenguaje en entornos con recursos limitados: permite experimentar con un Gemma 4 de 5.176 millones de parametros en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye mediciones propias de continuacion de texto (temperatura 0, longitud media) comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| cs | si | 100,0% | 91,2% | 1,74 → 1,74 | 45,0% → 45,3% |
| en | si | 97,6% | 72,0% | 2,36 → 2,38 | 56,6% → 56,4% |
| pl | no | 0,0% | 18,4% | 1,84 → 0,60 | 42,8% → 22,0% |

Mediciones de latencia y memoria en una prueba de 120 pulsaciones de teclado: modelo completo 3,6 s (1,1 s de CPU, pico de 535 MB); modelo recortado 2,9 s (0,7 s de CPU, pico de 419 MB). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica estrictamente, ya que esta pensado para CPU; en GPU, el fichero Q6_K ocupa 4,29 GB, por lo que requiere al menos 5-6 GB de VRAM para cargarse completo.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para no necesitar hardware de gama alta.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer con 6 GB o mas.
- Opciones de despliegue: llama.cpp (probado con build b11115), y por compatibilidad de formato GGUF tambien Ollama y otros runners basados en llama.cpp; vLLM y TGI no soportan GGUF de forma directa.
- Latencia y throughput: 2,9 s para 120 pulsaciones con 0,7 s de CPU y pico de 419 MB en la prueba del autor; no se proporcionan mas cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-cs-en-GGUF | 5.176.541.738 | no disponible | GGUF Q6_K (4,29 GB) | Apache 2.0 + terminos Gemma | Vocabulario recortado a 86.248 tokens para cs/en |
| Animateus/gemma-4-E4B-GGUF | 5.176.541.738 | no disponible | GGUF Q6_K (6,22 GB) | Apache 2.0 + terminos Gemma | Version completa, vocabulario de 262.144 tokens |
| google/gemma-4-E4B | 5.176.541.738 | no disponible | safetensors (bf16) | Apache 2.0 + terminos Gemma | Checkpoint base original de Google |

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente idiomas no contemplados: en polaco la tasa de sugerencias identicas cae al 18,4% y los caracteres ahorrados pasan de 1,84 a 0,60.
- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni para tareas de instruccion directa.
- No incluye codificadores de vision ni audio, por lo que no puede procesar imagenes ni sonido.
- Riesgo de alucinacion y de continuaciones incoherentes inherente a un modelo base de 5.176 millones de parametros.
- La licencia Apache 2.0 no exime de los terminos adicionales de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicando a estos pesos.
- "Gemma" es marca registrada de Google LLC; este repositorio no esta afiliado ni respaldado por Google.
- Los identificadores de token estan renumerados: herramientas que asuman los identificadores originales de Gemma 4 fallaran.
- No se dispone de datos sobre longitud de contexto, sesgos especificos ni composicion del dataset de entrenamiento original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-cs-en-GGUF
- Version completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
