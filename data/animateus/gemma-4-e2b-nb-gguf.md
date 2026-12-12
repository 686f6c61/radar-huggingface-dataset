# Animateus/gemma-4-E2B-nb-GGUF

## Resumen

`Animateus/gemma-4-E2B-nb-GGUF` es una conversión a formato GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación del modelo de Google con el vocabulario recortado específicamente para noruego bokmål (nb), pensada para el motor de sugerencias de texto en dispositivo TypeSeer. El modelo conserva la arquitectura y los pesos originales de Gemma 4 E2B, pero reduce el vocabulario de 262.144 tokens a 45.829, lo que rebaja el tamaño del archivo de 3,85 GB a 1,97 GB.

El checkpoint tiene aproximadamente 2.377 millones de parámetros totales y se distribuye en cuantización Q6_K con importancia ponderada (imatrix). Alrededor de la mitad de los parámetros de Gemma 4 E2B corresponden a tablas de embeddings con una fila por token, de modo que el recorte del vocabulario tiene un impacto directo y sustancial en el tamaño del modelo. Es un checkpoint base, no ajustado por instrucciones, por lo que debe utilizarse con texto crudo para continuación, no con formato de chat.

La relevancia de esta ficha radica en que ejemplifica una práctica creciente: la especialización de modelos base mediante poda de vocabulario para dominios o idiomas concretos, con el objetivo de reducir huella de memoria y latencia en despliegue local. El modelo se publica bajo licencia Apache 2.0, aunque Google mantiene restricciones de uso adicionales sobre la familia Gemma que no quedan anuladas por dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), checkpoint base sin ajuste por instrucciones |
| Parametros totales | 2.377.007.907 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importancia ponderada (imatrix); unico archivo publicado |
| Idiomas soportados | Noruego bokmål (optimizado); otros idiomas funcionan con peor rendimiento |
| Licencia | Apache 2.0 (con restricciones adicionales de Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de aproximadamente 2.377 millones de parámetros. La model card indica que Gemma 4 E2B dispone de un vocabulario de 262.144 tokens y que cerca de la mitad de sus parámetros son tablas de embeddings con una fila por token. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; el checkpoint es explícitamente base, no instruction-tuned.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en la poda del vocabulario. Se conservaron 45.829 tokens: todos los que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los necesarios para que las merges del tokenizador construyan esos tokens, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas restantes de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizador; los ids de token se renumeraron y los ids de tokens especiales se remapearon. El proceso se realizó con scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantización a Q6_K con la misma imatrix que `Animateus/gemma-4-E2B-GGUF`. Los codificadores de audio y visión no están incluidos.

## Capacidades

- Generación de texto y continuación de texto en formato base (sin instrucciones).
- Sugerencia de texto en dispositivo, caso de uso principal declarado (TypeSeer).
- Soporte nativo de noruego bokmål con vocabulario optimizado.
- Funcionamiento multilingüe degradado: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con peor predicción.
- No incluye capacidades de visión ni audio (codificadores excluidos).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de agente.

## Casos de uso

- Sugerencia de texto en dispositivo para noruego bokmål: es el caso de uso declarado; el modelo se ejecuta con llama.cpp en local y predice continuaciones de texto mientras el usuario escribe, con un consumo de memoria reducido (235 MB de pico en la prueba de 120 pulsaciones).
- Autocompletado en aplicaciones de escritorio o móviles: el archivo Q6_K de 1,97 GB y su bajo uso de CPU (0,5 s de CPU en la prueba de 120 pulsaciones) lo hacen viable en equipos sin GPU dedicada.
- Procesamiento de texto en noruego en entornos con recursos limitados: al reducir el vocabulario, se disminuye el peso de las tablas de embeddings y se acelera la inferencia en CPU.
- Prototipado de modelos de lenguaje base en local: sirve para experimentar con continuación de texto sin depender de servicios en la nube.
- Filtrado o generación de texto en noruego en pipelines por lotes: puede integrarse en scripts de llama.cpp para tareas de continuación y generación controlada.
- Investigación sobre poda de vocabulario: el modelo sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en la calidad por idioma, con métricas publicadas de tokens idénticos y caracteres ahorrados.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0), comparando el modelo recortado con el completo `Animateus/gemma-4-E2B-GGUF`.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nb | sí | 100,0% | 74,4% | 1,55 → 1,55 | 42,1% → 41,9% |
| en | no | 37,3% | 57,5% | 2,36 → 2,24 | 56,0% → 53,9% |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 2,2 s, 0,9 s de CPU, 373 MB de pico; modelo recortado 2,6 s, 0,5 s de CPU, 235 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 1,97 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) más overhead de contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 3 GB o más de VRAM, dado el tamaño del archivo; no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (probado con build b11115 para la conversión); se menciona `llama-cli` y la instalación vía Homebrew. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: en la prueba de 120 pulsaciones, 2,6 s de tiempo total y 0,5 s de CPU con 235 MB de pico; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-nb-GGUF | 2.377.007.907 | no disponible | 45.829 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E2B-GGUF | no disponible (mismo base) | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E2B | 2.377.007.907 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors (presumiblemente) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni como asistente conversacional.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del noruego bokmål; en inglés, solo el 37,3% de las líneas se dividen en exactamente los mismos tokens y la primera palabra correcta baja del 56,0% al 53,9%.
- Riesgo de alucinación inherente a los modelos de lenguaje base; no se documentan medidas de mitigación.
- No incluye codificadores de visión ni audio, por lo que no puede procesar imágenes ni sonido.
- Restricciones de licencia: aunque el repositorio se distribuye bajo Apache 2.0, Google aplica Gemma Terms of Use, Gemma Prohibited Use Policy y Gemma Intended Use Statement, que siguen vigentes sobre estos pesos independientemente de quién los redistribuya.
- El modelo no es una publicación oficial de Google y no está afiliado ni patrocinado por Google; "Gemma" es una marca de Google LLC.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas.
- El uso comercial está sujeto tanto a Apache 2.0 como a las restricciones de Gemma; conviene revisar la Prohibited Use Policy antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-nb-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión completa en GGUF: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
