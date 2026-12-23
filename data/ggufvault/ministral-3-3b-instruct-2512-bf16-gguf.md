# ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-GGUF es una redistribución en formato GGUF, cuantizada por ggufvault, del modelo multimodal Ministral-3-3B-Instruct-2512-BF16 de Mistral AI. Se trata de un modelo de 3.429.006.336 parámetros (3,85 B según la model card) con arquitectura `Mistral3ForConditionalGeneration`, orientado a tareas de imagen-texto-a-texto (image-text-to-text) y conversación, con licencia Apache 2.0.

El repositorio ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye el proyector multimodal (`mmproj`) necesario para el procesamiento de imágenes, así como la plantilla de chat Mistral con soporte de tool calling.

Su relevancia radica en que permite ejecutar un modelo multimodal de Mistral AI en hardware de consumo mediante cuantización, manteniendo el soporte de visión, tool calling y ocho idiomas (en, fr, es, de, it, pt, nl, zh) bajo una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 3.429.006.336 (3,85 B según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para visión); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Ministral-3-3B-Instruct-2512-BF16`, derivado de la línea `mistralai/Ministral-3-3B-Base-2512`. La arquitectura declarada es `Mistral3ForConditionalGeneration`, un transformer multimodal que combina un modelo de lenguaje con un proyector de visión (`mmproj`) para tareas de imagen-texto-a-texto. El modelo tiene 3.429.006.336 parámetros en total y no emplea arquitectura MoE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización de este repositorio se realizó mediante conversión estática K-Quant con llama.cpp, usando un corpus de calibración denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat Mistral.
- Procesamiento de imágenes (pipeline image-text-to-text) mediante el proyector multimodal `mmproj`.
- Soporte de tool calling / function calling con plantilla específica (`[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`).
- Razonamiento matemático y generación de código (incluido en el corpus de calibración).
- Capacidades multilingües en ocho idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés y chino.
- Compatibilidad con plantilla Jinja2 (`--jinja`) embebida en el GGUF.
- Compatible con endpoints y despliegue mediante vLLM, llama.cpp, Ollama y LM Studio.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imágenes junto con texto para describir, extraer información o responder preguntas sobre el contenido visual, ejecutándose en local con llama.cpp u Ollama gracias a las cuantizaciones Q4_K_M/Q5_K_M.
- Atención al cliente automatizada: la plantilla de chat Mistral y el soporte de tool calling permiten gestionar conversaciones multi-turno con invocación de funciones para consultar sistemas externos.
- Generación de código asistida: el modelo puede integrarse en editores o pipelines de desarrollo para autocompletar y explicar código, aprovechando su entrenamiento con instrucciones de código Python.
- Extracción de información de documentos con imágenes: combinando visión y texto, puede procesar capturas, formularios o diagramas para extraer datos estructurados.
- Agentes con razonamiento multi-paso: el soporte de tool calling y la plantilla de herramientas permiten construir agentes que planifican y ejecutan llamadas a funciones.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo o incluso CPU, adecuado para prototipado y pruebas locales.
- Procesamiento multilingüe: con soporte para ocho idiomas, puede usarse en tareas de traducción, resumen o clasificación en contextos europeos y asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 11,9 GB e incluye múltiples cuantizaciones y el proyector multimodal. Para un modelo de ~3,85 B de parámetros, las cuantizaciones Q4_K_M y Q5_K_M suelen ocupar del orden de 2 a 4 GB, aunque no se proporciona el desglose por archivo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el formato GGUF y las cuantizaciones K-Quant están orientados a despliegue local en Ollama, llama.cpp y LM Studio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (según los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-BF16-GGUF (este) | 3,85 B | No disponible | Apache 2.0 | GGUF en Hugging Face |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3,85 B | No disponible | Apache 2.0 | BF16 en Hugging Face |
| ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF | 3,85 B | No disponible | Apache 2.0 | GGUF con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de información sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la propia plantilla de sistema del modelo instruye a no inventar información cuando no hay herramientas disponibles, lo que sugiere que el riesgo de alucinación existe y se mitiga parcialmente con tool calling.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se limita a los ocho idiomas declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y la atribución correspondiente.
- Caveats para producción: las cuantizaciones K-Quant introducen pérdida de precisión respecto al modelo BF16; el repositorio incluye múltiples archivos y el proyector multimodal, por lo que debe seleccionarse la cuantización adecuada según el hardware. La plantilla de chat requiere el flag `--jinja` en llama.cpp para el soporte completo de herramientas.
- El modelo tiene una fecha de conocimiento declarada de 2023-10-01 en su plantilla de sistema, por lo que puede carecer de información actualizada sin herramientas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Línea base upstream: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/Ministral-3-3B-Instruct-2512-BF16-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
