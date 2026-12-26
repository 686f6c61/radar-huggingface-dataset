# Nanthasit/sakthai-context-3b-merged-v4-GGUF

## Resumen

SakThai Context 3B merged v4 (GGUF) es la distribucion cuantizada en formato GGUF de Nanthasit/sakthai-context-3b-merged-v4, un modelo de lenguaje de 3 085 938 688 parametros (~3,08 B) construido sobre Qwen2.5-3B-Instruct y afinado para tool calling y function calling en escenarios de agentes. Lo publica el usuario Nanthasit (House of Sak) y ofrece dos ficheros listos para llama.cpp y Ollama: Q4_K_M (1,93 GB) y Q8_0 (3,29 GB).

Su relevancia practica esta en el formato: al ser GGUF, se puede ejecutar en CPU, portatiles y equipos con poca VRAM mediante llama.cpp, llama-server, Ollama o llama-cpp-python, sin necesidad de descargar los pesos completos en safetensors del repositorio principal. El modelo esta entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 y declarado unicamente para ingles.

El repositorio se publico el 26 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta. La licencia es qwen-research, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen2.5-3B-Instruct (merge de un modelo SFT de tool calling) |
| Parametros totales | 3 085 938 688 (~3,08 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso en llama.cpp emplean `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (1 929 911 040 bytes, 1,93 GB) y Q8_0 (3 285 484 288 bytes, 3,29 GB) |
| Idiomas soportados | en |
| Licencia | other / qwen-research (uso no comercial) |
| Formato de pesos | GGUF (los pesos completos en safetensors estan en el repositorio base) |

## Arquitectura y entrenamiento

Se trata de un modelo denso de arquitectura transformer basado en Qwen2.5-3B-Instruct. Segun la model card, es el resultado de un merge de Nanthasit/sakthai-context-3b-tools-sft-v4 sobre Qwen2.5-3B-Instruct, es decir, un modelo afinado con datos especificos de tool calling y function calling combinado con los pesos del modelo instructivo de partida. El dataset declarado para el entrenamiento es Nanthasit/sakthai-cycle-suite-v1.

La model card no detalla el volumen de tokens, la composicion del corpus, ni si se emplearon tecnicas como RLHF o DPO; tampoco se especifica el metodo de merge (por ejemplo, task arithmetic o SLERP). El autor remite a la model card del repositorio principal (Nanthasit/sakthai-context-3b-merged-v4) para benchmarks, limites y detalles completos de entrenamiento. La configuracion de chat de Qwen2.5 se invoca en los ejemplos con la opcion `--jinja` en llama-server, lo que indica que el template de conversacion de Qwen2.5 se aplica desde el propio fichero GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, orientados a agentes: la propia model card los cita como etiquetas principales del modelo.
- Uso con plantilla de chat de Qwen2.5 (ejemplos de `create_chat_completion` en llama-cpp-python y `--jinja` en llama-server).
- Ejecucion en CPU y en GPU con llama.cpp, llama-server, Ollama y llama-cpp-python.
- No consta vision, audio, ni modo de razonamiento explicito ("thinking mode"); la model card no los menciona.
- Capacidades multilingues: solo ingles declarado en el campo `language`.

## Casos de uso

- Agentes locales de funcion calling: el modelo puede recibir un mensaje del usuario y devolver una llamada estructurada a funciones, ejecutandose en un portatil con la cuantizacion Q4_K_M (1,93 GB) mediante llama-server con `--jinja`. Es adecuado por su tamano reducido y por el afinado especifico en tool calling.
- Asistentes de escritorio con Ollama: con `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF:Q4_K_M` se obtiene un asistente conversacional en ingles ejecutable en local sin consumo de API; el tamano de 1,93 GB permite dejarlo residente en memoria.
- Pipelines de automatizacion en Python: mediante llama-cpp-python (`Llama.from_pretrained`), el modelo se integra en scripts de automatizacion de tareas que requieran decidir que herramienta invocar y con que argumentos, con `n_ctx=4096` en los ejemplos oficiales.
- Prototipado de agentes multi-paso: el formato GGUF permite iterar sobre plantillas de system prompt y definiciones de herramientas en escenarios de agentes sin levantar un servidor GPU dedicado.
- Servicio interno de bajo coste en CPU: la variante Q4_K_M puede servirse con `-c 4096` en hardware sin GPU, apta para entornos de desarrollo y pruebas con trafico bajo y en ingles.
- Evaluacion comparativa de cuantizaciones por calidad: el repositorio ofrece Q4_K_M y Q8_0 del mismo checkpoint (2,5 MB de diferencia funcional por parametro), lo que permite medir el impacto de la cuantizacion en tareas de function calling en el propio hardware.
- Experimentacion academica no comercial: la licencia qwen-research permite su uso en investigacion y docencia, por lo que la version cuantizada es utilizable en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (Nanthasit/sakthai-context-3b-merged-v4) para los datos de evaluacion, que no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,93 GB para Q4_K_M y ~3,29 GB para Q8_0 solo en pesos; anadir overhead de contexto segun `n_ctx` (los ejemplos usan 4096 tokens).
- Ejecucion en CPU: viable con Q4_K_M y 4096 tokens de contexto en maquinas con 4-6 GB de RAM libre (estimacion a partir del tamano del fichero; sin datos oficiales de memoria total).
- GPU: no se indican GPU concretas en la informacion disponible. Por tamano, cualquier GPU consumer con mas de ~4 GB de VRAM (p. ej. RTX 3050/4060, GTX 1660 6 GB) puede alojar Q4_K_M con `n_gpu_layers=-1`; Q8_0 requiere algo mas de margen.
- Despliegue: llama.cpp (`llama serve -hf ...`), `llama-server -m ... -c 4096 --jinja`, Ollama (`ollama run hf.co/...:Q4_K_M`), llama-cpp-python. No se mencionan vLLM ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 3B merged v4 (GGUF) | ~3,08 B | no disponible (ejemplos a 4096) | en | qwen-research (no comercial) | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct | ~3,09 B (base) | no disponible en la informacion aportada | multilingue (base) | qwen-research | safetensors, GGUF comunitarios | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2 B | no disponible en la informacion aportada | mayoritariamente en | Llama 3.2 Community License | GGUF, safetensors | Hugging Face / Meta |
| Phi-3 Mini Instruct (3,8 B) | ~3,8 B | no disponible en la informacion aportada | en | MIT | GGUF, safetensors | Hugging Face |

Los datos de los modelos comparables no proceden de la informacion proporcionada y las cifras de parametros son aproximadas; no se dispone de comparativas de rendimiento porque no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Licencia no comercial: el modelo se publica bajo Qwen Research License, con uso restringido a fines no comerciales. Verificar los ficheros LICENSE y NOTICE del repositorio antes de cualquier despliegue productivo.
- Solo ingles declarado: no hay soporte multilingue documentado; la marca "sakthai" del nombre no implica cobertura de tailandes en la metadata.
- Repositorio nuevo y sin traccion: 0 descargas y 0 likes en el momento de la consulta, publicado el 26 de diciembre de 2026. No hay evidencia externa de calidad ni de estabilidad de los resultados.
- Sin benchmarks publicados en la informacion disponible; no se puede comparar objetivamente su calidad de tool calling frente a la base Qwen2.5-3B-Instruct no afinada.
- Riesgo de alucinacion y de llamadas a herramientas mal formadas: inherente a modelos de 3 B con cuantizacion de 4 bits; recomendable validar los argumentos de las funciones en codigo antes de ejecutarlas.
- Longitud de contexto no documentada: los ejemplos oficiales usan 4096 tokens; no consta si el merge preserva la ventana completa del modelo base.
- Es una cuantizacion GGUF de un merge: los pesos completos y el tokenizer viven en otro repositorio (sakthai-context-3b-merged-v4), y este repositorio hermano solo contiene los ficheros comprimidos.
- La plantilla de chat requiere `--jinja` en llama-server; sin ella, el formato de tool calling puede degradarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF
- Repositorio principal (pesos completos): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Modelo SFT de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Qwen Research License: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
