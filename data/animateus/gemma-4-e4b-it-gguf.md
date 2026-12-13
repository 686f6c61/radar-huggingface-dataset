# Animateus/gemma-4-E4B-it-GGUF

## Resumen

Animateus/gemma-4-E4B-it-GGUF es una cuantizacion GGUF Q6_K del checkpoint base google/gemma-4-E4B de Google, publicada por el usuario Animateus para su uso con llama.cpp. La particularidad principal del repositorio es que el vocabulario original de 262.144 tokens se ha recortado a 47.075 entradas, conservando unicamente los tokens relevantes para el idioma italiano, con el objetivo de reducir el tamano del fichero de pesos de 6,22 GB a 3,86 GB. El modelo esta pensado para las sugerencias de texto en dispositivo de TypeSeer.

El modelo base cuenta con 4.655.070.762 parametros totales y, segun la model card, incorpora codificadores de audio y vision que no se incluyen en esta distribucion GGUF. El recorte afecta a las tablas de embeddings (token_embd y per_layer_token_embd) y a las entradas correspondientes del tokenizer, con renumeracion de los ids de token y remapeo de los ids de tokens especiales. El resto de capas y pesos permanece inalterado respecto al checkpoint original.

Es relevante para desarrolladores que necesiten ejecutar un modelo de la familia Gemma 4 en hardware modesto y con un sesgo claro hacia el italiano, a costa de un deterioro medible en otros idiomas. No es una publicacion oficial de Google y no debe confundirse con el checkpoint original ni con la cuantizacion completa del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles de atencion no disponibles |
| Parametros totales | 4.655.070.762 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix) |
| Idiomas soportados | Italiano (optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con terminos adicionales de uso de Gemma |
| Formato de pesos | GGUF (un unico fichero Q6_K de 3,86 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del checkpoint base google/gemma-4-E4B mas alla de su pertenencia a la familia Gemma 4 y de la existencia de codificadores de audio y vision, que no se incluyen en esta distribucion. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El checkpoint base es un modelo sin ajuste por instrucciones, por lo que debe usarse con texto plano para continuacion, no con formato de chat.

La innovacion tecnica de este repositorio es el recorte de vocabulario. Se conservaron todos los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos, y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de token_embd y per_layer_token_embd, junto con las entradas y merges correspondientes del tokenizer. El proceso se realizo con scripts propios de TypeSeer: conversion a bf16 con convert_hf_to_gguf.py (build b11115), recorte y cuantizacion a Q6_K con la misma importance matrix que Animateus/gemma-4-E4B-GGUF.

## Capacidades

- Generacion y continuacion de texto en italiano, con especial enfasis en sugerencias de texto en dispositivo.
- Continuacion de texto en otros idiomas con calidad degradada: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes.
- No es un modelo ajustado por instrucciones: no soporta de forma nativa el formato de chat ni instrucciones conversacionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas por el recorte de vocabulario; el ingles conserva solo el 21,7 % de segmentacion identica respecto al modelo completo.
- Vision y audio: los codificadores correspondientes no se incluyen en este GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Sugerencias de texto en dispositivo: es el caso de uso original del modelo, orientado a la continuacion de texto en italiano con latencia baja y consumo de memoria reducido (390 MB de pico en la prueba de 120 pulsaciones).
- Autocompletado en editores y teclados moviles para italiano: el recorte de vocabulario reduce el peso del modelo a 3,86 GB, lo que facilita su despliegue en equipos de sobremesa y portatiles sin GPU dedicada.
- Prototipado rapido de funcionalidades de continuacion de texto con llama.cpp: la instalacion via brew y la invocacion con llama-cli permiten probar el modelo en minutos.
- Filtrado y generacion de texto auxiliar en pipelines de datos italianos: util como modelo pequeno de continuacion en tareas de aumento de datos o preprocesado.
- Evaluacion comparativa del impacto del recorte de vocabulario: sirve como referencia para medir la perdida de calidad al reducir el vocabulario de un modelo Gemma.
- Demos educativas de cuantizacion GGUF e importance matrix: el repositorio documenta el proceso completo de conversion, recorte y cuantizacion, lo que lo hace util como ejemplo practico.
- Generacion de texto en ingles con fines no criticos: a pesar del deterioro medido (48,1 % de sugerencias identicas), puede usarse en tareas donde la calidad no sea estricta.

## Benchmarks y rendimiento

La model card incluye mediciones propias de TypeSeer comparando el modelo recortado con la cuantizacion completa Animateus/gemma-4-E4B-GGUF. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Italiano | si | 100,0 % | 92,6 % | 2,10 → 2,09 | 50,3 % → 50,6 % |
| Ingles | no | 21,7 % | 48,1 % | 2,36 → 2,29 | 56,6 % → 54,3 % |

Mediciones de rendimiento con 120 pulsaciones: modelo completo 4,0 s (1,1 s de CPU, 534 MB de pico); modelo recortado 3,2 s (0,6 s de CPU, 390 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un fichero Q6_K de 3,86 GB, se necesitan aproximadamente 4-5 GB de memoria para cargar los pesos, mas el espacio para el contexto y el estado de inferencia.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier herramienta compatible con GGUF como Ollama o LM Studio; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: la model card reporta 3,2 s para 120 pulsaciones en la prueba de TypeSeer, con 0,6 s de CPU y 390 MB de pico; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-it-GGUF (este) | 4.655.070.762 | no disponible | 47.075 tokens (recortado para italiano) | Apache 2.0 + terminos Gemma | GGUF Q6_K, 3,86 GB |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | 262.144 tokens | Apache 2.0 + terminos Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 4.655.070.762 | no disponible | 262.144 tokens | Apache 2.0 + terminos Gemma | Checkpoint original de Google |

La comparativa se limita a las variantes del mismo checkpoint base, ya que la informacion disponible no incluye modelos alternativos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El recorte de vocabulario degrada de forma medible la calidad en idiomas distintos del italiano: en ingles solo el 21,7 % de las lineas se segmentan igual y el 48,1 % de las sugerencias coinciden con el modelo completo.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni esperar respuestas a instrucciones.
- No incluye los codificadores de vision ni de audio del modelo original.
- No es una publicacion oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no esta afiliado ni respaldado por Google.
- Aunque la licencia es Apache 2.0, Google aplica restricciones de uso adicionales a la familia Gemma (Terminos de uso, Politica de uso prohibido y Declaracion de uso previsto) que siguen vigentes independientemente de quien redistribuya los pesos.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a un modelo de lenguaje base de este tamano.
- La renumercion de ids de token y el remapeo de tokens especiales pueden provocar incompatibilidades con herramientas que asuman el vocabulario original.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni rendimiento en tareas de razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-it-GGUF
- Cuantizacion completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaracion de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
