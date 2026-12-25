# goldnode/gemma-4-26B-A4B-it-gnde-GGUF

## Resumen

Gemma 4 26B-A4B-it-gnde-GGUF es una recopilación de cuantizaciones GGUF del modelo google/gemma-4-26B-A4B-it, publicada por el usuario goldnode. Se trata de un modelo de mezcla de expertos (MoE) con 25.233.142.046 parámetros totales y, según el nombre del checkpoint, 4B parámetros activos por token. El modelo base es el Gemma 4 instruct de Google, adaptado a formato GGUF para ejecución local mediante llama.cpp, LM Studio, Ollama u otros runners compatibles.

La característica diferencial de esta publicación no es el modelo en sí, sino el proceso de cuantización: los archivos se generan con un esquema de elección de formatos por medición (denotado "gnde"), de modo que cada cuantización resultante es más pequeña que la estándar equivalente y, a la vez, mantiene una divergencia KL menor respecto al modelo original. El autor reporta que Q4_K_M ocupa 16,61 GB (frente a 16,80 GB del estándar) con KL media de 0,295 (frente a 0,464), y que el archivo IQ4_XS de 13,37 GB cabe entero en una GPU de 16 GB.

El interés práctico del repositorio reside en que ofrece soluciones ajustadas por tamaño de VRAM (12, 16 y 24 GB) para un modelo MoE grande, con mediciones reales de velocidad en una RTX 5060 Ti de 16 GB. La licencia declarada es Apache 2.0, con enlace a la licencia oficial de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | 4 B (según la nomenclatura A4B del checkpoint) |
| Longitud de contexto | No especificada en la información disponible; el autor referencia mediciones con contexto de 8k tokens |
| Tipos de cuantizacion | GGUF IQ3_XXS, IQ4_XS, Q4_K_M (versión gnde); el autor menciona cuantizaciones estándar Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (enlace a la licencia oficial de Gemma 4 de Google) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: de los 25,2 mil millones de parámetros totales, solo una fracción pequeña se activa por token (la nomenclatura A4B indica aproximadamente 4B activos). Gracias a esta dispersión, la model card señala que un archivo GGUF puede ser mayor que la VRAM de la tarjeta y aun así ejecutarse razonablemente, manteniendo en memoria del sistema los expertos no usados. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones del modelo base, ya que la model card de esta publicación se centra exclusivamente en el proceso de cuantización.

La contribución técnica propia de este repositorio es el método "gnde": en lugar de aplicar las reglas fijas estándar de cuantización, los formatos de cada matriz se seleccionan midiendo la divergencia KL frente al modelo de precisión completa, evaluada sobre 120 conversaciones del propio modelo con ventanas de 512 tokens. Con ese esquema, los tres archivos publicados presentan KL y coincidencia de siguiente token superiores a los estándar equivalentes: IQ3_XXS gnde (10,70 GB, KL 0,858, 78,8 % de siguiente token idéntico) frente al IQ3_XXS estándar (11,33 GB, KL 1,326, 73,3 %); IQ4_XS gnde (13,37 GB, KL 0,408, 86,3 %) frente al estándar (13,92 GB, KL 0,626, 83,3 %); y Q4_K_M gnde (16,61 GB, KL 0,295, 89,0 %) frente al estándar (16,80 GB, KL 0,464, 85,3 %).

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de contenido textual en contextos de hasta 8k tokens (el autor mide rendimiento en ese tamaño de ventana).
- Ejecución local con overhead de memoria reducido gracias a la naturaleza MoE: parte de los expertos puede residir en memoria del sistema.
- Compatible con endpoints (etiqueta endpoints_compatible del Hub).
- Capacidades de tool calling, agentes, visión, audio, matemáticas o multilingüismo: no disponibles en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: con el archivo IQ3_XXS (10,7 GB) el modelo cabe entero en una tarjeta de 12 GB a 8k de contexto y genera a 148 tokens/s en llama.cpp sobre RTX 5060 Ti, lo que permite conversaciones multi-turno fluidas sin depender de la nube.
- Estación de trabajo con GPU de 16 GB: el archivo IQ4_XS (13,37 GB) se ajusta completo a 16 GB y ofrece 117 tokens/s de generación y 3.990 tokens/s de lectura de prompt, adecuado para tareas de resumen y análisis de documentos largos.
- Servidor de inferencia con GPU de 24 GB: Q4_K_M (16,6 GB) es la opción de mayor fidelidad de la serie (89,0 % de coincidencia de siguiente token con el original) y deja margen para contexto extendido y concurrencia.
- Ejecución en hardware limitado con offload de expertos: con tensrun en GPU de 8 GB e IQ3_XXS se obtienen 104-113 tokens/s de generación y 2.110 tokens/s de lectura de prompt (requiere 16 GB de memoria de sistema), útil para prototipos en equipos modestos.
- Integración en aplicaciones de escritorio: al ser GGUF, el modelo se carga en Ollama (`ollama run hf.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF:IQ4_XS`), LM Studio u otros clientes que leen GGUF, lo que facilita su incrustación en herramientas locales de escritura y programación.
- Evaluación e investigación sobre cuantización: los datos de KL y coincidencia de siguiente token publicados permiten comparar el método gnde frente a cuantizaciones estándar en experimentos reproducibles de compresión de modelos MoE.
- Despliegue con llama-server: el repositorio incluye comandos de llama.cpp con flags específicas (`--moe-cache-fit`, `-fitt 300`) para cachear expertos activos en GPU, aplicable a servicios de generación de texto en red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de fidelidad de cuantización y velocidad de inferencia:

| Archivo | Tamano | GPU recomendada | Tokens/s (generacion) | Tokens/s (lectura de prompt) | KL media | Siguiente token identico | Estándar equivalente (tamano / KL / coincidencia) |
|---|---|---|---|---|---|---|---|
| IQ3_XXS gnde | 10,70 GB | 12 GB | 148 | no disponible | 0,858 | 78,8 % | IQ3_XXS: 11,33 GB / 1,326 / 73,3 % |
| IQ4_XS gnde | 13,37 GB | 16 GB | 118 (117 con Q4_K_M en texto) | 3.990 | 0,408 | 86,3 % | IQ4_XS: 13,92 GB / 0,626 / 83,3 % |
| Q4_K_M gnde | 16,61 GB | 24 GB | no medido | no disponible | 0,295 | 89,0 % | Q4_K_M: 16,80 GB / 0,464 / 85,3 % |

Mediciones de velocidad en llama.cpp sobre RTX 5060 Ti 16 GB, Linux, contexto de 8k. Con tensrun y offload de expertos: 8 GB + IQ3_XXS 104-113 tokens/s, 12 GB + IQ4_XS 96-103 tokens/s, 16 GB + Q4_K_M 95-102 tokens/s (1 GB de GPU libre para escritorio; primera respuesta algo más lenta).

## Requisitos de hardware

- VRAM mínima: 10,7 GB con IQ3_XXS para GPU de 12 GB; 13,2-13,4 GB con IQ4_XS para GPU de 16 GB; aproximadamente 16,2 GB con Q4_K_M para GPU de 24 GB (mediciones a 8k de contexto con margen para escritorio).
- GPU recomendadas: RTX 5060 Ti 16 GB (mediciones del autor), tarjetas de 12 GB con IQ3_XXS, tarjetas de 16 GB con IQ4_XS, tarjetas de 24 GB con Q4_K_M.
- Uso con GPU insuficiente: tensrun (requiere GPU NVIDIA) mantiene en VRAM los expertos activos y deja el resto en memoria del sistema; para 8 GB de GPU se estiman 16 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp / llama-server, Ollama, LM Studio, tensrun y cualquier runner compatible con GGUF.
- Throughput medido: 148 tokens/s (IQ3_XXS, RTX 5060 Ti 16 GB), 117-118 tokens/s (IQ4_XS), 3.990 tokens/s de lectura de prompt; el modelo Q4_K_M estándar, con parte del modelo en RAM, baja a 94 y 2.000 tokens/s.
- Pipeline de ejecución en llama.cpp: `llama-server -hf goldnode/gemma-4-26B-A4B-it-gnde-GGUF:IQ3_XXS --moe-cache-fit -c 8192 -np 1 -fitt 300` (build posterior a v1.2.0, probado con b13598).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goldnode/gemma-4-26B-A4B-it-gnde-GGUF (IQ4_XS) | 25,2 B totales / ~4 B activos | referenciado a 8k en mediciones | KL 0,408, 86,3 % siguiente token; 117 tokens/s | Apache 2.0 | GGUF, Ollama, llama.cpp, tensrun |
| Cuantizacion estándar IQ4_XS del mismo base | 25,2 B / ~4 B | igual | KL 0,626, 83,3 %; 94 tokens/s con offload | Apache 2.0 (Gemma 4) | GGUF |
| goldnode/gemma-4-12B-it-gnde-GGUF | 12 B (no activos) | no disponible | no disponible | Apache 2.0 | GGUF |
| goldnode/gemma-4-E4B-it-gnde-GGUF | 4 B (efectivos) | no disponible | no disponible | Apache 2.0 | GGUF |

El autor indica que, con la misma GPU, el 26B-A4B es más capaz que el 12B de la misma familia a igual presupuesto de VRAM (por ejemplo, en 16 GB con IQ4_XS frente al 12B con Q4_K_M a 10 GB, y en 12 GB con IQ3_XXS frente al 12B con Q4_K_M). No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad no perfecta: incluso Q4_K_M gnde coincide en el siguiente token con el modelo de precisión completa solo el 89,0 % de las veces (78,8 % en IQ3_XXS), por lo que la precisión de tareas sensibles puede degradarse respecto al modelo original.
- Riesgo de alucinación y sesgos: no hay información sobre evaluación de sesgos, seguridad o alucinación en esta publicación; deben asumirse los del modelo base Gemma 4 instruct.
- Idiomas soportados no especificados en el repositorio; hay que consultar la ficha del modelo base google/gemma-4-26B-A4B-it.
- Licencia: el repositorio declara Apache 2.0 pero enlaza a la licencia oficial de Gemma 4 de Google; conviene revisar los términos reales de uso comercial del modelo base antes de desplegar en producción.
- En llama.cpp la caché de expertos puede estar desactivada por defecto y requiere flags específicas (`--moe-cache-fit`, `-fitt`); sin ellas, el rendimiento con offload cae sustancialmente (94 frente a 117 tokens/s en la medición del autor).
- Los datos de velocidad se midieron en una RTX 5060 Ti 16 GB bajo Linux; el propio autor advierte de que GPUs reales de 8 o 12 GB pueden ser más lentas.
- El archivo Q4_K_M no tiene velocidad medida; los programas que no reciben tag eligen Q4_K_M por defecto, lo que puede no ser adecuado en tarjetas de 12 o 16 GB (conviene pedir explícitamente `:IQ4_XS` o `:IQ3_XXS`).
- El método gnde solo se publica para las tallas en las que aporta mejora; no hay archivos Q8_0 ni Q6_K gnde en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Familia gnde relacionada:
  - https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
  - https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
  - https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
