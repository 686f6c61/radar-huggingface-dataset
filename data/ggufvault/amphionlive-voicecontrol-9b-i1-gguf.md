# ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF

## Resumen

AmphionLive-VoiceControl-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive/AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8,95 mil millones de parametros orientado a generacion de texto, control de voz y tool calling. La cuantizacion la ha realizado el usuario ggufvault mediante llama.cpp con el metodo i1-GGUF basado en iMatrix, ofreciendo ficheros en cuantizaciones no lineales compactas (IQ4_NL e IQ4_XS) con proteccion de tensores de salida y embedding en Q8_0.

El modelo base deriva de la linea XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y emplea la arquitectura Qwen3_5ForCausalLM (qwen3_5_text), con una ventana de contexto maxima de 262.144 tokens. Esta disenado para escenarios que combinan conversacion multi-turno, invocacion de herramientas y tareas de automatizacion, con soporte de plantilla ChatML preparada para modo de razonamiento mediante etiquetas think.

Su relevancia actual radica en que permite desplegar un modelo de casi 9B con contexto de 256K en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo la licencia Apache 2.0 del modelo original y sin necesidad de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0 en tensores de salida y embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal de 8,95B de parametros con ventana de contexto de 262.144 tokens. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de tool calling mediante bloques `<tool_call>` con argumentos en JSON. La plantilla Jinja2 embebida en el GGUF incluye manejo de partes multimodales (imagen, audio, video) mediante tokens especiales como `<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>` y `<|audio_pad|>`, aunque no se especifica si el modelo cuantizado expone esas capacidades.

El modelo base procede de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, una destilacion SFT sobre Qwen3.5-9B. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO. La cuantizacion i1-GGUF se ha calibrado con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que mezcla chat multi-turno, tool calling, chain-of-thought matematico y codigo, combinando Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los valores por defecto de muestreo del modelo fuente son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think) segun la plantilla "Thinking-Ready".
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON.
- Automatizacion y agentes multi-paso, respaldado por los benchmarks de AutomationBench, Terminal Bench y Toolathlon del modelo fuente.
- Generacion y edicion de codigo, con resultados destacados en SWE Verified y SWE Pro del modelo fuente.
- Razonamiento matematico y chain-of-thought (el corpus de calibracion incluye GSM8K).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision y audio: la plantilla incluye tokens multimodales, pero no se confirma que el modelo cuantizado las soporte; no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso de cliente, politicas y documentacion en la misma ventana sin truncar.
- Agentes de automatizacion de tareas: gracias al soporte de tool calling en formato JSON y a los resultados del modelo fuente en AutomationBench (30,3 frente a 5,0 de Qwen3.5-9B), es adecuado para orquestar llamadas a APIs y flujos multi-paso.
- Asistente de terminal y operaciones: los resultados en Terminal Bench 2.1 (37,1 en el modelo fuente) lo hacen util para agentes que ejecutan comandos y resuelven tareas de sistema.
- Generacion y reparacion de codigo en pipelines de CI/CD: con soporte de tool calling y buen rendimiento en SWE Verified (61,1) y SWE Pro (44,6), puede integrarse en revisiones automatizadas y correccion de parches.
- Analisis de documentos largos: la ventana de 256K tokens permite resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue local en estaciones de trabajo: al estar en GGUF con cuantizaciones IQ4_NL e IQ4_XS, se puede ejecutar en Ollama, LM Studio o llama.cpp en equipos con GPU de consumo, sin depender de servicios en la nube.
- Control de voz y asistentes conversacionales: el nombre y los tags voice-control sugieren su uso en interfaces de voz, aunque la informacion disponible no detalla el modulo de voz concreto.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo fuente XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (cifras previas a la cuantizacion), copiados de su model card. No hay benchmarks publicados especificos de la version cuantizada GGUF.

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

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4 (aproximadamente 4-5 bits por peso), el modelo de 8,95B ocupa del orden de 5-6 GB de pesos, mas overhead de contexto KV. El tamano total del repositorio es de 12,8 GB porque incluye varias cuantizaciones.
- GPU recomendadas: para contexto largo completo (256K) se necesita VRAM adicional significativa por la cache KV; para contextos moderados basta una GPU de 8-12 GB. En entornos de datacenter, A100 o H100 permiten contexto completo con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando IQ4_XS o IQ4_NL y contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF. El repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-i1-GGUF (este) | 8,95B | 262.144 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix para despliegue local |
| AmphionLive-VoiceControl-9B (base) | 8,95B | 262.144 | Apache 2.0 | transformers | Modelo original sin cuantizar |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | no disponible | no disponible | no disponible | Modelo fuente de la destilacion SFT |
| Qwen3.5-9B | 9B (aprox.) | no disponible | no disponible | no disponible | Referencia base en los benchmarks |

## Limitaciones y advertencias

- La cuantizacion IQ4_NL e IQ4_XS introduce perdida de precision frente al modelo en BF16/FP16; el rendimiento real puede degradarse respecto a las cifras del modelo fuente, especialmente en tareas sensibles a precision como matematicas o codigo.
- No se han publicado evaluaciones especificas de la version cuantizada; los benchmarks mostrados son del modelo fuente previo a la cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos sobre tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La plantilla incluye tokens multimodales (vision, audio, video), pero no se confirma que el modelo cuantizado soporte esas modalidades; no asumir capacidades de vision o audio.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- El contexto de 262.144 tokens requiere VRAM considerable para la cache KV; en GPU de consumo habra que reducir la longitud efectiva de contexto.
- El modelo esta orientado a control de voz y tool calling; su comportamiento fuera de esos escenarios no esta documentado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Linea upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
