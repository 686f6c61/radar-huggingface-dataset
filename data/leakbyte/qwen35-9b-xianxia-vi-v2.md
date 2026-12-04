# leakbyte/qwen35-9b-xianxia-vi-v2

## Resumen

Qwen3.5-9B Xianxia Translation (ZH → VI) v2 es un ajuste fino mediante LoRA del modelo base unsloth/Qwen3.5-9B, desarrollado por el usuario leakbyte. Está especializado en la traducción del chino al vietnamita de novelas web de género xianxia y cultivation (tiên hiệp, tu tiên, huyền huyễn), un dominio con terminología propia, pronombres clásicos y nombres propios sino-vietnamitas que los modelos generalistas suelen traducir de forma inconsistente.

El modelo resuelve un problema muy concreto: la traducción por párrafos con alineación estricta y glosario dinámico, manteniendo marcadores estructurados ([[TITLE]], [[P0001]]...[[Pxxxx]]) y un registro clásico sin coloquialismos modernos. Se entrenó con Unsloth sobre 132 capítulos auditados (505 muestras multigranularidad, ~1,86 M de tokens, contexto de 8K), con LoRA en BF16 de rango 32 sobre los módulos de atención y MLP.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de bajo coste (una sola L40S) para un dominio lingüístico nicho, con métricas de calidad publicadas frente al modelo base y una versión GGUF Q4_K_M lista para ejecutar en local. El repositorio incluye tanto el adaptador LoRA como la cuantización GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con adaptador LoRA |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens en entrenamiento; ejemplo de despliegue con -c 16384 |
| Tipos de cuantizacion | GGUF Q4_K_M (5,43 GB); LoRA en BF16 |
| Idiomas soportados | chino (zh), vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer decoder-only de ~9,2 mil millones de parámetros. Sobre él se aplica un adaptador LoRA en BF16 (load_in_4bit=False, siguiendo la recomendación de Unsloth para arquitecturas Qwen3.5) con r=32, lora_alpha=32, lora_dropout=0 y módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, lo que supone 58,2 M de parámetros entrenables (0,61 % del total).

El entrenamiento se realizó en una NVIDIA L40S (48 GB VRAM) mediante Hugging Face Jobs, con max_seq_length=8192, 1,5 épocas (96 pasos), batch efectivo 8, LR coseno de 1,5e-4, warmup_ratio=0,08, adamw_8bit y train_on_responses_only (la pérdida se calcula solo sobre la respuesta del asistente, excluyendo las etiquetas think del prompt). El dataset consta de 132 capítulos auditados alineados párrafo a párrafo, con vistas multigranularidad: fragmentos completos de 3200 caracteres chinos con glosario dinámico y subfragmentos de 1000 caracteres con dropout de glosario para interiorizar el estilo xianxia. El mejor checkpoint se restauró por eval_loss.

## Capacidades

- Traducción chino → vietnamita de prosa narrativa de género xianxia/cultivation con registro clásico.
- Alineación estructurada por párrafos mediante marcadores [[TITLE]] y [[P0001]]...[[Pxxxx]], preservando el número de segmentos del original.
- Uso de glosario dinámico inyectado en el system prompt (pares 漢語 => Hán Việt) con una tasa de acierto reportada del 99,46 %.
- Mantenimiento de pronombres clásicos (ta, ngươi, hắn, nàng, vi sư, sư phụ) y nombres propios sino-vietnamitas.
- Modo no-thinking (enable_thinking=False) entrenado explícitamente; el modelo no está optimizado para razonamiento extendido.
- Generación de texto conversacional según el pipeline declarado (text-generation, conversational).
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Traducción automatizada de novelas web xianxia: el modelo procesa capítulos completos divididos en fragmentos de 3200 caracteres y devuelve párrafos alineados con marcadores, lo que permite reconstruir el capítulo sin desajustes de segmentación.
- Plataformas de lectura de novelas chinas en vietnamita: integración mediante endpoint compatible con OpenAI (llama-server) para servir traducciones bajo demanda con temperatura baja (0,15) y salida estable.
- Localización editorial asistida: el traductor humano recibe una primera versión con glosario consistente y registro clásico, reduciendo el trabajo de corrección terminológica de nombres propios y técnicas de cultivo.
- Construcción de memorias de traducción de dominio: el glosario dinámico inyectado permite fijar la traducción de términos recurrentes (cultivos, sectas, rangos) y mantener coherencia entre capítulos.
- Procesamiento por lotes en local: la cuantización Q4_K_M (5,43 GB) permite ejecutar la traducción en hardware de consumo sin depender de APIs externas, útil para volúmenes grandes de capítulos.
- Investigación en traducción de bajo recurso: sirve como caso de estudio reproducible de ajuste fino LoRA con métricas de calidad publicadas (tasa de reparación, fugas de CJK, acierto de glosario) para dominios lingüísticos nicho.
- Filtrado y control de calidad: los marcadores de alineación y el equilibrio de comillas de diálogo al 100 % permiten validar automáticamente la salida antes de publicarla.

## Benchmarks y rendimiento

Evaluación sobre 5 capítulos de validación reservados (433 párrafos), con reparación automática desactivada (temperature=0,25, enable_thinking=false):

| Metrica | Base (Qwen3.5-9B) | v1 (41 capitulos) | v2 (132 capitulos) |
|---|---:|---:|---:|
| Segmentos que requieren reparación (%) ↓ | 25,17 % | 5,08 % | 4,16 % (3,46 % real) |
| Fugas de caracteres CJK/Hangul ↓ | 96 | 20 | 15 |
| Fugas de pronombres/registro moderno ↓ | 6 | 1 | 0 reales (2 falsos positivos) |
| Inglés/pinyin/erratas/paréntesis extra ↓ | 0 | 0 | 0 |
| Acierto de glosario de nombres propios (%) ↑ | 96,78 % | 99,20 % | 99,46 % |
| Alineación de fragmentos y marcadores [[Pxxxx]] (%) ↑ | 100,0 % | 100,0 % | 100,0 % |
| Equilibrio de comillas de diálogo (%) ↑ | 100,0 % | 100,0 % | 100,0 % |
| Comprobación anti-sobreajuste OOD | — | Pasa (0 fugas) | Pasa (0 fugas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GGUF Q4_K_M: 5,43 GB de pesos; inferencia viable con aproximadamente 8-10 GB de VRAM según longitud de contexto y batch.
- Adaptador LoRA en BF16: requiere cargar el modelo base de ~9,2 B en BF16, lo que supone del orden de 18-20 GB de VRAM para pesos, más overhead de contexto.
- GPU de entrenamiento utilizada: 1× NVIDIA L40S (48 GB VRAM, 62 GB RAM).
- GPU recomendadas para inferencia: RTX 4090 (24 GB) o RTX 3090 para la versión GGUF con contexto amplio; A100/H100 para servir el modelo base en BF16 con concurrencia.
- Cabe en GPU de consumo con la cuantización Q4_K_M; en BF16 completo requiere GPU profesional o de gama alta con 24 GB o más.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama, Unsloth Studio, y el ecosistema PEFT/Unsloth para el adaptador.
- Throughput y latencia: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-9b-xianxia-vi-v2 | ~9,2 B (LoRA) | 8192 | Traducción zh→vi xianxia | apache-2.0 | HF (LoRA + GGUF) |
| Qwen3.5-9B (base) | ~9,2 B | no disponible | Propósito general | no disponible | HF (unsloth) |
| v1 (41 capítulos) | ~9,2 B (LoRA) | 8192 | Traducción zh→vi xianxia | apache-2.0 | HF |
| Modelos de traducción generalistas zh→vi | no disponible | no disponible | Traducción general | variable | variable |

La comparación cuantitativa disponible se limita al modelo base y a la versión v1 del mismo autor, según la tabla de benchmarks anterior. No se dispone de datos de otros modelos de traducción zh→vi comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para traducción zh→vi de xianxia; su rendimiento fuera de ese género o par de idiomas no está validado.
- Fugas residuales de caracteres CJK aislados (~3 por capítulo) que requieren reparación ligera posterior o bajar la temperatura a 0,15.
- Riesgo de alucinación en nombres propios o términos no cubiertos por el glosario inyectado; el acierto reportado del 99,46 % no es del 100 %.
- El modo thinking está desactivado en el entrenamiento; no debe esperarse razonamiento extendido ni capacidades de agente.
- El contexto de entrenamiento es de 8192 tokens; superar ese límite en inferencia puede degradar la alineación de marcadores.
- Licencia apache-2.0 en el adaptador, pero conviene verificar la licencia del modelo base unsloth/Qwen3.5-9B antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leakbyte/qwen35-9b-xianxia-vi-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- llama.cpp (despliegue GGUF): https://github.com/ggml-org/llama.cpp
