# goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX

## Resumen

`goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX` es una cuantizacion experimental en 4 bits del modelo `openai/gpt-oss-20b`, creada por el autor goodmai para el runtime basalt sobre Apple Silicon (MLX). No es un modelo entrenado desde cero, sino un build derivado del base de OpenAI que aplica una tecnica propia de cuantizacion denominada PV-MACaQ con escalado afin y transformada de Walsh-Hadamard por bloques de 64, descomprimiendo los expertos enrutados desde el formato nativo MXFP4 del modelo original.

El interes practico del build reside en la mejora de calidad numerica frente a una cuantizacion 4-bit convencional: segun la model card, el SQNR medio de los expertos enrutados pasa de 19,34 dB a 21,71 dB, y el de la atencion de 19,82 dB a 22,08 dB, con un tamano de 11,79 GB en tres shards. El rendimiento medido en un Apple M4 Pro de 24 GB es de 75,2 tok/s en decodificacion greedy, practicamente identico al build MXFP4 estandar.

Es relevante ahora porque demuestra que es posible ejecutar un modelo de razonamiento de la familia gpt-oss en un portatil Apple Silicon con calidad numerica superior a la cuantizacion stock, a costa de depender de una version concreta del runtime basalt (posterior a v0.12.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de openai/gpt-oss-20b; no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 20B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine PV-MACaQ en expertos enrutados y atencion; 4-bit affine en embedding y `lm_head`; BF16 en router, attention sinks, normas y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base; incluye `USAGE_POLICY`) |
| Formato de pesos | safetensors (formato MLX), 3 shards, 11,79 GB |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de tipo Mixture of Experts que razona en el formato Harmony y, segun la model card, no permite desactivar el razonamiento. OpenAI recomienda temperatura 1.0 y top_p 1.0 para su uso.

Este build no reentrena el modelo: aplica una cuantizacion post-entrenamiento propia (PV-MACaQ) sobre los pesos del base. Los expertos enrutados, originalmente en MXFP4, se descomprimen y recuantizan a 4 bits con una transformada de Walsh-Hadamard por bloques de 64, un `pre_scale` por experto y un barrido de clipping con paso V. La atencion recibe el mismo tratamiento PV-MACaQ en 4 bits. Embedding y `lm_head` usan cuantizacion affine de 4 bits, mientras que componentes sensibles (router, attention sinks, normas y sesgos) se mantienen en BF16. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el formato Harmony, con etiquetas think activas de forma obligatoria (el modelo no puede desactivar el razonamiento).
- Edicion de codigo, evaluada en la model card con decodificacion a temperatura 0.7 (62,7 tok/s).
- Generacion de prosa a temperatura 1.0 (69,3 tok/s).
- Ejecucion mediante el runtime basalt con API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`), lo que habilita integracion con herramientas y agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de razonamiento en portatil Apple Silicon: con 11,79 GB de pesos y 13,0 GB de pico de GPU medidos en un M4 Pro de 24 GB, el modelo cabe holgadamente en un equipo de consumo y permite razonamiento multi-paso sin conexion a la nube.
- Edicion de codigo asistida en local: la model card reporta 62,7 tok/s en tareas de edicion de codigo a temperatura 0.7, suficiente para autocompletado y refactorizacion interactiva en un IDE.
- Integracion con agentes mediante MCP: el runtime basalt expone `basalt serve --mcp`, de modo que el modelo puede conectarse a servidores de herramientas locales y ejecutar flujos de varios pasos.
- Sustitucion de API en desarrollo: al hablar los protocolos de OpenAI y Anthropic, se puede apuntar clientes existentes a `basalt serve --rest` sin reescribir el codigo de integracion.
- Evaluacion comparativa de cuantizaciones: el build sirve como referencia para medir el impacto de PV-MACaQ frente a MXFP4 stock (SQNR, velocidad y memoria) en un mismo binario.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre Apple Silicon, evita enviar datos sensibles a servicios externos.
- Investigacion sobre cuantizacion post-entrenamiento: la tecnica de Walsh-Hadamard por bloques con `pre_scale` por experto es reproducible y comparable con el build de 3 bits del mismo autor.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad en un Apple M4 Pro de 24 GB con el runtime basalt `main`, decodificacion de 256 tokens tras un calentamiento:

| Build | Tamano | Decode greedy | Decode code edit t=0.7 / prose t=1.0 | Pico de GPU | Ladder warm-up / rungs |
|---|---|---|---|---|---|
| Este build (PV-MACaQ 4-bit) | 11,79 GB | 75,2 tok/s | 62,7 / 69,3 tok/s | 13,0 GB | 3/3, 3/5 |
| `mlx-community/gpt-oss-20b-MXFP4-Q4` (MXFP4 stock) | 11,2 GB | 77,5 tok/s | 63,7 / 71,3 tok/s | 12,2 GB | 3/3, 3/5 |

Metricas de calidad numerica reportadas: SQNR medio de expertos enrutados 21,71 dB (frente a 19,34 dB en 4-bit plano) y SQNR de atencion 22,08 dB (frente a 19,82 dB). La sonda de carga del modelo pasa con perplejidad 3,70 sobre el texto de prueba (dato correspondiente al build de 3 bits segun la model card). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/pico de GPU: 13,0 GB medidos en decodificacion con este build; 12,2 GB para el build MXFP4 stock.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (medido en Apple M4 Pro de 24 GB). No hay datos para GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas; no hay datos para RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: exclusivamente basalt (Swift 6.4 / MLX) sobre Apple Silicon, con `basalt serve --model ... --rest` o `--mcp`. Requiere una version de basalt posterior a v0.12.0 (issues goodmai/basalt#651 y #652); en v0.12.0 las capas MACaQ caian en la ruta lenta float32 x bfloat16 de MLX y la decodificacion bajaba a unos 36 tok/s. No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 75,2 tok/s greedy, 62,7 tok/s en edicion de codigo y 69,3 tok/s en prosa, medidos en M4 Pro de 24 GB con CI en reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX | 20B (base) | no disponible | 75,2 tok/s (M4 Pro 24 GB) | Apache 2.0 | Hugging Face, runtime basalt |
| mlx-community/gpt-oss-20b-MXFP4-Q4 | 20B (base) | no disponible | 77,5 tok/s (M4 Pro 24 GB) | Apache 2.0 (base) | Hugging Face, MLX |
| goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX | 20B (base) | no disponible | misma velocidad que MXFP4 segun la model card | Apache 2.0 | Hugging Face, runtime basalt |
| openai/gpt-oss-20b | 20B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta del runtime: necesita basalt posterior a v0.12.0; en versiones anteriores el rendimiento cae a aproximadamente la mitad (36 tok/s) por la ruta float32 x bfloat16 de MLX.
- Exclusivo de Apple Silicon y MLX: no hay soporte documentado para CUDA, vLLM, llama.cpp u otros stacks, lo que limita su uso en servidores Linux con GPU NVIDIA.
- El razonamiento no se puede desactivar: el modelo base razona siempre en formato Harmony con etiquetas think, lo que incrementa el consumo de tokens y la latencia en tareas simples.
- La cuantizacion introduce perdida numerica: el SQNR de 21,71 dB en expertos y 22,08 dB en atencion es bueno para 4 bits, pero sigue siendo una aproximacion respecto a los pesos originales; no hay benchmarks de tarea publicados que cuantifiquen el impacto en calidad final.
- La model card advierte de que la sonda de perplejidad (3,70) corresponde al build de 3 bits, no a este build de 4 bits, por lo que la verificacion de calidad de este artefacto concreto no esta documentada.
- Licencia Apache 2.0 heredada del base, con `USAGE_POLICY` adicional de OpenAI que debe revisarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son los del modelo base openai/gpt-oss-20b.
- Idiomas soportados no documentados en la informacion disponible.
- El autor indica que cada repositorio de modelo lleva su propia licencia de pesos, lo que debe verificarse al integrarlo en basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/gpt-oss-20b-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Build de 3 bits del mismo autor: https://huggingface.co/goodmai/gpt-oss-20b-PV-MACaQ-3bit-Affine-MLX
- Repositorio basalt: https://github.com/goodmai/basalt
- Release basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
