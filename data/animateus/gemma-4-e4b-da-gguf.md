# Animateus/gemma-4-E4B-da-GGUF

## Resumen

`Animateus/gemma-4-E4B-da-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y orientada especificamente a la generacion de sugerencias de texto en dispositivo para la aplicacion TypeSeer. No es una version oficial de Google: se trata de una redistribucion comunitaria con el vocabulario recortado al subconjunto de tokens que utiliza el danes, lo que reduce el tamano del fichero de 6,22 GB a 3,88 GB.

El modelo conserva la arquitectura y los pesos del checkpoint original (4.689.695.274 parametros totales segun los safetensors del modelo base) y solo modifica las tablas de embedding por token (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizer. El vocabulario pasa de 262.144 tokens a 49.676, manteniendo todos los tokens de control, bytes y ASCII imprimible, ademas de aquellos que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2).

Es relevante ahora porque demuestra una tecnica practica de compresion de vocabulario para despliegue en dispositivo: mantiene el rendimiento en danes casi intacto (1,88 caracteres ahorrados por posicion, identico al modelo completo) mientras reduce el uso de CPU y memoria en un entorno de autocompletado. La licencia declarada es Apache 2.0, aunque se heredan las restricciones de uso de la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base no instruction-tuned |
| Parametros totales | 4.689.695.274 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | Danes (optimizado); otros idiomas funcionan con peor prediccion |
| Licencia | Apache 2.0, con restricciones adicionales de Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | GGUF (fichero `gemma-4-E4B-da.Q6_K.gguf`, 3,88 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base `google/gemma-4-E4B`, por lo que hereda la arquitectura transformer de la familia Gemma 4 y sus pesos originales sin cambios en las capas. La unica modificacion respecto al modelo completo es el recorte del vocabulario: se eliminan las filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens que no cumplen el umbral de frecuencia, y se eliminan las entradas y merges del tokenizer asociados. Los identificadores de token se renumeran y los identificadores de tokens especiales se remapean.

El proceso de conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp (build b11115) a bf16, seguido del recorte con scripts propios de TypeSeer y una cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. No se incluyen los encoders de audio ni de vision. El modelo es un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con texto plano para continuacion, no con formato de chat. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin ajuste por instrucciones).
- Sugerencia de texto en dispositivo: el caso de uso principal declarado, con mediciones de caracteres ahorrados por posicion en una prueba de continuacion de TypeSeer.
- Prediccion de texto en danes con calidad practicamente identica al modelo completo (1,88 caracteres ahorrados por posicion en ambos).
- Funcionamiento en otros idiomas con peor rendimiento: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes.
- Soporte de control, bytes y ASCII imprimible en el vocabulario recortado.
- No se declaran capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible (los encoders de vision y audio no estan incluidos).
- No se declara modo thinking ni capacidades multilingues amplias mas alla de lo indicado.

## Casos de uso

- Sugerencia de texto en dispositivo para teclados y aplicaciones de escritura: el modelo esta disenado para continuar texto en danes con baja latencia, con 3,1 s y 396 MB de pico de memoria para 120 pulsaciones de tecla en la medicion del autor.
- Autocompletado en aplicaciones moviles o de escritorio: el fichero de 3,88 GB y el consumo medido (0,5 s de CPU en la prueba) lo hacen viable en equipos de consumo, aunque el tamano sigue siendo elevado para moviles de gama baja.
- Procesamiento de texto danes en local: continuacion de parrafos, redaccion asistida o generacion de borradores sin enviar datos a la nube, gracias al despliegue con llama.cpp.
- Prototipado de pipelines de generacion de texto en danes: sirve como base para experimentar con cuantizacion y recorte de vocabulario antes de pasar a modelos mayores.
- Investigacion sobre compresion de vocabulario: el repositorio documenta el impacto del recorte en tokens identicos (100,0% en danes, 53,0% en ingles) y en la calidad de sugerencia (86,0% en danes, 59,1% en ingles), util para estudiar tecnicas de reduccion de embeddings.
- Despliegue embebido con llama.cpp en entornos con recursos limitados: la reduccion de memoria pico de 536 MB a 396 MB en la prueba de 120 pulsaciones facilita la integracion en aplicaciones de escritorio.
- Generacion de texto en ingles con limitaciones: funciona, pero con peor prediccion (2,36 caracteres ahorrados por posicion en ambos casos, aunque solo el 53,0% de lineas se tokenizan igual), por lo que no es recomendable como modelo principal en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye mediciones propias de su prueba de continuacion de texto:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Danes (da) | si | 100,0% | 86,0% | 1,88 → 1,88 | 45,6% → 45,4% |
| Ingles (en) | no | 53,0% | 59,1% | 2,36 → 2,36 | 56,6% → 55,0% |

Medicion de latencia y memoria para 120 pulsaciones de tecla: modelo completo 3,4 s, 1,0 s de CPU, 536 MB de pico; modelo recortado 3,1 s, 0,5 s de CPU, 396 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 3,88 GB; se necesita al menos esa cantidad de memoria mas el espacio para el contexto y el estado de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-4-E4B-da-GGUF:Q6_K`), instalable via `brew install llama.cpp`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 3,1 s para 120 pulsaciones de tecla con 0,5 s de CPU y 396 MB de pico en la prueba del autor; no se proporcionan mas metricas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-da-GGUF | 4.689.695.274 | no disponible | 49.676 tokens | Apache 2.0 + restricciones Gemma | Hugging Face, GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 4.689.695.274 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Hugging Face, GGUF |
| google/gemma-4-E4B | 4.689.695.274 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Hugging Face, safetensors |

La comparativa se limita a las variantes del mismo checkpoint base documentadas en la informacion disponible; no se dispone de datos de rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones.
- El recorte del vocabulario degrada la prediccion en idiomas distintos del danes: en ingles solo el 53,0% de las lineas se tokenizan igual que el modelo completo y la primera palabra correcta baja del 56,6% al 55,0%.
- Los encoders de vision y audio no estan incluidos, por lo que no hay capacidades multimodales.
- La licencia Apache 2.0 convive con las restricciones de uso de Gemma (Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicando a los pesos independientemente de quien los redistribuya.
- No es una version oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Riesgo de alucinacion inherente a un modelo base de generacion de texto; no se documentan sesgos conocidos en la informacion disponible.
- El tamano de 3,88 GB puede ser excesivo para despliegue en moviles de gama baja, aunque el consumo medido en la prueba del autor es moderado.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el rendimiento en tareas de razonamiento, codigo o matematicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-da-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version GGUF completa: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
