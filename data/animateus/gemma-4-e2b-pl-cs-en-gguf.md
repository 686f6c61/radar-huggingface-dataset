# Animateus/gemma-4-E2B-pl-cs-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-pl-cs-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo ni de un ajuste fino: es el mismo modelo con los pesos intactos, pero con el vocabulario recortado de 262.144 a 99.282 tokens para conservar únicamente los que aparecen en polaco, checo e inglés (británico y americano). El objetivo declarado es el uso en sugerencias de texto en dispositivo para la aplicación TypeSeer.

El modelo cuenta con 2.938.050.595 parámetros totales (aproximadamente 2,9 mil millones) y se distribuye en un único archivo Q6_K de 2,43 GB, frente a los 3,85 GB de la conversión GGUF completa. La reducción se logra eliminando las filas de `token_embd` y `per_layer_token_embd` correspondientes a los tokens descartados, junto con sus entradas y merges del tokenizador, y renumerando los identificadores de token.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de recorte de vocabulario poco habitual que reduce el tamaño del modelo en un 37 % a costa de degradar idiomas no cubiertos; por otro, advierte de que se trata de un checkpoint base (no instruido) bajo licencia Apache 2.0 con las restricciones de uso adicionales de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); detalles de capas y atención no disponibles |
| Parametros totales | 2.938.050.595 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix); único archivo publicado |
| Idiomas soportados | Polaco, checo e inglés (británico y americano) de forma óptima; otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 2,9 mil millones de parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; al ser un checkpoint base, no incorpora ajuste por instrucciones. Tampoco se especifican innovaciones de arquitectura más allá de la pertenencia a la familia Gemma 4.

La modificación introducida por Animateus es puramente de tokenización y embeddings. Se conservaron todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las merges del tokenizador, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, y se renumeraron los identificadores, remapeando los tokens especiales. La conversión a bf16 se hizo con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, seguida del recorte y la cuantización a Q6_K con la misma imatrix que la conversión completa. Los codificadores de audio y visión no se incluyen.

## Capacidades

- Generación de texto autoregresiva como modelo base: continúa texto a partir de un prefijo, sin formato de chat ni instrucciones.
- Predicción de la siguiente palabra y sugerencias de texto en dispositivo, que es el caso de uso para el que se recortó el vocabulario.
- Cobertura óptima de polaco, checo e inglés (británico y americano).
- Capacidad residual para otros idiomas: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con calidad notablemente inferior.
- No incluye capacidades de visión ni de audio en este archivo, aunque el modelo base las tenga.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento; al ser un checkpoint base, no cabe esperar comportamiento instruido.

## Casos de uso

- Sugerencias de texto en dispositivo: es el escenario original de TypeSeer; el modelo predice continuaciones de pocas palabras con un consumo medido de 271 MB de pico y 0,5 s de CPU para 120 pulsaciones.
- Autocompletado en editores y teclados móviles para usuarios de polaco, checo o inglés, donde el recorte de vocabulario mantiene el 100 % de los tokens idénticos y alrededor del 90 % de las sugerencias coincidentes.
- Prototipado rápido en local con llama.cpp: el archivo de 2,43 GB cabe en equipos de consumo y permite experimentar con generación de texto sin infraestructura GPU dedicada.
- Generación de texto libre en inglés para tareas de continuación de párrafos, descripciones o borradores, aprovechando que el inglés conserva prácticamente el mismo rendimiento que el modelo completo (2,37 frente a 2,36 caracteres ahorrados por posición).
- Filtrado y clasificación de texto en pipelines ligeros donde se requiera baja latencia y no se dependa de instrucciones formateadas.
- Base para ajuste fino posterior en dominios concretos de estos tres idiomas, partiendo de un GGUF de menor tamaño que el original.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0), comparando el modelo recortado con la conversión completa:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| pl | sí | 100,0 % | 92,5 % | 1,75 → 1,74 | 40,4 % → 40,3 % |
| cs | sí | 100,0 % | 90,6 % | 1,37 → 1,37 | 39,3 % → 39,3 % |
| en | sí | 100,0 % | 72,9 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| de | no | 0,0 % | 22,1 % | 2,25 → 1,23 | 52,0 % → 38,4 % |

En rendimiento de ejecución, para 120 pulsaciones: el modelo completo tarda 2,4 s con 0,9 s de CPU y 372 MB de pico; el recortado, 1,9 s con 0,5 s de CPU y 271 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un Q6_K de 2,43 GB, se puede ejecutar con aproximadamente 3 GB de memoria, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problema, aunque el modelo es lo bastante pequeño para CPU.
- Cabe holgadamente en GPU de consumo y también en ejecución exclusiva por CPU; las mediciones de la model card se hicieron en CPU (0,5 s de CPU para 120 pulsaciones).
- Opciones de despliegue: llama.cpp (soporte nativo, incluido `llama-cli -hf`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; no se documenta compatibilidad con vLLM o TGI para este archivo.
- Latencia y throughput: no se publican cifras de tokens por segundo; las únicas métricas disponibles son las de la prueba de continuación descritas arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-pl-cs-en-GGUF | 2,94 mil millones | no disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K | Vocabulario recortado a pl/cs/en; 2,43 GB |
| Animateus/gemma-4-E2B-GGUF | 2,94 mil millones | no disponible | Apache 2.0 + restricciones Gemma | GGUF | Conversión completa; 3,85 GB; referencia de calidad |
| google/gemma-4-E2B | 2,94 mil millones | no disponible | Apache 2.0 + restricciones Gemma | safetensors (presumiblemente) | Checkpoint original de Google; incluye codificadores de audio y visión |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamaño, por lo que la comparación se limita a las variantes del mismo checkpoint.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni esperar que siga órdenes; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada gravemente idiomas no cubiertos: en alemán, el 0 % de las líneas se tokeniza igual y los caracteres ahorrados caen de 2,25 a 1,23.
- Los identificadores de token están renumerados y los tokens especiales remapeados, por lo que no es intercambiable con el tokenizador original de Gemma 4.
- No incluye los codificadores de audio ni de visión del modelo base.
- Riesgo de alucinación y sesgos inherente a un modelo base entrenado con texto web; la model card no documenta evaluaciones de sesgo.
- La licencia Apache 2.0 convive con las restricciones de uso de Gemma (Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicándose a estos pesos independientemente de quién los redistribuya.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por la compañía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar su robustez en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-pl-cs-en-GGUF
- Conversión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
