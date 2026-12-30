# ggufvault/LFM2.5-VL-450M-i1-GGUF

## Resumen

LFM2.5-VL-450M es un modelo multimodal de vision-lenguaje (pipeline `image-text-to-text`) desarrollado por LiquidAI, que combina un backbone de lenguaje de la familia LFM2.5-350M con un adaptador visual. Está disenado para despliegue en el borde (edge), con un total de aproximadamente 449 millones de parámetros (354.483.968 según los metadatos del Hub para el repositorio base), lo que lo hace ejecutable en hardware de consumo.

La ficha que nos ocupa, `ggufvault/LFM2.5-VL-450M-i1-GGUF`, es una cuantizacion comunitaria GGUF en formato iMatrix generada con llama.cpp y cuantizaciones IQ4_NL, IQ4_XS e IQ3_M, lista para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Incluye el componente `mmproj` para el procesamiento visual y soporta llama.cpp con plantilla de chat ChatML (compatible con modo razonamiento y con tool calling).

Este modelo es relevante ahora porque demuestra que se pueden obtener prestaciones competitivas de vision-lenguaje en un formato muy reducido (sub-500M), con contexto conversacional y soporte multilingue en ocho idiomas (ingles, japones, coreano, frances, espanol, aleman, arabe y chino), lo que facilita su integracion en dispositivos con recursos limitados o en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2VlForConditionalGeneration` (`lfm2_vl`), modelo multimodal vision-lenguaje |
| Parametros totales | ~449M (354.483.968 según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1-GGUF con iMatrix); versiones estandar Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio aparte |
| Idiomas soportados | en, ja, ko, fr, es, de, ar, zh |
| Licencia | other (licencia personalizada del modelo base) |
| Formato de pesos | GGUF (+ archivo `mmproj` para proyeccion visual) |

## Arquitectura y entrenamiento

LFM2.5-VL-450M emplea la arquitectura `Lfm2VlForConditionalGeneration`, que combina el backbone de lenguaje de LiquidAI LFM2.5-350M con un modulo de proyeccion visual (mmproj en las cuantizaciones GGUF). No se dispone de detalles tecnicos adicionales sobre la composicion interna del transformer, los datos exactos de entrenamiento ni si se aplico RLHF o DPO en la informacion proporcionada.

Los archivos de este repositorio han sido cuantizados por ggufvault mediante llama.cpp con cuantizacion ponderada iMatrix. La calibracion utiliza el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por la mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientada a chat multirrol, function/tool calling, razonamiento matematico y codigo. El perfil `vlm_mmproj_sota` aplica proteccion de tensores visuales.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto como entrada, texto como salida).
- Comprension de imagenes: descripcion, respuesta a preguntas visuales, extraccion de informacion de graficos y documentos.
- OCR y lectura de texto en imagenes.
- Deteccion y localizacion de objetos (task RefCOCO-M en benchmarks).
- Conteo de objetos (CountBench).
- Function calling / tool calling: plantilla ChatML con etiquetas `tool_call` y soporte para declarar herramientas en el campo de sistema.
- Multi-turno conversacional con plantilla ChatML (Qwen-style) compatible con etiquetas think (modo razonamiento).
- Multilingue en 8 idiomas (en, ja, ko, fr, es, de, ar, zh).
- Ejecucion local en borde mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- OCR en dispositivos: leer etiquetas, recibos o documentos escaneados usando la cuantizacion IQ4_NL (puntuacion 684 en OCRBench), sin necesidad de GPU, en un portatil o mini-PC.
- Descripcion de imagenes para accesibilidad: generar alt-text automatico en una aplicacion movil o pwa conectada a una API local (llama.cpp con `--jinja`).
- Atencion al cliente con soporte visual: permitir que un usuario envie capturas de pantalla y el modelo responda preguntas multi-turno invocando herramientas declaradas via tool calling.
- Asistentes de escritorio con LM Studio u Ollama: integrar el modelo via el `mmproj` para que el asistente local analice capturas de pantalla o imagenes copiadas al portapapeles.
- Analisis de documentos simples: preguntas y respuestas sobre graficos, tablas e infografias dentro de flujos de investigacion comunitaria, aprovechando el tamano reducido y los idiomas europeos.
- Prototipado de agentes con llamadas a funciones: BFCLv4 de 21,08 y Multi-IF de 34,63 sugieren viabilidad basica para pipelines de agentes en pruebas de concepto que necesiten ejecutarse en CPU.

## Benchmarks y rendimiento

Resultados del modelo base (LiquidAI/LFM2.5-VL-450M) en tareas multimodales, comparados con LFM2-VL-450M y SmolVLM2-500M:

| Modelo | MMStar | RealWorldQA | MMBench (dev en) | MMMU (val) | POPE | MMVet | BLINK | InfoVQA (val) | OCRBench | MM-IFEval | MMMB | CountBench | RefCOCO-M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LFM2.5-VL-450M | 43,00 | 58,43 | 60,91 | 32,67 | 86,93 | 41,10 | 43,92 | 43,02 | 684 | 45,00 | 68,09 | 73,31 | 81,28 |
| LFM2-VL-450M | 40,87 | 52,03 | 56,27 | 34,44 | 83,79 | 33,85 | 42,61 | 44,56 | 657 | 33,09 | 54,29 | 47,64 | - |
| SmolVLM2-500M | 38,20 | 49,90 | 52,32 | 34,10 | 82,67 | 29,90 | 40,70 | 24,64 | 609 | 11,27 | 46,79 | 61,81 | - |

Resultados del modelo base en tareas de lenguaje y agentes:

| Modelo | GPQA | MMLU Pro | IFEval | Multi-IF | BFCLv4 |
|---|---|---|---|---|---|
| LFM2.5-VL-450M | 25,66 | 19,32 | 61,16 | 34,63 | 21,08 |
| LFM2-VL-450M | 23,13 | 17,22 | 51,75 | 26,21 | - |
| SmolVLM2-500M | 23,84 | 13,57 | 30,14 | 6,82 | - |

Estos datos corresponden al modelo base sin cuantizar (referencia pre-cuantizacion). No se han reportado benchmarks especificos de la version i1-GGUF cuantizada; la degradacion esperada con IQ4_NL/IQ4_XS/IQ3_M puede variar y no se ha cuantificado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,5 GB para pesos cuantizados IQ4_NL/IQ4_XS; ~0,7 GB es el tamano total del repositorio con todos los formatos. Reservar ~0,5-1 GB adicionales para KV-cache y mmproj segun longitud de contexto.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de forma interactiva.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares son mas que suficientes; incluso iGPU modernas con 4-8 GB de memoria compartida.
- Opciones de despliegue: llama.cpp (con `--mmproj`), Ollama, LM Studio, Jan, Open WebUI; el repositorio complementario con cuantizaciones K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) está en `ggufvault/LFM2.5-VL-450M-GGUF`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-450M (esta cuantizacion) | ~449M | no disponible | other | GGUF (i1-GGUF y K-quants) | Mejor MMStar/MMBench/IFEval y OCRBench de su clase |
| LFM2-VL-450M (generacion anterior) | ~450M | no disponible | other | HF | Inferior en todas las tareas excepto MMMU (34,44 frente a 32,67) e InfoVQA (44,56 frente a 43,02) |
| SmolVLM2-500M | ~500M | no disponible | no disponible | HF | Inferior en casi todas las tareas; muy por debajo en MM-IFEval (11,27) y Multi-IF (6,82) |

## Limitaciones y advertencias

- Sesgos: no se han documentado sesgos especificos en la informacion disponible; como cualquier modelo entrenado con datos web, puede reproducir sesgos de genero, raza o idioma.
- Riesgo de alucinacion: dado su tamano (~450M), la fidelidad factual en tareas de mundo real (RealWorldQA 58,43) y conocimiento general (MMLU Pro 19,32, GPQA 25,66) es limitada; supervisar en produccion.
- Contexto: la longitud de contexto no esta publicada; no asumir ventanas largas sin verificacion empirica.
- Multilingue: los benchmarks publicados se centran en ingles; el rendimiento real en otros idiomas (especialmente ar, ja, ko, zh) no esta cuantificado.
- Licencia: etiquetada como `other`; es necesario revisar los terminos exactos del modelo base LiquidAI/LFM2.5-VL-450M antes de uso comercial.
- La cuantizacion IQ3_M puede causar perdidas notables de precision frente a Q5_K_M o Q6_K; validar caso de uso antes de desplegar en produccion.
- Repositorio comunitario: `ggufvault` es un cuantizador independiente, no LiquidAI; la trazabilidad de la cuantizacion depende del autor del repo.
- Plantilla de chat: requiere runtime compatible con ChatML (Qwen-style) y `--jinja` en llama.cpp para el formato correcto.

## Enlaces

- Repositorio HF: https://huggingface.co/ggufvault/LFM2.5-VL-450M-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Backbone de lenguaje: https://huggingface.co/LiquidAI/LFM2.5-350M
- Cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/LFM2.5-VL-450M-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datos de calibracion: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
