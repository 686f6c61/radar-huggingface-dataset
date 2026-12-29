# Nanthasit/sakthai-context-0.5b-merged-GGUF

## Resumen

SakThai Context 0.5B merged (GGUF) es la distribucion cuantizada en formato GGUF de un modelo de 0.5B parametros orientado a tool calling y function calling, derivado de Qwen2.5-0.5B-Instruct y publicado por el autor Nanthasit (House of Sak). El repositorio hermano contiene unicamente el archivo cuantizado; los pesos completos en safetensors, el tokenizador y los ficheros de evaluacion residen en el repositorio principal `Nanthasit/sakthai-context-0.5b-merged`.

El modelo esta disenado para inferencia en CPU en dispositivos de borde (Raspberry Pi, portatiles antiguos y telefonos), con un unico fichero Q4_K_M de 0,40 GB (397.808.352 bytes). La model card reporta una precision de seleccion de herramienta de 5/5 con ese fichero sobre llama.cpp en modo solo CPU con 2 hilos (fecha indicada: 2026-07-30).

Su relevancia actual es practica: permite desplegar agentes ligeros con soporte de function calling en hardware sin GPU, con licencia Apache 2.0 y compatibilidad directa con llama.cpp, Ollama y llama-cpp-python. El modelo base es de tipo transformer derivado de Qwen2.5, con 494.032.768 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-0.5B-Instruct (no disponible el detalle interno en la informacion proporcionada) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de uso de la model card (no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, llama-cpp-python); safetensors en el repositorio principal |

## Arquitectura y entrenamiento

La model card de este repositorio no detalla la arquitectura interna ni el proceso de entrenamiento; indica que se trata de un merge de Qwen2.5-0.5B-Instruct afinado para tool calling y que los detalles de entrenamiento, benchmarks y limites se publican en la model card principal (`Nanthasit/sakthai-context-0.5b-merged`). Los tags del Hub identifican el modelo como `qwen2.5` y `merged`, lo que confirma una arquitectura transformer derivada de la familia Qwen2.5 con fusion de pesos.

Los datasets referenciados en los metadatos son `Nanthasit/sakthai-combined-v7` (conjunto de entrenamiento) y `Nanthasit/sakthai-bench-v2` (evaluacion). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni de si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Tool calling y function calling, con un resultado reportado de 5/5 en seleccion de herramienta sobre llama.cpp en CPU.
- Uso como agente ligero y razonamiento multi-paso, segun los tags `agent`, `tool-calling` y `function-calling`.
- Inferencia en CPU en dispositivos de borde (Raspberry Pi, portatiles antiguos, telefonos).
- Compatibilidad con servidores compatibles con OpenAI mediante llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision, audio y modo de razonamiento explicito: no disponibles segun la informacion proporcionada.

## Casos de uso

- Agente de function calling en Raspberry Pi: el fichero Q4_K_M de 0,40 GB se ejecuta con llama.cpp en CPU con 2 hilos, por lo que puede servir de enrutador de herramientas en dispositivos con poca memoria y sin GPU.
- Asistente local de escritorio en portatiles antiguos: integrado via `llama-cpp-python` con `n_ctx=4096`, permite mantener conversaciones multi-turno y emitir llamadas a funciones locales sin conexion a la nube.
- Enrutador de herramientas en pipelines de automatizacion: la seleccion de herramienta reportada (5/5) lo hace adecuado como primer eslabon que decide que API o script invocar antes de delegar en un modelo mayor.
- Prototipado rapido de agentes: el despliegue con `ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-GGUF:Q4_K_M` permite levantar un endpoint conversacional en un solo comando para pruebas de integracion.
- Educacion y demostraciones de function calling: su tamano reducido y su licencia Apache 2.0 facilitan su uso en talleres y laboratorios sin requisitos de GPU.
- Servicio de chat de bajo coste para tareas acotadas: al caber en CPU y ocupar menos de 0,5 GB en disco, es viable en contenedores con limites estrictos de memoria para tareas de clasificacion de intenciones o extraccion de parametros de llamada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el fichero Q4_K_M y referencias al banco `sakthai-bench-v2`, util para medir el impacto de la cuantizacion en precision de tool selection.

## Benchmarks y rendimiento

| Metrica | Resultado | Entorno |
|---|---|---|
| Precision de seleccion de herramienta | 5/5 | llama.cpp, solo CPU, 2 hilos, fichero Q4_K_M (2026-07-30) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite al repositorio principal para los benchmarks completos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en modo CPU; el fichero Q4_K_M ocupa 0,40 GB (397.808.352 bytes). Con `n_gpu_layers=-1` en llama-cpp-python se descargan las capas en GPU si existe, con un consumo aproximado inferior a 1 GB.
- GPU recomendadas: no se especifican en la informacion proporcionada; el modelo esta orientado a CPU.
- GPU de consumo: cabe en cualquier GPU con al menos 1 GB de memoria libre, incluidas integradas, gracias al tamano del fichero cuantizado.
- Opciones de despliegue: llama.cpp (`llama serve -hf ... -c 4096`), `llama-server -m sakthai-0.5b-Q4_K_M.gguf -c 4096 --jinja`, Ollama (`ollama run` / `pull`) y llama-cpp-python. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la ejecucion con 2 hilos de CPU en el test de seleccion de herramienta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SakThai Context 0.5B merged GGUF | 494.032.768 | 4096 en ejemplos de uso | Tool calling en borde/CPU | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen2.5-0.5B-Instruct | 0,5B (familia) | No disponible en la informacion proporcionada | Instrucciones generales | No disponible en la informacion proporcionada | Safetensors, GGUF en terceros |
| Otras alternativas de 0,5B para function calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos de rendimiento de los modelos comparables, por lo que la comparativa se limita a parametros, formato y licencia del modelo descrito.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- El unico benchmark reportado es una prueba de 5/5 en seleccion de herramienta; no hay evidencia publicada en la informacion disponible sobre calidad generativa general, matematicas o codigo.
- Riesgo de alucinacion: no se documenta en la model card; en un modelo de 0,5B cabe esperar errores en tareas de razonamiento abierto, aunque no hay datos que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La cuantizacion Q4_K_M puede degradar la precision respecto a los pesos completos en safetensors del repositorio principal; no se ha publicado una comparativa entre ambos.
- El contexto de 4096 tokens aparece solo en los ejemplos de despliegue; conviene verificar la longitud maxima nativa antes de usarlo en produccion.
- La model card incluye una seccion narrativa personal del autor que no constituye documentacion tecnica y no debe interpretarse como especificacion del modelo.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF
- Repositorio principal (pesos safetensors y benchmarks): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Fichero Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF/resolve/main/sakthai-0.5b-Q4_K_M.gguf
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
