# ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF

## Resumen

AmphionLive-VoiceControl-9B-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo AmphionLive/AmphionLive-VoiceControl-9B, publicada por el usuario ggufvault. El modelo base es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 8,95B) con arquitectura Qwen3_5ForCausalLM (etiqueta interna qwen3_5_text), orientado a generacion de texto con soporte destacado de tool calling y control de voz. Su linaje aguas arriba se remonta a XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que sugiere una destilacion sobre la familia Qwen 3.5.

Esta edicion i1-GGUF aplica cuantizacion no lineal compacta de tipo IQ (IQ4_NL e IQ4_XS) generada con llama.cpp, con proteccion de tensores de salida y embeddings en Q8_0 y una calibracion iMatrix basada en un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. El resultado son ficheros pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con una ventana de contexto maxima de 262.144 tokens.

Su relevancia actual radica en que permite ejecutar un modelo de casi 9B con contexto de 256K y capacidades de function calling en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo original. La ficha se centra en la version cuantizada; los datos de entrenamiento y benchmarks proceden del modelo base y de su ascendente MiMo-V2.6-Distill-Qwen-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal autoregresivo |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0 en tensores de salida y embeddings; K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repo hermano |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos tecnicos: plantilla de chat ChatML (Qwen / Thinking-Ready), compatible con --jinja, de 3.915 caracteres; tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo temperature=0.6, top_p=0.95, top_k=20; tamano del repositorio 12,8 GB; perfil de cuantizacion con proteccion de tensores sota_protect y corpus de referencia bartowski_v6.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal autoregresiva de la familia Qwen 3.5 (clase Qwen3_5ForCausalLM), con 8,95B de parametros y soporte de contexto extendido hasta 262.144 tokens. La plantilla de chat ChatML incluye marcadores para vision, audio y video (`<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>`, etc.), lo que indica que el linaje MiMo/Qwen 3.5 contempla entradas multimodales, aunque la model card no detalla si esta variante concreta las habilita en inferencia.

El modelo base AmphionLive-VoiceControl-9B deriva de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo destilado con ajuste supervisado (SFT) segun la tabla de benchmarks. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1-GGUF si documenta su proceso: calibracion iMatrix con el corpus bartowski_v6 (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), disenada para preservar calidad en chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y cadena de pensamiento (plantilla "Thinking-Ready"; la model card menciona etiquetas think).
- Tool calling y function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Capacidades de agente y razonamiento multi-paso, evidenciadas por benchmarks como AutomationBench, Terminal Bench 2.1, Toolathlon-Verified y JobBench.
- Generacion y edicion de codigo, con resultados en SWE Verified, SWE Pro y MiMo Code.
- Matematicas y resolucion de problemas (calibracion con gsm8k).
- Control de voz y aplicaciones de voz, segun la denominacion VoiceControl del modelo.
- Soporte potencial de vision y audio en la plantilla (marcadores presentes), aunque no confirmado para esta variante cuantizada.
- Contexto largo de hasta 262.144 tokens.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes de voz y control por voz: el modelo esta especializado en VoiceControl y su plantilla incluye marcadores de audio, por lo que puede integrarse en pipelines de reconocimiento y sintesis de voz para comandos y dialogos conversacionales.
- Agentes autonomos con tool calling: el formato nativo `<tool_call>` y los buenos resultados en Toolathlon-Verified y AutomationBench lo hacen adecuado para agentes que invocan APIs y ejecutan tareas multi-paso.
- Automatizacion de terminal y operaciones: su rendimiento en Terminal Bench 2.1 (37,1 en el modelo destilado frente a 27,0 en Qwen3.5-9B) lo hace util para agentes que ejecutan comandos y scripts.
- Generacion y resolucion de codigo en produccion: con soporte de function calling y buen desempeno en SWE Verified (61,1) y SWE Pro (44,6), puede integrarse en pipelines de CI/CD para revision, parcheo y generacion de tests.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones largas con historial extenso y contexto documental sin truncar.
- Analisis de documentos extensos y tareas de oficina: su rendimiento en OfficeQA (19,5) y JobBench (18,3) sugiere utilidad en extraccion y razonamiento sobre documentos largos.
- Despliegue local en estaciones de trabajo: al estar cuantizado en GGUF IQ4, puede ejecutarse en Ollama o LM Studio en equipos con GPU de consumo para prototipado y uso personal.

## Benchmarks y rendimiento

Los siguientes datos proceden de la model card y corresponden al ascendente XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (figuras de referencia previas a la cuantizacion), comparado con Qwen3.5-9B:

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

No se han publicado resultados de benchmarks especificos para la version cuantizada i1-GGUF ni para la variante AmphionLive-VoiceControl-9B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4 (aproximadamente 4 bits por peso), el modelo de 8,95B ocupa del orden de 5-6 GB de pesos, mas overhead de contexto KV; para contexto largo (262K) la KV cache puede requerir varios GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo y buen throughput; RTX 3090/4080 (16-24 GB) para uso general; A100/H100 para despliegue en servidor con contexto completo.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB para contexto moderado con IQ4_XS/IQ4_NL, y en 16-24 GB para contextos extendidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base admite transformers y vLLM/TGI en formato safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmphionLive-VoiceControl-9B (i1-GGUF) | 8,95B | 262.144 | apache-2.0 | GGUF en Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aproximado) | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B | 9B (aproximado) | no disponible | no disponible | Hugging Face |

En rendimiento, el ascendente MiMo-V2.6-Distill-Qwen-9B supera a Qwen3.5-9B en todos los benchmarks publicados, con mejoras notables en MiMo Code (51,6 frente a 19,5), AutomationBench (30,3 frente a 5,0) y JobBench (18,3 frente a 2,6). La variante AmphionLive anade especializacion en control de voz sobre ese linaje. No se dispone de datos comparativos de la version cuantizada frente a los modelos sin cuantizar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta variante.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero el rendimiento en contextos muy largos no esta verificado; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; conviene verificar las condiciones del modelo base y del ascendente MiMo.
- Cuantizacion: IQ4_NL e IQ4_XS introducen perdida de precision frente al modelo original; los benchmarks mostrados corresponden al modelo sin cuantizar y no garantizan el mismo rendimiento tras la cuantizacion.
- Capacidades multimodales: la plantilla incluye marcadores de vision y audio, pero no se confirma que esta variante cuantizada las soporte en inferencia.
- Produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria; se recomienda evaluar antes de desplegar.
- El modelo esta orientado a texto y control de voz; no se documentan capacidades de generacion de imagenes ni audio de salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Ascendente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
