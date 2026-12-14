# DBMe/gemma-4-31B-it-uncensored-heretic-v2-exl3

## Resumen

`DBMe/gemma-4-31B-it-uncensored-heretic-v2-exl3` es una cuantizacion EXL3 (formato nativo de ExLlamaV3) del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v2`, una variante "uncensored" de Gemma 4 de 31.000 millones de parametros afinada para instrucciones. El trabajo de cuantizacion lo firma el usuario DBMe, mientras que el modelo base y el afinado corresponden a llmfan46. El repositorio se publico el 14 de diciembre de 2026 y se distribuye con licencia Apache 2.0.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 31B en GPUs de gama alta-consumo con una huella de VRAM de entre 20,5 y 30,4 GB segun la longitud de contexto y el tipo de cache KV. La cuantizacion disponible es un unico branch a 5,0 bits por peso (BPW) con cabecera de 6 bits (`5.0bpw_h6`), con un tamano de pesos de 21,11 GB.

Al tratarse de una cuantizacion derivada, no hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo base en la informacion proporcionada; esta ficha documenta con rigor lo que si consta (metricas de cuantizacion, VRAM, metodos de ejecucion) y marca explicitamente como no disponible el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de 31B; detalles no publicados en la informacion disponible) |
| Parametros totales | 31B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona contextos de hasta 128K en las tablas de VRAM, sin confirmar el maximo oficial) |
| Tipos de cuantizacion | EXL3, un unico branch a 5,0 BPW con cabecera de 6 bits (`5.0bpw_h6`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); repo de 22,7 GB |
| Libreria | exllamav3 |
| Pipeline | text-generation |
| Modelo base | llmfan46/gemma-4-31B-it-uncensored-heretic-v2 |
| Cuantizado por | DBMe |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento o afinado. Lo unico documentado es el proceso de cuantizacion EXL3 aplicado por DBMe:

- Codebook: `mul1`
- Output scales: `auto`
- Nivel HQ (`-hq`): `0`
- Asignacion: por defecto de ExLlamaV3 (half-rates por debajo de 4 BPW)
- Hessianos YAQA: desactivados
- Calibracion: 250 filas x 2048 tokens con el corpus integrado de ExLlamaV3
- Bits de MTP, vision, embed y n-gram: `default`
- Eps de afinidad MoE: desactivado
- Version de ExLlamaV3: 1.7.4 (commit `813d9d3`)
- Hardware de cuantizacion: NVIDIA RTX PRO 4500 Blackwell Server Edition

El modelo base es una variante "uncensored" afinada para instrucciones, segun su nombre. No hay informacion sobre el dataset de afinado, si hubo RLHF o DPO, ni sobre las tecnicas de "abliteracion" o eliminacion de rechazos aplicadas.

## Capacidades

- Generacion de texto en modo instrucciones (pipeline `text-generation`).
- El nombre del modelo indica un afinado "uncensored", orientado a reducir rechazos en respuestas; no hay documentacion tecnica que detalle el alcance de ese comportamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion mediante ExLlamaV3, con integracion en TabbyAPI (servidor compatible con OpenAI) y text-generation-webui.

## Casos de uso

- Inferencia local en GPU unica de gama alta: el modelo cabe en una RTX 4090 (24 GB) con cuantizacion 5,0 BPW y cache KV Q4 hasta 64K de contexto (23,1 GB estimados), lo que permite ejecutar un 31B en hardware de consumo alto.
- Servidor compatible con OpenAI mediante TabbyAPI: al exponer una API estilo OpenAI, se puede integrar en aplicaciones existentes que ya consumen endpoints de chat completions sin cambiar el codigo cliente.
- Prototipado de asistentes conversacionales sin restricciones de contenido: el afinado "uncensored" del modelo base es adecuado para entornos de investigacion donde se necesita estudiar respuestas sin filtros de rechazo, con las advertencias legales y eticas correspondientes.
- Evaluacion comparativa de cuantizaciones: las metricas publicadas (PPL, KLD, Top-1 Agree) permiten medir la perdida de calidad frente al modelo original y decidir si 5,0 BPW es suficiente para una tarea concreta.
- Despliegue en entornos con VRAM limitada: con cache KV Q4 y 4K de contexto la huella baja a 20,5 GB, util para servidores con GPUs de 24 GB compartidas entre pocas instancias.
- Integracion en text-generation-webui para experimentacion interactiva: el loader `ExLlamav3` permite cargar el branch directamente y probar prompts y plantillas de chat sin escribir codigo.
- Generacion de texto por lotes en pipelines de investigacion: la libreria nativa de ExLlamaV3 permite scripts de generacion con control de plantilla de chat (`examples/chat.py`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de calidad de cuantizacion frente al modelo original:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad (WikiText-2) | 5775,1986 | Chunks de 512 tokens, segunda mitad evaluada; menor es mejor |
| KLD media | 0,36536 | Divergencia KL frente al original (25 x 2048 tokens de WikiText-2) |
| KLD mediana | 0,03026 | Menor es mejor |
| Top-1 Agree | 83,89% | Coincidencia de token top-1 con el modelo original |

## Requisitos de hardware

- VRAM estimada (pesos cuantizados + cache KV + ~1,2 GB de overhead, batch 1), branch `5.0bpw_h6`:

| Contexto | FP16 KV | Q8 KV | Q4 KV |
|---|---|---|---|
| 4K | 20,7 GB | 20,6 GB | 20,5 GB |
| 8K | 21,0 GB | 20,8 GB | 20,6 GB |
| 16K | 21,7 GB | 21,1 GB | 20,8 GB |
| 32K | 22,9 GB | 21,8 GB | 21,1 GB |
| 64K | 25,4 GB | 23,1 GB | 21,8 GB |
| 128K | 30,4 GB | 25,7 GB | 23,2 GB |

- GPU recomendadas: NVIDIA RTX PRO 4500 Blackwell Server Edition (usada para cuantizar); cualquier GPU con al menos 24 GB de VRAM para contextos moderados. Para 128K con KV FP16 se necesitan mas de 30 GB (A100 40GB, H100, RTX 6000 Ada, etc.).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con KV Q4 hasta 64K de contexto (23,1 GB) y con KV FP16 hasta 32K (22,9 GB). En GPUs de 16 GB no cabe con esta cuantizacion.
- Los token embeddings permanecen en RAM del sistema, lo que reduce la VRAM necesaria.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI, backend oficial ExLlamaV3), text-generation-webui (loader `ExLlamav3`) y la libreria nativa ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| DBMe/gemma-4-31B-it-uncensored-heretic-v2-exl3 | 31B | EXL3 5,0 BPW | Apache 2.0 | Cuantizacion EXL3 de un Gemma 4 afinado uncensored |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v2 | 31B | pesos originales (no disponible) | no disponible | Modelo base del que deriva esta cuantizacion |
| Alternativas de 31B comparables | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "uncensored": el afinado del modelo base reduce los rechazos, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado. No debe desplegarse en aplicaciones de cara al publico sin filtros y moderacion adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen para este modelo.
- Perdida de calidad por cuantizacion: la KLD media de 0,365 y el Top-1 Agree del 83,89% indican una divergencia no trivial respecto al modelo original; para tareas sensibles a la precision conviene validar frente al modelo sin cuantizar.
- Contexto maximo no confirmado: las tablas de VRAM llegan a 128K, pero la model card no declara explicitamente el maximo oficial del modelo base.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue concreto.
- Restricciones de licencia: el repo declara Apache 2.0, pero la licencia del modelo base y del afinado no consta en la informacion disponible; conviene verificar la licencia original de Gemma 4 y los terminos del modelo afinado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente de las metricas publicadas.
- Un unico branch de cuantizacion (5,0 BPW): no hay alternativas de menor o mayor precision en este repositorio.
- Requiere ExLlamaV3: no es compatible con llama.cpp, GGUF, Ollama ni vLLM; el despliegue queda limitado al ecosistema ExLlamaV3/TabbyAPI/text-generation-webui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DBMe/gemma-4-31B-it-uncensored-heretic-v2-exl3
- Branch de cuantizacion 5,0 BPW: https://huggingface.co/DBMe/gemma-4-31B-it-uncensored-heretic-v2-exl3/tree/5.0bpw_h6
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
