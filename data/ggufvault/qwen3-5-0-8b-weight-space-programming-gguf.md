# ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF` es una recolleccion de pesos cuantizados en formato GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada por ggufvault a partir de `RikiyaT/Qwen3.5-0.8B-weight-space-programming`, un ajuste de la familia Qwen3.5 de 0,8B orientado a programacion en espacio de pesos (weight-space programming). El modelo original desciende de `Qwen/Qwen3.5-0.8B` y se distribuye bajo arquitectura `Qwen3_5ForConditionalGeneration`, con pipeline `image-text-to-text`, es decir, admite entrada multimodal de imagen y texto.

Con 772.845.888 parametros segun los metadatos del Hub (la model card indica 873M), el modelo esta pensado para ejecucion local en equipos modestos: al estar cuantizado en K-quants estaticos, cabe en GPU de consumo y en CPU con llama.cpp. Su relevancia actual radica en que combina un tamano muy reducido con plantilla ChatML lista para modo thinking, soporte de tool calling y manejo de imagenes mediante proyector multimodal (mmproj), lo que lo hace util para prototipos de agentes locales y aplicaciones de vision-lenguaje de bajo coste.

Esta ficha cubre exclusivamente el repositorio GGUF; la informacion disponible no incluye datos detallados de entrenamiento, idiomas ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-lenguaje) |
| Parametros totales | 772.845.888 (metadatos del Hub); 873M segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos via llama.cpp); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tokenizer.chat_template Jinja2 embebido y mmproj para vision) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 3,0 GB |
| Libreria declarada | transformers (pesos consumibles por llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration`, una implementacion multimodal de la familia Qwen3.5 que procesa conjuntamente texto e imagen. La plantilla Jinja2 embebida confirma el flujo multimodal: inserta marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>` para imagenes, y `<|video_pad|>` para video, con contadores de imagen y video y soporte de `add_vision_id`. La plantilla tambien implementa el formato de llamada a herramientas en bloques `<tools>` y `<tool_call>` con argumentos JSON, y esta preparada para plantillas de razonamiento (modo thinking) mediante etiquetas think.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni sobre si hubo RLHF o DPO. Lo unico documentado es el proceso de cuantizacion de este repositorio: conversion mediante llama.cpp con K-quants estaticos y calibracion con el corpus `bartowski_v6` de GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada busca preservar calidad en chat multiturno, llamada a funciones, matematica con cadena de razonamiento y generacion de codigo, dominios relevantes para el ajuste de weight-space programming del modelo original.

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Entrada multimodal imagen-texto: la pipeline declarada es `image-text-to-text`, con marcadores de imagen y video en la plantilla y apoyo en un proyector mmproj.
- Soporte de tool calling / function calling en formato JSON dentro de bloques `<tool_call>`, con definicion de herramientas en `<tools>`.
- Modo razonamiento opcional mediante etiquetas think (plantilla thinking-ready).
- Capacidad de seguimiento de instrucciones en formato de sistema, usuario y asistente.
- Generacion de codigo y resolucion de problemas matematicos por su calibracion y linaje (Qwen3.5 + ajuste sobre weight-space programming).
- Ejecucion local en runtimes ligeros mediante archivos GGUF estaticos.
- Despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

No se documentan en las fuentes capacidades de audio, agentes complejos de multiples pasos ni cobertura multilingue concreta.

## Casos de uso

- Asistentes de vision-lenguaje locales: el modelo acepta imagenes con marcadores `<|image_pad|>` y puede describir o responder preguntas sobre capturas, documentos escaneados o fotos usando el proyector mmproj junto con los pesos GGUF cuantizados.
- Prototipos de agentes con tool calling en local: la plantilla ChatML incluye el formato `<tools>` y `<tool_call>` con JSON, de modo que puede integrarse en un bucle de agente que invoque funciones como consultas SQL, APIs o ejecucion de comandos.
- Generacion de codigo en entornos sin GPU dedicada: al ser cuantizable a Q4_K_M y ejecutable con llama.cpp, encaja en portatiles para asistencia de autocompletado o generacion de fragmentos.
- Asistencia matematica paso a paso: la calibracion incluye `openai/gsm8k` y el modo thinking permite exponer razonamiento intermedio en contexto educativo o de verificacion.
- Chat de atencion al cliente orientado a tareas: con system prompt y herramientas, el modelo puede gestionar consultas con llamadas a sistemas internos en un despliegue Ollama o LM Studio.
- Evaluacion de tecnicas de weight-space programming: el modelo ajustado puede usarse como referencia para investigacion en modificacion de pesos, comparando comportamiento entre cuantizaciones Q8_0 y Q4_K_M.
- Documentacion multimodal en flujos de automatizacion: extraccion de informacion de imagenes combinadas con respuestas estructuradas en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye metricas (MMLU, HumanEval, GSM8K ni similares) ni datos de evaluacion de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,0 GB en su conjunto; con Q4_K_M el modelo cabe en aproximadamente 0,5-0,7 GB de pesos, y con Q8_0 alrededor de 0,9-1 GB, mas el proyector mmproj para vision y el coste de contexto.
- Cabe en GPU de consumo sin problema: GTX 1660, RTX 3060, RTX 4060, RTX 4090, y en equipos Apple Silicon con memoria unificada; tambien es viable en CPU mediante llama.cpp.
- GPU recomendadas para mayor comodidad: RTX 3060 o superiores para contexto largo y vision; A100/H100 innecesarias para este tamano, aunque pueden usarse en servidores compartidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y el endpoint compatible declarado en los tags; los archivos con `--jinja` habilitado aprovechan la plantilla embebida.
- Para vision hay que cargar el archivo mmproj correspondiente junto con el GGUF del modelo.
- Latencia y throughput: no disponibles en las fuentes; por el tamano del modelo se esperan velocidades altas en GPU de consumo y moderadas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF | 772.845.888 (metadatos Hub) | no disponible | Imagen y texto | apache-2.0 | Hugging Face, GGUF para runtimes locales |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 0,8B (familia Qwen3.5-0.8B) | no disponible | Imagen y texto segun plantilla | apache-2.0 (heredada) | Hugging Face, pesos originales |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible en las fuentes | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan benchmarks ni evaluaciones de calidad; el rendimiento real frente al modelo original sin cuantizar no se ha publicado.
- Las cuantizaciones K-quant bajas (Q4_K_M) introducen perdida de precision frente a Q8_0, especialmente en tareas matematicas y de codigo largo.
- El tamano de 0,8B limita el razonamiento complejo, la adherencia estricta a instrucciones y la capacidad de agentes de multiples pasos; conviene validar en el dominio destino.
- Riesgo de alucinacion propio de modelos pequenos, acrecentado en preguntas factuales y en interpretacion de imagenes.
- Idiomas soportados no documentados; no se garantiza un buen comportamiento fuera del idioma principal del ajuste.
- La plantilla lanza excepciones si el mensaje de sistema contiene imagenes o video, y en el caso de contenido no reconocido en la lista de elementos.
- Restricciones de licencia: el repo y el modelo base declaran apache-2.0; conviene verificar los terminos del modelo original `Qwen/Qwen3.5-0.8B` antes de usarlo comercialmente en produccion.
- El modo thinking consume tokens adicionales y requiere limite de generacion y manejo de las etiquetas think; el contexto maximo no esta especificado.
- El tarot de tags incluye `endpoints_compatible`, pero no se detalla el endpoint ni sus condiciones de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
