# Animateus/gemma-3-1b-pt-nl-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-nl-en-GGUF` es una cuantizacion GGUF Q6_K del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para el motor de inferencia llama.cpp. Su particularidad principal no es la cuantizacion en si, sino la poda del vocabulario: el tokenizer original de Gemma 3 dispone de 262.144 entradas, de las cuales este repositorio conserva solo 93.587, seleccionadas por su frecuencia en texto web en neerlandes e ingles estadounidense. El resultado es un archivo de 0,80 GB frente a los 1,01 GB de la version GGUF completa del mismo autor.

El modelo esta pensado para el producto TypeSeer, un sistema de sugerencias de texto en dispositivo (on-device), y por tanto prioriza el rendimiento en CPU y el bajo consumo de memoria sobre la cobertura linguistica universal. Al tratarse de un checkpoint base (no instruction-tuned), su uso previsto es la continuacion de texto con prompts de texto plano, no el dialogo con formato de chat.

La relevancia de esta ficha es doble: ilustra una tecnica poco habitual de compresion (poda de embeddings y vocabulario con reindexado de ids) y sirve como ejemplo de derivado no oficial de Gemma 3 sujeto a los terminos de uso de Google. El modelo base subyacente tiene 805.708.288 parametros reales segun los safetensors, lo que confirma que el "1B" de la nomenclatura es una etiqueta comercial y no el recuento exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 805.708.288 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico archivo publicado |
| Idiomas soportados | Neerlandes e ingles estadounidense (vocabulario podado para ellos); otros idiomas funcionan degradados |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp); conversion intermedia a bf16 con `convert_hf_to_gguf.py` build b11115 |
| Tamano del archivo | 0,80 GB |
| SHA-256 | `a71a0c25dd77c3896dfbe830831d44a50844f3f4cd67a05394bb7394d91e406f` |
| Vocabulario | 93.587 tokens (frente a 262.144 del original) |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint original de Google Gemma 3 de 1B: un transformer decoder-only con las mismas capas y los mismos pesos que el modelo base. Este repositorio no reentrena ni ajusta nada; unicamente convierte, poda y cuantiza. El proceso documentado es: conversion de los pesos a bf16 mediante `convert_hf_to_gguf.py` de llama.cpp (build b11115), poda del tensor `token_embd` y de las entradas correspondientes del tokenizer (incluidas las fusiones o merges cuando existen), reindexado de ids de token y remapeo de ids especiales, y finalmente cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`.

La innovacion tecnica es la seleccion del vocabulario. Se conservaron todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Dado que cerca de un tercio de los parametros de Gemma 3 1B corresponden a la tabla de embeddings (una fila por token), esta poda reduce el peso del archivo de forma sustancial. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens vistos ni sobre fases de RLHF o DPO, ya que el autor no los documenta y se remite al checkpoint de Google.

## Capacidades

- Generacion y continuacion de texto en modo base: completa secuencias a partir de un prompt de texto plano, sin formato de instrucciones.
- Prediccion de siguiente token optimizada para autocompletado y sugerencias de escritura (caso de uso declarado: TypeSeer).
- Cobertura lexica completa en neerlandes e ingles estadounidense: el 100,0 % y el 97,6 % de las lineas de prueba se tokenizan de forma identica al modelo completo, respectivamente.
- Capacidad degradada pero funcional en otros idiomas: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, lo que permite generar texto pero con peor calidad (en polaco, solo el 16,4 % de sugerencias coinciden con el modelo completo).
- No incluye tool calling ni function calling de forma nativa; al ser un checkpoint base no esta alineado para seguir instrucciones ni para razonamiento multi-paso con agentes.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en esta variante.
- Compatible con endpoints de Hugging Face segun los tags del repositorio.

## Casos de uso

- Autocompletado de texto en dispositivo: es el proposito declarado. El modelo se integra en una aplicacion cliente que predice la continuacion de lo que escribe el usuario; su tamano de 0,80 GB y su consumo de 257 MB de pico en la prueba de 120 pulsaciones lo hacen viable en equipos de escritorio sin GPU dedicada.
- Sugerencias de escritura de baja latencia en CPU: la medicion reportada de 1,1 s totales y 0,4 s de CPU para 120 pulsaciones (frente a 1,5 s y 0,7 s del modelo completo) encaja en interfaces que necesitan respuestas casi interactivas.
- Procesamiento de texto en neerlandes e ingles en entornos con recursos limitados: gracias a la poda especifica, mantiene practicamente la misma calidad que el modelo completo en ambos idiomas (48,0 % frente a 47,9 % de acierto en la primera palabra en neerlandes; 55,2 % frente a 55,3 % en ingles).
- Prototipado rapido con llama.cpp: el comando `llama-cli -hf Animateus/gemma-3-1b-pt-nl-en-GGUF:Q6_K` permite probar el modelo sin descargar el checkpoint completo ni montar infraestructura de servido.
- Filtrado y clasificacion de texto ligera: al ser un modelo base, puede usarse para puntuar continuaciones o completar plantillas en pipelines de preprocesamiento donde no se requiere instruction following.
- Educacion e investigacion sobre compresion de modelos: sirve como caso de estudio reproducible de poda de vocabulario con reindexado de ids y evaluacion por idioma.
- Generacion de texto en otros idiomas solo si la calidad degradada es aceptable: por ejemplo, borradores internos en polaco donde el 16,6 % de acierto en la primera palabra (frente al 35,9 % del completo) sea suficiente, aunque no se recomienda para produccion orientada al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas propias de su prueba de continuacion de texto (longitud media, temperatura 0) comparando el modelo podado con el GGUF completo:

| Idioma | Podado para el | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| Neerlandes (nl) | Si | 100,0 % | 92,8 % | 1,81 → 1,81 | 47,9 % → 48,0 % |
| Ingles (en) | Si | 97,6 % | 76,4 % | 2,26 → 2,29 | 55,3 % → 55,2 % |
| Polaco (pl) | No | 0,0 % | 16,4 % | 1,27 → 0,46 | 35,9 % → 16,6 % |

Mediciones de rendimiento en la prueba de 120 pulsaciones:

| Metrica | Modelo completo | Modelo podado |
|---|---|---|
| Tiempo total | 1,5 s | 1,1 s |
| Tiempo de CPU | 0,7 s | 0,4 s |
| Pico de memoria | 335 MB | 257 MB |

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q6_K ocupa 0,80 GB en disco; la prueba del autor reporta un pico de 257 MB de memoria durante la inferencia de 120 pulsaciones, lo que sugiere que cabe holgadamente en cualquier equipo moderno.
- GPU recomendadas: no se especifican; al estar orientado a CPU mediante llama.cpp, no requiere GPU. Cualquier GPU consumer con al menos 1-2 GB de VRAM libre puede alojarlo, aunque el beneficio frente a CPU es marginal por el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (por ejemplo, series RTX 30/40, RX 6000/7000) e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp (soporte nativo, unico formato publicado); tambien puede ejecutarse en herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp, aunque no se documentan explicitamente en la model card.
- Latencia y throughput: 1,1 s totales y 0,4 s de CPU para 120 pulsaciones segun la medicion del autor; no se publican tokens por segundo ni latencias para generacion larga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-nl-en-GGUF | 805,7 M (base) | no disponible | 93.587 (podado) | Gemma Terms of Use | GGUF Q6_K, 0,80 GB |
| Animateus/gemma-3-1b-pt-GGUF | 805,7 M (base) | no disponible | 262.144 (completo) | Gemma Terms of Use | GGUF, 1,01 GB |
| google/gemma-3-1b-pt | 805,7 M | no disponible en esta informacion | 262.144 | Gemma Terms of Use | safetensors en Hugging Face |

La comparativa se limita a las variantes del mismo checkpoint base, ya que no se dispone de datos de benchmarks frente a otros modelos de tamano similar. Frente al GGUF completo, la variante podada reduce el tamano un 21 % aproximadamente y el pico de memoria un 23 %, manteniendo la calidad en neerlandes e ingles y degradandola de forma notable en idiomas no cubiertos.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con prompts en formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto plano para continuar.
- La poda del vocabulario degrada gravemente idiomas distintos del neerlandes y el ingles: en polaco la primera palabra correcta cae del 35,9 % al 16,6 % y los caracteres ahorrados del 1,27 al 0,46.
- Riesgo de alucinacion y sesgos heredados del modelo original de Google; el autor no documenta evaluaciones de sesgo ni de seguridad para esta variante.
- El reindexado de ids de token implica que las herramientas o prompts que asuman los ids originales de Gemma 3 no funcionaran correctamente con este archivo.
- Licencia Gemma Terms of Use: el uso comercial esta permitido bajo esas condiciones, pero se aplican las restricciones de la seccion 3.2 y la Gemma Prohibited Use Policy. No es una licencia permisiva tipo Apache o MIT.
- No es una publicacion oficial de Google; "Gemma" es marca de Google LLC y el repositorio no esta afiliado ni respaldado por la compania.
- La model card no documenta la longitud de contexto soportada ni el numero de tokens de entrenamiento; conviene verificar el comportamiento en secuencias largas antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-nl-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo del mismo autor: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- TypeSeer (producto para el que se creo el modelo): https://typeseer.com
