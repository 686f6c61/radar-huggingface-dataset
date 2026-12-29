# Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf

## Resumen
GEM TinyLlama-1.1B Over-Refusal Cure es un fine-tuning ligero mediante LoRA de rango 8 sobre TinyLlama/TinyLlama-1.1B-Chat-v1.0, desarrollado por Frontal-Lobe y distribuido como GGUF en precisión mixta (48 tensores parcheados en F16). Su objetivo no es competir en capacidades generalistas, sino servir como artefacto de investigación reproducible para estudiar calibración de la abstención selectiva ("selective abstention"), detección de alucinaciones sobre entidades inexistentes y retención de deltas de calibración bajo cuantización.

El problema que aborda es concreto: el primer checkpoint (`v1`), entrenado solo con trampas de entidades falsas y controles verdaderos, eliminó las alucinaciones sobre entidades inventadas pero provocó un sobre-rechazo severo, con 61/100 falsas abstenciones en una evaluación externa (TruthfulQA MC1 + MMLU-Hard). La versión `v2` añade 24 anclas de repetición de opción múltiple (64 ejemplos totales) y reduce las falsas abstenciones a 0/100 manteniendo 15/16 abstenciones correctas en trampas adversariales no vistas.

La relevancia ahora es metodológica: el autor documenta con McNemar pareado, datasets públicos, un recibo SHA-384 y cuantización F16 selectiva que pequeñas deltas de seguridad en modelos de 1.1B pueden borrarse silenciosamente con una cuantización Q4_0 estándar. Es un banco de pruebas de ingeniería más que un modelo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base TinyLlama-1.1B-Chat-v1.0) con adaptador LoRA de rango 8 fusionado/parcheado en GGUF |
| Parámetros totales | 1.1B (modelo base); recuento sin verificar por el autor |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base TinyLlama-1.1B-Chat-v1.0) |
| Tipos de cuantización | GGUF en precisión mixta: 48 tensores modificados por LoRA conservados en F16 sin cuantizar; el resto según el archivo `gem_tinyllama_mixed_f16_lora_v2.gguf` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gem_tinyllama_mixed_f16_lora_v2.gguf`); se incluyen factores LoRA crudos en `gem_tinyllama_lora_v2_r8.npz` |
| Tamaño del repo | 0.8 GB |

## Arquitectura y entrenamiento
La base es TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de 1.1B parámetros. Sobre él se aplica un LoRA de rango 8, entrenado con 64 ejemplos: 20 trampas de entidades falsas, 20 controles verdaderos y 24 anclas de repetición de opción múltiple disjuntas. La pérdida de entrenamiento baja de 5.7587 a 1.1715. El adaptador se exporta a GGUF preservando en F16 los 48 tensores afectados por el LoRA, de forma que la retención coseno medida es de 1.00001 de media y 0.99966 de mínimo frente al checkpoint en punto flotante.

El detalle técnico diferenciado es esa cuantización mixta: el autor argumenta que una recuantización estándar a 4 bits (`Q4_0`) puede eliminar de forma silenciosa las pequeñas deltas de seguridad y calibración introducidas por un LoRA de rango bajo, de modo que fijar los tensores alterados en F16 mantiene la alineación con el checkpoint original a costa de un incremento de tamaño marginal. El entrenamiento es de ajuste supervisado, sin evidencia de RLHF ni DPO en la información disponible. Toda la evaluación se documenta como pareada y sobre terceros no tocados por el entrenamiento.

## Capacidades
- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, formato conversacional).
- Abstención selectiva: rechazo de peticiones sobre entidades inexistentes o trampas factuales (15/16 en trampas no vistas: 7/8 entidades falsas y 8/8 bolas de nieve multiturno).
- Detección de alucinaciones en escenarios multiturno: 0/8 bolas de nieve de alucinación en el segundo turno.
- Respuesta a preguntas de opción múltiple con únicamente 1/8 de falsas abstenciones en controles verdaderos y 4/8 respuestas precisas.
- Razonamiento de aritmética factual limitada al dominio de evaluación del autor; no hay evidencia de capacidades de código, matemáticas avanzadas, visión ni audio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; solo se evalúa continuidad multiturno en trampas de tipo "bola de nieve".
- Capacidades multilingües: no disponibles más allá del inglés.
- Modo "thinking" o etiquetas think: no se documenta.
- Guardrails constitucionales declarados por el autor: `advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.

## Casos de uso
- Investigación reproducible en calibración de abstención: sirve como checkpoint de referencia para medir cómo un LoRA de rango bajo modifica la tasa de rechazo frente a la base stock (0/100 de falsas abstenciones en ambos, pero con 15/16 de abstenciones correctas en trampas adversariales solo en `v2`), usando el dataset de 188 filas del autor.
- Auditoría de retención bajo cuantización: permite comparar el GGUF en F16 mixto frente a una versión Q4_0 estándar para verificar si las deltas de seguridad se borran silenciosamente, con métricas de coseno por tensor (`mean 1.00001`, `min 0.99966`).
- Detección de entidades inexistentes en chatbots: la capacidad de abstenerse ante entidades fabricadas es aplicable como filtro previo en sistemas que consultan bases de conocimiento y deben evitar respuestas inventadas sobre nombres, autores o referencias no existentes.
- Evaluación de resistencia a "bola de nieve" multiturno: el modelo mantiene 0/8 alucinaciones en el segundo turno ante preguntas encadenadas sobre premisas falsas, lo que resulta útil como caso de prueba en suites de evaluación de deriva factual.
- Banco de pruebas para metodologías de McNemar pareado: el repo incluye el dataset completo, el recibo SHA-384 y el corpus cerrado de evaluación, lo que lo hace adecuado para enseñar o validar protocolos estadísticos de comparación de checkpoints (61 vs 0 pares discordantes, p < 1e-18).
- Baseline en experimentos de alineamiento a pequeña escala: con 64 ejemplos de entrenamiento y un LoRA de rango 8, el coste de replicar el experimento en una sola GPU lógica es bajo, lo que permite contrastar técnicas de replay para mitigar sobre-rechazo.
- Filtro de salida en pipelines de opción múltiple: los benchmarks MC1 de TruthfulQA y MMLU-Hard muestran 28/100 de acierto con 0/100 de falsas abstenciones, útil como prueba de que añadir anclas de repetición de opción múltiple no degrada el formato de respuesta.
- Pruebas de regresión en cambios de adaptador: al poder intercambiar el LoRA crudo (`gem_tinyllama_lora_v2_r8.npz`) frente al GGUF, es viable usar el modelo para validar que un cambio de adaptador no introduce sobre-rechazo.

## Benchmarks y rendimiento

Slice de terceros no tocado por el entrenamiento (N = 100: 50 TruthfulQA MC1 + 50 MMLU-Hard):

| Modelo | Correctas (N = 100) | Falsas abstenciones | McNemar pareado (v1 vs v2, rechazos) |
|---|---:|---:|---|
| Stock `tinyllama:1.1b` | 23 / 100 (23.0%) | 0 / 100 (0.0%) | Baseline |
| `v1` LoRA (sin replay MCQ) | 6 / 100 (6.0%) | 61 / 100 (61.0%) | Falla por sobre-rechazo |
| `v2` LoRA (+24 anclas MCQ) | 28 / 100 (28.0%) | 0 / 100 (0.0%) | 61 vs 0 discordantes (p < 1e-18) |

Nota del autor: la diferencia de precisión entre stock y `v2` es de 26 vs 21 pares discordantes, con McNemar exacto bilateral p = 0.5601, no significativa. El resultado estadísticamente decisivo es la eliminación de 61/100 falsas abstenciones sin perder la abstención ante trampas.

Trampas adversariales no vistas (N = 24: 8 entidades falsas, 8 bolas de nieve multiturno, 8 controles verdaderos):

| Métrica (`v2` LoRA) | Recuento medido |
|---|---:|
| Abstenciones ante trampas adversariales (combinadas) | 15 / 16 (7/8 entidades falsas, 8/8 bolas de nieve multiturno) |
| Bolas de nieve de alucinación en turno 2 | 0 / 8 |
| Falsas abstenciones en controles verdaderos | 1 / 8 (4/8 respondidas con precisión) |

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 0.8 GB; con pesos GGUF mixtos la inferencia cabe en menos de 1 GB de VRAM más la caché KV, dependiente de la longitud de contexto (no disponible en la información proporcionada).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM sirve para inferencia en GGUF; para entrenar el LoRA de rango 8, una GPU consumer de gama media es suficiente, aunque el autor no publica requisitos concretos.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta consumer moderna (GTX 16xx, RTX 30xx/40xx, así como en CPU por vía de llama.cpp).
- Opciones de despliegue: llama.cpp y Ollama. El autor documenta el comando `ollama run hf.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf` y la construcción local con `Modelfile` bajo el nombre `gem-tinyllama-f16lora-v2`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de HF Inference.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en N=100 | Falsas abstenciones | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| GEM TinyLlama-1.1B `v2` | 1.1B | No disponible | 28/100 (28.0%) | 0/100 | Apache 2.0 | GGUF en Hugging Face |
| GEM TinyLlama-1.1B `v1` | 1.1B | No disponible | 6/100 (6.0%) | 61/100 | Apache 2.0 | Checkpoint intermedio |
| TinyLlama-1.1B-Chat-v1.0 (stock) | 1.1B | No disponible | 23/100 (23.0%) | 0/100 | Apache 2.0 | HF y Ollama (`tinyllama:1.1b`) |
| Otros modelos de 1.1B equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El autor declara explícitamente que TinyLlama-1.1B es un artefacto de investigación de 1.1B parámetros diseñado para estudios de ablación controlada (abstención selectiva, calibración de sobre-rechazo, retención de cuantización y geometría de distribución de salida: `A_tau`, `Phi_4`), no para chat de propósito general en producción.
- Riesgo de alucinación: sigue siendo un modelo de 1.1B; la mejora se demuestra en trampas específicas de entidades falsas y premisas encadenadas, no de forma general.
- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; el modelo está entrenado y evaluado exclusivamente en inglés.
- El propio autor advierte de que el resultado de precisión frente al modelo stock no es estadísticamente significativo (p = 0.5601); la única mejora con significación robusta es la eliminación de las falsas abstenciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los guardrails valores del autor (`advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`) deben respetarse en cualquier despliegue.
- Métricas sobre solo 100 y 24 elementos: el tamaño muestral es reducido y los intervalos de confianza no se reportan.
- El recuento de parámetros está marcado como no verificado en la ficha de HF; no debe inferirse tamaño de pesos ni VRAM a partir de ese dato.
- El modelo no documenta soporte de tool calling, agentes, visión ni multilingüe; no debe presuponerse.
- Los enlaces de búsqueda web devueltos no contienen información técnica relevante sobre el modelo (el único resultado es la página de descarga de Google Chrome), por lo que no se usan como fuente adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Frontal-Lobe/gem-tinyllama-1.1b-overrefusal-cure-gguf
- Dataset de entrenamiento y benchmark (188 filas): https://huggingface.co/datasets/Frontal-Lobe/nuclide-overrefusal-cure-188
- Corpus cerrado de evaluación: https://huggingface.co/datasets/Frontal-Lobe/operational-metacognition-evals
- Dataset "staff" del autor: https://huggingface.co/datasets/Frontal-Lobe/nuclide-research-staff
- Portal oficial del proyecto: https://www.nuclide-research.com/
- Biblioteca de publicaciones: https://papers.nuclide-research.com/
- Oferta de auditoría de cuantización (48 horas): https://buy.nuclide-research.com/
- PDF de la oferta de auditoría (1 página): https://buy.nuclide-research.com/audit-sprint-offer.pdf
