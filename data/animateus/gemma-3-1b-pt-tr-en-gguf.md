# Animateus/gemma-3-1b-pt-tr-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-tr-en-GGUF` es una conversión a formato GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una derivación del modelo Gemma 3 de 1.000 millones de parámetros (802.484.992 parámetros reales en safetensors) en la que se ha recortado el vocabulario del tokenizador para conservar únicamente los tokens utilizados por el turco y el inglés estadounidense. El resultado es un fichero de 0,80 GB en cuantización Q6_K, frente a los 1,01 GB de la versión completa del mismo autor.

El objetivo declarado es el uso en sugerencias de texto en dispositivo (on-device) para la aplicación TypeSeer. Al reducir el vocabulario de 262.144 a 90.789 tokens, se recorta aproximadamente un tercio de los parámetros del modelo (la tabla de embeddings de tokens) y se reduce el uso de memoria, manteniendo intactas las capas y los pesos del transformer. Es relevante ahora porque demuestra una técnica de compresión poco habitual —poda de vocabulario en lugar de solo cuantización— aplicada a un modelo pequeño pensado para ejecutarse en CPU.

Se trata de un checkpoint base (no ajustado para instrucciones), por lo que debe usarse con texto plano para continuar, no con formato de chat. La licencia es la Gemma Terms of Use, con las restricciones de uso de la sección 3.2 y la política de usos prohibidos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3), checkpoint base no instruido |
| Parametros totales | 802.484.992 (tras poda de vocabulario; el modelo base original tiene ~1.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); solo se publica ese fichero |
| Idiomas soportados | Turco e ingles estadounidense (vocabulario optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp), generado desde bf16 con convert_hf_to_gguf.py (build b11115) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer denso de la familia Gemma 3 de Google. No se ha reentrenado ni ajustado: el autor parte de los pesos originales, los convierte a bf16 con `convert_hf_to_gguf.py`, poda la tabla de embeddings `token_embd` y los tokenizadores asociados, y finalmente cuantiza a Q6_K usando la misma importance matrix que la versión completa `Animateus/gemma-3-1b-pt-GGUF`. Las capas y el resto de pesos permanecen inalterados.

La innovación técnica es la poda de vocabulario: de los 262.144 tokens originales se conservan 90.789. Se mantienen todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan las filas restantes de `token_embd` y las entradas correspondientes del tokenizador (incluidas las merges cuando existen), renumera los ids de token y remapea los ids de tokens especiales. Los scripts de poda son propios de TypeSeer. No se documentan datos de entrenamiento, RLHF ni DPO adicionales, ya que el modelo es un checkpoint base de Google sin ajuste posterior.

## Capacidades

- Generación de texto por continuación de texto plano (modelo base, sin formato de chat).
- Sugerencias de texto en dispositivo: continuación de frases en turco e inglés con latencia baja en CPU.
- Capacidades multilingües limitadas al turco y al inglés estadounidense; otros idiomas se degradan notablemente.
- Razonamiento y conocimiento general heredados del checkpoint Gemma 3 1B, aunque sin ajuste de instrucciones.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Sugerencias de texto en teclados móviles y aplicaciones de escritorio: el modelo está diseñado para continuar texto en turco e inglés con bajo consumo de memoria (256 MB de pico en la prueba de 120 pulsaciones), lo que lo hace apto para ejecución local en CPU.
- Autocompletado en editores de texto y campos de formulario: al ser un modelo base, se le pasa el texto ya escrito y se le pide continuación, integrándose en el flujo de entrada del usuario.
- Procesamiento de texto en el navegador o en el dispositivo sin conexión: el fichero GGUF de 0,80 GB puede cargarse con llama.cpp en entornos con recursos limitados.
- Prototipado rápido de aplicaciones de generación de texto en turco e inglés: la cuantización Q6_K y el tamaño reducido permiten iterar sin GPU dedicada.
- Filtrado y clasificación ligera de texto en pipelines de bajo coste: el modelo puede generar continuaciones o completar patrones en tareas de extracción simple, siempre con supervisión.
- Investigación sobre compresión de modelos: sirve como caso de estudio de poda de vocabulario frente a cuantización, comparando la degradación en idiomas incluidos y excluidos del vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de la poda de vocabulario frente a la versión completa:

| Idioma | Poda para ese idioma | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| tr | sí | 97,6% | 93,9% | 1,00 → 1,00 | 30,3% → 30,4% |
| en | sí | 97,6% | 76,4% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 12,6% | 1,27 → 0,34 | 35,9% → 11,6% |

Medición de rendimiento con 120 pulsaciones: versión completa 1,9 s, 0,6 s de CPU, 334 MB de pico; versión podada 1,6 s, 0,4 s de CPU, 256 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 0,80 GB; en la prueba del autor el pico de memoria fue de 256 MB con 120 pulsaciones.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cabe en cualquier GPU consumer con al menos 1 GB de memoria libre.
- Cabe en GPU consumer: sí, en cualquier tarjeta con ~1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, entre otros).
- Latencia y throughput: 1,6 s para 120 pulsaciones con 0,4 s de CPU en la prueba del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-tr-en-GGUF | 802.484.992 (podado) | no disponible | tr, en | Gemma | GGUF Q6_K | Vocabulario recortado a 90.789 tokens |
| Animateus/gemma-3-1b-pt-GGUF | ~1.000 millones | no disponible | multilingüe | Gemma | GGUF | Versión completa sin poda, 1,01 GB |
| google/gemma-3-1b-pt | ~1.000 millones | no disponible | multilingüe | Gemma | safetensors | Checkpoint base original de Google |

No se dispone de datos de rendimiento comparativo con otros modelos de 1B en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones: no debe usarse con formato de chat ni esperar respuestas a preguntas directas.
- La poda de vocabulario degrada gravemente idiomas distintos del turco y el inglés (en polaco, la primera palabra correcta cae del 35,9% al 11,6% y los caracteres ahorrados del 1,27 al 0,34).
- Riesgo de alucinación inherente a un modelo de 1B sin ajuste de instrucciones.
- Sesgos heredados de los datos de entrenamiento de Gemma 3, no documentados en esta ficha.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Gemma Terms of Use: uso comercial permitido con restricciones, sujeto a la sección 3.2 y a la política de usos prohibidos de Google.
- No es una publicación oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- Solo se publica un fichero Q6_K; no hay otras cuantizaciones disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-tr-en-GGUF
- Versión completa del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
