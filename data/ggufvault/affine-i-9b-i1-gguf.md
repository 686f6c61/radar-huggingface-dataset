# ggufvault/Affine-I-9B-i1-GGUF

## Resumen

Affine-I-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Affine-I-9B, publicada por el usuario ggufvault. Se trata de una cuantizacion no lineal de tipo IQ4_XS generada con llama.cpp y calibrada con un corpus hibrido (chat, tool calling, codigo y chain-of-thought), pensada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es affine-sn120/Affine-I-9B, cuya ascendencia declarada es XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.

El modelo tiene 9.410 millones de parametros segun la model card (8.953.803.264 en los metadatos del Hub) y arquitectura Qwen3_5ForConditionalGeneration, con plantilla de chat ChatML "thinking-ready". Esta orientado a tareas de agente, programacion, razonamiento y contexto largo, y su licencia MIT facilita el uso comercial. Su relevancia actual radica en que permite desplegar un modelo de ~9B con capacidades de agente y codigo en hardware de consumo mediante cuantizacion agresiva de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, segun la model card) |
| Parametros totales | 9,41B (model card) / 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el tag indica "long-context", sin cifra) |
| Tipos de cuantizacion | IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano ggufvault/Affine-I-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 6,1 GB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Qwen3_5ForConditionalGeneration, un transformer multimodal (image-text-to-text) con soporte declarado en la plantilla Jinja para imagenes, video y audio mediante tokens especiales de vision y audio. El modelo base es un destilado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, lo que sugiere un proceso de destilacion sobre Qwen3.5-9B; no se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset original.

La cuantizacion IQ4_XS se genero con llama.cpp usando calibracion iMatrix sobre el corpus "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica proteccion Q8_0 a los tensores de salida y embedding (perfil "kaggle_27b_q8"). Los parametros de muestreo por defecto son temperature=0.6, top_p=0.95 y top_k=20.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo de razonamiento ("thinking-ready", etiquetas think).
- Programacion y tareas de ingenieria de software (SWE Verified, SWE Pro en los benchmarks del modelo base).
- Razonamiento matematico (calibrado con GSM8K; benchmark GSM8K no publicado).
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Capacidades de agente y razonamiento multi-paso (AutomationBench, Terminal Bench, Toolathlon en los benchmarks del base).
- Multimodalidad declarada: image-text-to-text, con tokens de vision, video y audio en la plantilla de chat.
- Contexto largo (tag "long-context", sin cifra concreta).
- Capacidades ciberseguridad (benchmark MiMo Cyber en el modelo base).

## Casos de uso

- Agente de codigo en local: el modelo soporta tool calling y plantilla de agente, por lo que puede integrarse en flujos tipo SWE-agent o asistentes de terminal ejecutando comandos y editando ficheros en una maquina de desarrollo con GPU de consumo.
- Asistente de programacion en IDE: con 9,4B parametros y cuantizacion IQ4_XS (~5-6 GB en disco) se puede servir con llama.cpp u Ollama en un portatil con 8-12 GB de VRAM para autocompletado y refactorizacion.
- Automatizacion de tareas de escritorio y terminal: los benchmarks Terminal Bench y AutomationBench del modelo base indican capacidad para interpretar comandos y ejecutar flujos multi-paso en entornos controlados.
- Atencion al cliente con contexto largo: el tag "long-context" y la plantilla ChatML permiten conversaciones multi-turno extensas, aunque la longitud exacta de contexto no esta publicada.
- Analisis de documentos e imagenes: la arquitectura image-text-to-text y los tokens de vision de la plantilla permiten describir capturas o extraer informacion de imagenes en pipelines locales.
- Razonamiento matematico y chain-of-thought: el calibrado incluye GSM8K y el modo thinking permite resolver problemas paso a paso en entornos educativos o de analisis.
- Despliegue en entornos sin conexion: al ser GGUF con licencia MIT, es adecuado para instalaciones air-gapped en las que no se puede depender de APIs externas.

## Benchmarks y rendimiento

Los datos proceden del modelo base (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) antes de la cuantizacion; no hay benchmarks especificos del GGUF IQ4_XS.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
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

- VRAM estimada para inferencia: en torno a 5-6 GB con IQ4_XS (repo de 6,1 GB) mas overhead de contexto KV; con Q8_0 o Q6_K del repo hermano sube a 9-11 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando IQ4_XS; en 6 GB solo con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con el repo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: temperature=0.6, top_p=0.95, top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Affine-I-9B-i1-GGUF (este) | 9,41B | no disponible | MIT | GGUF IQ4_XS | Destilado de MiMo-V2.6 sobre Qwen3.5-9B, multimodal |
| Qwen3.5-9B | ~9B | no disponible | no disponible | safetensors/GGUF | Modelo de referencia en los benchmarks del base |
| MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | safetensors | Modelo base de la cadena; mejores cifras SFT |
| ggufvault/Affine-I-9B-GGUF | 9,41B | no disponible | MIT | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Misma familia, cuantizacion K-quant estandar |

## Limitaciones y advertencias

- No se han publicado datos de sesgo, idiomas soportados ni contexto maximo en la informacion disponible; conviene validarlos antes de produccion.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo base; los benchmarks mostrados son del base sin cuantizar, no del GGUF.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de codigo y agentes con tool calling.
- La plantilla de chat es "thinking-ready" con etiquetas think; algunos runtimes pueden requerir `--jinja` para procesarla correctamente.
- El modelo declara multimodalidad (imagen, video, audio) en la plantilla, pero la cuantizacion GGUF puede no incluir todos los componentes del projector; verificar antes de usar vision.
- Licencia MIT permite uso comercial, pero el modelo base y su ascendencia (MiMo, Qwen) pueden tener condiciones adicionales no reflejadas en esta ficha.
- No hay informacion sobre el proceso de RLHF/DPO ni sobre seguridad del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Affine-I-9B-i1-GGUF
- Repo hermano (K-quants): https://huggingface.co/ggufvault/Affine-I-9B-GGUF
- Modelo base: https://huggingface.co/affine-sn120/Affine-I-9B
- Ascendencia: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
