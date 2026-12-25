# crackerben/eidosper

## Resumen

Eidosper-12B es un ajuste fino (fine-tuning) de dominio y estilo del modelo `Eas00000n/RepressedMouse`, un checkpoint de 12B parametros derivado de `google/gemma-4-12B-it` (arquitectura `gemma4_unified`). Lo desarrolla el usuario de Hugging Face `crackerben` y tiene como objetivo emular la perspectiva analitica, el tono y el estilo de escritura del comentarista tecnologico de Zhihu conocido como Eidosper, cuyos articulos cubren semiconductores nacionales, el ecosistema HarmonyOS, las cadenas de suministro de smartphones y las tendencias de la industria de la IA.

El modelo se distribuye en dos formatos: un GGUF cuantizado en `Q4_K_M` (~7,38 GB) listo para `llama.cpp`, y un adaptador LoRA PEFT unificado en `bf16` (`r=64`, `alpha=128`, ~1,05 GB) aplicado sobre las 328 capas lineales del modelo de lenguaje. El entrenamiento se realizo en dos fases (SFT con LoRA y posterior DPO contrastivo y on-policy) sobre 11.483 muestras deduplicadas de preguntas y respuestas de Zhihu.

Su relevancia es acotada y experimental: se trata de un modelo de transferencia de estilo y personalidad, orientado a investigacion y a inferencia local, no a un modelo de proposito general. La licencia es Apache 2.0 y el soporte linguistico declarado es chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma4_unified` (Gemma 4 12B) con adaptador LoRA PEFT |
| Parametros totales | 12B (segun nombre del modelo y model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server` con `-c 131072`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` publicado; el adaptador LoRA se distribuye en `bf16` |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA PEFT), GGUF (`Q4_K_M`), tokenizer.json |
| Pipeline | no disponible |
| Tamano del repo | 8,5 GB |
| Modelo base | Eas00000n/RepressedMouse |
| LoRA | `r=64`, `lora_alpha=128`, `lora_dropout=0.05`, 328 modulos lineales |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint `Eas00000n/RepressedMouse`, identificado en la model card como derivado de `google/gemma-4-12B-it` (`gemma4_unified`). Sobre ese modelo base se aplico un post-entrenamiento en dos etapas. La primera etapa consistio en un SFT con QLoRA 4-bit NF4, con un LoRA de rango 64 (`alpha=128`, dropout 0,05) sobre las 328 capas lineales `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo de lenguaje, durante 718 pasos en `bf16` con batching por longitud y perdida NLL en `lm_head` troceada. El conjunto de entrenamiento fueron 11.483 muestras deduplicadas de QA y articulos de Zhihu, con 324 muestras de validacion reservadas.

La segunda etapa aplico DPO con 398 pares de preferencia (372 de entrenamiento y 26 de validacion), combinando pares contrastivos anti-base y pares on-policy de longitud y profundidad, con `rpo_alpha=0.05` durante 24 pasos. El objetivo era conservar la fidelidad de persona de la etapa 1 restableciendo la profundidad analitica de formato largo. La torre de vision del modelo base quedo congelada: el GGUF publicado es solo de texto, aunque puede emparejarse opcionalmente con el proyector `mmproj` del modelo base para entradas de imagen.

## Capacidades

- Generacion de texto conversacional en chino e ingles con una persona y estilo definidos (analista tecnologico de estilo Zhihu).
- Redaccion de articulos y analisis de formato largo sobre semiconductores, HarmonyOS, cadena de suministro de smartphones y tendencias de IA.
- Conversacion multi-turno mediante plantilla de chat Jinja embebida en el GGUF, con system prompt por defecto de Eidosper.
- Modo sin razonamiento por defecto (`--reasoning off`, `--reasoning-budget 0`), con las etiquetas think desactivadas en la configuracion de ejemplo.
- Emparejamiento opcional con el proyector `mmproj` del modelo base para entradas de imagen (solo si se usa el GGUF con el proyector o el LoRA sobre el checkpoint completo).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Generacion de comentarios de opinion tecnologica: el modelo produce respuestas con la perspectiva y el registro de un comentarista de Zhihu sobre semiconductores y movilidad, util para generar borradores editoriales y contrastar estilos de redaccion.
- Asistente de redaccion para articulos de analisis industrial: con 131.072 tokens de contexto puede procesar informes extensos y reescribirlos con el estilo de Eidosper, manteniendo coherencia de persona en textos de miles de caracteres.
- Investigacion sobre transferencia de estilo en LLM: la publicacion de una LoRA unificada de rango 64 y de metricas de validacion por etapa permite reproducir experimentos de estilo de autor y evaluar SFT frente a DPO en persona y longitud.
- Inferencia local en hardware de consumo: el GGUF `Q4_K_M` de ~7,38 GB con `llama.cpp` permite ejecutar el modelo en un portatil o una GPU de gama media para pruebas personales sin conexion.
- Generacion de contenido en chino para comunidades QA: respuestas a preguntas tecnicas sobre ecosistema chino de hardware y software, con vocabulario en chino nativo y registro cercano al de Zhihu.
- Evaluacion de seguridad y sesgo en modelos de persona: la model card reporta metricas de fuga de persona base y de "boilerplate" de IA, utiles como referencia para construir suites de evaluacion de persona en modelos ajustados.
- Punto de partida para nuevos adaptadores: al ser un adaptador PEFT sobre `Eas00000n/RepressedMouse`, se puede reutilizar como base para ajustes posteriores de dominio o idioma sin reentrenar desde cero.

## Benchmarks y rendimiento

Resultados de evaluacion en el split de validacion reservado (53.247 tokens) y una suite ciega de 30 prompts publicados en la model card:

| Checkpoint | Val NLL ↓ | Val PPL ↓ | Fuga de persona base ↓ | Boilerplate IA ↓ | Long. mediana (chars) | Long. media (chars) |
|---|---:|---:|---:|---:|---:|---:|
| Base (`Eas00000n/RepressedMouse`) | 4,6965 | 109,56 | 4 / 30 (13,3 %) | 1 / 30 (3,3 %) | 627 | 601,3 |
| Stage 1 (LoRA SFT) | 3,2410 | 25,56 | 0 / 30 (0,0 %) | 0 / 30 (0,0 %) | 98 | 240,2 |
| **Stage 2 (SFT + DPO, publicado)** | **3,2779** | **26,52** | **0 / 30 (0,0 %)** | **0 / 30 (0,0 %)** | **304** | **413,0** |

Metricas de validacion de DPO en la etapa 2: `dpo_val_acc = 92,31 %`, `dpo_val_margin = +3,420`, `dpo_val_loss = 0,2636`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,4 GB de pesos en GGUF `Q4_K_M`; en la practica, sumar memoria para caché KV a 131.072 tokens de contexto, que puede requerir decenas de GB si se usa la ventana completa con `-fa on`. Con contexto reducido cabe en GPUs de 8-12 GB.
- GPU recomendadas: para el GGUF `Q4_K_M` en local, RTX 3090/4090 (24 GB) o GPUs de 16 GB con contexto moderado; para el LoRA en `bf16` sobre el checkpoint base 12B, se requiere >24 GB o carga con `device_map="auto"` y cuantizacion del base.
- GPU de nivel centro de datos (A100, H100) solo son necesarias si se carga el modelo base en `bf16` a alta concurrencia o se usa contexto completo de 131.072 tokens.
- Cabe en GPU de consumo: si, con el GGUF `Q4_K_M` en tarjetas de 12 GB o superiores con contexto limitado.
- Despliegue: `llama.cpp` (`llama-server`, `llama-cli`), `transformers` + `peft` con el LoRA; el resto de servidores no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|
| crackerben/eidosper (este) | 12B | 131.072 | GGUF `Q4_K_M`, LoRA PEFT bf16 | apache-2.0 | Ajuste de estilo y dominio zh sobre RepressedMouse |
| Eas00000n/RepressedMouse | 12B (sin verificar) | no disponible | safetensors (checkpoint base) | no disponible | Base directa; incluye torre de vision |
| google/gemma-4-12B-it | 12B | no disponible | no disponible | no disponible | Modelo original de Google del que deriva la linea |
| Otros modelos de estilo/persona para zh | no disponible | no disponible | no disponible | no disponible | Sin comparables concretos en la informacion disponible |

## Limitaciones y advertencias

- Modelo de persona simulada: las respuestas reflejan un estilo y una perspectiva imitados y pueden contener opiniones o afirmaciones factualmente inexactas; la propia model card recomienda verificar los hechos de forma independiente.
- Riesgo de alucinacion: al ser un ajuste de estilo sobre 12B, no se documentan controles de factualidad ni evaluaciones de alucinacion.
- Cobertura linguistica limitada a chino e ingles; no hay garantia de rendimiento en castellano u otros idiomas.
- El GGUF publicado es solo de texto: la torre de vision del modelo base quedo congelada y requiere el proyector `mmproj` del base para imagenes.
- Recuento de parametros sin verificar; no inferir tamano de pesos ni VRAM a partir del nombre "12B".
- La model card advierte que el modelo esta pensado para investigacion, experimentacion de transferencia de estilo e inferencia local personal; no hay evaluaciones de produccion, seguridad ni robustez.
- Licencia Apache 2.0 declarada en los metadatos, pero la model card no detalla condiciones adicionales ni la licencia del checkpoint base `Eas00000n/RepressedMouse`.
- Sin datos de benchmarks estandar ni de comportamiento en tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crackerben/eidosper
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Modelo original de Google Gemma 4 12B (referenciado en la model card): `google/gemma-4-12B-it` (sin URL explicita en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
