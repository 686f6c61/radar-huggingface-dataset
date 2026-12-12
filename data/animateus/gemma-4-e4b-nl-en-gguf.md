# Animateus/gemma-4-E4B-nl-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-nl-en-GGUF` es una redistribucion no oficial del checkpoint base `google/gemma-4-E4B` en formato GGUF para llama.cpp, publicada por el usuario Animateus. Se trata de una cuantizacion Q6_K con matriz de importancia (imatrix) en la que se ha recortado el vocabulario original de 262.144 tokens hasta 87.353, conservando unicamente los tokens relevantes para neerlandes e ingles estadounidense. El objetivo declarado es el uso en sugerencias de texto on-device para la aplicacion TypeSeer.

El modelo base cuenta con 5.191.251.498 parametros y, segun la model card, incorpora codificadores de audio y vision que esta version no incluye: el artefacto distribuido es exclusivamente de texto. El recorte del vocabulario reduce el tamano del fichero de 6,22 GB a 4,30 GB, a costa de degradar notablemente el rendimiento en idiomas distintos del neerlandes y el ingles.

Es relevante porque ejemplifica una tecnica de optimizacion agresiva (vocabulary trimming mas cuantizacion Q6_K) orientada a despliegue en CPU y dispositivos con memoria limitada, con mediciones publicadas de latencia, memoria pico y calidad de continuacion de texto. No es un lanzamiento de Google y no esta afinado para instrucciones: es un checkpoint base pensado para continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun modelo base; detalles no disponibles) |
| Parametros totales | 5.191.251.498 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico fichero publicado) |
| Idiomas soportados | Neerlandes e ingles estadounidense (vocabulario recortado); otros idiomas funcionan con degradacion |
| Licencia | Apache 2.0, con restricciones de uso adicionales de la familia Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint base `google/gemma-4-E4B` realizada con `convert_hf_to_gguf.py` (build b11115) de llama.cpp. El proceso consistio en convertir a bf16, recortar el vocabulario y cuantizar a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`. Las capas y los pesos no se han modificado; solo se han eliminado filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens descartados, junto con las entradas del tokenizer y las fusiones (merges) asociadas. Los identificadores de token se han renumerado y los identificadores de tokens especiales se han remapeado.

El criterio de recorte conserva todo token que aparece al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimibles. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa u otras) en la informacion disponible.

## Capacidades

- Generacion y continuacion de texto en modo base (sin formato de chat ni instrucciones).
- Sugerencia de texto predictivo on-device, caso de uso principal declarado.
- Razonamiento y codigo: capacidades heredadas del modelo base, no verificadas en esta version recortada.
- Soporte de tool calling / function calling: no disponible en esta version (checkpoint base, sin ajuste de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas: optimizado para neerlandes e ingles; otros idiomas pierden calidad de forma medible.
- Vision y audio: no incluidas en este artefacto (los codificadores del modelo base se han omitido).
- Modo thinking: no disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en teclados moviles: el modelo esta disenado para continuar texto corto con baja latencia (3,2 s para 120 pulsaciones, 0,7 s de CPU y 419 MB de memoria pico), lo que encaja en inferencia local en dispositivos.
- Prediccion de siguiente palabra en aplicaciones de escritura en neerlandes: el recorte preserva el 100 % de los tokens de prueba en este idioma y mantiene el 90,2 % de sugerencias identicas respecto a la version completa.
- Herramientas de asistencia a la redaccion en ingles estadounidense: mantiene el 97,6 % de tokenizacion identica y el 72,1 % de sugerencias identicas, adecuado para correctores o expansores de texto locales.
- Despliegue en CPU sin GPU: el formato GGUF Q6_K y el recorte de vocabulario permiten ejecutar el modelo en equipos sin acelerador, con consumo de memoria contenido.
- Prototipado de pipelines de generacion de texto con llama.cpp: sirve como checkpoint base ligero para experimentar con continuacion de texto antes de pasar a modelos mayores.
- Investigacion sobre compresion de vocabularios: las mediciones publicadas (tokens identicos, caracteres ahorrados, acierto de primera palabra) permiten reproducir y comparar estrategias de recorte multilingue.
- Generacion de texto en neerlandes para entornos con requisitos de privacidad: al ejecutarse localmente, evita enviar datos a servicios en la nube.

## Benchmarks y rendimiento

La model card publica mediciones de continuacion de texto (longitud media, temperatura 0) comparando la version recortada con la completa:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | si | 100,0 % | 90,2 % | 2,16 → 2,16 | 53,9 % → 53,8 % |
| en | si | 97,6 % | 72,1 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 16,7 % | 1,84 → 0,63 | 42,8 % → 21,8 % |

Rendimiento de ejecucion (120 pulsaciones): version completa 3,2 s con 1,0 s de CPU y 538 MB de pico; version recortada 3,2 s con 0,7 s de CPU y 419 MB de pico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el fichero Q6_K ocupa 4,30 GB y puede ejecutarse en CPU con memoria RAM suficiente.
- Memoria pico medida en el caso de uso de sugerencias: 419 MB (recortado) frente a 538 MB (completo), para continuaciones cortas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato GGUF permite descarga parcial de capas a GPU en llama.cpp, pero no se documentan requisitos ni resultados.
- Opciones de despliegue: llama.cpp (soporte nativo, comando `llama-cli -hf Animateus/gemma-4-E4B-nl-en-GGUF:Q6_K`); otros runners compatibles con GGUF no estan verificados.
- Latencia y throughput: 3,2 s para 120 pulsaciones con 0,7 s de CPU en la prueba publicada; no se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-nl-en-GGUF | 5.191.251.498 | no disponible | GGUF Q6_K | Apache 2.0 + terminos Gemma | Vocabulario recortado a 87.353 tokens; solo texto; 4,30 GB |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 + terminos Gemma | Version completa, sin recorte; 6,22 GB; incluye vocabulario de 262.144 tokens |
| google/gemma-4-E4B | 5.191.251.498 | no disponible | safetensors (presumiblemente) | Apache 2.0 + terminos Gemma | Checkpoint original de Google; incluye codificadores de audio y vision |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera de neerlandes e ingles: en polaco, el acierto de primera palabra cae del 42,8 % al 21,8 % y los caracteres ahorrados de 1,84 a 0,63.
- El recorte elimina tokens poco frecuentes incluso en los idiomas objetivo; algunas palabras se representan con tokens mas cortos o bytes, lo que puede afectar a la coherencia.
- Es un checkpoint base, no afinado para instrucciones: no debe usarse con formato de chat ni esperar cumplimiento de ordenes.
- Sin codificadores de vision ni audio: no admite entradas multimodales.
- Riesgo de alucinacion propio de los modelos de lenguaje base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, siguen aplicandose los Terminos de uso de Gemma, la Politica de uso prohibido y la Declaracion de uso previsto de Google.
- No es un lanzamiento oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-nl-en-GGUF
- Version completa en GGUF: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
