# ggufvault/AmphionLive-VoiceControl-9B-GGUF

## Resumen

AmphionLive-VoiceControl-9B-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8.953.803.264 parametros (~8,95B) desarrollado por AmphionLive y distribuido en cuantizacion por ggufvault. El modelo base deriva de la estirpe XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y emplea la arquitectura Qwen3_5ForCausalLM (etiqueta qwen3_5_text), con una ventana de contexto maxima de 262.144 tokens.

Este repositorio ofrece conversiones estaticas K-Quant generadas con llama.cpp en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo esta orientado a generacion de texto con soporte de tool calling y control de voz, y su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

Su relevancia actual radica en que combina un contexto muy amplio (256K) con un tamano de 9B que cabe en GPUs de consumo en cuantizaciones bajas, y en que la cuantizacion se ha calibrado con un corpus hibrido multi-dominio (chat, herramientas, codigo y razonamiento en cadena), lo que reduce la degradacion tipica en tareas de tool calling tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo decoder-only, identificada en los metadatos como Qwen3_5ForCausalLM (qwen3_5_text). Se trata de un modelo denso de 8,95B de parametros con una ventana de contexto de 262.144 tokens y una plantilla de chat ChatML compatible con modo thinking (el template Jinja2 embebido en el GGUF ocupa 3.915 caracteres y soporta `--jinja`). La plantilla contempla marcadores para vision, audio y video (`<|vision_start|>`, `<|mimo_audio_start|>`, etc.), lo que sugiere que la estirpe original contempla modalidades adicionales, aunque este repositorio se publica con pipeline text-generation.

El modelo base AmphionLive-VoiceControl-9B deriva de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo destilado con SFT. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos, calibrados con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que cubre chat multi-turno, tool calling, matematicas con cadena de razonamiento y codigo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking (etiquetas think en la plantilla).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Razonamiento en cadena de pensamiento (CoT), reforzado por la calibracion con GSM8K.
- Generacion de codigo, con calibracion especifica sobre instrucciones de codigo Python.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Capacidades de agentes y razonamiento multi-paso, segun los benchmarks del modelo base (Terminal Bench, Toolathlon, AutomationBench).
- Control de voz segun la denominacion del modelo (VoiceControl), aunque la naturaleza exacta de esta capacidad no se detalla en la informacion disponible.
- Soporte multilingue: no disponible en los metadatos.

## Casos de uso

- Asistentes de voz y control por comandos: el modelo, orientado a VoiceControl, puede gestionar la capa de interpretacion de intenciones y tool calling en pipelines de asistente de voz, traduciendo transcripciones a llamadas estructuradas a funciones.
- Atencion al cliente automatizada: con 262.144 tokens de contexto, puede mantener conversaciones multi-turno con historial extenso y documentacion de producto inyectada en el prompt, ademas de invocar tools para consultar pedidos o abrir incidencias.
- Agentes de automatizacion de escritorio y terminal: los benchmarks del modelo base (Terminal Bench 2.1 con 37,1 y AutomationBench con 30,3) lo hacen adecuado para agentes que ejecutan comandos y automatizan tareas de oficina.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para generar parches y ejecutar tests mediante llamadas a herramientas.
- Analisis de documentos largos: la ventana de 256K permite resumir, extraer datos y responder preguntas sobre contratos, informes o bases de codigo completas sin trocear el contexto.
- Despliegue local en estaciones de trabajo: al estar en GGUF con cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en portatiles con GPU de consumo o incluso en CPU via llama.cpp/Ollama, habilitando asistentes privados sin conexion a la nube.
- Razonamiento matematico y resolucion de problemas: la calibracion con GSM8K y el modo thinking permiten usarlo en tutoria o resolucion paso a paso de problemas cuantitativos.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (cifras de referencia previas a la cuantizacion), copiadas de la model card del repositorio:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

No se han publicado en la informacion disponible resultados de benchmarks especificos para la version cuantizada en GGUF ni para el ajuste VoiceControl de AmphionLive.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 8,95B): aproximadamente 10-11 GB en Q8_0, 8-9 GB en Q6_K, 6,5-7,5 GB en Q5_K_M y 5,5-6,5 GB en Q4_K_M, incluyendo overhead de contexto KV (que crece con la ventana usada).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue de produccion con contexto completo de 256K; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M/Q6_K.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con Q4_K_M o Q5_K_M y contexto moderado; en GPUs de 8 GB solo con cuantizaciones bajas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (los cuatro formatos GGUF incluidos); para el modelo base en safetensors, transformers y servidores compatibles con OpenAI (endpoints_compatible segun tags).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-GGUF (este) | 8,95B | 262.144 | apache-2.0 | GGUF (Q8_0 a Q4_K_M) | Orientado a tool calling y control de voz; calibracion hibrida |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | safetensors | Modelo base de la estirpe; benchmarks publicados |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Referencia de comparacion en los benchmarks del modelo base |
| AmphionLive/AmphionLive-VoiceControl-9B | 8,95B | 262.144 | apache-2.0 | safetensors | Modelo base sin cuantizar; requiere transformers |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo destilado de Qwen, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM de 9B; el modo thinking y el tool calling reducen errores en tareas estructuradas, pero no los eliminan.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens es el maximo teorico; en cuantizaciones bajas y GPUs de consumo el contexto efectivo estara limitado por la VRAM. Los idiomas soportados no estan declarados en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: las cifras de benchmarks corresponden al modelo base MiMo-V2.6-Distill-Qwen-9B y no al ajuste VoiceControl ni a la version cuantizada, por lo que el rendimiento real puede diferir; la calibracion de las cuantizaciones es de tipo K-Quant estatico, y para mayor precision en tool calling conviene evaluar Q6_K o Q8_0 frente a Q4_K_M. Los metadatos muestran 0 descargas y 0 likes, por lo que no hay validacion comunitaria publica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Estirpe upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repositorio de iQuants: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
