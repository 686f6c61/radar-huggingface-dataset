# ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF

## Resumen

AmphionLive-VoiceControl-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive/AmphionLive-VoiceControl-9B, publicada por el usuario ggufvault. Se trata de una cuantizacion de tipo i1-GGUF (iMatrix) pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con especial enfasis en el control por voz mediante tool calling y en despliegues conversacionales.

El modelo original tiene 8.953.803.264 parametros (8,95B) y arquitectura Qwen3_5ForCausalLM (etiquetada como qwen3_5_text). Su linaje ascendente es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que situa el modelo en la familia de modelos densos de ~9B orientados a razonamiento, codigo, agentes y automatizacion, con una ventana de contexto maxima de 262.144 tokens (256K).

Es relevante ahora porque combina una ventana de contexto muy grande para su tamano con cuantizaciones no lineales compactas (IQ4_NL e IQ4_XS) que reducen el peso en disco y VRAM manteniendo protegidos los tensores de embedding y salida en Q8_0. Esto permite desplegar un modelo de ~9B con contexto de 256K en hardware de consumo o en servidores modestos, algo que antes requeria GPUs de datacenter. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, proteccion Q8_0 en embeddings y salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales: el repositorio ocupa 12,8 GB, fue creado el 2026-12-20 y actualizado el 2026-12-28, acumula 2.858 descargas y 0 likes. Los parametros de muestreo por defecto del modelo base son temperature=0.6, top_p=0.95, top_k=20.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de la familia Qwen3.5, segun la etiqueta Qwen3_5ForCausalLM y el espacio de nombres qwen3_5_text. El modelo base deriva de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que a su vez se presenta como una version destilada y ajustada (SFT) sobre Qwen3.5-9B. La model card de esta cuantizacion no describe de forma detallada el proceso de entrenamiento del modelo base; unicamente indica la linea de ascendencia y que se trata de un modelo ajustado con SFT. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

En cuanto al proceso de cuantizacion, ggufvault ha utilizado cuantizacion iMatrix con una corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), que combina texto de datav5 de Bartowski con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es un perfil estratificado que cubre chat multiturno, function/tool calling, chain-of-thought matematico y fragmentos de codigo. Los tensores de embedding y de salida se mantienen en Q8_0 para reducir la degradacion de la calidad. El chat template es ChatML (Qwen / Thinking-Ready), con tokens de parada <|im_end|> y <|im_start|>, e incluye soporte para tool/function calling mediante bloques <tool_call>. El modelo anuncia soporte de etiquetas think (thinking mode), lo que permite razonamiento previo a la respuesta.

## Capacidades

- Generacion de texto conversacional en formato ChatML multiturno.
- Razonamiento extendido mediante etiquetas think (thinking mode).
- Tool calling y function calling con sintaxis <tool_call> y argumentos en JSON.
- Razonamiento en varios pasos y ejecucion de agentes, con la ventana de 256K tokens para retener historial y contexto de herramientas.
- Codigo: generacion y depuracion, orientada a tareas tipo SWE (resolucion de issues, edicion de repositorios).
- Matematicas y razonamiento de cadena de pensamiento (el corpus de calibracion incluye GSM8K).
- Capacidades mixtas de vision/audio en el template (bloques de imagen, audio y video presentes en la plantilla Jinja), aunque la cuantizacion se comercializa como text-generation; no se confirma la disponibilidad efectiva de vision en la ficha proporcionada.
- Soporte multilingue: no disponible (el modelo base no detalla idiomas).

## Casos de uso

- Atencion al cliente automatizada: gestionar conversaciones multiturno con memoria de hasta 256K tokens permite incorporar el historial completo de una incidencia o base de conocimiento sin truncar, dando respuestas consistentes a lo largo de sesiones largas.
- Control por voz y asistentes de interaccion hablada: el modelo esta especializado en voice-control y soporta tool calling, de forma que se puede usar como nucleo de un asistente que interpreta peticiones y lanza funciones (llamadas, reminders, control de dispositivos).
- Automatizacion de workflows con agentes: mediante function calling se integra en pipelines que encadenan herramientas (busqueda, calculo, APIs) en varios pasos, apropiado para tareas complejas con estados intermedios.
- Agente de resolucion de incidencias de codigo: su desempeño en SWE Verified (61,1) y SWE Pro (44,6) del modelo base lo hace util para localizar y corregir bugs en repositorios, sugiriendo parches.
- Asistentes de terminal y automatizacion de DevOps: los resultados en Terminal Bench (37,1) y AutomationBench (30,3) indican que puede manejar comandos, scripts y tareas administrativas en entornos de linea de comandos.
- Generacion de codigo en produccion con revision humana: integrarlo en CI/CD como generador de tests o de parches, con tool calling para consultar el estado de la pipeline y decidir la siguiente accion.
- Razonamiento matematico y analisis: la combinacion de chain-of-thought y las etiquetas think permite resolver problemas paso a paso y explicar los resultados, util en asistentes de formacion o tutorizacion.
- Despliegue local en entornos sin conexion: al ser GGUF con cuantizacion IQ4, cabe en equipos de consumo y puede correr en Ollama o LM Studio sin depender de la nube.

## Benchmarks y rendimiento

Los resultados disponibles proceden del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (previos a la cuantizacion) y se comparan con Qwen3.5-9B:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Estos datos son del modelo base antes de la cuantizacion; la model card no publica benchmarks propios de la version IQ4_NL/IQ4_XS, por lo que el rendimiento exacto tras la cuantizacion no esta disponible.

## Requisitos de hardware

- VRAM estimada: para 8,95B parametros en cuantizacion de 4 bits (IQ4) se espera un uso aproximado de 5-7 GB para los pesos, mas KV cache. Con ventana de 256K tokens la KV cache crece significativamente y puede superar los 20-30 GB si se usa el contexto completo; con ventanas moderadas (8K-32K) el consumo es mucho menor.
- GPU recomendadas: A100, H100 o L40S para contextos largos en produccion; RTX 4090, RTX 3090 o RTX A6000 para uso profesional con contextos de 8K-32K; RTX 4060 Ti 16GB, RTX 4070 o RTX 3080 12GB para consumo con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB de VRAM (RTX 3060 12GB, RTX 4070 12GB, RTX 4060 Ti 16GB) para cuantizaciones IQ4 con ventanas moderadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibility con endpoints.
- Latencia y throughput: no disponible en la informacion proporcionada. Como referencia general, un modelo de ~9B en 4 bits en una RTX 4090 suele ofrecer decenas de tokens por segundo, pero no se ha confirmado para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-i1-GGUF | 8,95B | 256K | Apache 2.0 | GGUF (IQ4_NL/IQ4_XS) | Cuantizacion de ggufvault sobre base Qwen3.5-9B; orientado a voice control y tool calling |
| Qwen3.5-9B | 9B | 256K | no disponible | safetensors/GGUF | Versión base de referencia; resultados inferiores en SWE y AutomationBench segun la tabla del modelo |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | 256K | no disponible | safetensors | Modelo base del linaje; los benchmarks citados provienen de esta variante |
| ggufvault/AmphionLive-VoiceControl-9B-GGUF | 8,95B | 256K | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones estaticas K-quants, alternativa a i1-GGUF |

## Limitaciones y advertencias

- Sesgos: no hay informacion publicada sobre sesgos; al ser un modelo base de ~9B destilado, es esperable que herede sesgos de los datos de entrenamiento no documentados.
- Riesgo de alucinacion: inherente a los LLM de este tamano; los datos de OfficeQA (19,5) y JobBench (18,3) sugieren precision moderada en tareas factuales y de dominio, por lo que se requiere verificacion en produccion.
- Limitaciones de contexto e idioma: la ventana es de 256K tokens pero el uso completo dispara el consumo de VRAM; los idiomas soportados no estan disponibles en la ficha.
- Licencia: Apache 2.0 permite uso comercial y modificacion; no se declaran restricciones adicionales, pero conviene revisar la licencia del modelo base en el repositorio original.
- Cuantizacion: las cuantizaciones IQ4_NL e IQ4_XS introducen perdida de calidad respecto al modelo en safetensors; los benchmark publicados son del modelo base, no de la version cuantizada.
- Funcionalidades de vision/audio: la plantilla menciona bloques de imagen/audio/video, pero la cuantizacion se publica como text-generation; no se garantiza el soporte multimodal en este artefacto.
- Calidad de la cuantizacion: el perfil sota_protect protege embeddings y salida, pero no hay medidas cuantitativas del impacto de la cuantizacion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base AmphionLive: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Linaje ascendente XiaomiMiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Cuantizaciones K-quants estaticas: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
