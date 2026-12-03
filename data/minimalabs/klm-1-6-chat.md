# MinimaLabs/KLM-1.6-Chat

## Resumen

KLM 1.6-Chat es un modelo de lenguaje conversacional de 99 millones de parámetros desarrollado por MinimaLabs, construido sobre el modelo base KLM 1.6. Se trata de una arquitectura híbrida que combina capas de Gated DeltaNet-2 con capas de atención tradicional en una proporción 3:1, complementada con un módulo de memoria de n-gramas de 5,4 millones de parámetros. El modelo está diseñado específicamente para instrucciones, conversación multi-turno, uso de herramientas y razonamiento en contextos de hasta 32.768 tokens.

La relevancia de este modelo radica en su relación entre capacidades y tamaño: con apenas 99M de parámetros, compite en tareas de seguimiento de instrucciones (IFEval, Multi-IF) con modelos entre 2,3 y 17 veces más grandes, como LFM2.5-230M, Granite 4.0-H-350M, Qwen3.5-0.8B y SmolLM2-1.7B. Esto lo posiciona como una opción atractiva para despliegues en entornos con recursos limitados, dispositivos de borde o aplicaciones donde la latencia y el coste de inferencia son críticos.

El modelo se distribuye con licencia Apache 2.0, soporta únicamente inglés y está disponible en formato safetensors a través de la librería transformers con código personalizado. Su pipeline de post-entrenamiento incluye SFT sobre aproximadamente 45.000 millones de tokens, especialistas de RL por habilidad y destilación on-policy, lo que refleja un esfuerzo significativo por parte del autor para maximizar el rendimiento de una arquitectura compacta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet-2 y atención (proporción 3:1), con memoria de n-gramas y Block Attention Residuals |
| Parámetros totales | 98.975.308 (5.411.832 corresponden a la memoria de n-gramas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura de KLM 1.6-Chat se basa en 24 capas que alternan Gated DeltaNet-2 y atención en una proporción 3:1. El tamaño oculto es de 512, con 4 cabezas de Gated DeltaNet-2 de dimensión 128 y, en las capas de atención, 8 cabezas de consulta, 4 cabezas KV, tamaño de cabeza 64, RoPE con YaRN, QK-norm y puerta de salida. Los residuales utilizan Block Attention Residuals, una innovación descrita en el paper arXiv:2603.15031. La feed-forward emplea SwiGLU con tamaño oculto de 1.408, y el vocabulario es de 4.100 tokens con embeddings atados. Adicionalmente, incorpora una memoria de n-gramas compuesta por 125.000 bigramas y 38.000 trigramas, cada uno con su propio vector aprendido.

El entrenamiento se estructura en varias fases. Primero, se completó el decaimiento de la tasa de aprendizaje del modelo base KLM 1.6 sobre 10.000 millones de tokens de secuencias de 32K con YaRN, partiendo de una longitud de preentrenamiento de 2K. Después, se realizó un SFT de aproximadamente 45.000 millones de tokens con datos de chat, seguimiento de instrucciones, uso de herramientas, razonamiento y conversaciones largas, provenientes de fuentes como Nemotron (IF-Chat v2/v3, Agentic v4, Math v4, Long-Context Transduction v1, BBQ v1), SmolTalk2, UltraChat 200k, UltraData-SFT y LongAlign-10k, entre otras. Posteriormente se entrenaron seis especialistas de RL, uno por habilidad, con recompensas basadas en verificadores de código o modelos juez, y se aplicó destilación on-policy para que el modelo fine-tuneado aprendiera de todos ellos. Finalmente, una pasada de identidad le enseña su nombre y a mantener la persona definida en el system prompt.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Seguimiento de instrucciones complejas, incluyendo formatos estrictos y restricciones múltiples.
- Razonamiento y resolución de problemas matemáticos elementales (GSM8K).
- Uso de herramientas y function calling, con soporte para agentes y trazas de smolagents.
- Razonamiento multi-paso y agentes de búsqueda, código y propósito general.
- Capacidades multilingües limitadas al inglés.
- Modo de conversación con persona configurable mediante system prompt.
- Memoria de n-gramas que aporta conocimiento léxico y de secuencias locales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, lo que permite mantener el hilo de interacciones largas y recordar detalles previos sin truncamientos agresivos. Su licencia Apache 2.0 facilita el despliegue comercial en sistemas de soporte.
- Asistentes embebidos en dispositivos de borde: con 99M de parámetros, es viable ejecutarlo en hardware con recursos limitados (Raspberry Pi, móviles de gama alta, NPUs), lo que permite asistentes locales sin dependencia de la nube y con baja latencia.
- Generación de código asistida en entornos con restricciones de recursos: aunque no es su punto fuerte, el modelo ha sido entrenado con datos de código y puede integrarse en pipelines de CI/CD para autocompletar, generar docstrings o sugerir correcciones simples, siempre con validación humana.
- Automatización de flujos con tool calling: su soporte de function calling y agentes permite construir asistentes que consulten APIs, bases de datos o servicios externos en pasos encadenados, adecuado para tareas de automatización de back-office.
- Procesamiento de documentos largos: con 32K de contexto, puede resumir, extraer información o responder preguntas sobre contratos, informes o transcripciones extensas en inglés, útil en legaltech o análisis documental.
- Prototipado rápido y experimentación académica: al ser un modelo pequeño con licencia permisiva y código personalizado, es idóneo para investigar arquitecturas híbridas, técnicas de destilación o métodos anti-doom-loop en entornos con presupuesto computacional reducido.
- Clasificación y reescritura de texto: entrenado con datos de reescritura, resumen y Table-GPT, puede emplearse para normalizar, reformatear o resumir contenido en pipelines de preprocesamiento de datos.

## Benchmarks y rendimiento

| Benchmark | KLM 1.6-Chat (99M) | LFM2.5-230M | Granite 4.0-H-350M | Qwen3.5-0.8B | SmolLM2-1.7B |
| :--- | :---: | :---: | :---: | :---: | :---: |
| IFEval (prompt strict) | **66,9** | 66,0 | 55,1 | 52,1 | 48,8 |
| IFBench (prompt loose) | 25,0 | **42,0** | 20,7 | 21,0 | 20,0 |
| Multi-IF (English, 3 turns) | **63,2** | 60,4 | 41,7 | — | 43,3 |
| GSM8K | 26,5 | 33,1 | 32,4 | — | **40,0** |
| MMLU | 27,7 | 38,0 | 27,1 | — | **47,3** |

Todos los modelos se evaluaron con el mismo harness, zero-shot y muestreo con temperatura 0,7 y top-p 0,9, excepto Qwen3.5-0.8B, cuyos resultados provienen de su model card. El eje de cada panel parte de la precisión de adivinación aleatoria (0% para tests generativos, 25% para MMLU).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 99M de parámetros, en fp32 ocupa aproximadamente 0,4 GB; en fp16, unos 0,2 GB; en cuantizaciones de 8 bits o 4 bits, menos de 0,1 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluyendo RTX 3060, RTX 4060, RTX 4090, así como iGPUs recientes y NPUs. También puede ejecutarse en CPU sin dificultad.
- Cabe en cualquier GPU consumer y en dispositivos de borde; no requiere GPU de centro de datos (A100, H100) para inferencia.
- Opciones de despliegue: transformers (librería nativa, con código personalizado), y previsiblemente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se confirma en la información disponible. vLLM y TGI no están confirmados para esta arquitectura híbrida.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera una latencia muy baja en hardware consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval | Multi-IF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KLM 1.6-Chat | 99M | 32K | 66,9 | 63,2 | Apache 2.0 | Hugging Face |
| LFM2.5-230M | 230M | No disponible | 66,0 | 60,4 | No disponible | No disponible |
| Granite 4.0-H-350M | 350M | No disponible | 55,1 | 41,7 | No disponible | No disponible |
| Qwen3.5-0.8B | 800M | No disponible | 52,1 | — | No disponible | No disponible |
| SmolLM2-1.7B | 1.700M | No disponible | 48,8 | 43,3 | No disponible | No disponible |

KLM 1.6-Chat lidera en IFEval y Multi-IF pese a ser el más pequeño de la comparativa. En GSM8K y MMLU queda por detrás, lo que es coherente con su menor capacidad de conocimiento almacenado y aritmética. LFM2.5-230M lo supera en IFBench (42,0 frente a 25,0).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al entrenarse principalmente con datos en inglés de fuentes diversas, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa o inventada, especialmente en tareas de conocimiento factual (MMLU 27,7) y matemáticas (GSM8K 26,5), donde su rendimiento es limitado.
- Limitaciones de contexto o idioma: solo soporta inglés; no se garantiza un rendimiento adecuado en otros idiomas. El contexto máximo es de 32.768 tokens, y superarlo puede degradar la calidad.
- Doom loops: según la model card, tras el fine-tuning el 13% de las respuestas a prompts propensos a bucles entraban en uno. Aunque se aplicó una optimización anti-doom-loop que lo redujo al 0,5%, esta rompió el function calling, por lo que el estado final no queda completamente especificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir aviso de licencia y atribución. No se identifican restricciones adicionales.
- Caveats para producción: el modelo requiere código personalizado (custom_code) para cargarse en transformers, lo que puede complicar la integración con herramientas estándar. No se confirma soporte en vLLM, TGI o llama.cpp. Su reducido tamaño limita el conocimiento factual y las capacidades matemáticas, por lo que no es adecuado para tareas que requieran precisión enciclopédica o cálculo complejo.

## Enlaces

- [Hugging Face: MinimaLabs/KLM-1.6-Chat](https://huggingface.co/MinimaLabs/KLM-1.6-Chat)
- [Modelo base: MinimaLabs/KLM-1.6](https://huggingface.co/MinimaLabs/KLM-1.6)
- [Space de demostración](https://huggingface.co/spaces/Eclipse-Senpai/KLM-1.6-Chat)
- [Paper Block Attention Residuals (arXiv:2603.15031)](https://arxiv.org/abs/2603.15031)
- [Repositorio antidoom de Liquid AI](https://github.com/Liquid4All/antidoom)
- [Dataset Nemotron IF-Chat v2](https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v2)
- [Dataset Nemotron IF-Chat v3](https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3)
- [Dataset Nemotron Agentic v4](https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4)
- [Dataset Nemotron Math v4](https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4)
- [Dataset Nemotron Long-Context Transduction v1](https://huggingface.co/datasets/nvidia/Nemotron-SFT-Long-Context-Transduction-v1)
- [Dataset Nemotron BBQ v1](https://huggingface.co/datasets/nvidia/Nemotron-SFT-BBQ-v1)
- [Dataset SmolTalk2](https://huggingface.co/datasets/HuggingFaceTB/smoltalk2)
- [Dataset UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
- [Dataset UltraData-SFT](https://huggingface.co/datasets/openbmb/UltraData-SFT-2605)
- [Dataset UltraData-SFT-Agent](https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609)
- [Dataset LongAlign-10k](https://huggingface.co/datasets/zai-org/LongAlign-10k)
