# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen

Este repositorio contiene una cuantización a 3 bits (W3A8) del modelo Qwen4-35B-A3B, un modelo MoE de texto de la familia Qwen, preparada por EliovpAI para ejecutarse en una única GPU AMD Radeon AI PRO R9700 de 32 GB con arquitectura RDNA4. La cuantización forma parte del ecosistema Paiton, un conjunto de herramientas y kernels HIP propios que se integran con vLLM 0.29 mediante un plugin, y no carga en vLLM estándar.

El objetivo del proyecto es resolver un problema práctico muy concreto: hacer caber un modelo de 35 parámetros totales (con unos 3 activados por token) en la VRAM de una tarjeta profesional AMD de 32 GB, manteniendo la calidad del original de 16 bits y un rendimiento de decodificación alto. Los datos publicados por el autor muestran 284,9 tok/s con una petición y 668,6 tok/s con ocho concurrentes, con una desviación mínima respecto al modelo de referencia.

Es relevante porque combina varias técnicas de optimización: pesos de expertos en 3 bits, atención en fp8, decodificación especulativa con un drafter propio, contexto de casi 500.000 tokens por petición y despliegue íntegro en hardware AMD vía ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con multi-token prediction |
| Parametros totales | 35.000 millones aprox. (base Qwen4-35B-A3B); el repo cuantizado pesa 41,2 GB |
| Parametros activos | no disponible (el sufijo A3B sugiere unos 3.000 millones activados por token, pero no consta en la ficha) |
| Longitud de contexto | 499.712 tokens por petición; KV cache total de 656.064 tokens (páginas fp8 QSA) |
| Tipos de cuantizacion | Expertos enrutados: códigos de 3 bits con grupos de escala de 64 pesos (down projections de capas 20-39 en 4 bits, ~3,29 bits por peso de experto); atención, shared expert y demás pesos densos: fp8 e4m3 con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Paiton personalizado, con FORMAT.md y manifest.json) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen. Sobre esa arquitectura, EliovpAI aplica un esquema mixto de cuantización: los expertos enrutados se comprimen a códigos de 3 bits con grupos de escala de 64 pesos, salvo las proyecciones down de las capas 20 a 39, que se dejan en 4 bits (unos 3,29 bits medios por peso de experto); la atención, el experto compartido y el resto de pesos densos usan coma flotante de 8 bits e4m3 con una escala por fila. El repositorio incluye también la tabla n-gram (PLE), los expertos de la capa de multi-token prediction y los fragmentos de 16 bits compartidos entre los dos juegos de pesos publicados.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no hay datos en la información disponible. La innovación destacable de esta publicación está en el sistema de inferencia: kernels HIP propios para RDNA4, un plugin Paiton para vLLM 0.29, KV cache en fp8 (páginas QSA) y decodificación especulativa con un drafter propio (Paiton-Q4-35B-Draft), activado por defecto en la imagen de despliegue.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo de pensamiento opcional: el thinking está desactivado por defecto y se activa por petición con `chat_template_kwargs: {"enable_thinking": true}`.
- Aritmética y matemáticas: 94,2 % en GSM8K (con thinking activado y drafter activado).
- Generación de código: 98,8 % en HumanEval en las mismas condiciones.
- Conocimiento y razonamiento académico: 84,5 % en MMLU-Pro (subconjunto emparejado).
- Razonamiento multi-paso y agentes: la evaluación de fidelidad se hizo sobre 118 conversaciones de chat y agente.
- Contexto ultra-largo: hasta 499.712 tokens por petición, con primer token en 13,5 s con un prompt de 114.004 tokens.
- No hay indicios de capacidades de visión o audio en la información disponible.

## Casos de uso

- Chatbots de asistencia técnica con documentos largos: con casi 500.000 tokens de contexto, el modelo puede ingerir manuales completos o historiales extensos y responder sobre ellos; el primer token con un prompt de 114.000 tokens llega en 13,5 s, razonable para este caso.
- Generación de código y asistentes de programación: el 98,8 % en HumanEval lo hace adecuado para autocompletado, revisión y refactorización de código, especialmente con thinking activado.
- Servicios de inferencia multiusuario en una sola GPU: con 668,6 tok/s agregados para ocho peticiones concurrentes, sirve para despliegues de equipo o pequeñas empresas sobre un único nodo AMD sin necesidad de clúster.
- Procesado masivo de documentos (RAG a gran escala): la lectura de prompts se mantiene en torno a 8.700-9.300 tok/s incluso con prompts de 47.000 tokens, ideal para indexar o resumir corpus grandes en lote.
- Agentes con cadenas largas de herramientas: la evaluación de fidelidad se realizó sobre conversaciones de agente, y el bajo KL (0,0594) frente al modelo de 16 bits indica comportamiento prácticamente equivalente en escenarios multi-paso.
- Razonamiento matemático y extracción de datos estructurados: el 94,2 % en GSM8K y la estabilidad del log-likelihood (+0,0006) frente al original lo hacen apto para tareas de cálculo y transformación de datos en producción.
- Despliegue en entornos AMD/ROCm: es una de las pocas cuantizaciones optimizadas específicamente para RDNA4, útil para organizaciones que no usan hardware NVIDIA.

## Benchmarks y rendimiento

Resultados publicados por el autor (con thinking activado; drafter activado/desactivado):

| Benchmark | 3 bits (drafter on / off) | 4 bits (drafter on / off) |
|---|---|---|
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

Ninguna de las diferencias es estadísticamente significativa: todos los intervalos de confianza del 95 % contienen el cero. El KL frente al modelo de 16 bits es 0,0594 (el propio modelo de 16 bits contra sí mismo da 0,0142) y coincide en el token superior con el original en el 90,64 % de las posiciones.

Rendimiento en una Radeon AI PRO R9700 (32 GB, 300 W, BetterBench 0.6.0, temperatura 0,7, thinking off, drafter on):

| Métrica | Valor |
|---|---|
| Decodificación, 1 / 2 / 4 / 8 peticiones | 284,9 / 377,0 / 524,5 / 668,6 tok/s |
| Lectura de prompts (1.528 a 47.028 tokens) | 9.308 a 8.669 tok/s |
| Primer token, prompt corto / 114.004 tokens | 57 ms / 13,5 s |
| Decodificación tras prompt de 28.241 / 114.004 tokens | 212,5 / 225,8 tok/s |

No se han publicado comparaciones directas con otros modelos en benchmarks estándar (MMLU, etc.) de modelos rivales en la información disponible.

## Requisitos de hardware

- GPU objetivo: una única AMD Radeon AI PRO R9700 de 32 GB (RDNA4); los pesos ocupan 41,2 GB en disco pero caben en los 32 GB de VRAM gracias a la cuantización mixta 3/4/8 bits.
- Software: imagen de runtime Paiton con vLLM 0.29 y el plugin Paiton; los pesos NO cargan en vLLM estándar ni en llama.cpp u Ollama (no hay soporte GGUF).
- Despliegue: script `run-qwen4-35b.sh` desde el repositorio paiton-vllm-plugin; el servidor expone una API compatible con OpenAI en el puerto 8000 (nombre de modelo `qwen4`), con verificación SHA256 de todos los ficheros.
- Decodificación especulativa: el drafter Paiton-Q4-35B-Draft va incluido en la imagen y activado por defecto.
- Consumo: la tarjeta se mide a 300 W en el perfil de benchmark.
- Requisitos de VRAM exactos para otras configuraciones, latencia en otras GPUs y throughput en hardware NVIDIA: no disponible.

## Comparativa con modelos similares

Comparativa con el modelo base de 16 bits y con el juego de pesos alternativo de 4 bits del mismo autor:

| Característica | Esta ficha (3 bits W3A8) | Qwen4-35B-A3B 4 bits (mismo autor) | Qwen/Qwen4-35B-A3B (base) |
|---|---|---|---|
| Precisión | 3/4 bits expertos, fp8 atención | 4 bits | 16 bits |
| Tamaño de pesos | 41,2 GB | no disponible | no disponible |
| GSM8K (thinking, drafter on) | 94,2 % | 93,3 % | no disponible |
| HumanEval (thinking, drafter on) | 98,8 % | 95,7 % | no disponible |
| MMLU-Pro (emparejado) | 84,5 % | 84,2 % | no disponible |
| Contexto | 499.712 tokens | no disponible | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (presumible) | Apache 2.0 |
| Hardware objetivo | 1x R9700 (RDNA4) | 1x R9700 (RDNA4) | general |
| Runtime | Paiton + vLLM 0.29 | Paiton + vLLM 0.29 | vLLM estándar |

Comparativas con modelos de otros fabricantes de tamaño similar: no disponible.

## Limitaciones y advertencias

- Los pesos no cargan en vLLM estándar, ni en llama.cpp, Ollama o TGI: dependen por completo del ecosistema Paiton y de kernels HIP específicos para RDNA4, lo que ata el despliegue a hardware AMD R9700 y a la imagen del autor.
- El KL frente al modelo de 16 bits (0,0594) es una cota inferior del valor real, pues solo usa los 64 tokens más probables por posición; existe una desviación real, aunque el 90,64 % de coincidencia en el token superior y la diferencia de log-likelihood (+0,0006) sugieren que es pequeña.
- El thinking está desactivado por defecto; hay que activarlo explícitamente por petición, lo que puede sorprender en integraciones que esperen razonamiento extendido.
- Idiomas soportados, parámetros activos exactos y datos de entrenamiento del modelo base: no disponible en la ficha del repositorio.
- Proyecto de autor individual (EliovpAI) con muy pocas descargas (18) y sin likes: menor respaldo comunitario, menor detección de errores y menor garantía de mantenimiento a largo plazo que los repositorios oficiales de Qwen.
- Sesgos y riesgo de alucinación: heredados del modelo base Qwen4-35B-A3B; no hay evaluaciones específicas de sesgo o veracidad en la información disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes.
- El primer token con prompts muy largos (13,5 s con 114.004 tokens) puede ser un problema para aplicaciones interactivas con contextos enormes.

## Enlaces

- Modelo cuantizado: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del modelo (README completo con tabla de velocidades): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261205-r1/models/Qwen4-35B-A3B/README.md
