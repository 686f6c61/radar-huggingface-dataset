# ggufvault/Youtu-LLM-2B-GGUF

## Resumen

Youtu-LLM-2B es un modelo de lenguaje conversacional de 1,96 B de parametros desarrollado por Tencent, con arquitectura YoutuForCausalLM y una ventana de contexto maxima de 131.072 tokens. La ficha que aqui se documenta es la cuantizacion GGUF publicada por ggufvault a partir del modelo original `tencent/Youtu-LLM-2B`, generada con llama.cpp en cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El interes de esta publicacion es de despliegue: permite ejecutar un modelo de 2B con contexto muy largo en entornos locales mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin depender de GPUs de datacenter. El modelo base declara resultados competitivos frente a alternativas del mismo rango en razonamiento matematico, generacion de codigo y tareas de investigacion profunda.

La cuantizacion emplea el corpus de calibracion `bartowski_v6` bajo el esquema "GGUFVault v6 Hybrid", que combina chat multi-turno, tool calling, razonamiento matematico y fragmentos de codigo, lo que busca preservar el comportamiento conversacional y de llamadas a herramientas tras la compresion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YoutuForCausalLM (transformer causal) |
| Parametros totales | 1.961.560.064 (1,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion estatica K-Quant); los iQuants IQ4_NL, IQ4_XS e IQ3_M se publican en el repositorio ggufvault/Youtu-LLM-2B-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF (repo de 6,6 GB); plantilla de chat Jinja2 embebida, compatible con `--jinja` |

Parametros de muestreo por defecto del modelo base (`generation_config.json`): temperature 1.0, top_p 0.95, top_k 20. Token EOS: `<|end_of_text|>`.

## Arquitectura y entrenamiento

El modelo es un transformer causal de 1,96 B de parametros bajo la clase `YoutuForCausalLM`, con ventana de contexto de 131.072 tokens. La lineage declarada parte de `tencent/Youtu-LLM-2B-Base` hacia `tencent/Youtu-LLM-2B` (version conversacional). No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica relevante en esta publicacion no reside en el modelo base, sino en el proceso de cuantizacion: conversion estatica K-Quant con llama.cpp calibrada sobre el corpus `bartowski_v6`, compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La mezcla busca cubrir de forma estratificada conversacion multi-turno, function calling, razonamiento matematico y codigo, de modo que los pesos cuantizados no degraden de manera desproporcionada las capacidades de agente y de programacion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Jinja2 embebida y soporte de `--jinja`.
- Razonamiento logico y de sentido comun, evaluado via MMLU-Redux, MMLU-Pro, DROP, MUSR y BBH en los datos del modelo base.
- Razonamiento matematico y STEM: MATH-500, AIME 2024/2025 y GPQA-Diamond segun los resultados publicados.
- Generacion de codigo en Python y otros lenguajes: HumanEval, HumanEval+, MBPP, MBPP+, LiveCodeBench v6 y SWE-Bench-Verified.
- Soporte de tool calling / function calling mediante el esquema de chat de la plantilla (BFCL V3 y tau2-Bench reportados en el modelo base).
- Capacidades de agente y razonamiento multi-paso para investigacion profunda (GAIA y xbench).
- Contexto largo de 131.072 tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Compatibilidad declarada con endpoints de tipo OpenAI y con runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues y modalidades adicionales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener historiales largos y documentos de producto en el mismo contexto; las versiones Q4_K_M o Q5_K_M caben en GPUs de consumo, por lo que puede ejecutarse en infraestructura propia sin API.
- Asistente de programacion en local: con 95,9 % en HumanEval y 89,0 % en HumanEval+ sobre el modelo base, la cuantizacion Q6_K resulta adecuada para autocompletado y generacion de funciones dentro de editores o pipelines de CI/CD, ejecutandose en una sola GPU.
- Agentes con llamadas a herramientas: la plantilla de chat soporta turnos de tipo `tool`, y el calibrado del quant incluye function calling de OpenHermes, lo que facilita construir flujos de agente con herramientas externas mediante Ollama o llama.cpp.
- Soporte de analisis de documentacion extensa: resumenes, extraccion de datos y preguntas sobre informes de decenas de miles de tokens aprovechando el contexto de 128K sin necesidad de recuperacion fragmentada.
- Razonamiento matematico asistido: MATH-500 al 93,7 % y AIME 2025 al 49,8 % en el modelo base, util para tutoria o resolucion de problemas paso a paso en un despliegue privado.
- Investigacion automatizada (deep research): los resultados de GAIA (33,9 %) y xbench (19,5 %) lo hacen viable como motor de agentes que navegan fuentes y sintetizan resultados, aunque requiere verificacion humana.
- Prototipado offline y entornos sin conectividad: al distribuirse en GGUF, puede desplegarse en portatiles o estaciones de trabajo con LM Studio o Jan para pruebas de concepto sin salida a Internet.
- Moderacion y clasificacion de texto en lote: el formato Q4_K_M reduce el coste por token en inferencia batch en CPU o GPU modestas.

## Benchmarks y rendimiento

Resultados copiados del modelo base `tencent/Youtu-LLM-2B` (referencia previa a la cuantizacion; no se han publicado mediciones especificas del GGUF):

| Benchmark | DeepSeek-R1-Distill-Qwen-1.5B | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | DeepSeek-R1-Distill-Llama-8B | Youtu-LLM-2B |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| MMLU-Redux | 53,0 % | 74,1 % | 75,6 % | 83,8 % | 78,1 % | 75,8 % |
| MMLU-Pro | 36,5 % | 54,9 % | 53,0 % | 69,1 % | 57,5 % | 61,6 % |
| IFEval | 29,4 % | 70,4 % | 60,4 % | 83,6 % | 34,6 % | 81,2 % |
| DROP | 41,3 % | 72,5 % | 72,0 % | 82,9 % | 73,1 % | 86,7 % |
| MUSR | 43,8 % | 56,6 % | 54,1 % | 60,5 % | 59,7 % | 57,4 % |
| MATH-500 | 84,8 % | 89,8 % | 91,8 % | 95,0 % | 90,8 % | 93,7 % |
| AIME 24 | 30,2 % | 44,2 % | 46,7 % | 73,3 % | 52,5 % | 65,4 % |
| AIME 25 | 23,1 % | 37,1 % | 34,2 % | 64,2 % | 34,4 % | 49,8 % |
| GPQA-Diamond | 33,6 % | 36,9 % | 43,8 % | 55,2 % | 45,5 % | 48,0 % |
| BBH | 31,0 % | 69,1 % | 76,3 % | 87,8 % | 77,8 % | 77,5 % |
| HumanEval | 64,0 % | 84,8 % | 79,9 % | 95,4 % | 88,1 % | 95,9 % |
| HumanEval+ | 59,5 % | 76,2 % | 74,7 % | 87,8 % | 82,5 % | 89,0 % |
| MBPP | 51,5 % | 80,5 % | 66,7 % | 92,3 % | 73,9 % | 85,0 % |
| MBPP+ | 44,2 % | 67,7 % | 56,7 % | 77,6 % | 61,0 % | 71,7 % |
| LiveCodeBench v6 | 19,8 % | 30,7 % | 30,8 % | 48,5 % | 36,8 % | 43,7 % |

| Benchmark | Qwen3-1.7B | SmolLM3-3B | Qwen3-4B | Youtu-LLM-2B |
| :--- | :---: | :---: | :---: | :---: |
| GAIA | 11,4 % | 11,7 % | 25,5 % | 33,9 % |
| xbench | 11,7 % | 13,9 % | 18,4 % | 19,5 % |
| SWE-Bench-Verified | 0,6 % | 7,2 % | 5,7 % | 17,7 % |
| EnConda-Bench | 10,8 % | 3,5 % | 16,1 % | 21,5 % |
| BFCL V3 | 55,5 % | 31,5 % | 61,7 % | 58,0 % |
| tau2-Bench | 2,6 % | 9,7 % | 10,9 % | 15,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia (cifras orientativas segun el peso en disco de cada cuantizacion del repo de 6,6 GB; no confirmadas por el autor): Q4_K_M alrededor de 1,3 GB, Q5_K_M alrededor de 1,5 GB, Q6_K alrededor de 1,8 GB y Q8_0 alrededor de 2,2 GB, mas el coste de la cache KV, que crece de forma proporcional a la longitud de contexto y puede dominar el uso de memoria con ventanas de 128K.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM ejecuta las variantes Q4_K_M y Q5_K_M; RTX 3060, RTX 4060, RTX 4090 y GPU de datacenter como A100 o H100 son mas que suficientes para el modelo base, y las placas grandes permiten contextos mas largos.
- Cabe en GPU de consumo: si, en tarjetas desde el rango de 4 GB de VRAM para Q4_K_M; el contexto completo de 131.072 tokens requiere mucha mas memoria por la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el paquete tambien es compatible con pipelines `transformers` y endpoints de tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ejecucion en CPU: posible con las cuantizaciones Q4_K_M y Q5_K_M, con rendimiento dependiente del numero de nucleos y del ancho de banda de memoria; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Posicion relativa |
|---|---|---|---|---|---|
| Youtu-LLM-2B (esta ficha, GGUF) | 1,96 B | 131.072 | other | Hub de Hugging Face, GGUF para llama.cpp/Ollama | Mejor en DROP (86,7 %), HumanEval (95,9 %), GAIA (33,9 %) y SWE-Bench-Verified (17,7 %) |
| Qwen3-4B | 4 B | no disponible en esta informacion | no disponible | Hub de Hugging Face | Mejor en MMLU-Redux, MMLU-Pro, IFEval, MATH-500, AIME 2024/2025, GPQA-Diamond, BBH, MBPP, LiveCodeBench v6 y BFCL V3 |
| Qwen3-1.7B | 1,7 B | no disponible en esta informacion | no disponible | Hub de Hugging Face | Inferior en casi todas las categorias salvo MUSR (56,6 % frente a 57,4 %, muy cerca) |
| SmolLM3-3B | 3 B | no disponible en esta informacion | no disponible | Hub de Hugging Face | Inferior en DROP, MATH-500, AIME, HumanEval, MBPP, GAIA y SWE-Bench; superior en BBH (76,3 % frente a 77,5 %) |

## Limitaciones y advertencias

- La cuantizacion K-Quant introduce una perdida de precision no medida en esta publicacion; los benchmarks mostrados pertenecen al modelo base sin cuantizar y no garantizan el mismo rendimiento tras la cuantizacion.
- La licencia es `other` heredada del modelo base; no se especifican en la informacion disponible las condiciones exactas de uso comercial, por lo que debe revisarse la licencia de `tencent/Youtu-LLM-2B` antes de un despliegue productivo.
- No se ha publicado la lista de idiomas soportados; el comportamiento multilingue no esta verificado.
- Los modelos de 2B presentan un riesgo de alucinacion mayor que los de mayor tamano; en tareas de investigacion profunda y generacion de codigo conviene validar las salidas.
- La ventana de 131.072 tokens tiene un coste alto de memoria y latencia; el uso de contextos muy largos en GPU de consumo puede provocar desbordamiento a memoria del sistema.
- La plantilla de chat debe aplicarse correctamente con `--jinja` para que el soporte de tool calling se comporte como espera el modelo base; una plantilla mal truncada puede romper el formato de herramientas.
- No hay datos de benchmarks del propio GGUF ni metricas de latencia o throughput publicadas por el cuantizador.
- La informacion disponible no detalla sesgos conocidos del modelo base.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/Youtu-LLM-2B-GGUF
- Repositorio de quants i1: https://huggingface.co/ggufvault/Youtu-LLM-2B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Modelo base conversacional: https://huggingface.co/tencent/Youtu-LLM-2B
- Lineage base: https://huggingface.co/tencent/Youtu-LLM-2B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets
- Datasets de calibracion referenciados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
- Paper tecnico del modelo: no disponible en la informacion proporcionada
