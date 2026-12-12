# Animateus/gemma-4-E2B-es-GGUF

## Resumen

`Animateus/gemma-4-E2B-es-GGUF` es una distribucion cuantizada en GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus y pensada para ejecucion local con llama.cpp. No es una version oficial de Google: se trata de una conversion a bf16, un recorte del vocabulario centrado en espanol y una cuantizacion Q6_K con matriz de importancia, manteniendo intactas las capas y los pesos del modelo original. El modelo tiene 2.398.871.075 parametros totales y un repositorio de 2,0 GB.

La innovacion principal de esta ficha no esta en la arquitectura, sino en la optimizacion del vocabulario: el modelo original maneja 262.144 tokens y aproximadamente la mitad de sus parametros son tablas de embeddings con una fila por token. Este repositorio conserva 47.912 tokens, eliminando las filas correspondientes de `token_embd` y `per_layer_token_embd` y reasignando los identificadores. El resultado pasa de 3,85 GB (version GGUF completa de Animateus) a 1,99 GB.

Es relevante para desarrolladores que necesiten inferencia de texto en dispositivo con presupuesto de memoria ajustado y uso principal en espanol, como es el caso de TypeSeer y sus sugerencias de texto on-device. El modelo es un checkpoint base, no afinado para instrucciones, y no incluye los codificadores de audio ni de vision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), sin codificadores de audio ni vision en este repositorio |
| Parametros totales | 2.398.871.075 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico archivo publicado) |
| Idiomas soportados | Optimizado para espanol; el texto en otros idiomas funciona con peor calidad (vocabulario recortado) |
| Licencia | Apache 2.0, con terminos y politicas de uso de Gemma aplicables |
| Formato de pesos | GGUF (`gemma-4-E2B-es.Q6_K.gguf`, 1,99 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de unos 2,4 mil millones de parametros. No se dispone de informacion detallada sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO; la model card de esta distribucion no los documenta. El checkpoint es de tipo base, es decir, sin ajuste por instrucciones.

El trabajo de esta publicacion consiste en la conversion y el recorte. Se convirtio el checkpoint a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), se recorto el vocabulario y se cuantizo a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E2B-GGUF`. El criterio de recorte conserva todo token que aparece al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan las filas restantes de las tablas de embeddings y las entradas y fusiones correspondientes del tokenizador, reasignando los identificadores de tokens especiales. Las capas y los pesos no se modifican.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto sin formato (modelo base, no instruccional).
- Sugerencia de texto en dispositivo: caso de uso declarado por el autor, con pruebas de continuacion de texto a temperatura 0.
- Inferencia local en CPU y GPU mediante llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Manejo de texto multilingue degradado: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- No incluye vision ni audio en este repositorio.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; al ser un checkpoint base, no se espera un uso conversacional directo.

## Casos de uso

- Sugerencias de texto en dispositivo: el escenario declarado por el autor (TypeSeer). El modelo predice continuaciones a partir de pulsaciones de teclado con un consumo medido de 236 MB de pico y 0,5 s de CPU para 120 pulsaciones, lo que lo hace apto para ejecucion local en hardware modesto.
- Autocompletado en editores y formularios en espanol: al conservar el 100 % de los tokens del test en espanol y mantener la misma sugerencia en el 90 % de las lineas, sirve para continuar frases en aplicaciones de escritura con latencia baja.
- Prototipado de modelos de lenguaje en local: util para investigadores que quieran experimentar con un checkpoint Gemma 4 pequeno sin depender de infraestructura en la nube, gracias a su tamano de 1,99 GB.
- Pruebas de cuantizacion y recorte de vocabulario: sirve como caso de referencia para medir el impacto del recorte de vocabulario en calidad por idioma, con metricas publicadas de tokens coincidentes y caracteres ahorrados.
- Generacion de texto offline en entornos con recursos limitados: al caber en memoria de sistemas consumer y ejecutarse en CPU, es adecuado para dispositivos sin GPU dedicada.
- Evaluacion comparativa de tokenizadores: permite analizar como afecta la reduccion del vocabulario a la tokenizacion de texto en espanol frente a ingles, con datos de coincidencia de tokens (100,0 % en espanol frente a 9,6 % en ingles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones propias de continuacion de texto y de coste de inferencia:

| Metrica | Completo (Animateus/gemma-4-E2B-GGUF) | Recortado (este repo) |
|---|---|---|
| Tokens identicos, espanol | 100,0 % | 100,0 % |
| Misma sugerencia, espanol | 90,0 % | 90,0 % |
| Caracteres ahorrados por posicion, espanol | 2,10 | 2,12 |
| Primera palabra correcta, espanol | 47,6 % | 47,8 % |
| Tokens identicos, ingles | 100,0 % (referencia) | 9,6 % |
| Misma sugerencia, ingles | 46,5 % (referencia) | 46,5 % |
| Caracteres ahorrados por posicion, ingles | 2,36 | 2,11 |
| Primera palabra correcta, ingles | 56,0 % | 51,6 % |
| Tiempo, 120 pulsaciones | 2,3 s (0,9 s CPU) | 2,4 s (0,5 s CPU) |
| Memoria pico, 120 pulsaciones | 373 MB | 236 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 1,99 GB; con overhead de contexto y buffers de llama.cpp se puede estimar en torno a 2,5-3 GB de memoria, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: no se especifican; por tamano, cabe en GPU consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM; tambien funciona en CPU, con un pico medido de 236 MB en la prueba de 120 pulsaciones.
- Opciones de despliegue: llama.cpp (probado, build b11115), con compatibilidad declarada de endpoints; Ollama, vLLM o TGI no se mencionan como soportados en la informacion disponible.
- Latencia y throughput: 120 pulsaciones en 2,4 s con 0,5 s de CPU y 236 MB de pico en la prueba del autor; no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-es-GGUF (este) | 2.398.871.075 | no disponible | GGUF Q6_K, 1,99 GB | Apache 2.0 + politicas Gemma | Vocabulario recortado a 47.912 tokens, optimizado para espanol |
| Animateus/gemma-4-E2B-GGUF | no disponible | no disponible | GGUF, 3,85 GB | Apache 2.0 + politicas Gemma | Version completa sin recorte de vocabulario |
| google/gemma-4-E2B | 2.398.871.075 | no disponible | safetensors (checkpoint original) | Apache 2.0 + politicas Gemma | Checkpoint base oficial, incluye codificadores de audio y vision |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un checkpoint base, no afinado para instrucciones: debe usarse con texto sin formato para continuar, no con formato de chat.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del espanol: en ingles solo el 9,6 % de las lineas se tokenizan igual y la primera palabra correcta cae del 56,0 % al 51,6 %.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion en la informacion disponible; al ser un modelo base, estos riesgos no estan mitigados por ajuste.
- No incluye los codificadores de audio ni de vision del modelo original, por lo que no puede procesar esos modos.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma: siguen aplicandose los terminos de uso, la politica de uso prohibido y la declaracion de uso previsto de Google, independientemente de quien redistribuya los pesos.
- "Gemma" es una marca de Google LLC; este repositorio no esta afiliado, respaldado ni patrocinado por Google.
- No se especifica la longitud de contexto soportada en esta distribucion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-es-GGUF
- Version GGUF completa: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
