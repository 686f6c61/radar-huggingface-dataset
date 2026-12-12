# Animateus/gemma-3-1b-pt-it-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-it-en-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo modelo base de Gemma 3 (arquitectura transformer decoder-only, aproximadamente 806 millones de parametros reales en safetensors) con una modificacion sustancial del vocabulario. El autor ha recortado la tabla de embeddings de 262.144 tokens a 93.940, conservando unicamente los tokens relevantes para italiano e ingles estadounidense, con el objetivo de reducir el tamano del fichero y acelerar la inferencia en dispositivos.

El caso de uso declarado es TypeSeer, un sistema de sugerencias de texto en dispositivo (on-device). El recorte del vocabulario reduce el fichero de 1,01 GB a 0,80 GB en Q6_K, lo que se traduce en menor uso de CPU y memoria en entornos con recursos limitados. El modelo no esta afinado para instrucciones: es un checkpoint base que debe alimentarse con texto en crudo para continuacion, no con formato de chat.

La relevancia de esta ficha es acotada: se trata de un artefacto muy especializado, con cero descargas y cero likes en el momento de la consulta, orientado a un producto concreto y con un vocabulario deliberadamente limitado a dos idiomas. Resulta util como referencia tecnica de como el recorte de vocabulario afecta al rendimiento multilingue, pero no es una opcion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 806.114.944 (safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Italiano e ingles estadounidense (vocabulario recortado); otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 de Google, en su variante de 1B parametros y en version preentrenada (pt), sin ajuste por instrucciones. El autor no aporta detalles adicionales sobre la arquitectura interna, el numero de tokens de entrenamiento ni la composicion del dataset, mas alla de remitir al checkpoint original de Google. No se ha realizado RLHF ni DPO sobre esta version.

La innovacion tecnica de este repositorio no esta en el modelo sino en el postprocesado del vocabulario. Partiendo de los 262.144 tokens del tokenizer original, el autor conserva 93.940: todos los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de `token_embd` y las entradas del tokenizer (y merges), renumerando los ids de token y remapeando los ids de tokens especiales. El resto de capas y pesos permanece inalterado. El flujo fue: conversion a bf16 con `convert_hf_to_gguf.py` (build b11115), recorte y cuantizacion a Q6_K con la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

## Capacidades

- Generacion de texto por continuacion: el modelo es un checkpoint base, por lo que su tarea natural es completar texto en crudo, no seguir instrucciones.
- Continuacion de texto en italiano e ingles estadounidense con calidad practicamente identica al modelo completo (100,0% y 97,6% de coincidencia de tokens respectivamente en las pruebas del autor).
- Sugerencia de texto en dispositivo: el caso de uso declarado, con latencia y consumo de memoria medidos por el autor.
- Capacidades multilingues muy limitadas: el rendimiento en idiomas distintos del italiano y el ingles cae drasticamente (en polaco, 0,0% de coincidencia de tokens y 12,0% de acierto en la primera palabra frente a 35,9% del modelo completo).
- Soporte de tool calling / function calling: no disponible (es un modelo base sin ajuste para instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Sugerencia de texto predictivo en aplicaciones de escritura en italiano e ingles: el modelo esta disenado para continuar texto tecleado por el usuario con baja latencia (1,0 s para 120 pulsaciones, 0,3 s de CPU, 256 MB de pico de memoria segun el autor), lo que lo hace viable en portatiles y equipos modestos.
- Autocompletado en editores o formularios web: al ser un modelo base pequeno y con vocabulario reducido, puede integrarse en un servicio local que prediga la siguiente palabra o frase sin depender de la nube.
- Prototipado de sistemas de escritura asistida en dispositivos sin GPU: el fichero de 0,80 GB y el consumo de 256 MB de pico permiten ejecutarlo en CPU con llama.cpp en equipos de gama media.
- Generacion de texto de relleno o continuacion en corpus italianos e ingleses: util para tareas de aumento de datos o pruebas de pipelines de generacion donde no se requiera calidad de modelo grande.
- Evaluacion comparativa de tecnicas de recorte de vocabulario: el repositorio incluye mediciones de coincidencia de tokens y acierto por idioma que sirven como referencia para estudiar el impacto del pruning de embeddings.
- Educacion e investigacion sobre cuantizacion: sirve como ejemplo practico de cuantizacion Q6_K con importance matrix y de conversion a GGUF con llama.cpp.

## Benchmarks y rendimiento

El autor publica mediciones propias de su test de continuacion de texto (longitud media, temperatura 0), comparando el modelo recortado con el completo `Animateus/gemma-3-1b-pt-GGUF`. No son benchmarks academicos estandar (MMLU, HumanEval, GSM8K) y no hay datos de estos ultimos.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Italiano | si | 100,0% | 98,1% | 1,72 → 1,72 | 44,2% → 44,2% |
| Ingles | si | 97,6% | 77,4% | 2,26 → 2,28 | 55,3% → 55,2% |
| Polaco | no | 0,0% | 14,3% | 1,27 → 0,34 | 35,9% → 12,0% |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 1,2 s (0,6 s de CPU, 334 MB de pico); modelo recortado 1,0 s (0,3 s de CPU, 256 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 0,80 GB; en CPU el pico medido es de 256 MB. En GPU, la VRAM necesaria ronda 1 GB o menos segun el backend y el contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU sin GPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en placas integradas.
- Opciones de despliegue: llama.cpp (referencia del autor, con `llama-cli`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio; no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: 1,0 s para 120 pulsaciones en el test del autor, con 0,3 s de CPU y 256 MB de pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-3-1b-pt-it-en-GGUF` | 806 M | no disponible | 93.940 tokens (recortado) | Gemma Terms of Use | GGUF Q6_K, 0,80 GB |
| `Animateus/gemma-3-1b-pt-GGUF` (modelo completo) | 806 M | no disponible | 262.144 tokens | Gemma Terms of Use | GGUF, 1,01 GB |
| `google/gemma-3-1b-pt` (original) | 806 M | no disponible | 262.144 tokens | Gemma Terms of Use | safetensors |

La comparativa se limita a las variantes del mismo modelo base, ya que el autor no ofrece datos frente a otras familias. No se dispone de informacion sobre modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no afinado para instrucciones: no debe usarse con formato de chat ni esperar que siga ordenes.
- El vocabulario recortado degrada gravemente el rendimiento en idiomas distintos del italiano y el ingles: en polaco la coincidencia de tokens cae al 0,0% y el acierto de primera palabra del 35,9% al 12,0%.
- Incluso en ingles, la coincidencia de sugerencia baja al 77,4% frente al modelo completo, aunque la primera palabra acierte casi igual (55,2% vs 55,3%).
- Riesgo de alucinacion inherente a un modelo base de 1B parametros; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obliga a cumplir la Gemma Prohibited Use Policy; el autor incluye copias en `LICENSE` y `PROHIBITED_USE_POLICY.md`.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el numero de tokens de entrenamiento del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-it-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa GGUF del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
