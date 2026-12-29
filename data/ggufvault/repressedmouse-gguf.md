# ggufvault/RepressedMouse-GGUF

## Resumen

RepressedMouse-GGUF es la versión cuantizada en formato GGUF del modelo multimodal `Eas00000n/RepressedMouse`, un VLM (vision-language model) derivado de `google/gemma-4-12B-it`. La cuantización la ha realizado ggufvault con `llama.cpp` en el formato estático Q6_K, empaquetando también el template de chat original y el conector de visión (`mmproj`), de modo que puede ejecutarse directamente en runtimes locales como Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo tiene 11,96 mil millones de parámetros y una arquitectura `Gemma4UnifiedForConditionalGeneration`, lo que lo sitúa en la gama de 12B de la familia Gemma 4. Su rasgo diferencial no es arquitectónico sino de personalización: el template de chat embebido define una persona concreta (un asistente en chino con tono y estilo definidos, orientado a conversación y análisis de imágenes de personajes) en lugar de un asistente genérico. El repositorio soporta los idiomas chino e inglés y se publica bajo licencia Apache-2.0.

Su relevancia ahora es doble: por un lado, demuestra la madurez del ecosistema de cuantizaciones GGUF multimodal (modelo + `mmproj` en un solo repo), que permite desplegar VLMs de ~12B en hardware de consumo; por otro, es un caso ilustrativo de cómo los templates de chat pueden alterar sustancialmente el comportamiento de un modelo base sin reentrenar pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal |
| Parámetros totales | 11.907.350.576 (≈11,96B) según metadatos del Hub |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; la comparativa del modelo base recoge datos de MRCR v2 a 128k |
| Tipos de cuantización | Q6_K (este repo); Q8_0, Q5_K_M y Q4_K_M mencionados como método de conversión; iQuants (IQ4_NL, IQ4_XS, IQ3_M) en el repo hermano `RepressedMouse-i1-GGUF` |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para visión), template de chat Jinja2 embebido en `tokenizer.chat_template` (19.034 caracteres) |

## Arquitectura y entrenamiento

El modelo es una instancia de `Gemma4UnifiedForConditionalGeneration`, la arquitectura multimodal unificada de Gemma 4 que integra un backbone de lenguaje con un encoder de visión bajo un mismo `pipeline_tag` de `image-text-to-text`. La cuantización se ha hecho con conversión K-Quant estática mediante `llama.cpp`, con corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, código y chain-of-thought) compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, ejecutada con `--chunks 40` y `--chunk 512` (≈20.480 tokens de calibración).

No se dispone de información sobre el proceso de entrenamiento del modelo base `Eas00000n/RepressedMouse` (número de tokens, composición del dataset, RLHF/DPO). Lo que sí está documentado es el mecanismo de personalización: el template de chat incluye un `system` prompt en chino que define la persona del asistente y altera su estilo de respuesta; junto con los parámetros de muestreo por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=64`), esto condiciona fuertemente la salida. El formato de turno es `Gemma 4 Turn Format`, con stop tokens `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento matemático y de sentido común, con modo de pensamiento (etiquetas think) heredado de Gemma 4.
- Generación y comprensión de código.
- Comprensión de imágenes (image-text-to-text): descripción y análisis de contenido visual mediante el `mmproj` incluido.
- Tool calling / function calling, con formato de parámetros definido por funciones Jinja2 en el template.
- Agentes y razonamiento multi-paso (soporte de bucle de herramientas en el template).
- Capacidades multilingües limitadas a los idiomas declarados (zh, en).
- Persona específica embebida: el prompt de sistema por defecto define un personaje con estilo propio; si se desea un asistente neutro, hay que sobrescribir el mensaje `system`.

## Casos de uso

- Asistente conversacional multimodal local: desplegar el modelo en Ollama o LM Studio para chats con imágenes en máquina individual, aprovechando el paquete GGUF + `mmproj` sin necesidad de infraestructura cloud.
- Análisis de documentación visual: extracción de texto y estructura de capturas o páginas escaneadas, tarea en la que los modelos Gemma 4 muestran resultados en OmniDocBench (0,164 de distancia de edición media en referencia pre-cuantización).
- Prototipado de agentes con herramientas: el template incluye soporte de function calling, por lo que resulta adecuado para pruebas de pipelines de agentes con llamadas a API externas antes de pasar a un modelo mayor.
- Pruebas de personalización de personajes: el repositorio es un ejemplo reproducible de cómo un template de chat reorienta el comportamiento de un VLM, útil para investigar control de estilo y seguridad en modelos personalizados.
- Evaluación de cuantizaciones GGUF multimodales: comparar el Q6_K frente a los iQuants del repo hermano para medir degradación de calidad visual y de lenguaje en hardware de consumo.
- Aplicaciones de visión con presupuesto de VRAM reducido: cuando no cabe un VLM de 26B o 31B, esta variante de 12B permite mantener capacidades de visión y tool calling a menor coste computacional.
- Generación de código asistida con contexto de imágenes: por ejemplo, describir capturas de error o diagramas de arquitectura y obtener código o explicaciones asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible. La model card reproduce las cifras del modelo base `google/gemma-4-12B-it` como referencia pre-cuantización:

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B |
|---|---:|---:|---:|
| MMLU Pro | 77,2 % | 82,6 % | 85,2 % |
| AIME 2026 sin herramientas | 77,5 % | 88,3 % | 89,2 % |
| LiveCodeBench v6 | 72,0 % | 77,1 % | 80,0 % |
| Codeforces ELO | 1659 | 1718 | 2150 |
| GPQA Diamond | 78,8 % | 82,3 % | 84,3 % |
| Tau2 (media de 3) | 69,0 % | 68,2 % | 76,9 % |
| HLE sin herramientas | 5,2 % | 8,7 % | 19,5 % |
| BigBench Extra Hard | 53,0 % | 64,8 % | 74,4 % |
| MMMLU | 83,4 % | 86,3 % | 88,4 % |
| MMMU Pro (visión) | 69,1 % | 73,8 % | 76,9 % |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 |
| MATH-Vision | 79,7 % | 82,4 % | 85,6 % |
| MedXPertQA MM | 48,7 % | 58,1 % | 61,3 % |
| MRCR v2 8-needle 128k | 43,4 % | 44,1 % | 66,4 % |

Advertencia: estas cifras corresponden al Gemma 4 12B base y no miden el efecto de la cuantización Q6_K ni de la personalización de la persona; el comportamiento real del modelo derivado puede diferir.

## Requisitos de hardware

- VRAM estimada: el repo pesa 10,3 GB en Q6_K, de modo que la inferencia completa (pesos + `mmproj` + KV cache) requiere del orden de 12–14 GB de VRAM para contexto moderado; con cuantizaciones Q4_K_M de los repositorios asociados puede bajar de 8 GB para el modelo de lenguaje, a lo que hay que sumar el conector de visión.
- GPU recomendadas: adecuado para GPUs con 16 GB o más (RTX 4080/4090, RTX 5080, A5000, A6000); en datacenter, A100, H100 o L40S ofrecen margen amplio.
- Cabe en GPU de consumo: sí en Q4_K_M en tarjetas de 8–12 GB con contexto reducido; el Q6_K requiere 16 GB para un uso cómodo.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan y Open WebUI, según la model card; los iQuants se sirven por el mismo runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| RepressedMouse-GGUF (Q6_K) | 11,96B | no disponible | Apache-2.0 | Hugging Face, GGUF local |
| Gemma 4 12B Unified (base) | ~12B | no disponible (datos a 128k) | no disponible en la ficha | Hugging Face |
| Gemma 4 26B A4B | 26B | no disponible | no disponible en la ficha | Hugging Face |
| Gemma 4 31B | 31B | no disponible | no disponible en la ficha | Hugging Face |

La comparativa de rendimiento con los hermanos de familia figura en la tabla de benchmarks. No se ha dispuesto de datos sobre modelos de terceros con los que contrastar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el template de chat embebido impone una persona en chino con un tono muy particular y contenido orientado a personajes de anime; este comportamiento por defecto puede resultar inapropiado en entornos profesionales y debe sobrescribirse con un `system` prompt neutro.
- Riesgo de alucinación: no se han publicado evaluaciones propias del modelo derivado; los resultados de benchmarks del base no garantizan el comportamiento tras la personalización ni tras la cuantización.
- Limitaciones de idioma: solo se declaran chino e inglés; el español no está soportado explícitamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Eas00000n/RepressedMouse` y del upstream `google/gemma-4-12B-it`, cuyos términos no se detallan en la ficha.
- Caveats de producción: el modelo tiene 0 descargas y 0 likes y se creó en diciembre de 2026; es un artefacto reciente y sin validación comunitaria. La persona embebida puede activar comportamientos no deseados si no se controla el prompt de sistema.
- La cuantización Q6_K introduce una pérdida de precisión no cuantificada frente al modelo original; para tareas sensibles a la precisión (visión médica, OCR fino) conviene validar antes de producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/RepressedMouse-GGUF
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Upstream: https://huggingface.co/google/gemma-4-12B-it
- Variante iQuant: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
