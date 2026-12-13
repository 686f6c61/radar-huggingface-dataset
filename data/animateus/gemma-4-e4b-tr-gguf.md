# Animateus/gemma-4-E4B-tr-GGUF

## Resumen

`Animateus/gemma-4-E4B-tr-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, redistribuida por el usuario Animateus y optimizada específicamente para el idioma turco. No se trata de un lanzamiento oficial de Google: es una adaptación derivada que recorta el vocabulario del modelo original de 262.144 tokens a 33.367, eliminando las filas de los embeddings asociadas a tokens poco frecuentes en turco. El resultado es un archivo de 3,71 GB frente a los 6,22 GB de la conversión completa del mismo autor, con una pérdida de calidad controlada en turco y más acusada en otros idiomas.

El modelo conserva la arquitectura y los pesos del checkpoint base de Google, con 4.472.589.866 parámetros totales, y se distribuye en cuantización Q6_K ponderada por importancia (importance-weighted), generada con el mismo imatrix que la versión completa. Está pensado para inferencia en dispositivo (on-device) con llama.cpp, en concreto para el sistema de sugerencias de texto TypeSeer, lo que explica la agresiva reducción de vocabulario y el enfoque en latencia y huella de memoria.

Es relevante ahora porque demuestra una técnica poco habitual: el recorte de vocabulario como método de compresión para modelos pequeños orientados a un solo idioma. Frente a la cuantización clásica, que reduce la precisión de todos los pesos, aquí se eliminan filas completas de las tablas de embeddings, que en modelos con vocabularios grandes concentran una parte importante de los parámetros. El precio es un empeoramiento medible en idiomas distintos del turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), checkpoint base |
| Parametros totales | 4.472.589.866 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importance-weighted); unico archivo publicado |
| Idiomas soportados | Turco (optimizado); otros idiomas funcionan con degradacion |
| Licencia | Apache 2.0, con terminos adicionales de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint base `google/gemma-4-E4B`, sin entrenamiento adicional ni ajuste fino. La arquitectura es la del transformer decoder-only de la familia Gemma 4, con las mismas capas y los mismos pesos que el original. La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp (build b11115) a bf16, seguida del recorte de vocabulario y de la cuantización a Q6_K usando la misma importance matrix que la conversión completa de Animateus. Los codificadores de audio y visión del modelo original no se incluyen en este archivo.

La innovación técnica está en el recorte del vocabulario. Se conservaron 33.367 tokens de los 262.144 originales: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y `per_layer_token_embd`, junto con las entradas del tokenizador y las fusiones (merges). Los identificadores de token se renumeraron y los identificadores de tokens especiales se remapearon. Los scripts de recorte son propios de TypeSeer. No se dispone de información sobre el volumen de datos de entrenamiento original del checkpoint de Google ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto por continuación de texto sin formato: el modelo es un checkpoint base, no ajustado a instrucciones, por lo que debe usarse con texto en crudo y no con formato de chat.
- Continuación de texto optimizada para turco, con un 97,6 % de líneas que se tokenizan exactamente igual que con el vocabulario completo y un 81,1 % de sugerencias idénticas en la prueba de continuación de TypeSeer.
- Generación de texto en otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens más cortos o bytes, y el modelo las predice peor.
- No incluye capacidades de visión ni de audio, ya que los codificadores correspondientes se han excluido del archivo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de agente.

## Casos de uso

- Sugerencias de texto en dispositivo para turco: es el caso de uso para el que se creó el modelo, integrado en TypeSeer. El recorte de vocabulario reduce el archivo a 3,71 GB y el pico de memoria a 385 MB en la prueba de 120 pulsaciones, lo que permite ejecutarlo en hardware modesto con llama.cpp.
- Autocompletado en editores y teclados móviles: con 4,8 s de latencia total y 0,7 s de CPU en la prueba de referencia, encaja en escenarios de predicción de siguiente palabra o frase donde la latencia y el consumo de memoria son críticos.
- Prototipado de generación de texto en turco sin GPU: la cuantización Q6_K y el tamaño reducido permiten ejecutar el modelo en CPU con llama.cpp, útil para demos y pruebas de concepto.
- Investigación sobre compresión por recorte de vocabulario: sirve como referencia reproducible para estudiar el equilibrio entre tamaño, cobertura léxica y calidad por idioma, con métricas publicadas de tokens idénticos y caracteres ahorrados.
- Generación de texto base para tareas de continuación en turco: redacción asistida, completado de frases o generación de borradores donde no se requiere un modelo ajustado a instrucciones.
- Evaluación comparativa de degradación multilingüe: el modelo permite medir empíricamente cuánto pierde un modelo monolingüe recortado al enfrentarse a inglés u otros idiomas, con datos concretos de acierto de primera palabra (56,6 % a 50,2 % en inglés).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de la prueba de continuación de texto de TypeSeer comparando la versión recortada con la completa:

| Metrica | Turco (recortado para el) | Ingles |
|---|---|---|
| Tokens identicos | 97,6 % | 2,4 % |
| Sugerencia identica | 81,1 % | 38,0 % |
| Caracteres ahorrados, completo → recortado | 1,20 → 1,25 | 2,36 → 2,08 |
| Primera palabra correcta, completo → recortado | 35,1 % → 36,0 % | 56,6 % → 50,2 % |

Rendimiento de ejecución en la prueba de 120 pulsaciones: versión completa 3,8 s, 1,1 s de CPU y 538 MB de pico de memoria; versión recortada 4,8 s, 0,7 s de CPU y 385 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 3,71 GB; con overhead de contexto y caché KV, se recomienda al menos 5-6 GB de memoria disponible, aunque la ejecución en CPU es viable.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabría en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema, aunque el modelo está pensado para CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (probado con la build b11115 y el comando `llama-cli -hf`); compatible con endpoints según los tags del repositorio; no se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: en la prueba del autor, 4,8 s para 120 pulsaciones con 0,7 s de CPU y 385 MB de pico de memoria; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-tr-GGUF | 4,47 B | no disponible | Turco optimizado | Apache 2.0 + terminos Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 4,47 B (mismo checkpoint) | no disponible | Multilingue completo | Apache 2.0 + terminos Gemma | GGUF |
| google/gemma-4-E4B | 4,47 B | no disponible | Multilingue completo | Apache 2.0 + terminos Gemma | safetensors (original) |

La comparación principal es con la conversión completa del mismo autor: misma arquitectura y pesos, pero 6,22 GB frente a 3,71 GB, y mejor rendimiento en inglés a costa de mayor tamaño. Frente al checkpoint original de Google, este archivo pierde los codificadores de visión y audio y el vocabulario completo. No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del turco: en inglés solo el 2,4 % de las líneas se tokenizan igual y la primera palabra correcta cae del 56,6 % al 50,2 %.
- No incluye visión ni audio, pese a que el checkpoint original de Gemma 4 los soporta.
- No es un lanzamiento oficial de Google y no está afiliado ni respaldado por Google; "Gemma" es una marca de Google LLC.
- Aunque la licencia es Apache 2.0, los términos de uso, la política de uso prohibido y la declaración de uso previsto de Gemma siguen aplicándose a estos pesos y no quedan anulados por la etiqueta Apache.
- Los identificadores de token están renumerados: cualquier herramienta que espere el vocabulario original de Gemma 4 fallará o producirá resultados incorrectos.
- Riesgo de alucinación inherente a un modelo base de 4,47 B parámetros; no se documentan evaluaciones de sesgo.
- Los scripts de recorte son propios de TypeSeer y no se detalla su disponibilidad pública, lo que dificulta reproducir el proceso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-tr-GGUF
- Conversión completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
