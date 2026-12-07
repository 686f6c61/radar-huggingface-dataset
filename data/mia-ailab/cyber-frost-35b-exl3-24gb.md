# Mia-AiLab/Cyber-Frost-35B-EXL3-24GB

## Resumen

Cyber-Frost-35B-EXL3-24GB es una cuantización de 4 bits en formato EXL3 (4,00 bits por peso, bpw) del modelo Blackfrost-AI/Cyber-Frost-35B, un derivado afinado de Qwen/Qwen4-35B-A3B orientado a ciberseguridad y conversación. Lo desarrolla Mia-AiLab y su objetivo es ofrecer una versión del modelo base que quepa de forma holgada en GPUs de consumo y profesionales con 24 GB de VRAM, manteniendo una fidelidad muy alta respecto al original en BF16.

El modelo base emplea una arquitectura Mixture of Experts (MoE) de la familia Qwen4, con aproximadamente 30,73 mil millones de parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A3B del modelo original sugiere unos 3 mil millones de parámetros activos, aunque este dato no se confirma en la información disponible). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

La relevancia de esta ficha radica en que documenta una cuantización que reduce los pesos a unos 18,51 GiB residentes en GPU, con una divergencia (KL) media de 0,01196 frente a BF16 y un 96,62 % de acuerdo Top-1 sobre 59.937 tokens de evaluación. Es una opción atractiva para desplegar un MoE multimodal con contexto de conversación en hardware de gama alta de consumo, aunque la información publicada sobre arquitectura interna, idiomas y benchmarks estándar es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 30.734.485.011 (~30,73 B) |
| Parametros activos | no disponible (el modelo base se denomina A3B, sin confirmación numérica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,00 bpw (esta variante); la serie incluye 2.0, 2.5, 2.67, 3.0 y 3.5 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es una cuantización EXL3 (formato de ExLlamaV3, desarrollado por turboderp) del modelo Blackfrost-AI/Cyber-Frost-35B, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), tal como indican los tags `qwen4_moe` y `moe`. La cuantización se ha calibrado con una carga de trabajo multi-dominio centrada en ciberseguridad, y se ha evaluado directamente contra el modelo BF16 de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO en el modelo base o en el afinado. La innovación técnica destacable de esta publicación es el proceso de cuantización y su evaluación rigurosa: se miden la divergencia KL y el acuerdo Top-1 por dominio (tools, math, chat, code, cyber) sobre 59.937 tokens retenidos, lo que permite cuantificar la pérdida de calidad respecto a BF16. El runtime de servicio indicado es TensorFold / ExLlamaV3.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Razonamiento matemático y generación de código, con evaluación específica en los dominios `math` y `code`.
- Uso de herramientas (tool calling / function calling), con un dominio `tools` evaluado y un acuerdo Top-1 del 98,75 % frente a BF16.
- Capacidades multimodales de entrada: el pipeline es `image-text-to-text`, por lo que acepta imágenes junto con texto.
- Conocimiento especializado en ciberseguridad (dominio `cyber`), con un modelo base descrito como "de-risked" (sin contenido de riesgo).
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de ciberseguridad en local: el modelo puede analizar consultas técnicas sobre vulnerabilidades, configuraciones y buenas prácticas, con el conocimiento especializado del dominio `cyber` y sin enviar datos a la nube, gracias a que los pesos caben en 24 GB de VRAM.
- Generación de código en producción: su buen acuerdo Top-1 en el dominio `code` (95,41 %) y el soporte de tool calling lo hacen apto para integrarse en pipelines de CI/CD o asistentes de IDE que invocan funciones externas.
- Automatización de soporte técnico multi-turno: el pipeline conversacional y el formato EXL3 permiten servir conversaciones con contexto en una única GPU de 24 GB, reduciendo costes de infraestructura.
- Análisis de imágenes con texto asociado: al ser un modelo image-text-to-text, puede usarse para describir capturas, diagramas de red o interfaces y responder preguntas sobre ellas.
- Razonamiento matemático asistido: útil para tareas de cálculo, verificación de fórmulas o tutoría, con una fidelidad del 97,71 % Top-1 respecto a BF16 en el dominio `math`.
- Despliegue en estaciones de trabajo de investigación: al ser una cuantización Apache 2.0 con evaluación transparente, sirve para experimentar con un MoE de ~30 B en GPUs de consumo de gama alta sin renunciar a la calidad del BF16.
- Evaluación comparativa de cuantizaciones: la serie de seis variantes (de 2,0 a 4,0 bpw) permite estudiar el compromiso entre VRAM y calidad para elegir el punto óptimo según el hardware disponible.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantización con el modelo BF16 de referencia sobre 59.937 tokens de evaluación:

| Dominio | Tokens | PPL BF16 | PPL EXL3 | KL vs BF16 | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| tools | 3.918 | 1,332 | 1,329 | 0,00679 | 98,75 % |
| math | 22.844 | 1,566 | 1,566 | 0,00838 | 97,71 % |
| chat | 14.812 | 2,785 | 2,777 | 0,00916 | 96,26 % |
| code | 14.798 | 2,308 | 2,312 | 0,01637 | 95,41 % |
| cyber | 3.565 | 5,454 | 5,416 | 0,03388 | 93,88 % |
| Overall | 59.937 | 2,117 | 2,116 | 0,01196 | 96,62 % |

Comparativa dentro de la serie EXL3 (calidad frente a VRAM):

| Variante | bpw | VRAM | KL asistente | Top-1 |
|---|---:|---:|---:|---:|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,05549 | 92,41 % |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,03443 | 93,99 % |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,02917 | 94,41 % |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02063 | 95,45 % |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01577 | 96,15 % |
| EXL3-24GB (esta) | 4,00 | 18,51 GiB | 0,01196 | 96,62 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 18,51 GiB de pesos residentes en GPU; con caché KV y overhead del runtime, se recomienda una GPU de 24 GB.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB) o superiores; en A100/H100 cabe holgadamente con margen para contexto largo.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM (RTX 4090, RTX 3090, RTX 4080 Super no alcanza los 24 GB, por lo que no es suficiente).
- Opciones de despliegue: ExLlamaV3 / TensorFold (runtime indicado por el autor); el formato EXL3 no es compatible con llama.cpp, Ollama o vLLM de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-24GB (esta) | ~30,73 B MoE | no disponible | Apache 2.0 | EXL3 safetensors, ExLlamaV3 |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | BF16, referencia del autor |
| Qwen/Qwen4-35B-A3B | ~35 B MoE (A3B) | no disponible | no disponible | safetensors original |
| Cyber-Frost-35B-EXL3-3.5bpw | ~30,73 B MoE | no disponible | Apache 2.0 | EXL3, 16,64 GiB VRAM |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30 B en 4 bits) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base se describe como "de-risked", pero no se detalla el proceso de mitigación.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan, lo que impide garantizar su comportamiento en lenguas distintas del inglés o en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (Qwen4) y del afinado, ya que la información disponible no la detalla.
- Compatibilidad de despliegue: el formato EXL3 solo funciona con ExLlamaV3/TensorFold; no es portable a llama.cpp, Ollama o vLLM sin reconversión.
- El modelo está especializado en ciberseguridad; su uso en tareas ofensivas o de análisis de malware debe enmarcarse en un contexto legal y ético.
- Con cero descargas y cero likes en el momento de la ficha, no hay validación comunitaria independiente de su calidad.
- El dominio `cyber` muestra la mayor divergencia respecto a BF16 (KL 0,03388, Top-1 93,88 %), por lo que es donde más se nota la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-24GB
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato EXL3 (ExLlamaV3): https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/Mia-AiLab
- Variantes de la serie: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.0bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-2.5bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-16GB, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.0bpw, https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-3.5bpw
