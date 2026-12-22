# goldnode/gemma-4-E4B-it-gnde-GGUF

## Resumen

`gemma-4-E4B-it-gnde-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E4B-it`, publicada por el usuario goldnode. El modelo base es la variante E4B de la familia Gemma 4 de Google en su version instruction-tuned, con 7.518.069.290 parametros segun los metadatos del Hub. La contribucion del autor no es un fine-tune, sino una cuantizacion optimizada: los formatos de cada tensor se eligen mediante medicion (divergencia KL y tasa de coincidencia del siguiente token) en lugar de aplicar las reglas fijas estandar de llama.cpp.

La relevancia practica esta en el objetivo declarado: ficheros mas pequenos que la cuantizacion estandar del mismo nombre y mas cercanos al modelo original. El `IQ3_XXS` gnde ocupa 3,33 GB frente a 4,01 GB del estandar, con una divergencia KL media de 0,082 frente a 0,310 y un 90,5% de coincidencia de siguiente token frente al 81,3% del estandar. El `Q4_K_M` gnde ocupa 5,31 GB con KL 0,0066 y 97,4% de coincidencia, frente a 5,33 GB, KL 0,052 y 92,7% del estandar. Esto permite ejecutar el modelo en GPUs de 4 GB y 6-8 GB con una perdida de calidad notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor referencia mediciones a 8k de contexto) |
| Tipos de cuantizacion | IQ3_XXS (3,33 GB), Q4_K_M (5,31 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (terminos Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base `google/gemma-4-E4B-it` en la documentacion disponible: ni tipo de transformer, ni numero de capas, ni datos de entrenamiento, ni si hubo RLHF o DPO. Lo unico conocido es que se trata de la variante E4B de la familia Gemma 4 de Google en version instruction-tuned, con aproximadamente 7,5 mil millones de parametros.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. En lugar de aplicar las reglas fijas estandar de llama.cpp, el autor selecciona el formato de cada matriz mediante medicion, generando una matriz de importancia (`gemma-4-E4B-it-gnde.imatrix.gguf`) a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). La evaluacion se realiza contra el modelo en precision completa sobre 120 conversaciones propias del modelo (respuestas a prompts que la eleccion de formatos nunca vio), con ventanas de 512 tokens. Los ficheros estandar de comparacion se generaron desde los mismos pesos con la misma matriz. El autor indica que solo publica los tamanos que se benefician de este metodo y que no repite cuantizaciones estandar (Q8_0, Q6_K, Q4_K_M y similares) que ya ofrecen otros publicadores.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modelo instruction-tuned (`-it`), orientado a seguir instrucciones en conversacion.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en GPUs de 4 GB: con el fichero `IQ3_XXS` (3,33 GB, 2,7 GB de VRAM en uso a 8k de contexto) el modelo cabe integramente en tarjetas de 4 GB dejando aproximadamente 1 GB libre para el escritorio, lo que permite desplegar un chatbot instruction-tuned en equipos de gama baja.
- Despliegue en GPUs de 6-8 GB con calidad casi intacta: el `Q4_K_M` (5,31 GB, 4,0 GB de VRAM a 8k) mantiene el 97,4% de coincidencia de siguiente token con el modelo original, adecuado para aplicaciones donde la fidelidad al modelo base es prioritaria.
- Generacion de texto en produccion con llama.cpp u Ollama: el autor documenta 92 tokens/s en una RTX 5060 Ti con el `Q4_K_M` y 122 tokens/s con el `IQ3_XXS` en llama.cpp (89 y 124 en tensrun), cifras suficientes para servir peticiones interactivas.
- Prototipado e investigacion en maquinas sin GPU dedicada: la tabla del autor indica que la variante E2B de la misma familia corre en procesador de 8 nucleos a unos 14 tokens/s; E4B no aparece con cifra de CPU, pero el ecosistema GGUF permite ejecucion en CPU con llama.cpp.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de KL y coincidencia de siguiente token publicados permiten reproducir y contrastar el metodo gnde frente a las cuantizaciones estandar en tareas de medicion de deriva de calidad.
- Integracion en aplicaciones de escritorio y entornos de desarrollo: al ser GGUF, el modelo se carga en LM Studio, Ollama (`ollama run hf.co/goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`) o llama-server (`llama-server -hf goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`), sin necesidad de infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las metricas de fidelidad de cuantizacion y el rendimiento de generacion medidos por el autor:

| Metrica | gnde IQ3_XXS | Estandar IQ3_XXS | gnde Q4_K_M | Estandar Q4_K_M |
|---|---|---|---|---|
| Tamano del fichero | 3,33 GB | 4,01 GB | 5,31 GB | 5,33 GB |
| Divergencia KL media | 0,082 | 0,310 | 0,0066 | 0,052 |
| Coincidencia de siguiente token | 90,5% | 81,3% | 97,4% | 92,7% |
| VRAM en uso a 8k de contexto | 2,7 GB (2,8 en tensrun) | no disponible | 4,0 GB (4,2 en tensrun) | no disponible |
| Velocidad en RTX 5060 Ti (llama.cpp / tensrun) | 122 / 124 tok/s | no disponible | 92 / 89 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia a 8k de contexto: 2,7 GB con `IQ3_XXS` y 4,0 GB con `Q4_K_M` (medido en llama.cpp; 2,8 GB y 4,2 GB en tensrun).
- GPU recomendadas por el autor: 4 GB para `IQ3_XXS`; 6-8 GB para `Q4_K_M`. En 8 GB el autor sugiere como alternativa el modelo 12B con `Q3_K_M`, senalando que E4B es mas rapido y el 12B mas capaz.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB (por ejemplo, RTX 5060 Ti para las mediciones de velocidad) con `IQ3_XXS`, y en GPUs de 6-8 GB con `Q4_K_M`. Cada fichero deja aproximadamente 1 GB libre para el escritorio a 8k de contexto.
- Opciones de despliegue: llama.cpp (`llama-server -hf goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`), LM Studio y tensrun (`tensrun chat -m goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M --download`). Cualquier programa que lea GGUF.
- Latencia y throughput: 92 tokens/s con `Q4_K_M` y 122 tokens/s con `IQ3_XXS` en una RTX 5060 Ti segun llama.cpp (89 y 124 en tensrun).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-gnde-GGUF (este) | 7.518.069.290 | no disponible | apache-2.0 | GGUF en Hugging Face | Cuantizacion optimizada por medicion; 3,33 GB (IQ3_XXS) y 5,31 GB (Q4_K_M) |
| gemma-4-E4B-it, cuantizacion estandar IQ3_XXS / Q4_K_M | 7.518.069.290 | no disponible | apache-2.0 | GGUF (otros publicadores) | Mismos pesos; IQ3_XXS 4,01 GB (KL 0,310), Q4_K_M 5,33 GB (KL 0,052) |
| gemma-4-E2B-it-gnde-GGUF | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face | Misma familia, menor tamano; el autor lo recomienda en 4 GB como alternativa mas rapida y menos capaz |
| gemma-4-12B-it-gnde-GGUF | no disponible | no disponible | apache-2.0 | GGUF en Hugging Face | Misma familia, mayor capacidad; recomendado en 8 GB con Q3_K_M y en 10 GB con Q4_K_M |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el autor indica que el comportamiento del modelo, incluidas las salvaguardas integradas por sus creadores, es el del modelo original, al no tratarse de un fine-tune.
- Riesgo de alucinacion: no se aportan datos especificos; es inherente a los modelos de lenguaje de este tamano y no se mitiga con la cuantizacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados figuran como no disponibles. Las mediciones de VRAM y velocidad se realizaron a 8k de contexto.
- Restricciones de licencia: Apache 2.0 con los terminos de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license); conviene revisar dichos terminos antes de uso comercial. La matriz de importancia se genero con WikiText-103, distribuido bajo CC BY-SA 4.0.
- Caveat de produccion: los datos de fidelidad y velocidad proceden de mediciones del propio autor (120 conversaciones, ventanas de 512 tokens, una RTX 5060 Ti) y no han sido verificados de forma independiente. Los ficheros gnde se publican con retraso respecto al lanzamiento del modelo base y solo para los tamanos que se benefician del metodo.
- Seleccion de fichero: los programas eligen `Q4_K_M` cuando no se especifica etiqueta, por lo que en una tarjeta de 4 GB hay que solicitar explicitamente `:IQ3_XXS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio tensrun: https://github.com/goldnode/tensrun
- Variante E2B gnde GGUF: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Variante 12B gnde GGUF: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Variante 26B-A4B gnde GGUF: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
