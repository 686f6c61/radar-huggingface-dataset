# LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Super

## Resumen

Temple-Tiny-Qwen3-1.7B-Super es un ajuste fino del modelo Qwen/Qwen3-1.7B publicado por el usuario LeonidasTGBU bajo el paraguas denominado "Temple Models". El modelo aplica un pipeline de post-entrenamiento en cinco fases que combina RLVR (reinforcement learning con recompensa verificable) sobre problemas de codigo, matematicas y formato, Delta-DPO, destilacion "no-think" de modelos frontera y un model soup en espacio de pesos FP32 (55 % RLVR y 45 % no-think). El checkpoint resultante tiene 2.031.739.904 parametros y se distribuye en formato safetensors con licencia Apache 2.0.

La propuesta del autor es mejorar dos debilidades tipicas de los modelos de 1,7B: la generacion de codigo Python que pasa tests estrictos y el seguimiento de instrucciones con multiples reglas sin deriva tematica. Segun la model card, el modelo reporta mejoras de +14,0 puntos en HumanEval+ y +12,0 en MBPP+ frente al Qwen3-1.7B base, ademas de una extension de contexto declarada hasta 200K tokens mediante un checkpoint hermano basado en PoSE. Es relevante para desarrolladores que buscan un modelo pequeno, desplegable en GPU de consumo, con buen rendimiento en tareas verificables de codigo y con soporte de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 200K tokens (segun la model card, mediante extension PoSE-200K) |
| Tipos de cuantizacion | BF16 (checkpoint principal); variante SuperTern 1.58-bit (1,66 GiB) mencionada en la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1,7B parametros. Sobre esa base, el autor aplica un pipeline de post-entrenamiento en cinco fases que la model card describe como "Five-Phase Scientific Post-Training Pipeline". Las dos ramas principales son: (1) RLVR con recompensa verificable por codigo Python sobre problemas de matematicas, logica y formato estricto, combinado con Delta-DPO a partir de pares de preferencia generados a partir de errores; y (2) destilacion "no-think" de 4.000 ejemplos de respuesta directa procedentes de modelos frontera, con el rastro de razonamiento eliminado.

Ambas ramas se fusionan mediante un model soup ortogonal en espacio FP32 con ponderacion 55 % RLVR y 45 % no-think. La model card reporta un efecto superaditivo en codigo Python y mejoras menores en conocimiento general, razonamiento cientifico y seguimiento de instrucciones. Adicionalmente, se menciona un checkpoint hermano con extension de contexto PoSE-200K que alcanza 15/15 de recuperacion exacta en Needle-in-a-Haystack de 4K a 204.800 tokens, con ratio de perplejidad 1,0100x. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF adicional.

## Capacidades

- Generacion de texto y razonamiento en dominios de matematicas, logica y ciencia.
- Generacion de codigo Python con enfasis en pasar tests ejecutables (HumanEval+, MBPP+).
- Seguimiento de instrucciones con multiples restricciones de formato (IFEval).
- Modo de respuesta directa sin rastro de razonamiento visible, gracias a la destilacion "no-think" (la model card menciona etiquetas think como parte del formato Qwen3, pero el ajuste busca respuestas directas).
- Contexto largo de hasta 200K tokens segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo Python en pipelines de CI: el modelo esta entrenado con RLVR sobre pruebas ejecutables, lo que lo hace adecuado para tareas donde el codigo generado se valida automaticamente con pytest o similar antes de integrarse.
- Asistentes de refactorizacion y correccion de bugs: la mejora de +12 puntos en MBPP+ y +14 en HumanEval+ frente al base indica mayor fiabilidad en funciones cortas y autocontenidas, tipicas de tareas de reparacion.
- Procesamiento de documentos largos: con la extension PoSE-200K declarada, puede emplearse para resumen o extraccion sobre contratos, informes o expedientes de hasta 200.000 tokens, siempre que se valide el comportamiento real en el caso de uso.
- Evaluacion automatizada de respuestas con formato estricto: la mejora en IFEval (30,50 % estricto / 33,65 % laxo a nivel de instruccion) lo hace util para generar salidas JSON, tablas o plantillas con reglas multiples.
- Despliegue en entornos con GPU de consumo: al caber en 16-24 GiB en BF16 y existir una variante 1.58-bit de 1,66 GiB, es viable en estaciones de trabajo con RTX 3080 Laptop o RTX 3090.
- Prototipado rapido de agentes de razonamiento sin rastro visible: la destilacion no-think reduce la verbosidad, lo que simplifica el parseo de respuestas en cadenas de procesamiento automatico.
- Educacion y tutoria en matematicas basicas: el entrenamiento RLVR sobre problemas verificables permite usarlo como generador de soluciones paso a paso en entornos de bajo coste.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Base (Qwen3-1.7B) | Temple Super (BF16) | Temple SuperTern (1.58-bit) | Delta |
|---|---:|---:|---:|---:|
| HumanEval+ (Python Exec) | 32,0 % | 46,0 % | — | +14,0 % |
| MBPP+ (Python Exec) | 52,0 % | 64,0 % | — | +12,0 % |
| LiveCodeBench Lite | 8,0 % | 8,0 % | — | +0,0 % |
| MMLU-Pro (200 muestras) | 25,00 % | 27,50 % | 19,00 % | +2,50 % |
| ARC-Challenge (acc_norm) | 42,83 % | 43,77 % | 36,86 % | +0,94 % |
| IFEval Inst-Level (strict / loose) | 28,62 % / 31,45 % | 30,50 % / 33,65 % | 28,93 % / 29,56 % | +1,88 % / +2,20 % |
| IFEval Prompt-Level (strict / loose) | 13,00 % / 17,50 % | 15,00 % / 19,00 % | 13,50 % / 14,00 % | +2,00 % / +1,50 % |
| GSM8K (5-shot strict) | 68,00 % | 65,50 % | 35,50 % | -2,50 % |
| GPQA-Diamond (0-shot) | — | 24,75 % | 26,26 % | — |
| 200K Needle Recall (4K-204,8K) | — | 15/15 (100 % linea 1) | — | 1,0100x PPL |

Rendimiento y latencia medidos por el autor:

| Hardware | Variante | TTFT (ms) | Decode (tok/s) |
|---|---|---:|---:|
| RTX 3090 (24 GiB) | Base BF16 | 26,83 | 113,10 |
| RTX 3090 (24 GiB) | Super BF16 | 10,35 | 111,82 |
| RTX 3090 (24 GiB) | SuperTern 1.58-bit | 10,26 | 114,91 |
| RTX 3080 Laptop (16 GiB) | Base BF16 | 69,77 | 51,55 |
| CPU (12 hilos) | Base BF16 | — | 10,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GiB en BF16 para 2,03B parametros, mas el espacio de la KV cache, que crece con el contexto (hasta 200K tokens puede requerir decenas de GiB adicionales segun la implementacion).
- GPU recomendadas: RTX 3090 (24 GiB) reporta 111,82 tok/s en BF16; RTX 3080 Laptop (16 GiB) reporta 51,55 tok/s en el modelo base.
- Cabe en GPU de consumo: si, en tarjetas de 16 GiB o superiores en BF16; la variante SuperTern 1.58-bit ocupa 1,66 GiB y cabe en GPUs de 4-8 GiB.
- Opciones de despliegue: no se especifican en la informacion proporcionada; por el formato safetensors y la arquitectura Qwen3, son compatibles vLLM, TGI, llama.cpp (via conversion a GGUF) y Ollama (via GGUF), aunque el autor no lo confirma.
- Latencia y throughput: TTFT de 10,35 ms y 111,82 tok/s en RTX 3090 para Super BF16; 10,26 ms y 114,91 tok/s para SuperTern 1.58-bit; 10,33 tok/s en CPU de 12 hilos para el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Codigo (HumanEval+) | Notas |
|---|---:|---:|---|---:|---|
| Temple-Tiny-Qwen3-1.7B-Super | 2,03B | 200K (declarado) | Apache 2.0 | 46,0 % | Ajuste RLVR + no-think sobre Qwen3-1.7B |
| Qwen/Qwen3-1.7B (base) | 1,7B | 32K (tipico Qwen3) | Apache 2.0 | 32,0 % | Modelo base de referencia |
| Llama 3.2 1B Instruct | 1,24B | 128K | Llama 3.2 Community | No disponible | Alternativa de tamano similar, sin datos comparables en la informacion |
| Gemma 2 2B Instruct | 2,6B | 8K | Gemma Terms | No disponible | Alternativa de tamano similar, sin datos comparables en la informacion |

La comparativa con Llama 3.2 1B y Gemma 2 2B se ofrece solo como referencia de categoria; no se dispone de resultados de benchmarks de esos modelos en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- El modelo es un ajuste fino de Qwen3-1.7B; hereda los sesgos y limitaciones del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de tasas de alucinacion; el entrenamiento RLVR se centra en tareas verificables, no en conocimiento factual abierto.
- El rendimiento en GSM8K empeora ligeramente respecto al base (-2,50 puntos), lo que sugiere un posible compromiso entre razonamiento matematico de varios pasos y las mejoras en codigo y formato.
- La variante SuperTern 1.58-bit muestra caidas notables en MMLU-Pro (19,00 % frente a 27,50 %) y GSM8K (35,50 % frente a 65,50 %), por lo que su uso debe restringirse a escenarios donde el ahorro de memoria compense la perdida de calidad.
- La extension de contexto a 200K se atribuye a un "checkpoint hermano" PoSE-200K; no queda claro en la informacion disponible si el checkpoint principal distribuido en este repositorio incorpora dicha extension o si requiere cargar un archivo adicional.
- No se especifican los idiomas soportados; el entrenamiento parece centrado en ingles (benchmarks y ejemplos en ingles), por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el numero de descargas (50) y likes (0) indica un modelo con validacion externa muy limitada.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben tratarse como orientativos.
- No se dispone de informacion sobre soporte de tool calling, agentes o multimodalidad, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Super
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
