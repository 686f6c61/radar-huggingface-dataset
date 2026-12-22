# ggufvault/internlm3-8b-instruct-GGUF

## Resumen

internlm3-8b-instruct-GGUF es la version cuantizada en formato GGUF del modelo instructivo InternLM3-8B-Instruct, desarrollado originalmente por el equipo InternLM (Shanghai AI Laboratory) y empaquetado por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base cuenta con 8.804.241.408 parametros (8,80B) y una ventana de contexto maxima de 32.768 tokens, con arquitectura InternLM3ForCausalLM y licencia Apache 2.0.

Esta ficha se centra en la distribucion cuantizada, que ofrece cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas mediante llama.cpp con el corpus de calibracion bartowski_v6, una mezcla estratificada de chat multi-turno, tool calling, matematicas con chain-of-thought y codigo. El objetivo es permitir la ejecucion de un modelo de 8,8B en hardware de consumo, manteniendo un rendimiento cercano al modelo original en tareas de razonamiento, matematicas y codigo.

Su relevancia actual radica en que el modelo base muestra resultados competitivos frente a Qwen2.5-7B-Instruct y Llama3.1-8B-Instruct en benchmarks como CMMLU, MATH-500, GPQA-Diamond y AlpacaEval 2.0, y esta version GGUF facilita su integracion en flujos de trabajo locales sin necesidad de GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternLM3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.804.241.408 (8,80B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura InternLM3ForCausalLM, un transformer decoder-only de 8,80B parametros con una ventana de contexto de 32.768 tokens. La model card de esta distribucion cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; estos datos corresponden al modelo base internlm/internlm3-8b-instruct y no estan disponibles en la informacion proporcionada.

La innovacion principal de esta distribucion es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla busca preservar la calidad en chat multi-turno, function/tool calling, razonamiento matematico y generacion de codigo tras la cuantizacion. El chat template es ChatML, copiado del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`, y es compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte multi-turno.
- Razonamiento general y de sentido comun (evaluado en MMLU, MMLU-Pro, HellaSwag, DROP).
- Razonamiento matematico avanzado (MATH-500, AIME2024) con chain-of-thought.
- Generacion de codigo (HumanEval, LiveCodeBench) y resolucion de problemas de programacion.
- Seguimiento de instrucciones estricto (IFEval Prompt-Strict: 79,3).
- Manejo de contexto largo: ventana de 32.768 tokens, con rendimiento RULER reportado de 87,9 en el modelo base.
- Soporte de tool calling / function calling, incluido en el corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base reporta CMMLU (chino) con 83,1.
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener el historial completo de una sesion y documentacion de producto sin truncar.
- Asistente de programacion local: con HumanEval Pass@1 de 82,3 en el modelo base y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletar, explicar codigo y generar tests.
- Tutoria matematica: el rendimiento en MATH-500 (83,0) y AIME2024 (20,0) lo hace adecuado para resolver problemas paso a paso con chain-of-thought en entornos educativos.
- Analisis de documentos largos: la ventana de 32K tokens permite resumir, extraer entidades y responder preguntas sobre contratos, informes o articulos extensos en local.
- Agentes autonomos de multiples pasos: el soporte de function calling y el buen rendimiento en IFEval (79,3) facilitan la orquestacion de herramientas en flujos agenticos.
- Despliegue en estaciones de trabajo sin conexion: al estar en GGUF y con licencia Apache 2.0, es apto para entornos con requisitos de privacidad o sin acceso a internet.
- Generacion de codigo en produccion: puede integrarse en pipelines de revision automatica o generacion de documentacion tecnica gracias a su calidad en LiveCodeBench (17,8) y HumanEval (82,3).

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base internlm/internlm3-8b-instruct antes de la cuantizacion, segun la model card:

| Categoria | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini |
|---|---|---|---|---|---|
| General | CMMLU (0-shot) | 83,1 | 75,8 | 53,9 | 66,0 |
| General | MMLU (0-shot) | 76,6 | 76,8 | 71,8 | 82,7 |
| General | MMLU-Pro (0-shot) | 57,6 | 56,2 | 48,1 | 64,1 |
| Razonamiento | GPQA-Diamond (0-shot) | 37,4 | 33,3 | 24,2 | 42,9 |
| Razonamiento | DROP (0-shot) | 83,1 | 80,4 | 81,6 | 85,2 |
| Razonamiento | HellaSwag (10-shot) | 91,2 | 85,3 | 76,7 | 89,5 |
| Razonamiento | KOR-Bench (0-shot) | 56,4 | 44,6 | 47,7 | 58,2 |
| Matematicas | MATH-500 (0-shot) | 83,0 | 72,4 | 48,4 | 74,0 |
| Matematicas | AIME2024 (0-shot) | 20,0 | 16,7 | 6,7 | 13,3 |
| Codigo | LiveCodeBench (2407-2409 Pass@1) | 17,8 | 16,8 | 12,9 | 21,8 |
| Codigo | HumanEval (Pass@1) | 82,3 | 85,4 | 72,0 | 86,6 |
| Instrucciones | IFEval (Prompt-Strict) | 79,3 | 71,7 | 75,2 | 79,7 |
| Contexto largo | RULER (4-128K promedio) | 87,9 | 81,4 | 88,5 | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,80B parametros):
  - Q8_0: aproximadamente 9-10 GB.
  - Q6_K: aproximadamente 7-8 GB.
  - Q5_K_M: aproximadamente 6-7 GB.
  - Q4_K_M: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers y vLLM/TGI (no confirmado para GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| InternLM3-8B-Instruct (GGUF) | 8,80B | 32K | Apache 2.0 | GGUF | MATH-500 83,0; CMMLU 83,1; AlpacaEval 51,1 |
| Qwen2.5-7B-Instruct | 7B | 32K (no confirmado en la informacion) | Apache 2.0 | safetensors, GGUF | HumanEval 85,4; MMLU 76,8 |
| Llama3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | RULER 88,5; MMLU 71,8 |

InternLM3-8B-Instruct destaca en matematicas (MATH-500, AIME2024), chino (CMMLU) y calidad conversacional (AlpacaEval 2.0, WildBench), mientras que Qwen2.5-7B-Instruct lidera en HumanEval y Llama3.1-8B-Instruct en contexto largo (RULER). La licencia Apache 2.0 de InternLM3 es mas permisiva que la de Llama 3.1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de 8B; los resultados de benchmarks no garantizan fiabilidad en dominios especializados.
- Limitaciones de contexto o idioma: ventana de 32.768 tokens; los idiomas soportados no estan documentados en esta distribucion, aunque el modelo base muestra buen rendimiento en chino (CMMLU).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar los terminos del modelo base.
- Caveats para produccion: los benchmarks corresponden al modelo base sin cuantizar; el rendimiento real tras cuantizacion puede degradarse, especialmente en Q4_K_M. La calibracion bartowski_v6 no esta validada para todos los dominios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad.
- El modelo base tiene codigo personalizado (`custom_code`), lo que puede requerir versiones especificas de transformers para cargar los pesos originales; en GGUF esto no aplica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Variante con iQuants: https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
