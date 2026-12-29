# ggufvault/LFM2.5-230M-i1-GGUF

## Resumen

LFM2.5-230M-i1-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-230M, un modelo de lenguaje de 229,7 millones de parametros desarrollado por LiquidAI y optimizado para despliegue en el borde (edge). Esta ficha corresponde a la cuantizacion publicada por ggufvault, que emplea cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con el corpus iMatrix bartowski_v6.

El modelo base emplea la arquitectura Lfm2ForCausalLM, con una ventana de contexto maxima de 128.000 tokens y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol). Su interes radica en ofrecer capacidades conversacionales, de tool calling y de razonamiento en un tamano muy reducido, lo que permite ejecutarlo en hardware modesto, incluidas CPU y GPUs de gama baja, mediante Ollama, llama.cpp o LM Studio.

La relevancia actual de esta ficha es practica: permite evaluar el modelo en su formato cuantizado listo para produccion local, con pesos que ocupan aproximadamente 0,5 GB en el repositorio y una plantilla de chat ChatML compatible con el formato de Qwen y preparada para modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM |
| Parametros totales | 229.693.184 (230M) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix / i1-GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Lfm2ForCausalLM, segun los metadatos del repositorio. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion ni mecanismos internos especificos en la informacion proporcionada.

Respecto al proceso de cuantizacion, la ficha indica que se usaron cuantizaciones no lineales IQ con proteccion de tensores de salida y embedding en Q8_0, calibradas con el corpus bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se detalla el proceso de entrenamiento del modelo base (numero de tokens, RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 128.000 tokens.
- Soporte de tool calling y function calling mediante el formato de plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Modo de razonamiento (thinking-ready) segun la plantilla de chat incluida, con etiquetas think.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Razonamiento matematico y de cadena de pensamiento, evidenciado por el uso de gsm8k en la calibracion.
- Generacion de codigo, evidenciada por el uso de python_code_instructions en la calibracion.
- Capacidad de seguir instrucciones (IFEval, IFBench, Multi-IF reportados en benchmarks del modelo base).
- No se indica soporte de vision ni audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, adecuado para historiales de cliente extensos en entornos con recursos limitados.
- Asistente local en dispositivos de borde: al ocupar aproximadamente 0,5 GB en formato GGUF, puede ejecutarse en portatiles, mini-PC o incluso Raspberry Pi mediante llama.cpp u Ollama, sin depender de la nube.
- Agentes con tool calling en flujos ligeros: la plantilla ChatML incluye soporte de `<tools>` y `<tool_call>`, lo que permite integrarlo en agentes que consultan APIs o bases de datos en escenarios de bajo coste.
- Generacion de codigo asistida en entornos sin GPU: con cuantizacion IQ4_XS o IQ3_M, puede servir como autocompletado o generador de fragmentos de codigo en editores locales.
- Razonamiento matematico y resolucion de problemas sencillos: el modelo base reporta resultados en GPQA Diamond y MMLU-Pro, y la calibracion incluye gsm8k, lo que lo hace util para tutoria o verificacion de calculos basicos.
- Traduccion y asistencia multilingue: con soporte para ocho idiomas, puede emplearse en tareas de traduccion o generacion multilingue en aplicaciones de bajo consumo.
- Clasificacion y extraccion de informacion en pipelines de datos: su bajo coste de inferencia permite procesar grandes volumenes de texto para etiquetado o extraccion estructurada.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base LFM2.5-230M antes de la cuantizacion, copiados de la model card del autor original. No se han publicado resultados de benchmarks especificos para la version cuantizada i1-GGUF en la informacion disponible.

| Modelo | GPQA Diamond | MMLU-Pro | IFEval | IFBench | Multi-IF |
|---|---|---|---|---|---|
| LFM2.5-230M | 25,41 | 20,25 | 71,71 | 38,40 | 37,70 |
| LFM2.5-350M | 30,64 | 20,01 | 76,96 | 40,69 | 44,92 |
| LFM2-350M | 27,58 | 19,29 | 64,96 | 18,20 | 32,92 |
| Granite 4.0-H-350M | 22,32 | 13,14 | 61,27 | 17,22 | 28,70 |
| Granite 4.0-350M | 25,91 | 12,84 | 53,48 | 15,98 | 24,21 |
| Qwen3.5-0.8B (Instruct) | 27,41 | 37,42 | 59,94 | 22,87 | 41,68 |
| Gemma 3 1B IT | 23,89 | 14,04 | 63,49 | 20,33 | 44,25 |

| Modelo | CaseReportBench | BFCLv3 | BFCLv4 | τ²-Bench Telecom | τ²-Bench Retail |
|---|---|---|---|---|---|
| LFM2.5-230M | 22,51 | 43,26 | 21,03 | 5,26 | 13,68 |
| LFM2.5-350M | 32,45 | 44,11 | 21,86 | 18,86 | 17,84 |
| LFM2-350M | 11,67 | 22,95 | 12,29 | 10,82 | 5,56 |
| Granite 4.0-H-350M | 12,44 | 43,07 | 13,28 | 13,74 | 6,14 |
| Granite 4.0-350M | 0,84 | 39,58 | 13,73 | 2,92 | 6,14 |
| Qwen3.5-0.8B (Instruct) | 13,83 | 35,08 | 18,70 | 12,57 | 6,14 |
| Gemma 3 1B IT | 2,28 | 16,61 | 7,17 | 9,36 | 6,43 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el repositorio completo; cada archivo cuantizado individual ocupa menos, en funcion de la cuantizacion (IQ3_M es la mas compacta, IQ4_NL la mayor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090, GTX 1650, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Rendimiento (MMLU-Pro / IFEval) |
|---|---|---|---|---|---|
| LFM2.5-230M (esta ficha, cuantizado) | 230M | 128.000 | other | GGUF (IQ), safetensors base | 20,25 / 71,71 |
| LFM2.5-350M | 350M | no disponible | other | no disponible | 20,01 / 76,96 |
| Qwen3.5-0.8B (Instruct) | 800M | no disponible | no disponible | no disponible | 37,42 / 59,94 |
| Gemma 3 1B IT | 1B | no disponible | no disponible | no disponible | 14,04 / 63,49 |

El modelo destaca en IFEval (71,71) frente a alternativas de mayor tamano como Qwen3.5-0.8B (59,94) y Gemma 3 1B IT (63,49), aunque queda por detras en MMLU-Pro. En BFCLv3 obtiene 43,26, superior a Qwen3.5-0.8B (35,08) y Gemma 3 1B IT (16,61).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de 230M; su reducido tamano limita la fiabilidad en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: aunque soporta ocho idiomas, el rendimiento puede degradarse en idiomas distintos del ingles; el contexto maximo es de 128.000 tokens, pero la calidad en ventanas muy largas no esta verificada.
- Restricciones de licencia: la licencia es "other"; debe revisarse el texto completo de la licencia del modelo base LiquidAI/LFM2.5-230M antes de uso comercial.
- Caveats para produccion: los benchmarks reportados corresponden al modelo base sin cuantizar; la cuantizacion IQ3_M puede introducir perdida de calidad adicional. La plantilla de chat ChatML requiere `--jinja` en llama.cpp para su uso correcto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa de la cuantizacion.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/ggufvault/LFM2.5-230M-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/LFM2.5-230M-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
