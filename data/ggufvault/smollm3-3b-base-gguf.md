# ggufvault/SmolLM3-3B-Base-GGUF

## Resumen

SmolLM3-3B-Base-GGUF es la version cuantizada en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, publicada por el tercero ggufvault. El modelo original es un transformer causal de 3.075.098.624 parametros (3,08 B) con una ventana de contexto maxima de 65.536 tokens, entrenado para generacion de texto en ocho idiomas: ingles, frances, espanol, italiano, portugues, chino, arabe y ruso.

Esta publicacion no introduce un modelo nuevo: es una conversion mediante llama.cpp con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) pensada para despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI. Su relevancia practica radica en que reduce el peso en disco y la memoria necesaria de un modelo de 3,08 B con contexto de 64K, manteniendo la licencia Apache 2.0 del modelo base y permitiendo inferencia en hardware de consumo.

Al tratarse de la variante **Base** (no instruct ni chat), el modelo no incorpora plantillas de conversacion ni un ajuste especifico de instrucciones: su uso esperado es como base para fine-tuning o para generacion de texto completa (text completion), no como asistente conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase SmolLM3ForCausalLM) |
| Parametros totales | 3.075.098.624 (3,08 B) |
| Parametros activos | No es MoE: no aplica |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); las cuantizaciones ponderadas IQ4_NL, IQ4_XS, IQ3_M y similares se publican en un repositorio aparte: ggufvault/SmolLM3-3B-Base-i1-GGUF |
| Idiomas soportados | Ingles, frances, espanol, italiano, portugues, chino, arabe, ruso (metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como compatible con transformers.js y ONNX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 3,08 B de parametros identificado en los metadatos como `SmolLM3ForCausalLM`, con una ventana de contexto de 65.536 tokens. La informacion disponible no detalla el numero de capas, dimensiones de atencion, tipo de normalizacion ni configuracion exacta de la atencion larga; tampoco se indica si la arquitectura incorpora mecanismos adicionales como atencion lineal, decodificacion especulativa o mezcla de expertos (no hay parametros activos porque no es un modelo MoE).

Respecto al entrenamiento, la model card disponible no documenta el volumen de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Lo unico que si se documenta es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp, calibrada con un corpus denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, herramientas, codigo y cadena de pensamiento) que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Ese corpus es solo de calibracion para las cuantizaciones, no de entrenamiento del modelo.

## Capacidades

- Generacion de texto autoregresiva en modo completion (el modelo es Base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general: evaluado en HellaSwag, ARC-CF, Winogrande, CommonsenseQA, PIQA, OpenBookQA, BoolQ y MMLU (variantes CF y Pro).
- Matematicas y codigo: evaluado en HumanEval+, MBPP+, MATH 4-shot y GSM8K 5-shot.
- Contexto largo: evaluado en la suite Ruler a 32K, 64K y 128K, con ventana declarada de 65.536 tokens.
- Multilingue: ocho idiomas soportados, con evaluaciones especificas para frances, espanol, aleman, italiano y portugues (MLMM Hellaswag, Belebele, Global MMLU CF, Flores-200 5-shot).
- Tool calling y function calling: no disponible. No se documenta soporte de llamadas a herramientas ni plantilla de chat en esta variante Base; la calibracion menciona datos de tool calling, pero eso no implica capacidad de tool calling en inferencia.
- Agentes y razonamiento multi-paso: no disponible en esta variante; no se documenta modo de pensamiento ni etiquetas think propias del modelo base.
- Capacidades especiales: sin vision ni audio documentados. El tag `onnx` y `transformers.js` indica compatibilidad de despliegue en entornos web y JavaScript, no una capacidad adicional.

## Casos de uso

- Fine-tuning y adaptacion de dominio: al ser un modelo Base con 3,08 B de parametros y licencia Apache 2.0, sirve como punto de partida para ajustar a un dominio concreto (legal, medico, soporte interno) sin los costes de un modelo de mayor tamano y sin obligaciones virales de licencia.
- Generacion de texto en local sin conexion: con cuantizaciones Q4_K_M o Q5_K_M el modelo cabe en GPU de consumo y puede ejecutarse en llama.cpp u Ollama sobre portatiles, lo que encaja en entornos con datos sensibles que no pueden salir de la maquina.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir, extraer informacion o continuar texto sobre contratos, informes o Codebases completos sin truncar; la evaluacion Ruler 64K (67,85) y Ruler 32K (76,35) indica calidad aprovechable en ese rango.
- Inferencia en el navegador o en edge: las etiquetas `transformers.js` y `onnx` permiten ejecutar la red en clientes web o dispositivos sin backend dedicado, util para demos y funciones de autocompletado.
- Generacion de codigo como base para auto-completado: los resultados en HumanEval+ (30,48) y MBPP+ (52,91) lo sitúan como base razonable para fine-tuning especifico de autocompletado en un idioma y framework concretos, aunque no para produccion sin ajuste.
- Servicio de generacion multi-idioma para el mercado europeo: el modelo cubre espanol, frances, italiano, portugues y aleman en evaluaciones, lo que permite usarlo en aplicaciones de generacion de contenidos o resumen multilingue en esos idiomas.
- Prototipado rapido de embeddings/pipelines: al ser pequeno, se puede desplegar en CPU para pruebas de concepto de pipelines de generacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base, comparando el modelo pre-cuantizacion con alternativas de tamano similar:

| Categoria | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento y sentido comun | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | MMLU Pro MCF | 32,70 | 31,32 | 25,07 | 30,39 | 41,07 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Codigo y matematicas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8k (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32K | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64K | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128K | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

Resultados multilingues (modelo base, pre-cuantizacion):

| Idioma | Metrica | SmolLM3-3B | Qwen2.5-3B | Llama3.2-3B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Frances | MLMM Hellaswag | 63,94 | 57,47 | 57,66 | 51,26 | 61,00 |
| | Global MMLU (CF) | 38,37 | 34,22 | 33,71 | 34,94 | 41,80 |
| | Flores-200 (5-shot) | 62,85 | 61,38 | 62,89 | 58,68 | 65,76 |
| Espanol | MLMM Hellaswag | 65,85 | 58,25 | 59,39 | 52,40 | 61,85 |
| | Global MMLU (CF) | 38,51 | 35,84 | 35,60 | 34,79 | 41,22 |
| | Belebele | 47,00 | 48,88 | 47,00 | 47,56 | 50,33 |
| | Flores-200 (5-shot) | 48,25 | 50,00 | 44,45 | 46,93 | 50,16 |
| Aleman | MLMM Hellaswag | 59,56 | 49,99 | 53,19 | 46,10 | 56,43 |
| | Flores-200 (5-shot) | 56,60 | 65,73 | 54,95 | 52,58 | 50,48 |
| Italiano | MLMM Hellaswag | 62,49 | 53,21 | 54,96 | 48,72 | 58,76 |
| | Global MMLU (CF) | 36,99 | 33,91 | 32,79 | 35,37 | 39,26 |
| | Flores-200 (5-shot) | 52,65 | 54,87 | 48,83 | 48,37 | 49,11 |
| Portugues | MLMM Hellaswag | 63,22 | 57,38 | 56,84 | 50,73 | 59,89 |
| | Global MMLU (CF) | 36,88 | 34,72 | no disponible | no disponible | no disponible |

Nota: estos valores corresponden al modelo base sin cuantizar, no a las versiones GGUF de este repositorio. No se publican en la informacion disponible benchmarks medidos sobre las cuantizaciones Q4_K_M, Q5_K_M, Q6_K o Q8_0 especificas.

## Requisitos de hardware

- VRAM en inferencia (estimacion derivada del tamano y de la cuantizacion, no documentada por el autor):
  - Q8_0: aproximadamente 3,3-3,6 GB de pesos en memoria, mas overhead de contexto KV; con 64K de contexto la cache KV puede sumar varios GB.
  - Q6_K: aproximadamente 2,6-2,9 GB de pesos.
  - Q5_K_M: aproximadamente 2,3-2,5 GB de pesos.
  - Q4_K_M: aproximadamente 1,9-2,1 GB de pesos.
- GPU recomendadas: al no haber mediciones publicadas, se indica que cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090) puede ejecutar la cuantizacion Q4_K_M o Q5_K_M con contexto moderado; para contextos de 32K-64K se recomienda al menos 8 GB de VRAM o inferencia parcial en CPU.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas para Q4_K_M/Q5_K_M con contexto corto, y en Apple Silicon o CPU con llama.cpp (el peso Q4_K_M cabe comodamente en memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX runtime (segun los tags del repositorio). Tambien es usable desde transformers con cuantizacion propia si se prefiere el modelo original.
- Latencia y throughput: no disponible. No se publican mediciones de tokens por segundo ni latencias en la informacion proporcionada.
- El repositorio ocupa 10,2 GB en total, lo que corresponde a la suma de las cuatro cuantizaciones estaticas mas metadatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos clave frente a SmolLM3-3B |
|---|---|---|---|---|
| SmolLM3-3B-Base (este, GGUF) | 3,08 B | 65.536 | Apache 2.0 | Buen equilibrio en razonamiento (HellaSwag 76,15, ARC-CF 65,61) y contexto largo (Ruler 64K 67,85); debil en codigo (HumanEval+ 30,48) |
| Qwen2.5-3B | 3 B aprox. | no disponible en los datos | no disponible en los datos | Superior en GSM8k (70,13) y Winogrande (61,41); inferior en HellaSwag (74,19) y ARC-CF (59,81) |
| Llama3.2-3B | 3 B aprox. | no disponible en los datos | no disponible en los datos | Mejor en CommonsenseQA (60,60) y Ruler 128K (71,30); mucho peor en matematicas (MATH 7,44, GSM8k 25,92) |
| Qwen3-4B-Base | 4 B aprox. | no disponible en los datos | no disponible en los datos | Supera a SmolLM3-3B en la mayoria de metricas (MMLU-CF 47,65, HumanEval+ 54,87, GSM8k 74,14), a costa de mayor tamano |

Las comparativas de licencia y disponibilidad para los modelos de referencia no se detallan en la informacion proporcionada, salvo que SmolLM3-3B-Base es Apache 2.0.

## Limitaciones y advertencias

- Es una variante **Base**: no esta ajustada a instrucciones ni a chat. Usarla como asistente conversacional sin fine-tuning o sin una plantilla adecuada da resultados deficientes.
- No hay soporte documentado de tool calling, function calling, agentes ni modo de razonamiento (etiquetas think), a diferencia de las variantes instruct o thinking.
- Riesgo de alucinacion: como cualquier modelo de 3 B de tipo base, puede fabricar datos facticos; los resultados en MMLU-CF (44,13) y MMLU Pro CF (19,61) indican un conocimiento limitado.
- Rendimiento desigual en codigo y matematicas: HumanEval+ 30,48 y GSM8k 67,63 estan por debajo de modelos como Qwen3-4B-Base, lo que desaconseja usarlo en produccion para generacion de codigo sin fine-tuning.
- Contexto largo con matiz: aunque la ventana declarada es de 65.536 tokens, la evaluacion Ruler 128K es 61,03 y la de 64K baja a 67,85 desde 76,35 en 32K; la degradacion es progresiva y hay que validar el tramo concreto de uso.
- Multilingue documentado para ocho idiomas, pero con calidad variable: por ejemplo, Flores-200 5-shot en espanol es 48,25 frente a 50,00 de Qwen2.5-3B.
- Las cuantizaciones introducen perdida adicional de calidad no medida: no hay benchmarks sobre los ficheros GGUF de este repositorio.
- El repositorio lo publica un tercero (ggufvault), no el autor original del modelo; la trazabilidad de la conversion debe verificarse antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar los avisos de copyright y la licencia; conviene revisar las obligaciones de atribucion atribuidas al modelo base de HuggingFaceTB.
- El autor marca como disponibles cuantizaciones IQ en un repositorio separado; usar solo las K-Quant de este repo si no se ha validado el repositorio alternativo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Repositorio del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Organizacion publicadora: https://huggingface.co/ggufvault
- Cuantizaciones IQ separadas: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
- Plataforma llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
