# ggufvault/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-4B, publicada por el usuario ggufvault. El modelo base es un modelo multimodal de 4,54 mil millones de parametros, derivado de la linea Qwen/Qwen3.5-4B, orientado a toma de decisiones y prediccion estructurada, con soporte de entrada de imagen y texto (pipeline image-text-to-text). Esta cuantizacion permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece una via de despliegue en hardware de consumo para un modelo de 4B con capacidades de vision, tool calling y razonamiento estructurado. El repositorio incluye cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, con un corpus de calibracion hibrido que combina chat multi-turno, llamadas a herramientas, matematicas con cadena de pensamiento y codigo.

El modelo hereda la plantilla de chat ChatML de Qwen, con soporte de etiquetas think, y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 4,54B (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de texto e imagen. La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp, generando versiones Q8_0, Q6_K, Q5_K_M y Q4_K_M. El repositorio incluye un fichero mmproj para el componente de vision y una plantilla Jinja2 de chat embebida en el tokenizer del GGUF, compatible con `--jinja`.

El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratifica multi-turno, function/tool calling, cadena de pensamiento matematica y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidad de vision: procesamiento de imagen y texto (image-text-to-text) mediante mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y JSON de herramientas en el prompt de sistema.
- Toma de decisiones y prediccion estructurada (decision-making, structured-prediction segun los tags).
- Razonamiento con etiquetas think (plantilla ChatML "Thinking-Ready").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con agentes y razonamiento multi-paso: no confirmada explicitamente en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y tool calling para consultar sistemas internos, desplegado en local con Ollama o llama.cpp.
- Clasificacion y toma de decisiones estructurada: su orientacion a decision-making y structured-prediction lo hace adecuado para pipelines que requieren salidas JSON o decisiones categorizadas a partir de texto e imagen.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede extraer informacion de capturas, formularios o graficos y combinarla con texto para generar respuestas.
- Asistente de codigo en local: el corpus de calibracion incluye instrucciones de codigo Python; el modelo puede usarse en entornos de desarrollo sin conexion via LM Studio o llama.cpp.
- Razonamiento matematico asistido: con soporte de cadena de pensamiento (etiquetas think) y calibracion con GSM8K, es util para resolver problemas paso a paso en entornos educativos o de prototipado.
- Despliegue en entornos con privacidad de datos: al ejecutarse en local con cuantizacion Q4_K_M, permite procesar informacion sensible sin enviar datos a la nube, integrandose en Open WebUI o Jan.
- Automatizacion con function calling: el formato `<tool_call>` permite integrarlo en flujos que invocan APIs externas para tareas de decision y enrutamiento.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base internlm/Sage-Decision-1.5-4B antes de la cuantizacion, copiados de su model card. No se han publicado resultados de benchmarks especificos para la version GGUF cuantizada.

| Modelo | Public Decision Index 0.3 ↑ | Public Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47,34 | 59,89 | 31,34 | 51,06 | 49,37 | 68,05 | 37,13 |
| Microsoft Decision 1.1 | 60,78 | 68,71 | 50,32 | 63,51 | 65,28 | 75,90 | 44,07 |
| Gemini Decision 1 | 60,82 | 73,34 | 51,06 | 63,50 | 65,93 | 75,87 | 41,37 |
| Jev 1.14 | 60,70 | 74,08 | 57,12 | 61,18 | 63,53 | 73,78 | 39,16 |
| Intern-Decision-4B | 25,48 | 61,83 | 22,94 | 36,29 | 11,43 | 28,15 | 27,35 |
| Sage-Decision-1.5-2B | 59,18 | 68,62 | 35,42 | 61,96 | 69,75 | 82,26 | 50,05 |
| **Sage-Decision-1.5-4B** | **68,63** | **75,61** | **51,59** | **71,58** | **74,28** | **88,20** | **58,00** |
| Sage-Decision-1.5-9B | 70,60 | 76,24 | 55,79 | 73,39 | 75,26 | 88,29 | 60,04 |
| Sage-Decision-1.5-27B | 73,76 | 79,35 | 62,99 | 76,03 | 76,14 | 89,01 | 63,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4,54B en GGUF, las cuantizaciones Q4_K_M, Q5_K_M y Q6_K reducen el peso respecto al modelo en precision completa, pero no se proporcionan cifras concretas en la informacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el modelo esta pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que sugiere viabilidad en hardware de consumo, pero sin datos concretos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; plantilla Jinja2 compatible con `--jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (GGUF) | 4,54B | no disponible | 68,63 (base) | Apache 2.0 | GGUF en HF |
| Sage-Decision-1.5-2B | no disponible | no disponible | 59,18 | no disponible | HF (base) |
| Sage-Decision-1.5-9B | no disponible | no disponible | 70,60 | no disponible | HF (base) |
| Intern-Decision-4B | no disponible | no disponible | 25,48 | no disponible | HF (base) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; como modelo de 4B, cabe esperar mayor propension a errores que modelos de mayor tamano, pero no hay datos confirmados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los componentes de vision.
- Caveats para produccion: los benchmarks corresponden al modelo base sin cuantizar; el rendimiento real de las versiones GGUF puede degradarse respecto a la referencia. No se han publicado evaluaciones de la cuantizacion.
- El repositorio i1-GGUF con cuantizaciones ponderadas (IQ4_NL, IQ4_XS, IQ3_M) esta separado y no forma parte de este repositorio.
- El modelo requiere el fichero mmproj para las capacidades de vision; sin el, solo funcionara como modelo de texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
