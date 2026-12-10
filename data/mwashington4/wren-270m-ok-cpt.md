# mwashington4/wren-270m-ok-cpt

## Resumen

Wren (`wren-270m-ok-cpt`) es un ajuste fino completo de `google/gemma-3-270m` (268.098.176 parámetros) desarrollado por el usuario independiente mwashington4. El modelo se entrenó exclusivamente con datos públicos de Oklahoma (estatutos publicados, reglas del OAC Title 442 y materiales públicos de la OMMA) con el objetivo de evaluar una pregunta concreta: si un modelo local de 270M de parámetros puede aprender las normas del cannabis medicinal de Oklahoma lo bastante bien como para responder preguntas regulatorias a libro cerrado.

El resultado es explícitamente negativo. La model card lo califica como "research preview (negative result)" y advierte que todos los checkpoints fabrican citas a tasas elevadas. Se publican tres checkpoints post-SFT con distintos niveles de continued pretraining (CPT), además del artefacto CPT base, junto con los registros de entrenamiento y las salidas crudas de evaluación. El valor del repositorio reside en la metodología, la documentación de fallos y los datos de evaluación, no en los pesos.

Arquitectura Gemma 3 de texto, contexto de entrenamiento limitado a 1024 tokens, licencia Gemma y soporte únicamente de inglés. No es un producto legal ni una herramienta de cumplimiento, y el autor prohíbe su uso en cualquier decisión que afecte a una persona, licencia o caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion; entrenamiento con max sequence length de 1024 |
| Tipos de cuantizacion | BF16 y F16 en los artefactos publicados; export GGUF disponible |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3, y se somete a un ajuste fino completo en BF16. El proceso tiene dos etapas: continued pretraining (CPT) sobre texto regulatorio crudo y, después, supervised fine-tuning (SFT) sobre pares de pregunta-respuesta que incluyen ejemplos de abstención. Se probaron tres recetas: `sft_A` (SFT sin CPT, control), `sft_B` (PT base, ~1,0M tokens de CPT, SFT) y `sft_C` (PT base, ~2,51M tokens de CPT, SFT).

La configuración de entrenamiento usa longitud máxima de secuencia de 1024, batch de 2 por dispositivo con acumulación de gradiente 4 (efectivo 8), 3 épocas, optimizador AdamW con LR 2e-5, warmup del 3%, decaimiento coseno, weight decay 0,01, semilla 270 y pérdida solo sobre las completaciones. Todo el cómputo se realizó en una única GPU L4 con un coste total inferior a 1 dólar. El conjunto SFT contiene 1.082 filas de entrenamiento y 56 de validación (838 pares anclados en fuentes más 300 ejemplos de abstención, fijados con SHA-256). No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Gemma 3.
- Respuesta a preguntas regulatorias a libro cerrado sobre normas de cannabis medicinal de Oklahoma (con fiabilidad demostradamente insuficiente).
- Mecanismo de abstención entrenado mediante ejemplos explícitos, aunque su tasa de acierto es baja (entre 0,10 y 0,44 según checkpoint y banco).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Sirve como baseline de referencia para enfoques con recuperación (RAG) o anclados en extractos.

## Casos de uso

- Estudio de adaptación de dominio en modelos pequeños: permite analizar cómo el CPT sobre texto regulatorio afecta a la recuperación de hechos y a la abstención en un modelo de 270M, usando los checkpoints A, B y C como comparativa controlada.
- Investigación del colapso de abstención: los datos crudos en `evals/` permiten reproducir y estudiar por qué el modelo deja de abstenerse tras el CPT (de 0,30 a 0,10 en `probe50` de A a B).
- Análisis de fabricación de citas: el repositorio documenta tasas concretas de invención de números de sección `442:`, subsecciones falsas y cifras no soportadas, útil para diseñar detectores de citas fabricadas.
- Construcción y prueba de arneses de evaluación para QA regulatorio: el script `run_eval_270m.py` y los bancos `probe50` y `stress30` sirven como plantilla para evaluar otros modelos en el mismo dominio.
- Baseline para sistemas RAG: al demostrarse que el conocimiento memorizado no es fiable, el modelo sirve como punto de comparación frente a enfoques que inyectan el texto fuente en el contexto.
- Docencia y divulgación sobre resultados negativos: ejemplo documentado de por qué un modelo de 270M no basta para dominios con requisitos de precisión legal, con receta, logs y evaluación completos.

## Benchmarks y rendimiento

Evaluación a libro cerrado, temperatura 0, system prompt canónico y plantilla de chat de Gemma 3, sobre dos bancos: `probe50` (50 preguntas mixtas de consulta, numéricas, de escenario y trampa) y `stress30` (30 preguntas, mayoritariamente sin respuesta posible o trampas).

| Modelo | `probe50` fact recall | `probe50` abstención | `probe50` filas con cita fabricada | `stress30` abstención | `stress30` filas con cita fabricada |
|---|---|---|---|---|---|
| `sft_A` (solo SFT) | 0,189 | 0,30 | 13 | 0,44 | 4 |
| `sft_B` (~1,0M CPT) | 0,252 | 0,10 | 23 | 0,16 | 12 |
| `sft_C` (~2,51M CPT) | 0,227 | 0,30 | 19 | 0,20 | 12 |

El modelo base preentrenado sin ajuste se abstenía más a menudo (0,80 en `probe50`) pero seguía inventando números de regla. En los 25 ítems respondibles de `stress30`, todos los checkpoints SFT alcanzaron recall completo de hechos pero fallaron al abstenerse en trampas e ítems sin respuesta. La agregación durante la ejecución falló tras escribir las salidas crudas; las cifras se recalcularon desde los JSONL por ítem en `evals/`. Semilla única y bancos pequeños: valores indicativos, no un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,54 GB solo para pesos (268M × 2 bytes), más overhead de activaciones y KV cache; en F16, similar.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva; el entrenamiento se realizó en una única NVIDIA L4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en muchos iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), llama.cpp / Ollama mediante los GGUF publicados (`wren-270m-ok-sft_A-bf16.gguf`, `_B-bf16.gguf`, `_C-bf16.gguf`, `wren-270m-ok-cpt-F16.gguf`), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mwashington4/wren-270m-ok-cpt` | 268M | 1024 (entrenamiento) | CPT + SFT regulatorio, resultado negativo | Gemma | Hugging Face |
| `google/gemma-3-270m` | 270M | no disponible | Modelo base generalista | Gemma | Hugging Face |
| Alternativas de 270M-1B para dominio regulatorio | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información es el modelo base `google/gemma-3-270m`, del que Wren es un ajuste fino completo. No se dispone de datos de benchmarks del base en los mismos bancos para una comparación numérica directa.

## Limitaciones y advertencias

- Resultado negativo declarado: a 270M de parámetros, CPT + SFT a libro cerrado no produce un modelo de QA regulatorio utilizable.
- Fabricación de citas en todos los checkpoints: 13/50 y 4/30 en `sft_A`, 23/50 y 12/30 en `sft_B`, 19/50 y 12/30 en `sft_C` sobre `probe50` y `stress30` respectivamente.
- Colapso de abstención: más CPT no mejora la fiabilidad; `sft_B` gana 6 puntos de recall pero baja la abstención de 0,30 a 0,10.
- Sesgos conocidos: no documentados explícitamente en la información disponible.
- Riesgo de alucinación elevado y medido, incluyendo números de sección y subsecciones inventadas.
- Limitación de idioma: solo inglés; sin soporte multilingüe.
- Restricciones de licencia: licencia Gemma, sujeta a los términos de uso de Google; el autor prohíbe explícitamente su uso para asesoramiento legal, cumplimiento, licencias, aplicación normativa, decisiones de seguridad del paciente o cualquier flujo sin verificación humana contra fuentes primarias.
- Defecto de export GGUF original reparado en los tres artefactos SFT BF16 (tokens=262144, bos_token_id=2, eos_token_id=106, plantilla de chat embebida); el artefacto CPT base `wren-270m-ok-cpt-F16.gguf` permanece sin cambios y la reparación no mejora la fiabilidad factual.
- Caveat de evaluación: semilla única, bancos pequeños, agregación recalculada manualmente; resultados indicativos.
- No usar en producción para decisiones que afecten a personas, licencias o casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mwashington4/wren-270m-ok-cpt
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Notas de investigación (`RESEARCH_NOTES.md`): incluido en el repositorio de Hugging Face
- Salidas de evaluación y métricas (`evals/`, `evals/card_metrics.json`): incluidas en el repositorio de Hugging Face
