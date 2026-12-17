# AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF

## Resumen

KTS-Bilge-9B-Sohbet-Thinking-GGUF es una cuantizacion en formato GGUF del modelo KTS-Bilge-9B-Sohbet-Thinking, un modelo de lenguaje de 9.031.693.312 parametros (~9B) orientado a conversacion y razonamiento en turco e ingles. Lo desarrolla AlperKTS (KTS) como version comunitaria independiente sobre el modelo base BILGEM-AI/Bilge-9B-base de TUBITAK BILGEM, e incorpora tecnicas de razonamiento con etiquetas think y modos de esfuerzo configurables. La arquitectura subyacente es de tipo Qwen3, segun las etiquetas del repositorio.

El modelo resuelve el problema de disponer de un asistente conversacional en turco con capacidad de razonamiento multi-paso y control del esfuerzo computacional, algo poco cubierto en el ecosistema abierto. Su relevancia actual radica en que ofrece pesos cuantizados listos para llama.cpp, Ollama y LM Studio, con tamanos de 5-9 GiB que caben en GPUs de consumo, y en que se apoya en un extenso conjunto de datasets turcos de SFT, DPO y razonamiento.

Se trata de una variante experimental y no oficial: el autor advierte explicitamente de que no es una publicacion oficial de TUBITAK ni cuenta con certificacion. La licencia es bilge-community-1.0, una licencia comunitaria propia del ecosistema Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según etiquetas del repositorio) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en los ejemplos de llama.cpp se usa -c 8192) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, Q4_K_M (variantes adicionales del ecosistema: MLX 4-bit, MLX 8-bit, FP8, NVFP4) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (repositorio base en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de KTS-Bilge-9B-Sohbet-Thinking, que a su vez deriva de AlperKTS/KTS-Bilge-9B-Reasoning y del modelo base BILGEM-AI/Bilge-9B-base. La arquitectura corresponde a un transformer de tipo Qwen3 con 9B parametros. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

El entrenamiento se apoya en un conjunto amplio de datasets turcos e ingleses de instruccion, chat, DPO y razonamiento, entre ellos MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, husnu/tquad2, veripazari/Turkish-STEM-DPO-Dataset, TFLai/OpenOrca-tr-1-million-sharegpt, barandinho/turkish-reasoning-distilled-sft, barandinho/turkish-math-rlvr, open-r1/OpenR1-Math-220k, interstellarninja/hermes_reasoning_tool_use, asi como datasets genericos como teknium/OpenHermes-2.5 y HuggingFaceH4/ultrafeedback_binarized. La model card menciona una version v2 basada en GRPO, lo que indica uso de aprendizaje por refuerzo con verificacion para el razonamiento. El modelo soporta cuatro modos de razonamiento (high, medium, low, off) controlables mediante parametros de esfuerzo de razonamiento.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con system prompt orientado a estilo natural y preciso.
- Razonamiento multi-paso con etiquetas think y control del esfuerzo de razonamiento en cuatro niveles (high, medium, low, off).
- Razonamiento matematico y logico, con verificacion de condiciones paso a paso segun el system prompt recomendado.
- Generacion de codigo y resolucion de problemas tecnicos (modo medium recomendado para matematicas, codigo y analisis de parrafos).
- Escritura creativa, poesia y textos literarios en turco (modo low recomendado para razonamiento rapido y textos literarios).
- Traduccion y chat rapido sin latencia de razonamiento (modo off).
- Soporte de tool calling y uso de herramientas segun los datasets de entrenamiento (hermes_reasoning_tool_use).
- Compatible con llama.cpp, llama-server, Ollama y LM Studio mediante GGUF.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con un system prompt de estilo controlado y modo off o low para respuestas rapidas sin latencia de razonamiento, adecuado para chatbots de soporte en mercados turcos.
- Asistencia educativa y resolucion de examenes: entrenado con datasets de preguntas de examen universitario turco (yeniguno/turkish-university-entrance-exam-questions) y STEM, el modo medium permite resolver problemas matematicos y de ciencias paso a paso.
- Generacion de codigo en pipelines de desarrollo: el modo medium y el soporte de tool calling permiten integrarlo en asistentes de programacion o pipelines de revision de codigo, con cuantizacion Q5_K_M para caber en GPUs de consumo.
- Traduccion y localizacion turco-ingles: el modo off ofrece traduccion de baja latencia, util para herramientas de localizacion de contenido o documentacion tecnica.
- Escritura creativa y contenido editorial en turco: el modo low esta optimizado para poesia y textos literarios, aprovechando el entrenamiento en datasets turcos de instruccion y chat.
- Razonamiento multi-paso para investigacion y analisis: el modo high con presupuesto de razonamiento de 1536 tokens permite tareas de analisis complejo, util en entornos de investigacion o prototipado.
- Despliegue local en estaciones de trabajo: al ser GGUF con tamanos de 5-9 GiB, puede ejecutarse en Ollama o LM Studio en equipos con 8-12 GB de VRAM para prototipos y demos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye datos de rendimiento de inferencia en una RTX 3090:

| Cuantizacion | Tamano | VRAM recomendada | Rendimiento en RTX 3090 |
|---|---|---|---|
| Q8_0 | 8.94 GiB | 12 GB+ | 72.3 tok/s (+10.0 GiB VRAM) |
| Q5_K_M (recomendada) | 6.00 GiB | 8-12 GB | 93.8 tok/s (+7.3 GiB VRAM) |
| Q4_K_M | 5.15 GiB | 8 GB | 108.0 tok/s (+6.5 GiB VRAM) |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB para Q4_K_M, 8-12 GB para Q5_K_M, 12 GB+ para Q8_0.
- GPU recomendadas: RTX 3090 (datos medidos), cualquier GPU con 8-12 GB de VRAM para cuantizaciones Q4/Q5; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4080/4090 y GPUs con 8 GB o mas segun cuantizacion.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, y variantes MLX para Apple Silicon.
- Latencia y throughput estimados: 108.0 tok/s (Q4_K_M), 93.8 tok/s (Q5_K_M) y 72.3 tok/s (Q8_0) en RTX 3090.
- Contexto de ejecucion en los ejemplos: -c 8192 con -ngl 99 (descarga completa a GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KTS-Bilge-9B-Sohbet-Thinking-GGUF | ~9B | no disponible | tr, en | bilge-community-1.0 | GGUF | Version comunitaria experimental sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | tr, en | no disponible | safetensors | Modelo base oficial de TUBITAK BILGEM |
| AlperKTS/KTS-Bilge-9B-Reasoning | ~9B | no disponible | tr, en | bilge-community-1.0 | safetensors, GGUF | Version BF16 del mismo linaje, orientada a razonamiento |
| AlperKTS/KTS-Bilge-9B-Sohbet-GGUF | ~9B | no disponible | tr, en | bilge-community-1.0 | GGUF | Version de chat sin modo thinking |

## Limitaciones y advertencias

- Modelo experimental y no oficial: el autor indica explicitamente que no es una publicacion de TUBITAK ni cuenta con aprobacion o certificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datasets turcos e ingleses de instruccion y DPO, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo de 9B con razonamiento, debe validarse en produccion.
- Limitaciones de idioma: solo turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: bilge-community-1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Requiere configuracion especifica de parametros de muestreo y modos de razonamiento para obtener el comportamiento esperado; los valores por defecto pueden no ser optimos.
- El repositorio tiene un tamano de 62.0 GB por incluir multiples cuantizaciones; la descarga debe seleccionarse por archivo concreto.
- La longitud de contexto no esta documentada explicitamente en la informacion disponible; los ejemplos usan 8192 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-Thinking-GGUF
- Modelo base de razonamiento: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Modelo base oficial: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Version de chat GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Version de chat: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Cuantizacion MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Cuantizacion MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Cuantizacion FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Cuantizacion NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Notebook de Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Licencia Bilge: https://bilge.gov.tr/license
