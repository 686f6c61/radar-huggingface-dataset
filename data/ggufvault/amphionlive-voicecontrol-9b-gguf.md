# ggufvault/AmphionLive-VoiceControl-9B-GGUF

## Resumen

AmphionLive-VoiceControl-9B-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive/AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8,95 mil millones de parametros orientado a generacion de texto, control por voz y tool calling. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp, con el objetivo de permitir el despliegue local en entornos como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La arquitectura del modelo subyacente es Qwen3_5ForCausalLM (etiqueta qwen3_5_text), con una ventana de contexto maxima de 262.144 tokens y plantilla de chat ChatML con soporte para modo razonamiento ("thinking-ready"). Su linaje aguas arriba procede de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que sugiere un entrenamiento de destilacion sobre una base Qwen 3.5 de 9B.

El interes practico de esta ficha radica en que ofrece una distribucion ligera (cuantizaciones estaticas K-Quant Q8_0, Q6_K, Q5_K_M y Q4_K_M) bajo licencia Apache 2.0, apta para equipos con GPU de consumo, y con capacidades declaradas de function calling y agentes que la hacen relevante para prototipado de asistentes de voz y automatizacion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer decoder-only |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); tambien existe repositorio i1-GGUF con IQ4_NL, IQ4_XS, IQ3_M, etc. |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura Qwen3_5ForCausalLM, un transformer decoder-only con atencion por causalidad estandar. No hay indicios en la informacion disponible de arquitectura hibrida, SSM ni mezcla de expertos; se trata de un modelo denso de 8,95B parametros.

Los datos completos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en esta ficha. Si se conoce el linaje: el modelo deriva de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que apunta a un proceso de destilacion sobre una base Qwen 3.5. La cuantizacion se realizo con llama.cpp mediante el metodo Static K-Quant y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a chat multiturno, tool calling, matematicas y codigo.

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de system prompt.
- Tool calling y function calling mediante etiquetas `<tool_call>` y bloque `<tools>`.
- Capacidad de agente y razonamiento multi-paso (uso de herramientas encadenadas).
- Modo razonamiento ("thinking-ready") segun la plantilla ChatML de la model card; las etiquetas think se gestionan a traves de la plantilla del modelo.
- Razonamiento matematico y resolucion de problemas (evidenciado en los benchmarks de la familia).
- Generacion y edicion de codigo, incluyendo tareas tipo SWE (SWE Verified, SWE Pro).
- Capacidades multimodales declaradas en la plantilla (imagen, audio, video) con tokens especiales `vision_start`/`image_pad`/`mimo_audio_start`, aunque el pipeline declarado es text-generation y no se confirma su uso efectivo en esta cuantizacion.
- Enfoque especifico de control por voz segun el nombre del modelo y las etiquetas (voice-control).

## Casos de uso

- Asistente de voz local en escritorio: integrado en un front end como Open WebUI o Jan con un motor de voz, el modelo gestiona la conversacion y la invocacion de funciones de control del sistema (abrir apps, ajustar volumen) gracias al soporte de tool calling y a su ventana de contexto de 262.144 tokens.
- Automatizacion de agentes sobre terminal: el modelo puntua en Terminal Bench 2.1 (37,1 avg@1) y Toolathlon-Verified (35,2 avg@1) de su familia, lo que lo hace adecuado para pilotar comandos de shell en un entorno controlado de desarrollo.
- Generacion de codigo asistida en IDE: con soporte en SWE Verified (61,1 avg@3 en su linaje) y SWE Pro (44,6), puede usarse como asistente local de patch y refactorizacion en proyectos de tamano medio.
- Prototipado de funciones tool-calling en un backend: sirve para validar esquemas de herramientas JSON y flujos de function calling localmente antes de pasar a un modelo de mayor tamano en produccion.
- Atencion al cliente automatizada en un intranet: su contexto largo y la plantilla ChatML permiten sostener conversaciones multiturno con memoria amplia sobre documentacion interna, siempre que se valide la calidad con pruebas propias.
- Evaluacion e investigacion de la familia MiMo/Qwen 3.5 en entorno local: util para investigadores que quieran comparar variantes cuantizadas Q8_0 a Q4_K_M en tareas de codigo y matemeticas sin depender de la nube.

## Benchmarks y rendimiento

Los benchmarks disponibles son los del modelo pre-cuantizado de referencia, copiados de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (no corresponden directamente a estas cuantizaciones GGUF).

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---:|---:|---:|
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

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de ggufvault en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-10 GB en Q8_0; 7-8 GB en Q6_K; 6,5-7 GB en Q5_K_M; 5,5-6 GB en Q4_K_M (calculado a partir de 8,95B parametros y overhead de contexto).
- GPU recomendadas para produccion: A100 40GB, H100 80GB o L40S 48GB para contextos maximos y alto throughput.
- GPU de consumo: si cabe en RTX 4090 (24 GB) en todas las cuantizaciones; en RTX 3090 24GB y RTX 4080 16GB tambien cabe; en GPU de 8 GB solo Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repo esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran de la cuantizacion, la GPU y la longitud de contexto. El repo ocupa 31,4 GB por incluir todas las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-GGUF (esta ficha) | 8,95B | 262.144 | Apache 2.0 | Cuantizado GGUF estatico, orientado a tool calling y voz |
| Qwen3.5-9B | 9B aprox. | no disponible | no disponible | Base de la familia; aparece en las columnas de benchmark como referencia |
| MiMo-V2.6-Distill-Qwen-9B | 9B aprox. | no disponible | no disponible | Linaje aguas arriba; mismos benchmarks pre-cuantizacion |

La informacion disponible no incluye una tabla comparativa externa detallada; las cifras de benchmarks mostradas comparan simplemente Qwen3.5-9B con la variante destilada MiMo-V2.6.

## Limitaciones y advertencias

- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del linaje XiaomiMiMo (que no se detallan en la informacion proporcionada).
- Riesgo de alucinacion: al ser un modelo denso de 9B, especialmente en contextos muy largos (hasta 262.144 tokens), la calidad puede degradarse; se recomienda limitar el contexto practico y hacer RAG con citas.
- Idiomas: no estan declarados; el ChatML y los benchmarks no garantizan buen rendimiento en castellano, por lo que es necesario evaluarlo en espanol antes de usarlo en produccion.
- Las cuantizaciones bajas (Q4_K_M) pueden degradar mas de lo habitual las tareas de codigo y matemeticas; para tareas criticas se recomienda Q6_K o Q8_0.
- La capacidad multimodal declarada en la plantilla no equivale a soporte funcional en GGUF text-generation; no asumir vision o audio sin validarlo.
- El repo fue creado en diciembre de 2026 y tiene pocas descargas; el ecosistema de robustez y soporte es limitado.
- No hay informacion detallada sobre datos de entrenamiento ni evaluaciones independientes del modelo AmphionLive concreto.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio i1-GGUF alternativo: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base AmphionLive: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Linaje aguas arriba: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
