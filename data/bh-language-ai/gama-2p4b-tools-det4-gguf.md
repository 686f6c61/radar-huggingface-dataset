# BH-Language-AI/gama-2p4b-tools-det4-GGUF

## Resumen

gama-2p4b-tools-det4-GGUF es la versión cuantizada en formato GGUF del modelo BH-Language-AI/gama-2p4b-tools-det4, un modelo de lenguaje de 2,41 mil millones de parámetros desarrollado por BH-Language-AI y entrenado desde cero con una arquitectura propia denominada `bs_llm` (34 capas, vocabulario de 65.536 tokens y contexto máximo de 1024 tokens). El modelo está especializado en el uso de herramientas (tool calling) para las lenguas del espacio bosnio-croata-serbio (bosnio, croata y serbio).

El problema que resuelve es la ejecución determinista de llamadas a herramientas sobre texto en bs/hr/sr: en una evaluación determinista de 200 tareas con 6 herramientas (pdv17, date_add, convert, percent, strip_diacritics, json_check) obtiene 185/200 = 92,5 % de coincidencia exacta y 193/200 = 96,5 % de salidas válidas. En la evaluación general de 360 rúbricas obtiene 186/360 = 51,7/50,9, lo que evidencia que es un modelo de nicho: muy fuerte en herramientas y moderado en capacidades generales.

Su relevancia ahora es práctica: los GGUF permiten ejecutarlo en portátiles y GPUs de consumo con llama.cpp u Ollama, con cuantizaciones Q4_K_M (unos 1,4 GB) y Q8_0 (unos 2,3 GB), bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador `bs_llm` propia, con RoPE, RMSNorm, SwiGLU y embeddings compartidos (tied embeddings); 34 capas |
| Parametros totales | 2.316.987.648 (~2,41B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q4_K_M (~1,4 GB), Q8_0 (~2,3 GB); f16 disponible en la conversion |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado con `convert_hf_to_gguf.py` en f16 y cuantizado con `llama-quantize`) |

Otros datos: vocabulario de 65.536 tokens (tokenizer BPE `bs-65k`), `add_bos_token=false`, EOS=`</s>`, tamaño del repositorio 3,9 GB.

## Arquitectura y entrenamiento

La arquitectura `bs_llm` es un transformer decodificador entrenado desde cero, con RoPE, RMSNorm, SwiGLU y embeddings compartidos entre la capa de entrada y la de salida, con 34 capas y un vocabulario de 65.536 tokens. Para exportar a GGUF, los pesos se convirtieron al diseño Llama de Hugging Face (separando `qkv` en q/k/v, manteniendo RMSNorm y MLP sin cambios) y después se exportaron con `convert_hf_to_gguf.py` a f16 y se cuantizaron a Q8_0 y Q4_K_M.

El modelo es un especialista de herramientas (`tools`) obtenido a partir del ajuste supervisado con un conjunto de datos de tool SFT (`BH-Language-AI/gama-det-tool-sft`) que define 6 firmas de herramientas y el formato `<tool_call>Ellipsis</tool_call>`. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en bs, hr y sr con formato de chat `Korisnik: ...\nAsistent:` y sistema `Sistem: ...`.
- Llamadas a herramientas estructuradas: 6 utilidades concretas (pdv17, date_add, convert, percent, strip_diacritics, json_check) con el formato `<tool_call>...</tool_call>`, condicionadas a incluir el prompt de sistema exacto del dataset de tool SFT.
- Ejecución determinista con temperatura 0 (`--temp 0`), lo que lo hace adecuado como componente de pipelines con salidas repetibles.
- Normalización y validación de datos: eliminación de diacríticos y comprobación de JSON formateado.
- Operaciones de fecha, conversión de unidades y cálculo de porcentajes mediante herramientas.
- Capacidades generales limitadas: 186/360 = 51,7/50,9 en la rúbrica general de held-out.
- No consta soporte de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de back office sobre texto en bs/hr/sr: el modelo recibe una tarea en lenguaje natural y emite la llamada a `date_add`, `convert` o `percent`; con temperatura 0 la salida es repetible, condición necesaria para registrar operaciones financieras o de calendario.
- Limpieza y homologación de bases de datos: llamadas a `strip_diacritics` para normalizar nombres y direcciones en registros de las tres lenguas, habitualmente mezcladas en un mismo corpus.
- Validación de payloads en APIs internas: uso de `json_check` para comprobar sintaxis antes de reenviar el objeto a un servicio, con 96,5 % de salidas válidas en la evaluación determinista.
- Preclasificación y enrutado de solicitudes: encaja en ventanas de 1024 tokens, suficiente para tickets cortos, y permite decidir qué herramienta invocar y con qué argumentos.
- Asistente de línea de comandos o plugin de ollama: `ollama run hf.co/BH-Language-AI/gama-2p4b-tools-det4-GGUF` en un portátil para prototipos locales sin GPU dedicada gracias a Q4_K_M (~1,4 GB).
- Chequeo de regresión de cuantizaciones: el autor recomienda usar el benchmark como regression check al comparar f16, Q8_0 y Q4_K_M (misma estructura de tool-call en las tres variantes, aunque los números publicados son los de transformers, no reevaluados en llama.cpp).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Held-out determinista, 200 tareas, 6 herramientas (coincidencia exacta) | 185/200 = 92,5 % |
| Held-out determinista, 200 tareas (salidas válidas) | 193/200 = 96,5 % |
| Held-out general, rúbrica de 360 | 186/360 = 51,7/50,9 |

Los resultados corresponden a la ejecución con transformers del modelo base; no se han reevaluado las cuantizaciones GGUF. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,4 GB para Q4_K_M y ~2,3 GB para Q8_0, más la sobrecarga del contexto (máximo 1024 tokens) y la caché KV.
- Cabe en cualquier GPU de consumo con 4 GB o más; también en CPU en un portátil con RAM modesta para Q4_K_M.
- GPU recomendadas: RTX 3060, RTX 4070, RTX 4090 o superiores para throughput alto; A100/H100 innecesarias por el tamaño del modelo.
- Despliegue: llama.cpp (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints. No se menciona soporte para vLLM ni TGI.
- Rendimiento: no disponible (no se publican latencias ni throughput medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| gama-2p4b-tools-det4 | 2,41B | 1024 | bs, hr, sr | Apache 2.0 | Especialista en 6 herramientas; 92,5 % exacto en benchmark determinista |
| Alternativas comparables en bs/hr/sr | no disponible | no disponible | no disponible | no disponible | No hay datos de modelos equivalentes en la información proporcionada |
| Alternativas comparables en tool calling de tamaño ~2B | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (2-3B especializados en herramientas para bs/hr/sr) en la fuente consultada.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens: insuficiente para documentos largos o conversaciones multiturno extensas.
- Cobertura limitada a bs, hr y sr; su rendimiento en castellano u otras lenguas no está documentado.
- Es un modelo especializado: en la rúbrica general obtiene 51,7/50,9, por lo que no debe usarse como modelo conversacional de propósito general.
- Requiere anteponer el prompt de sistema exacto del dataset de tool SFT (6 firmas y formato `<tool_call>...</tool_call>`); sin él, el comportamiento de tool calling puede degradarse.
- Los números de benchmark son de transformers sobre el modelo base, no de las cuantizaciones GGUF; el autor indica que el runtime cuantizado difiere numéricamente y que no se ha reevaluado el benchmark en llama.cpp.
- Riesgo de alucinación en tareas fuera de las 6 herramientas definidas; en conversación abierta no hay datos de fiabilidad.
- Sesgos: no se han publicado análisis de sesgos para las lenguas cubiertas.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar las dependencias del código de conversión.
- Popularidad nula en el Hub (0 descargas, 0 likes) y repositorio creado en enero de 2027; conviene validar el modelo en el caso de uso propio antes de llevarlo a producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/BH-Language-AI/gama-2p4b-tools-det4-GGUF
- Modelo base: https://huggingface.co/BH-Language-AI/gama-2p4b-tools-det4
- Dataset de tool SFT: https://huggingface.co/BH-Language-AI/gama-det-tool-sft
- Repositorio de código, recetas y benchmarks: https://github.com/gamai-io/gama-models
- Zenodo v1.1: https://doi.org/10.5281/zenodo.25873825
