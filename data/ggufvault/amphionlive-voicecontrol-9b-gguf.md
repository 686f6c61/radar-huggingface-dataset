# ggufvault/AmphionLive-VoiceControl-9B-GGUF

## Resumen

AmphionLive-VoiceControl-9B-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8,95 mil millones de parametros orientado a generacion de texto, control por voz y tool calling. La cuantizacion la ha realizado ggufvault mediante llama.cpp con el metodo de K-Quants estaticos (Q8_0, Q6_K, Q5_K_M y Q4_K_M), lo que permite desplegarlo localmente en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de la linea XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y utiliza la arquitectura Qwen3_5ForCausalLM (qwen3_5_text) con una ventana de contexto maxima de 262.144 tokens. Su relevancia radica en que combina una ventana de contexto muy amplia con capacidades de function calling, razonamiento multi-paso y control de voz, todo bajo licencia Apache 2.0, lo que facilita su integracion en aplicaciones de agentes y automatizacion.

El repositorio ocupa 31,4 GB e incluye los distintos niveles de cuantizacion, con 2.110 descargas registradas y plantilla de chat ChatML (Qwen / Thinking-Ready) embebida en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quants); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForCausalLM, un transformer causal de 8,95B de parametros con ventana de contexto de 262.144 tokens. La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos en cuatro niveles (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El corpus de calibracion utilizado es bartowski_v6, un mix hibrido de chat, tool calling, codigo y chain-of-thought compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

El modelo base, AmphionLive-VoiceControl-9B, procede de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo destilado con SFT. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con soporte para etiquetas think, y los parametros de muestreo por defecto son temperature=0.6, top_p=0.95 y top_k=20. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con ventana de contexto de hasta 262.144 tokens.
- Tool calling y function calling mediante etiquetas `<tool_call>` en la plantilla ChatML.
- Razonamiento multi-paso y modo thinking (etiquetas think).
- Capacidades de agente y automatizacion (AutomationBench, Terminal Bench, Toolathlon).
- Generacion y edicion de codigo (SWE Verified, SWE Pro, MiMo Code).
- Razonamiento matematico (el corpus de calibracion incluye GSM8K).
- Control por voz segun el nombre del modelo y sus etiquetas (voice-control).
- Soporte multimodal en la plantilla (imagen, audio y video mediante etiquetas de pad), aunque no se confirma si el modelo GGUF de texto conserva esas capacidades.
- Compatibilidad con endpoints y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo sin truncar.
- Agentes de automatizacion de tareas: soporta tool calling y razonamiento multi-paso, lo que permite orquestar llamadas a APIs y ejecutar flujos de trabajo complejos (AutomationBench, Toolathlon).
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y resolucion de issues (SWE Verified, SWE Pro).
- Asistentes de voz locales: el enfoque voice-control permite construir interfaces conversacionales por voz ejecutadas en local sin depender de la nube.
- Automatizacion de terminal y operaciones: Terminal Bench 2.1 indica capacidad para tareas de linea de comandos y administracion de sistemas.
- Analisis de documentos extensos: la ventana de 256K tokens permite procesar contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

Los datos proceden del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (cifras previas a la cuantizacion):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

No se han publicado resultados de benchmarks especificos para la version cuantizada GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (8,95B de parametros): aproximadamente 9,5 GB en Q8_0, 7,5 GB en Q6_K, 6,5 GB en Q5_K_M y 5,5 GB en Q4_K_M, sin contar el coste del contexto KV cache.
- GPU recomendadas: A100 40GB o H100 para despliegues de alto rendimiento con contexto largo; RTX 4090 (24 GB) para uso profesional en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM usando Q4_K_M o Q5_K_M; en 16 GB o mas se pueden usar Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B-GGUF | 8,95B | 262.144 | apache-2.0 | GGUF | Cuantizado, orientado a voz y tool calling |
| Qwen3.5-9B | 9B (aprox.) | no disponible | no disponible | no disponible | Referencia base en los benchmarks |
| MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | no disponible | no disponible | no disponible | Modelo upstream del que deriva |

No se dispone de datos suficientes para una comparativa completa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; se recomienda validacion en produccion.
- Los idiomas soportados no estan especificados; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del upstream.
- La cuantizacion introduce perdida de precision respecto al modelo original; los benchmarks mostrados corresponden al modelo sin cuantizar.
- Aunque la plantilla incluye etiquetas multimodales (imagen, audio, video), no se confirma que la version GGUF de texto conserve dichas capacidades.
- El contexto de 262.144 tokens exige una gestion cuidadosa de la memoria KV cache en hardware limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Modelo base: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Modelo upstream: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repositorio iQuants: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
