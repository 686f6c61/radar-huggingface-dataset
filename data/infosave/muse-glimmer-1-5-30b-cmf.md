# infosave/Muse-Glimmer-1.5-30B-cmf

## Resumen

Muse Glimmer 1.5 30B — CMF es una cuantización del modelo denso Muse Glimmer 1.5 30B de Meta, publicada por el usuario infosave en formato CMF (Cortiq Model File) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python. El modelo base está orientado a agentes y generación de código, con 29,6 mil millones de parámetros y 52 capas, y permite fijar el nivel de razonamiento por petición.

El repositorio distribuye tres variantes cuantizadas —q4tp calibrada con GPTQ, q2tp mixta y q8_2f— junto con un drafter DFlash-2 de 4 bits para decodificación especulativa. El objetivo es ejecutar un modelo de 30B en GPUs de consumo y de centro de datos de gama media: la variante de 4 bits ocupa unos 15,8 GB y la de 2 bits unos 12,4 GB, lo que permite inferencia en tarjetas de 16 y 24 GB.

Su relevancia radica en la combinación de cuantización calibrada, decodificación especulativa integrada y un servidor compatible con la API de OpenAI dentro del propio motor, lo que simplifica el despliegue en entornos locales sin pila Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, segun la model card) |
| Parametros totales | 29,6B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens por defecto en el servidor (`CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q4tp (4 bits calibrada GPTQ, embedding y head en 8 bits); q2tp (gate y up en 2 bits, resto en 4 bits, calibrada); q8_2f (todas las matrices en 8 bits); drafter DFlash-2 en 4 bits |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model File), con tokenizer, plantilla de chat y geometria incluidas |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros y 52 capas, descrito por la model card como el modelo de Meta para agentes y programación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta distribución está en la capa de cuantización e inferencia: los ficheros q4tp y q2tp se calibraron con GPTQ, con embeddings y cabeza de salida en 8 bits para preservar precisión. Además, se incluye un drafter DFlash-2 de 4 bits que se carga automáticamente si está junto al modelo y cabe en la GPU, habilitando decodificación especulativa. El modelo siempre razona antes de responder y el esfuerzo de razonamiento se controla por petición con los niveles `low`, `medium`, `high` y `xhigh` (este último por defecto).

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable por petición (`low`, `medium`, `high`, `xhigh`).
- Generación de código: los ejemplos de la model card se centran en funciones Python y explicaciones técnicas.
- Soporte de tool calling / function calling mediante el parámetro `tools` en el endpoint de chat completions.
- Separación del razonamiento y la respuesta final: el razonamiento se devuelve en el campo `reasoning_content`.
- Decodificación especulativa mediante el drafter DFlash-2 incluido.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Servidor HTTP compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/health`) con interfaz web integrada.
- Streaming de respuestas (`stream: true`).

## Casos de uso

- Asistente de programación local: el modelo genera funciones y explica conceptos técnicos con un nivel de razonamiento ajustable; la variante q4tp cabe en una GPU de 24 GB y produce código a 32,5 tok/s con el drafter activo en una NVIDIA L4.
- Agente con llamadas a funciones: el soporte de `tools` en el endpoint de chat permite integrar el modelo en flujos de agentes que invocan APIs externas, con el razonamiento separado de la respuesta para auditoría.
- Despliegue en estaciones de trabajo con GPU de 16 GB: la variante q2tp (12,4 GB) permite ejecutar el modelo en tarjetas de 16 GB con una penalización de perplejidad del 15,2 % respecto al original, adecuada para prototipado y tareas no críticas.
- Servicio interno compatible con OpenAI: `cortiq serve` expone una API compatible con los clientes de OpenAI, de modo que aplicaciones existentes pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Procesamiento de conversaciones largas: con 32 768 tokens de contexto por defecto, el modelo puede mantener diálogos multi-turno extensos o analizar documentos de código de cierto tamaño.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio ofrece tres niveles de precisión con hashes SHA-256 verificables (`cortiq verify FILE`), lo que facilita comparar calidad y velocidad en un mismo hardware.
- Inferencia en entornos sin CUDA: el motor soporta Vulkan y DX12, lo que permite ejecutar el modelo en GPUs no NVIDIA o en configuraciones sin la pila CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de rendimiento y calidad de cuantización:

| Metrica | q4tp | q2tp |
|---|---|---|
| Velocidad de generación de código en NVIDIA L4 (24 GB), con drafter | 32,5 tok/s | 37,3 tok/s |
| Velocidad sin drafter | 14,4 tok/s | 17,1 tok/s |
| Incremento de perplejidad respecto al original (30 720 tokens, cinco tipos de texto) | 1,2 % | 15,2 % |

## Requisitos de hardware

- VRAM estimada: q4tp ocupa 15,8 GB en disco; q2tp 12,4 GB; q8_2f 27,9 GB. El drafter DFlash-2 añade 1,76 GB.
- GPU recomendadas según la model card: NVIDIA L4 de 24 GB para q4tp; tarjeta de 16 GB para q2tp; tarjeta de 32 GB o más para q8_2f.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con q2tp y de 24 GB con q4tp.
- Opciones de despliegue: motor cortiq (Rust) con soporte CUDA, Vulkan y DX12; servidor HTTP compatible con OpenAI mediante `cortiq serve`; instalación vía `cargo install --locked cortiq-cli` (versión 0.9.55 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,5 tok/s (q4tp) y 37,3 tok/s (q2tp) en NVIDIA L4 con drafter; 14,4 y 17,1 tok/s respectivamente sin drafter.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card únicamente compara las variantes cuantizadas entre sí y frente al modelo original en términos de perplejidad y velocidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; el modelo siempre razona antes de responder, pero no hay evaluación publicada de fiabilidad factual.
- Idiomas: solo inglés, chino y ruso; no hay soporte declarado de español.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta.
- La variante q2tp presenta un incremento de perplejidad del 15,2 % respecto al original, lo que puede degradar tareas sensibles a la precisión.
- El servidor por defecto escucha en todas las interfaces y no comprueba API key; para uso local debe indicarse `--host 127.0.0.1`.
- El contexto del servidor está limitado a 32 768 tokens por defecto (`CMF_MAX_SEQ`).
- El ecosistema de ejecución es específico: requiere el motor cortiq y el formato CMF; no hay pesos en safetensors ni GGUF en este repositorio.
- La cuantización está calibrada con GPTQ, pero no se detalla el conjunto de calibración ni su cobertura idiomática.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/Muse-Glimmer-1.5-30B-cmf
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
