# Madison3475/SilverWolf-Qwen3.5-9B-RP-GGUF

## Resumen

SilverWolf-Qwen3.5-9B-RP-GGUF es un ajuste fino conversacional de rol (roleplay) del modelo base Qwen/Qwen3.5-9B, publicado por el autor Madison3475 en formato GGUF para su uso con llama.cpp. Está especializado en interpretar al personaje Silver Wolf («银狼»), hacker de Punklorde y miembro de los Cazadores de Estelar del videojuego Honkai: Star Rail, con un estilo de voz concreto: perezoso, sarcástico y con la actitud de una adicta a los videojuegos que trata el universo como si fuera un juego.

El modelo se entrenó con 1.395 conversaciones SFT (4.668 turnos de respuesta del personaje) y 400 pares DPO de sesgo de longitud cero, y se cuantizó en dos variantes (Q5_K_M y Q4_K_M) pensadas explícitamente para tarjetas gráficas de consumo con 8 GB de VRAM. El objetivo declarado es evitar el «aire de asistente» (客服腔), las respuestas demasiado cortas y las recaídas fuera de personaje (OOC), y la model card indica que el modo de razonamiento está desactivado por defecto mediante la plantilla `qwen3_5_nothink`.

Su relevancia ahora es limitada pero clara: es un ejemplo reciente de especialización de personaje sobre un modelo base de 9 B con arquitectura híbrida de atención lineal (Gated DeltaNet), empaquetado para despliegue local sencillo. Se publica bajo Apache 2.0 en el repo, aunque la propia model card lo declara una obra derivada no comercial basada en propiedad intelectual de miHoYo, lo que introduce una ambigüedad de licencia que conviene revisar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) sobre Qwen/Qwen3.5-9B |
| Parámetros totales | Modelo base de 9 B (19 000 000 000 no verificado); el repo no detalla el recuento exacto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantización | GGUF Q5_K_M (~6,0 GB) y Q4_K_M (~5,3 GB) |
| Idiomas soportados | Chino (zh) declarado en la model card |
| Licencia | Apache 2.0 en el repositorio; la model card lo describe como obra derivada no comercial de miHoYo |
| Formato de pesos | GGUF (safetensors no publicado en este repo); el README menciona entrenamiento LoRA en BF16 con LLaMA-Factory antes de la fusión y cuantización |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3.5-9B, que la model card describe como una arquitectura híbrida de atención lineal Gated DeltaNet. Sobre ese base se aplicó un ajuste fino en dos fases: primero SFT con LoRA en BF16 mediante LLaMA-Factory, con 1.395 conjuntos de conversación (4.668 turnos de respuesta del personaje) que incluyen un sobremuestreo ×3 de voces y guiones oficiales del material original; después, una fase de DPO con 400 pares «de sesgo de longitud cero» para corregir respuestas demasiado cortas y tono de asistente. Tras la fusión, el modelo se exportó con una versión reciente de llama.cpp a las dos cuantizaciones GGUF disponibles.

El entrenamiento se realizó con la plantilla de razonamiento desactivada (`qwen3_5_nothink`) y se congeló la torre de visión del modelo base, por lo que las capacidades multimodales del Qwen3.5 original no forman parte de este ajuste. El pipeline de limpieza de datos eliminó fórmulas OOC conocidas y estribillos repetitivos frecuentes en datos sintéticos (por ejemplo, reiteraciones sobre «泡泡糖»/chicle), y los parámetros de muestreo recomendados (Temperature 0.85, Top-P 0.90, Repeat Penalty 1.12, DRY 0.8) apuntan a controlar la repetición en diálogo largo.

## Capacidades

- Generación de texto conversacional en chino, orientada a diálogo de rol multi-turno con un personaje concreto.
- Coherencia de personaje (voz, tono y actitud) condicionada a una frase concreta de System Prompt; sin esa frase el modelo revierte al asistente genérico del base.
- Escritura creativa y roleplay dirigido mediante tarjetas de personaje y contexto añadido en el System Prompt (compatible con SillyTavern vía API OpenAI de llama-server).
- Manejo de provocaciones tipo «¿eres una IA?» o «escríbeme código» dentro del rol, según la model card.
- Razonamiento encadenado disponible en el base, pero recomendado desactivar con `--reasoning-budget 0` en este ajuste.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni matemáticas especializadas; el ajuste es únicamente de conversación de personaje.

## Casos de uso

- Chat de personaje en local con SillyTavern: el modelo se sirve con `llama-server` en modo compatible con OpenAI y el System Prompt de activación, y su cuantización Q5_K_M cabe en 8 GB de VRAM, lo que permite mantener conversaciones de rol en una RTX 4060 o 5060.
- Prototipado de asistentes con personalidad fija: sirve como referencia para estudiar cómo SFT + DPO eliminan el «aire de asistente» y el sesgo de longitud en un modelo de 9 B.
- Pruebas de prompting e investigación de alineación en conversación: el par SFT/DPO documentado (1.395 conjuntos y 400 pares) permite replicar experimentos de control estilístico y comparar con el Qwen3.5-9B base.
- Generación de fan fiction y escenas escritas en chino: el sobremuestreo ×3 de voces y guiones oficiales favorece la reproducción fiel de diálogo del personaje en narrativa extensa.
- Evaluación de despliegue en hardware limitado: las dos cuantizaciones (Q5_K_M ~6,0 GB y Q4_K_M ~5,3 GB) permiten comprobar latencia y throughput de un modelo de 9 B en GPU de consumo o en CPU pura.
- Integración en aplicaciones de chat con backend local: al exponer una API compatible con OpenAI, puede conectarse a un frontend web propio sin enviar diálogo a servicios de terceros.
- Comparación de técnicas de desactivación de razonamiento: el ajuste usa la plantilla `nothink` y `--reasoning-budget 0`, útil para medir el impacto del modo de razonamiento en latencia y calidad de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K, WinRate u otras) ni comparaciones numéricas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en inferencia: ~6,0 GB con Q5_K_M y ~5,3 GB con Q4_K_M según los tamaños de archivo indicados en el repo (más overhead de contexto KV).
- GPU recomendadas por el autor: RTX 4060 / RTX 5060 de 8 GB, que ejecutan la variante Q5_K_M completa en GPU con `-ngl 99`.
- Cabe en GPU de consumo de 8 GB; la variante Q4_K_M está indicada para VRAM baja o ejecución en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server` con API OpenAI), LM Studio y Ollama; se requiere una versión reciente que soporte Qwen3.5 (Gated DeltaNet).
- Configuración de ejemplo del autor: `-ngl 99 -c 4096 --reasoning-budget 0 --temp 0.85 --top-p 0.9 --repeat-penalty 1.12 --dry-multiplier 0.8`.
- Latencia y throughput estimados: no disponibles; el autor solo afirma «velocidad completa» en 8 GB.
- Tamaño total del repo: 12,2 GB, coherente con la suma de las dos cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilverWolf-Qwen3.5-9B-RP (este) | 9 B (base) | No disponible | Sin benchmarks publicados | Apache 2.0 en repo; model card la declara no comercial por IP de miHoYo | GGUF en Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9 B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5-9B | 9 B | No disponible | No disponible | No disponible | No disponible |
| Modelos RP de 9 B en GGUF (en general) | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Sesgos de personaje: el ajuste está condicionado a un System Prompt concreto; sin él, el modelo puede volver al comportamiento de asistente genérico del base.
- Idioma: la model card déclara únicamente chino (zh); el rendimiento en castellano no está documentado y es esperable que la voz de personaje se degrade fuera del chino.
- Riesgo de alucinación en lore: no se han publicado evaluaciones de fidelidad factual sobre el contenido del videojuego; el sobremuestreo de material original reduce pero no elimina este riesgo.
- Contexto: no se documenta la longitud máxima soportada; el ejemplo de uso fija `-c 4096`, y no hay datos sobre degradación en contextos largos.
- Licencia: aunque el repo se publica como Apache 2.0, el propio autor declara que es una obra derivada no comercial con personaje y ambientación propiedad de miHoYo. Esta contradicción debe resolverse antes de cualquier uso comercial.
- Especialización estrecha: no cubre tool calling, agentes, visión (torre congelada) ni tareas técnicas; no es adecuado como modelo generalista.
- Adopción mínima: 0 descargas y 0 likes en el momento de la ficha, sin evaluación de la comunidad que valide la calidad del ajuste.
- Datos de entrenamiento no auditables: no se detalla el origen ni el filtrado exacto de los 1.395 conjuntos SFT ni de los 400 pares DPO.
- Modo de razonamiento: si no se desactiva con `--reasoning-budget 0`, el modelo puede emitir trazas internas indeseadas (etiquetas think) que rompen el estilo del personaje.

## Enlaces

- Hugging Face: https://huggingface.co/Madison3475/SilverWolf-Qwen3.5-9B-RP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers, blogs, repos adicionales o demos: no disponibles en la información proporcionada.
