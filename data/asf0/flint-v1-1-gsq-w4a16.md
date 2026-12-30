# asf0/flint-v1.1-GSQ-W4A16

## Resumen

flint-v1.1-GSQ-W4A16 es una cuantizacion mixta de precision del modelo RecursiveSI/flint-v1.1, publicada por el usuario asf0 el 25 de diciembre de 2026. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) de 49 capas con 256 expertos enrutados por sigmoides mas expertos compartidos, disenado para generacion de texto conversacional. El objetivo de esta version es reducir el peso en disco a 23,3 GiB manteniendo la compatibilidad directa con vLLM estandar, sin kernels ni operadores personalizados.

La relevancia de este checkpoint radica en su formato: usa `compressed-tensors` con esquema `pack-quantized`, que vLLM reconoce de forma nativa en NVIDIA (Marlin), AMD ROCm y GPU de memoria unificada. La cuantizacion combina W4A16-g32 en los expertos enrutados con W8A16-g128 en la columna vertebral densa (343 proyecciones densas), un esquema que busca conservar la precision del backbone mientras reduce drasticamente el coste de memoria de los pesos expertos.

El modelo esta bajo licencia Apache 2.0 y declara soporte de tool calling y de modo de razonamiento mediante parsers de vLLM (`glm45`). El repositorio ocupa 50,0 GB en Hugging Face, aunque la model card indica 23,3 GiB de pesos en disco. El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 49 capas, 256 expertos enrutados sigmoides mas expertos compartidos (base: RecursiveSI/flint-v1.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el comando de servicio de vLLM) |
| Tipos de cuantizacion | W4A16-g32 (expertos enrutados), W8A16-g128 (backbone denso), formato compressed-tensors pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Herramienta de cuantizacion | GSQ-RCO MoE v4.5 (GPTQ + CD, RCO, QAD Tail-KL) |
| Repositorio | 50,0 GB en Hugging Face; 23,3 GiB en disco segun la model card |
| Vistas | 91 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base es RecursiveSI/flint-v1.1, una red MoE de 49 capas con 256 expertos enrutados mediante funcion sigmoide y expertos compartidos. La cuantizacion de asf0 mantiene las 343 proyecciones densas del backbone en W8A16 con grupos de 128 y degrada los expertos enrutados a W4A16 con grupos de 32, un reparto de precision que penaliza menos la informacion densa y concentra el ahorro en los pesos expertos.

El proceso de cuantizacion tiene tres etapas documentadas. La primera es una calibracion GPTQ con CD sobre 512 secuencias de 1024 tokens, con las opciones `--intra-actorder`, `--cd-passes 3` y `--swiglu-w-balance`. La segunda, denomina<｜place▁holder▁no▁291｜> Variance-Normalized RCO, promueve las tres capas MoE con mayor cola de valores atipicos (L10, L11 y L44, 768 expertos en total) a W8A16-g128. La tercera es un ajuste de cuantizacion (QAD) con Tail-KL sobre 65 bins que optimiza 1.136,51 millones de escalas de expertos `[E,N,G]`, escalas densas y RMSNorms durante 160 pasos, reduciendo la divergencia KL de validacion de 0,32870 a 0,28162 (valor marcado como mejor). La model card no documenta datos de preentrenamiento del modelo original, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de codigo en el pipeline `text-generation`.
- Razonamiento con modo thinking, activable mediante el reasoning parser `glm45` de vLLM (la model card menciona etiquetas think).
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser `glm45`.
- Soporte de agentes y razonamiento multi-paso a traves de la combinacion de herramienta y modo thinking.
- Ventana de contexto de hasta 262.144 tokens, coherente con cargas de trabajo de documento largo y sistemas agénticos.
- Despliegue en vLLM estandar sin operadores personalizados: NVIDIA Marlin, AMD ROCm y GPU de memoria unificada.
- Capacidades multilingues: no disponibles en la ficha del repositorio.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial muy amplio gracias a la ventana de 262.144 tokens, evitando truncar el contexto de cliente y manteniendo el formato conversacional que anuncia la etiqueta `conversational`.
- Integracion en agentes con herramientas: al ejecutarse en vLLM con `--enable-auto-tool-choice` y parser `glm45`, encaja en orquestadores que requieren llamadas a funciones estructuradas, por ejemplo reservas, consultas a bases de datos o automatizacion de tareas internas.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el arranque directo con `vllm serve` permiten desplegarlo como servicio interno para revision, generacion de parches o documentacion tecnica sin desarrollar kernels propios.
- Analisis de documentos largos: con 262.144 tokens de contexto puede procesar contratos, informes o codebases completos en una sola pasada, tarea inviable para modelos de contexto reducido.
- Razonamiento matematico asistido: el resultado en GSM8K emparejado (206/250) indica una capacidad matematica equiparable o ligeramente superior al modelo BF16 de referencia en el conjunto medido (`+13/-8`, McNemar p = 0,3833, sin significancia estadistica), lo que permite usarlo en tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware AMD Strix Halo con NPU XDNA2: la model card incluye una receta Docker (`docker/recipes/flint-1.1-gsq-df2.yaml`) y tasas de 2.874 tok/s en prefill y 50,9 tok/s en decode con `libstrix`, adecuadas para estaciones de trabajo con memoria unificada.
- Evaluacion de tecnicas de cuantizacion: es un caso de estudio publico para medir el impacto de RCO y QAD frente a BF16 en tareas generativas y de razonamiento, con metricas de KL y PPL documentadas.

## Benchmarks y rendimiento

Metricas publicadas en la model card, evaluadas en vLLM V1 sobre WikiText-2 retenido (`depth=2048` con BOS), GSM8K emparejado (`n=250`, modo thinking desactivado):

| Benchmark | Configuracion | Resultado |
|---|---|---|
| BOS-KLD @ 2k | vLLM estandar (`STRIX_DISABLE=all`) | 0,22085 (p95 = 0,8131; 85,14% top-1; PPL 7,053 -> 7,241) |
| BOS-KLD @ 2k | `libstrix` + NPU | 0,20438 (p95 = 0,7917; 85,35% top-1; PPL 7,053 -> 7,008) |
| GSM8K emparejado | n = 250, frente a BF16 201/250 | 206/250 (82,4%); `+13/-8`; McNemar p = 0,3833 |
| GSM8K (version v4 de la cuantizacion) | n = 250 | 204/250 |

No se han publicado resultados de benchmarks comparativos con modelos de terceros (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: los pesos cuantizados ocupan 23,3 GiB en disco; con overhead de KV cache y activaciones el despliegue requiere mas memoria, pero la cifra exacta no esta disponible para cada configuracion.
- GPU recomendadas: la model card menciona compatibilidad con NVIDIA Marlin (familia Ampere y posteriores, H100/A100 incluidos), AMD ROCm y GPU de memoria unificada; no ofrece una lista cerrada de modelos.
- GPU de consumo: la model card no documenta ejecucion en RTX 4090 u otras GPU consumer; con 23,3 GiB de pesos, una GPU de 24 GB queda muy justa y no hay confirmacion de que sea viable.
- Opciones de despliegue: vLLM estandar (`vllm serve asf0/flint-v1.1-GSQ-W4A16 --max-model-len 262144 --enable-auto-tool-choice --tool-call-parser glm45 --reasoning-parser glm45`), y en AMD Strix Halo el stack `libstrix` con receta Docker `docker/recipes/flint-1.1-gsq-df2.yaml`. No se mencionan llama.cpp, GGUF, Ollama ni TGI.
- Rendimiento declarado en Strix Halo (contexto de 2k): 2.874 tok/s de prefill y 50,9 tok/s de decode con `libstrix`, frente a 1.345 tok/s de prefill y 42,7 tok/s de decode en vLLM estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| flint-v1.1-GSQ-W4A16 | no disponible (MoE, 49 capas, 256 expertos) | 262.144 | W4A16-g32 + W8A16-g128 | Apache 2.0 | Publicado, 91 descargas |
| RecursiveSI/flint-v1.1 (BF16) | no disponible | no disponible | BF16 | no disponible | Referencia de precision; 201/250 en GSM8K emparejado |
| Version v4 de la cuantizacion GSQ-RCO | no disponible | no disponible | no disponible | no disponible | 204/250 en GSM8K emparejado |

No se han identificado modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar el tamano real ni los requisitos de VRAM.
- Riesgo de alucinacion: es un modelo generativo sin datos de evaluacion de fiabilidad factual publicados; GSM8K y KLD no miden alucinacion.
- Perdida de calidad por cuantizacion: la PPL sobre WikiText-2 pasa de 7,053 a 7,241 en vLLM estandar, aunque con `libstrix` + NPU mejora a 7,008.
- La ganancia en GSM8K frente a BF16 (206 frente a 201) no es estadisticamente significativa (McNemar p = 0,3833); no debe interpretarse como superioridad demostrada.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue fuera del idioma de entrenamiento.
- La model card no menciona el tokenizador ni el formato de plantilla de chat, por lo que el despliegue depende de la configuracion de vLLM y del modelo base.
- La compatibilidad se limita a stacks que soporten `compressed-tensors` `pack-quantized`; llama.cpp, Ollama y formatos GGUF no aparecen soportados.
- El contexto de 262.144 tokens requiere memoria de KV cache proporcionalmente grande; la model card no cuantifica ese consumo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base RecursiveSI/flint-v1.1 no tiene licencia documentada en la informacion disponible, lo que conviene verificar antes de produccion.
- Modelo recien publicado (25-12-2026) con 91 descargas y 0 likes: sin validacion comunitaria ni pruebas independientes conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/flint-v1.1-GSQ-W4A16
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
