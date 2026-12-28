# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es una version cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, publicado por el usuario ggufvault el 15 de diciembre de 2026. Se trata de un modelo de 9B parametros (8.953.803.264 pesos segun los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, capaz de procesar entradas de imagen y texto, orientado a despliegue local en entornos con llama.cpp, Ollama y LM Studio.

La relevancia de esta publicacion reside en que aplica una cuantizacion iMatrix (imatrix) sobre el modelo base, preservando las capas mas sensibles del transformer y anadiendo el proyector multimodal (`mmproj`) para mantener las capacidades de vision tras la compresion. El repositorio ocupa 12,8 GB e incluye perfiles IQ4_NL e IQ4_XS, pensados para reducir el consumo de VRAM sin degradar significativamente la calidad respecto al modelo en precision completa.

Esta ficha describe el paquete cuantizado distribuido por ggufvault, no el modelo base original de ornith-ai, cuyas especificaciones completas no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base Ornith-1.0-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con soporte de texto, imagen y video, segun se deduce de las etiquetas de la model card (vision, mmproj, image-text-to-text) y de las etiquetas `<|vision_start|><|image_pad|><|vision_end|>` presentes en la plantilla de chat. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion se realizo con llama.cpp y el perfil `sota_protect` de iMatrix (referencia `bartowski_v6`). El corpus de calibracion fue GGUFVault v6 Hybrid, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Esta mezcla busca cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla ChatML de Qwen (compatible con modo thinking).
- Comprension de imagenes y videos mediante el modulo `mmproj` (pipeline image-text-to-text).
- Tool calling y function calling con formato `<tool_call>` / `<function=...>`.
- Razonamiento de cadena de pensamiento (etiquetas think en la plantilla).
- Generacion de codigo y resolucion de problemas matematicos segun el corpus de calibracion (no confirmado con benchmarks).
- Soporte multilingue: no confirmado.
- Compatibilidad con endpoints y runtimes locales (Ollama, llama.cpp, LM Studio, Jan, Open WebUI).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto amplio y tool calling para consultar sistemas internos (pedidos, stock) sin salir del entorno local.
- Procesamiento de documentos escaneados: al soportar vision, permite extraer texto y resumir imagenes o capturas en flujos de archivado.
- Generacion de codigo en entornos locales: puede integrarse en editores o scripts con llama.cpp para autocompletar y refactorizar sin conexion a la nube.
- Analisis de capturas de pantalla en tareas de QA: el modelo puede describir pantallas, identificar errores visuales y responder preguntas sobre ellas.
- Asistentes de escritorio con function calling: conectado a herramientas locales (calendario, terminal, busqueda de ficheros) en LM Studio o Jan.
- Prototipado de agentes multi-paso: su formato de chat estructurado permite encadenar razonamiento y llamadas a herramientas en pipelines experimentales.
- Traduccion o redaccion: no confirmado por ausencia de datos de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se aportan cifras concretas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con IQ4_XS (~4-5 GB) o IQ4_NL (~5 GB) mas el `mmproj` puede caber en GPUs consumer de 8-12 GB.
- GPU recomendadas: no disponibles; para una inferencia fluida a 9B en cuantizacion 4-bit se recomiendan GPUs con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) o superiores para contexto largo.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8 GB o mas, aunque no se confirma oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF (este) | ~9B | no disponible | MIT | Hugging Face (GGUF) |
| Ornith-1.0-9B-GGUF (K-Quants) | ~9B | no disponible | MIT | Hugging Face (GGUF) |
| Alternativas de 9B multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Al ser una cuantizacion 4-bit, puede haber perdida de precision frente al modelo base en tareas sensibles (matematicas, codigo complejo).
- Riesgo de alucinacion inherente a modelos de 9B; no se han publicado evaluaciones especificas del cuantizado.
- Idiomas soportados no disponibles; no conviene asumir cobertura multilingue amplia.
- La licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base original y de los datasets de calibracion.
- El repositorio ocupa 12,8 GB, lo que refleja la suma de todos los perfiles; descargar solo el fichero necesario.
- El campo `Parameters` de la model card aparece como `1M`, en contradiccion con los 9B de los metadatos del Hub; debe tomarse como errata de la plantilla.
- El modelo base Ornith-1.0-9B tiene licencia MIT segun la informacion proporcionada, pero no se detallan restricciones adicionales de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio K-Quants: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
