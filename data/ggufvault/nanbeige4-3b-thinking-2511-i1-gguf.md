# ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-i1-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, un modelo de lenguaje de 3.930 millones de parametros con arquitectura LlamaForCausalLM y una ventana de contexto de 65.536 tokens. Lo publica el usuario ggufvault, que actua como cuantizador del modelo base original de Nanbeige (vinculado a la empresa BOSS直聘, segun el chat template del propio modelo), y distribuye los pesos bajo licencia Apache 2.0.

El modelo esta especializado en generacion de texto conversacional con capacidad de razonamiento (modo thinking) y soporte de llamada a funciones. Esta orientado a un publico que quiere ejecutar inferencia local en hardware de consumo sin renunciar a un contexto largo: los ficheros GGUF permiten desplegarlo con llama.cpp, Ollama, LM Studio, Jan o Open WebUI en GPUs de gama media o incluso solo con CPU.

La relevancia de esta ficha radica en que ofrece tres cuantizaciones compactas no lineales (IQ4_NL, IQ4_XS e IQ3_M) generadas con el metodo iMatrix y una calibracion estratificada que mezcla chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo. Para desarrolladores que quieran evaluar un modelo de ~4B con contexto de 64K en local, esta version ofrece un equilibrio entre tamano en disco, calidad de cuantizacion y compatibilidad de runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso) |
| Parametros totales | 3.933.637.120 (~3,93B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF); los K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repo separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); modelo base original en safetensors/transformers |
| Tamano del repositorio | 7,6 GB |
| Plantilla de chat | ChatML (estilo Qwen, compatible con modo thinking), con soporte Jinja y `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Metodo de calibracion | iMatrix con perfil `sota_protect` y corpus de referencia `bartowski_v6` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de tipo causal (LlamaForCausalLM) con 3,93B de parametros. No es un modelo MoE ni incorpora mecanismos hibridos SSM: es un transformer clasico ampliado a una ventana de contexto de 65.536 tokens. El modelo base original se publica en Hugging Face como Nanbeige/Nanbeige4-3B-Thinking-2511 y desciende de Nanbeige/Nanbeige4-3B-Base.

Esta version concreta es una cuantizacion realizada por ggufvault con llama.cpp aplicando cuantizacion iMatrix (IQ4_NL, IQ4_XS, IQ3_M) y proteccion de tensores de salida/embedding en Q8_0. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en chat multi-turno, llamada a funciones, razonamiento matematico paso a paso y fragmentos de codigo. No se especifican en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento del modelo original, la composicion completa del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Modo de razonamiento (thinking) integrado en la plantilla ChatML, compatible con el esquema Qwen.
- Llamada a funciones y uso de herramientas mediante bloques XML `<tool_call>` con argumentos en JSON, y respuestas de herramienta en `<tool_response>`.
- Razonamiento de varios pasos (multi-step) cuando hay intercambio iterativo con herramientas.
- Razonamiento matematico y resolucion de problemas tipo GSM8K (presente en el corpus de calibracion).
- Generacion de codigo y asistencia de programacion (presente en el corpus de calibracion con instrucciones de Python).
- Capacidad multilingue limitada a ingles y chino.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- No se documenta capacidad de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de atencion al cliente en chino e ingles: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentos de referencia en la misma ventana sin truncar.
- Agente con llamada a herramientas en local: la plantilla ChatML incluye bloques `<tool_call>` y `<tool_response>`, de modo que puede orquestar APIs externas (busqueda, bases de datos, calculos) en flujos de varios pasos sin depender de la nube.
- Copiloto de programacion local para desarrolladores: con cuantizacion IQ4_XS o IQ4_NL cabe en una GPU de consumo y puede ofrecer autocompletado y generacion de fragmentos en Python y otros lenguajes en un IDE conectado a llama.cpp o Ollama.
- Analisis de documentos largos: los 65.536 tokens de contexto permiten resumir informes tecnicos, contratos o articulos de investigacion en ingles o chino sin segmentar el texto.
- Chatbot de soporte para producto destinado a mercado chino: el modelo tiene chino nativo y una plantilla con instrucciones de sistema en chino, por lo que es directamente desplegable en escenarios de soporte en ese idioma.
- Experimentacion academica con modelos de ~4B en local: es util para investigar tecnicas de cuantizacion, evaluar el impacto de iMatrix frente a K-Quants, o para entrenar adaptadores LoRA sobre la version safetensors y desplegar la cuantizada.
- Asistente de razonamiento matematico en entornos sin red: con cuantizacion IQ4 o IQ3 cabe en hardware modesto y puede resolver problemas aritmeticos paso a paso con la plantilla thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibracion, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,5 GB en IQ3_M, 2,2-2,8 GB en IQ4_XS y 2,5-3,2 GB en IQ4_NL, mas overhead de contexto KV; con contexto de 64K el KV cache puede aumentar significativamente el consumo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; A100/H100 sobredimensionadas para un modelo de este tamano pero validas en entornos de servidor.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650 4 GB, RTX 3050, RTX 3060); con cuantizacion IQ3_M puede ejecutarse incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidor de inferencia del propio llama.cpp con `--jinja` para plantillas.
- Latencia y throughput: no disponible; dependen del hardware, la cuantizacion y la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511-i1-GGUF | 3,93B | 65.536 | Apache 2.0 | Si (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con calibracion mixta |
| Nanbeige4-3B-Thinking-2511-GGUF | 3,93B | 65.536 | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantizacion K-Quants estandar |
| Nanbeige/Nanbeige4-3B-Thinking-2511 | 3,93B | 65.536 | Apache 2.0 | No (safetensors) | Modelo original en transformers |
| no disponible | - | - | - | - | Sin datos de benchmarks para comparar rendimiento numerico con alternativas |

Nota: no se dispone de datos de rendimiento comparativo con modelos de la misma categoria (por ejemplo, Qwen2.5-3B, Llama 3.2 3B u otros modelos de ~3-4B) porque la informacion proporcionada no incluye resultados de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible. Al estar entrenado con corpus en ingles y chino (incluyendo BOSS直聘), es esperable un sesgo hacia esos dominios y hacia contenido chino corporativo.
- Riesgo de alucinacion: al ser un modelo de 3,93B con razonamiento thinking y sin resultados publicados de evaluacion, la fiabilidad factual en tareas abiertas no esta verificada; conviene validacion en produccion.
- Limitaciones de contexto e idioma: el soporte multilingue se limita a ingles y chino; no se declara soporte para castellano ni otras lenguas, por lo que el rendimiento fuera de esos idiomas es incierto. El contexto de 64K es amplio pero el KV cache asociado puede agotar VRAM en consumo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; debe conservarse el aviso de licencia y la atribucion al modelo base original Nanbeige.
- Caveats para produccion: la cuantizacion IQ3_M puede degradar calidad notablemente respecto a IQ4_XS e IQ4_NL; se recomienda evaluar la cuantizacion mas adecuada para cada caso. La plantilla Jinja contiene instrucciones de sistema en chino, lo que puede influir en el comportamiento en conversaciones en ingles. Los tokens de parada `<|im_end|>` y `<|im_start|>` deben configurarse correctamente en el servidor o cliente.
- Este repositorio es una cuantizacion de terceros (ggufvault), no la publicacion oficial de Nanbeige; la trazabilidad de la calibracion y los tensores protegidos no ha sido verificada de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Linea original Nanbeige4-3B-Base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Cuantizaciones K-Quants estandar del mismo autor: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Perfil del cuantizador ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
