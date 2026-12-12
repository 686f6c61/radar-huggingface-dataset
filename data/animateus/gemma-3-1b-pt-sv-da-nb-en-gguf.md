# Animateus/gemma-3-1b-pt-sv-da-nb-en-GGUF

## Resumen

Este repositorio contiene una versión en GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para su uso con llama.cpp. La modificación principal no afecta a los pesos del transformer, sino al vocabulario: se ha recortado de 262.144 tokens a 100.790, conservando únicamente los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) para sueco, danés, noruego bokmål e inglés americano. El resultado es un archivo Q6_K de 0,81 GB frente a los 1,01 GB de la versión sin recortar.

El modelo está pensado para TypeSeer, un sistema de sugerencias de texto en dispositivo, de ahí que el objetivo sea reducir el tamaño del vocabulario (que en Gemma 3 1B representa aproximadamente un tercio de los parámetros totales) sin degradar la calidad en los cuatro idiomas soportados. El checkpoint base tiene 814.006.144 parámetros reales según los safetensors del modelo original, y este GGUF mantiene la misma arquitectura y capas, solo cambia la tabla de embeddings y el tokenizador.

Es relevante porque demuestra una técnica de compresión poco habitual: en lugar de cuantizar más agresivamente los pesos, se elimina capacidad del vocabulario para idiomas no objetivo, lo que reduce el uso de memoria y acelera la tokenización en un contexto de inferencia en CPU. No es una versión oficial de Google y no está afinado para instrucciones: es un modelo base que continúa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 814.006.144 (modelo original); el GGUF recortado reduce el vocabulario a 100.790 tokens |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); solo se publica ese archivo |
| Idiomas soportados | Sueco, danés, noruego bokmål e inglés americano (vocabulario recortado para ellos); otros idiomas funcionan peor |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 en su variante de 1B parámetros, en estado base (sin ajuste por instrucciones ni RLHF). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de alineación, más allá de que se trata del checkpoint preentrenado oficial de Google.

La innovación técnica de esta publicación es el recorte del vocabulario. Se conservaron los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para que el tokenizador construya esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (y merges cuando aplica), renumerando los ids de token y remapeando los ids de tokens especiales. El proceso se hizo con los scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantización a Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Las capas y el resto de pesos no se modificaron.

## Capacidades

- Generación de texto por continuación: al ser un checkpoint base, se le pasa texto crudo y continúa, no acepta instrucciones en formato chat.
- Predicción de siguiente token optimizada para sueco, danés, noruego bokmål e inglés americano.
- Sugerencias de texto y autocompletado en dispositivo (caso de uso declarado: TypeSeer).
- Inferencia en CPU con llama.cpp, con huella de memoria reducida respecto al modelo completo.
- Tokenización eficiente en los cuatro idiomas objetivo (100% de líneas de test con los mismos tokens en sv, da y nb; 97,6% en en).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: es el caso de uso declarado. El modelo se integra en TypeSeer para predecir continuaciones mientras el usuario escribe, con latencia de 1,1 s y 260 MB de pico de memoria para 120 pulsaciones en CPU.
- Teclados predictivos multilingües nórdicos: al conservar el vocabulario completo de sv, da y nb, puede ofrecer sugerencias de siguiente palabra en aplicaciones de escritura para esos mercados sin cargar el vocabulario completo de 262.144 tokens.
- Prototipado de modelos de lenguaje en hardware modesto: el archivo de 0,81 GB cabe en dispositivos con poca RAM y permite experimentar con generación de texto en local sin GPU.
- Filtrado y clasificación de texto ligero: al ser un modelo base, puede usarse para puntuar perplejidad o continuaciones en corpus suecos, daneses, noruegos o ingleses, aunque sin fine-tuning la calidad en tareas discriminativas es limitada.
- Investigación sobre compresión de vocabularios: sirve como referencia para estudiar el impacto del recorte de tokens en la calidad de un modelo base, con métricas publicadas de tokens idénticos y caracteres ahorrados.
- Generación de texto de relleno o aumentación de datos en los idiomas objetivo: útil para crear corpus sintéticos pequeños en entornos con restricciones de memoria, siempre que se valide la calidad de la salida.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí mediciones propias comparando el modelo recortado con el GGUF completo (`Animateus/gemma-3-1b-pt-GGUF`):

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| sv | sí | 100,0% | 91,8% | 1,38 → 1,38 | 39,9% → 40,2% |
| da | sí | 100,0% | 84,6% | 1,45 → 1,45 | 40,1% → 40,4% |
| nb | sí | 100,0% | 76,2% | 1,46 → 1,46 | 38,1% → 38,1% |
| en | sí | 97,6% | 76,4% | 2,26 → 2,29 | 55,3% → 55,2% |
| pl | no | 0,0% | 16,4% | 1,27 → 0,40 | 35,9% → 14,0% |

Rendimiento medido en la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) con 120 pulsaciones: versión completa 1,4 s, 0,6 s de CPU y 334 MB de pico; versión recortada 1,1 s, 0,4 s de CPU y 260 MB de pico.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 0,81 GB; en inferencia con llama.cpp el pico medido en CPU es de 260 MB para una prueba corta, por lo que cabe en cualquier GPU consumer con más de 1-2 GB de memoria libre.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 2 GB (GTX 1050 Ti, RTX 3050, etc.) es suficiente; A100 o H100 no aportan ventaja por el tamaño del modelo.
- Cabe en GPU consumer: sí, en todas las actuales y en muchas integradas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: 1,1 s para 120 pulsaciones en CPU según la model card; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-sv-da-nb-en-GGUF | 814 M (vocabulario recortado a 100.790) | no disponible | sv, da, nb, en (recortado) | Gemma Terms of Use | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 814 M (vocabulario completo, 262.144) | no disponible | multilingüe completo | Gemma Terms of Use | GGUF |
| google/gemma-3-1b-pt | 814 M | no disponible | multilingüe | Gemma Terms of Use | safetensors |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado para instrucciones ni para diálogo; usarlo con formato chat produce resultados pobres.
- El recorte del vocabulario degrada notablemente otros idiomas: en polaco, la primera palabra correcta cae del 35,9% al 14,0% y los caracteres ahorrados pasan de 1,27 a 0,40.
- Riesgo de alucinación propio de un modelo de 1B parámetros sin alineación; no se han publicado evaluaciones de veracidad.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; el uso comercial está sujeto a esas condiciones.
- No es una versión oficial de Google y no está afiliada ni patrocinada por Google; "Gemma" es marca de Google LLC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- No se documentan sesgos específicos ni evaluación de seguridad en la información disponible.
- Al renumerar los ids de token, cualquier herramienta que asuma el vocabulario original de Gemma 3 fallará; hay que usar el tokenizador incluido en el GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-sv-da-nb-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
