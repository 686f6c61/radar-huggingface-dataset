# GencoDiv/novicera-tr-math-bilge9b-lora-v0.1

## Resumen

`novicera-tr-math-bilge9b-lora-v0.1` es un adaptador LoRA de rango 64 publicado por el usuario GencoDiv sobre el modelo base `BILGEM-AI/Bilge-9B-base`, un modelo turco-first de 9.000 millones de parámetros. El adaptador está entrenado específicamente para mejorar el razonamiento matemático y el seguimiento de instrucciones en turco e inglés, usando exclusivamente datos con licencias abiertas (Apache-2.0 y MIT).

El modelo se presenta como un "research preview" experimental (v0.1) y no está destinado a producción. Su relevancia radica en que es un ejemplo de ajuste fino eficiente sobre un modelo base turco, con un enfoque riguroso en la procedencia de los datos y en la corrección de problemas de generación (como el ajuste de la fila EOS del `lm_head` para evitar generaciones infinitas con `repetition_penalty=1.1`).

El adaptador pesa aproximadamente 721 MB y el repositorio completo ocupa 0,8 GB. Se distribuye en formato PEFT/safetensors y requiere aplicar una actualización adicional de la fila EOS del `lm_head` (`lm_head_eos_row.pt`) para funcionar correctamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Bilge-9B) con adaptador LoRA |
| Parámetros totales | No disponible (modelo base de 9B; adaptador LoRA ~721 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (con restricciones; ver LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) + `lm_head_eos_row.pt` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango `r=64` con `alpha=128`, entrenado sobre el modelo base `BILGEM-AI/Bilge-9B-base` (revisión `80a1afcddd45b33cebad7924d3233316d33dde88`). El entrenamiento se realizó en una NVIDIA L4 (23,66 GB) en precisión `bf16`, con `lr=2e-4`, `eos_weight=5.0`, 1,0 época, `batch=1 × grad_accum=32`, `max_length=1536` y 454 pasos, alcanzando una `train_loss=1.023` y un pico de VRAM de 22,30 GB. Además del adaptador LoRA, se entrenó una actualización de la fila EOS (`<|im_end|>`, id=1) del `lm_head` en `fp32` (`bilge_eos_delta`, `lr=1e-3`, `wd=0.0`), necesaria porque el modelo base tiene un `lm_head` no atado (`untied`) y una escala de logits alta (~216–228) que provoca que `repetition_penalty=1.1` penalice el token EOS y la generación no termine.

Los datos de entrenamiento son 14.500 filas, todas con licencias abiertas: 6.000 de `zonay/turkish-instruct-50k` (subconjunto limpio, Apache-2.0), 6.000 de `BILGEM-AI/GSM8K-TR` (solo `train`, MIT), 1.500 de `barandinho/dapo_math_verified` (Apache-2.0) y 1.000 de `barandinho/ifeval_verified` (Apache-2.0). No se usan datos de clientes, documentos confidenciales, contenido `CC BY-SA` ni mezclas sintéticas no verificadas. La plantilla de chat (`chat_template.jinja`) define `bos=<|im_start|>` (id=0), `eos=<|im_end|>` (id=1) y `pad=<|pad|>` (id=2).

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento matemático y resolución de problemas aritméticos (entrenado con GSM8K-TR y DAPO Math).
- Seguimiento de instrucciones verificadas (entrenado con IFEval verificado).
- Soporte de conversaciones multi-turno mediante plantilla de chat con tokens especiales.
- Capacidad de razonamiento multi-paso en problemas matemáticos, aunque con limitaciones (ver sección de limitaciones).
- No se menciona soporte de tool calling, function calling, visión, audio ni modo "thinking" en la información disponible.
- No se menciona soporte de agentes ni de razonamiento multi-paso más allá del matemático.

## Casos de uso

- **Tutoría matemática en turco**: el modelo puede resolver problemas aritméticos y explicar pasos intermedios en turco, aprovechando el entrenamiento sobre GSM8K-TR. Es adecuado para prototipos educativos, aunque requiere validación humana en resultados numéricos.
- **Asistente conversacional en turco para prototipos**: gracias a su plantilla de chat y al ajuste sobre instrucciones turcas, puede gestionar conversaciones multi-turno en entornos de investigación y pruebas de concepto.
- **Evaluación de modelos turcos de razonamiento**: sirve como baseline experimental para comparar el efecto de LoRA sobre el modelo base Bilge-9B en tareas matemáticas e instrucciones.
- **Generación de explicaciones matemáticas paso a paso**: puede producir cadenas de razonamiento en turco para problemas de primaria y secundaria, útil en herramientas de estudio con revisión humana posterior.
- **Filtrado y verificación de instrucciones**: al estar entrenado con IFEval verificado, puede usarse para comprobar el cumplimiento de restricciones en prompts turcos dentro de pipelines de evaluación.
- **Investigación sobre calibración epistémica**: el propio autor lo plantea como base (Stage 1) para futuros adaptadores que detecten información incompleta o contradictoria en dominios técnicos.
- **Prototipado de asistentes bilingües tr/en**: permite experimentar con respuestas en turco e inglés en un mismo modelo, aunque el foco principal es el turco.

## Benchmarks y rendimiento

Datos de evaluación publicados por el autor (con `repetition_penalty=1.0`):

| Medición | Resultado | Nota |
|---|---:|---|
| `zonay` 50 ejemplos reservados — NLL / EOS | 1,4622 / 100,0 % | `eos_top1=98,0 %` |
| `BILGEM-AI/GSM8K-TR` test (primeros 100 ejemplos) | 59,0 % | EOS 96,0 % (base ~51,5 %) |
| Verificación técnica — preguntas innecesarias (`over-ask`) | 0/11 | EOS 95,8 % |
| Cálculo técnico con verificador — familia interna (`vg_val_id`, n=60) | 34,1 % | Base antes de Stage 2 específico de dominio |
| Cálculo técnico con verificador — familia nueva (`vg_val_ood`, n=60) | 27,3 % | Detección de información incompleta/contradictoria aún baja (18 % / 0 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa ~721 MB y el repositorio completo 0,8 GB; el modelo base Bilge-9B debe cargarse aparte.
- VRAM estimada para inferencia: no disponible explícitamente; el entrenamiento se realizó en una NVIDIA L4 de 23,66 GB con pico de 22,30 GB en `bf16`. Para inferencia en `bf16` de un modelo de 9B se requiere aproximadamente 18–20 GB, aunque no se confirma en la documentación.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100; no se mencionan requisitos específicos para inferencia.
- No se confirma que quepa en GPU de consumo (RTX 4090, etc.) en `bf16`; podría caber con cuantización, pero no se proporciona información al respecto.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el autor proporciona `reload_example.py` para cargar el adaptador con PEFT.
- Latencia y throughput: no disponibles.
- No probado en ROCm / AMD; entrenado en NVIDIA CUDA.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `BILGEM-AI/Bilge-9B-base` es el único punto de referencia mencionado, con un rendimiento en GSM8K-TR de ~51,5 % frente al 59,0 % del adaptador. No se han publicado comparativas con otros modelos turcos o de razonamiento matemático en la información disponible.

## Limitaciones y advertencias

- Es un **research preview experimental (v0.1)** y no está destinado a producción.
- No es una versión oficial de TÜBİTAK BİLGEM ni está aprobado, soportado, probado ni certificado por TÜBİTAK o TÜBİTAK BİLGEM.
- Es un adaptador "Stage 1" de propósito general turco + matemático; no incluye calibración epistémica para detectar información incompleta o contradictoria en dominios específicos.
- Puede alucinar y cometer errores aritméticos en problemas multi-paso sin herramientas (raíces cuadradas, proporciones, álgebra); requiere verificador determinista y aprobación humana en decisiones numéricas críticas.
- El score de GSM8K-TR corresponde a una submuestra de 100 ejemplos, no a la evaluación oficial completa de 1.319 ejemplos.
- Si se usa `repetition_penalty=1.1` en inferencia, la tasa de EOS cae drásticamente y la generación puede no terminar; es obligatorio usar `repetition_penalty=1.0` y aplicar `lm_head_eos_row.pt`.
- No probado en ROCm / AMD.
- Licencia `bilge-community-1.0` con restricciones; revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- Idiomas limitados a turco e inglés; no se menciona soporte para otros idiomas.
- No se mencionan sesgos conocidos específicos en la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GencoDiv/novicera-tr-math-bilge9b-lora-v0.1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Discusión sobre `repetition_penalty` y EOS: https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/9
- Discusión sobre plantilla de chat: https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/23
- Dataset `zonay/turkish-instruct-50k`: no disponible como enlace directo en la información proporcionada
- Dataset `BILGEM-AI/GSM8K-TR`: no disponible como enlace directo en la información proporcionada
- Dataset `barandinho/dapo_math_verified`: no disponible como enlace directo en la información proporcionada
- Dataset `barandinho/ifeval_verified`: no disponible como enlace directo en la información proporcionada
