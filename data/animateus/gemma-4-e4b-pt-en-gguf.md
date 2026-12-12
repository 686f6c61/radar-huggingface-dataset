# Animateus/gemma-4-E4B-pt-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-pt-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, redistribuida por el usuario Animateus para su uso con llama.cpp. No se trata de un lanzamiento oficial de Google: es una derivada que toma los pesos originales, los convierte a bf16 y los cuantiza a Q6_K con una matriz de importancia, incorporando ademas una reduccion agresiva del vocabulario.

La modificacion principal es el recorte del vocabulario: de los 262.144 tokens del modelo original se conservan 89.669, seleccionados por frecuencia de aparicion (al menos 3 veces) en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para portugues e ingles americano. Esto reduce el tamano del fichero de 6,22 GB a 4,32 GB, a costa de degradar notablemente el rendimiento en idiomas no contemplados.

El modelo esta pensado para sugerencias de texto en dispositivo (on-device) dentro de la aplicacion TypeSeer. Al ser un checkpoint base, no esta ajustado por instrucciones: debe usarse con texto en crudo para continuacion, no con formato de chat. Los codificadores de audio y vision no estan incluidos en esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), pesos derivados de `google/gemma-4-E4B`; detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 5.222.082.090 (5,22 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico fichero publicado) |
| Idiomas soportados | Entrenado y recortado para portugues (pt) e ingles americano (en); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `google/gemma-4-E4B`, un transformer de la familia Gemma 4 con 5,22 mil millones de parametros totales. La informacion disponible no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni el regimen de entrenamiento original (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles.

La innovacion tecnica de esta distribucion es el recorte de vocabulario. Se conservan los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizer y las fusiones (merges) asociadas; los identificadores de token se renumeran y los identificadores de tokens especiales se remapean. El proceso de conversion se realizo con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, seguido de recorte y cuantizacion a Q6_K con la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`. Las capas y los pesos restantes son identicos al original.

## Capacidades

- Generacion de texto y continuacion de texto en crudo (modelo base, sin ajuste por instrucciones).
- Sugerencia de texto predictiva en dispositivo, caso de uso principal declarado por el autor.
- Capacidad multilingue limitada: portugues e ingles americano conservan calidad; otros idiomas funcionan mediante tokens mas cortos o bytes, con degradacion medible.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no incluidos en esta distribucion (los codificadores fueron descartados).
- Modo thinking: no disponible.

## Casos de uso

- Sugerencias de texto en teclados moviles y de escritorio: el modelo esta optimizado para continuacion de texto corta con baja latencia (4,0 s y 0,7 s de CPU para 120 pulsaciones, con 422 MB de pico de memoria), lo que lo hace adecuado para integracion en aplicaciones de escritura predictiva en portugues e ingles.
- Autocompletado en editores de texto y campos de formulario: al ser un modelo base, se le pasa el texto previo en crudo y se aprovecha su capacidad de continuacion para predecir la siguiente palabra o fragmento.
- Procesamiento de texto en dispositivos con recursos limitados: el fichero de 4,32 GB y el consumo de memoria medido permiten ejecucion local en equipos de consumo mediante llama.cpp, sin depender de la nube.
- Generacion de texto en portugues e ingles en pipelines ligeros: sirve para tareas de continuacion o completado en estas dos lenguas, donde el recorte de vocabulario apenas penaliza (100,0 % y 97,6 % de coincidencia de tokens respectivamente).
- Prototipado e investigacion sobre recorte de vocabulario: el repositorio documenta el proceso y las mediciones de degradacion, lo que lo convierte en una referencia practica para estudiar el impacto del pruning de embeddings en modelos multilingues.
- Experimentacion con llama.cpp y cuantizacion Q6_K: util como banco de pruebas para medir rendimiento de inferencia en CPU con modelos de ~5 mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones propias de su prueba de continuacion de texto (temperatura 0, longitud media) comparando el modelo completo con el recortado:

| Idioma | Recortado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pt | si | 100,0 % | 91,8 % | 1,70 → 1,76 | 43,6 % → 44,4 % |
| en | si | 97,6 % | 72,5 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 14,6 % | 1,84 → 0,43 | 42,8 % → 15,8 % |

Mediciones de rendimiento con 120 pulsaciones: modelo completo 4,4 s (1,2 s de CPU, 539 MB de pico); modelo recortado 4,0 s (0,7 s de CPU, 422 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 4,32 GB para cargar el fichero Q6_K completo; en la practica se recomienda disponer de 5-6 GB de memoria libre para margen de contexto y buffers.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con 6 GB o mas de VRAM puede alojar el modelo (por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100, H100). El autor lo orienta a ejecucion en CPU.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; tambien en CPU con 422 MB de pico medidos en la prueba de continuacion.
- Opciones de despliegue: llama.cpp (soporte nativo del formato GGUF); el autor documenta `llama-cli` con descarga directa desde Hugging Face. Otros motores compatibles con GGUF no estan confirmados en la informacion disponible.
- Latencia y throughput: 4,0 s para 120 pulsaciones en la prueba del autor, con 0,7 s de CPU y 422 MB de pico de memoria. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-pt-en-GGUF | 5,22 mil millones | no disponible | GGUF Q6_K | Apache 2.0 + restricciones Gemma | Vocabulario recortado a 89.669 tokens; solo pt/en |
| Animateus/gemma-4-E4B-GGUF | 5,22 mil millones | no disponible | GGUF | Apache 2.0 + restricciones Gemma | Version completa sin recorte, 6,22 GB, vocabulario de 262.144 tokens |
| google/gemma-4-E4B | 5,22 mil millones | no disponible | safetensors | Apache 2.0 + restricciones Gemma | Checkpoint base original de Google, incluye codificadores de vision y audio |

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del portugues y el ingles: en polaco la primera palabra correcta cae del 42,8 % al 15,8 % y los caracteres ahorrados de 1,84 a 0,43.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones; hay que alimentarlo con texto en crudo para continuacion.
- Los codificadores de vision y audio no estan incluidos, por lo que el modelo no procesa imagenes ni audio.
- No es un lanzamiento oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- La licencia Apache 2.0 no exime del cumplimiento de las restricciones de uso de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicando a estos pesos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo base entrenado con texto web, hereda los sesgos de esos datos.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- Los identificadores de token han sido renumerados y los especiales remapeados, lo que puede romper compatibilidad con herramientas que asuman el vocabulario original de Gemma 4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-pt-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF sin recorte: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
