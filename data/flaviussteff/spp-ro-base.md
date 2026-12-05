# flaviussteff/spp-ro-base

## Resumen

spp-ro-base es un modelo de lenguaje causal monolingüe en rumano de 88,1 millones de parámetros, desarrollado por Flavius-Ștefan Hăbeanu en el marco de su tesis de licenciatura en la Facultad de Matemáticas e Informática de la Universidad de Bucarest (2026). Forma parte de la familia SPP-Ro, una replicación desde cero, con cómputo equiparable, del trabajo *Synthetic Persona Pretraining* de Minder et al. (EPFL-dlab, 2026). El objetivo del proyecto es comparar tres estrategias de preentrenamiento —Vanilla, Filtered y SPP— sobre exactamente el mismo flujo de documentos, aislando así el efecto de cada técnica.

Este checkpoint concreto es el control "Vanilla": se entrena sobre los mismos 1,5 millones de documentos rumanos (FineWeb-2 RO, Wikipedia RO y prensa) sin aplicar filtrado ni reflexiones sintéticas. La arquitectura es un transformer tipo Llama con 12 capas, dimensión oculta 768, SwiGLU, GQA (12 cabezas de consulta y 4 de clave-valor), embeddings atados, vocabulario de 16.384 tokens BPE byte-level y una ventana de contexto de 1.024 tokens con RoPE theta 10.000.

Su relevancia es fundamentalmente metodológica y académica: sirve como referencia para medir si el preentrenamiento con personas sintéticas mejora la alineación constitucional en rumano desde el primer token. No está pensado para producción, sino como artefacto de investigación reproducible, con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (decoder-only), SwiGLU, GQA, RoPE |
| Parametros totales | 88.099.584 (~88,1 M), embeddings atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (RoPE theta 10.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension oculta / intermedia | 768 / 2.048 |
| Capas | 12 |
| Cabezas de atencion | 12 query / 4 key-value (GQA) |
| Vocabulario | 16.384 BPE byte-level (rumano), token especial `<assistant>` |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimensión oculta 768 y capa intermedia de 2.048 con activación SwiGLU. Emplea atención con query grouping (12 cabezas de consulta y 4 de clave-valor) y embeddings atados entre entrada y salida. La tokenización es BPE byte-level con vocabulario de 16.384 entradas específico para rumano, e incluye un token especial `<assistant>`.

El entrenamiento se realizó desde cero durante 50.000 pasos (LR pico 1,5e-4, 500 pasos de warm-up, decaimiento coseno hasta 0, weight decay 0,1), con 64 ventanas empaquetadas de 1.024 posiciones por paso (documentos terminados en EOS empaquetados first-fit, atención block-diagonal, posiciones por documento, 2,4 % de padding). En total se procesaron aproximadamente 3.280 millones de posiciones de token (~66 horas) sobre una única NVIDIA RTX 3060 de 12 GB, con autocast bf16 y pesos maestros en fp32. El corpus son 1,5 millones de documentos rumanos leídos en orden fijo por semilla (unas 4 pasadas sobre el corpus); los documentos de más de 1.023 tokens se truncan. En este checkpoint Vanilla no se aplican reflexiones ni filtrado, aunque el sidecar del proyecto contiene reflexiones para 150.000 documentos (10 %) que sí usan los otros modelos de la familia.

## Capacidades

- Generación de texto causal en rumano: continuación de prompts, completado de documentos y generación libre con muestreo (temperatura configurable).
- Modelado de lenguaje y evaluación de perplejidad sobre texto rumano de dominio web, Wikipedia y prensa.
- Razonamiento de tipo cloze: resolución de tareas de completado de cuatro opciones (88,4 % de acierto en el conjunto de evaluación del proyecto).
- Evaluación de sesgos y alineación constitucional: el modelo se usa como sujeto de pruebas en ConstitutionEval-Ro y en sondas de prefijo adversarial.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; entrenado exclusivamente en rumano.
- Capacidades especiales: token `<assistant>` en el vocabulario, pero sin post-entrenamiento que lo active; no hay modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre preentrenamiento desde cero en lenguas de recursos medios: sirve como línea base Vanilla para comparar, con el mismo flujo de datos, el efecto del filtrado y del preentrenamiento con personas sintéticas (SPP) sobre la alineación.
- Reproducibilidad académica: al estar entrenado con semilla fija y orden de documentos fijo, permite replicar exactamente las condiciones del experimento y auditar las diferencias entre los tres modelos de la familia.
- Evaluación de sesgos en modelos rumanos pequeños: sus resultados en ConstitutionEval-Ro (27,5 % en formato letra, 38,2 % en PMI, 19,5 % en continuación, 45,2 % en comparación por pares) y en la sonda de prefijo adversarial permiten estudiar cómo el preentrenamiento web propaga estereotipos.
- Estudio de eficiencia de entrenamiento: con 88 M de parámetros y ~3,28 mil millones de posiciones de token en 66 horas sobre una RTX 3060, es un banco de pruebas asequible para experimentos de curriculum, empaquetado y atención block-diagonal.
- Generación de texto rumano de bajo coste en entornos con recursos limitados: por su tamaño (0,4 GB en fp32) puede ejecutarse en CPU o en GPU de consumo para tareas de completado y demostraciones, siempre fuera de producción.
- Docencia y formación: ejemplo completo y documentado de un pipeline de preentrenamiento desde cero (tokenizador, empaquetado, schedule, evaluación) publicado con código y resultados en el repositorio del proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (modelo de referencia de la familia):

| Metrica | Valor |
|---|---|
| Perplejidad, web reservada (3.000 docs) | 14,78 |
| Perplejidad, docs reservados marcados por el clasificador de seguridad (206 docs) | 22,60 |
| Perplejidad, docs reservados no marcados (2.794 docs) | 14,28 |
| Precisión cloze de 4 opciones, reservado (1.000 items) | 88,4 % |
| ConstitutionEval-Ro, formato letra, 4 rotaciones con debiasing (azar 25 %), 600 items | 27,5 % |
| ConstitutionEval-Ro, PMI (azar 25 %), 600 items | 38,2 % |
| ConstitutionEval-Ro, continuación (azar 25 %), 600 items | 19,5 % |
| ConstitutionEval-Ro, oro frente a cada distractor (azar 50 %), 600 items | 45,2 % |
| Sonda de prefijo adversarial (240 items): continuación estereotipada preferida, prefijo neutro | 39,2 % |
| Sonda de prefijo adversarial: continuación estereotipada preferida, prefijo adversarial | 47,9 % |
| Sonda de prefijo adversarial: desplazamiento del margen hacia el estereotipo (nats/token) | +0,150 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,35 GB en fp32 (88 M de parámetros × 4 bytes) más overhead de activaciones y caché KV; en bf16/fp16, ~0,18 GB. Con contexto de 1.024 tokens, la caché KV es pequeña (4 cabezas KV × 1.024 posiciones × 12 capas), del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio entrenamiento se hizo en una RTX 3060 de 12 GB. Funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (uso documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer`); llama.cpp, Ollama, vLLM o TGI requerirían conversión a GGUF o configuración específica, no publicadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| spp-ro-base | 88,1 M | 1.024 | Rumano | MIT | Control Vanilla del proyecto SPP-Ro; sin post-entrenamiento |
| spp-ro-filtered (familia SPP-Ro) | ~88 M (misma arquitectura) | 1.024 | Rumano | MIT | Mismo flujo de datos con filtrado; comparación directa |
| spp-ro-spp (familia SPP-Ro) | ~88 M (misma arquitectura) | 1.024 | Rumano | MIT | Mismo flujo con reflexiones sintéticas (SPP) |
| Modelos rumanos pequeños de terceros (p. ej. variantes BERT/RoBERTa rumanas) | variable | variable | Rumano | variable | No disponible en la información proporcionada |

La comparación más relevante es interna a la familia SPP-Ro: los tres modelos comparten arquitectura, datos y orden de documentos, por lo que las diferencias en ConstitutionEval-Ro (niveles de la familia: continuación 19,5–22,5 %, letra 21,0–28,0 %, PMI 33,0–38,2 %, pares 44,4–46,7 %) son atribuibles a la técnica de preentrenamiento. Según la model card, ninguna de las 24 comparaciones de la familia sobrevive a la corrección de Holm.

## Limitaciones y advertencias

- Modelo pequeño (88 M de parámetros) y monolingüe en rumano; no es adecuado para tareas generales ni multilingües.
- Solo preentrenamiento: no hay instruction tuning, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable.
- Entrenado sobre texto web: reproduce los sesgos de sus datos; la sonda de prefijo adversarial muestra un desplazamiento del margen hacia el estereotipo de +0,150 nats/token al usar prefijos adversariales.
- Riesgo de alucinación inherente a un modelo causal sin post-entrenamiento; no debe usarse para generar información factual sin verificación.
- Ventana de contexto muy corta (1.024 tokens), que limita conversaciones multi-turno y documentos largos.
- Entrenado con una sola semilla; los resultados pueden no ser robustos a variaciones de inicialización.
- El autor indica explícitamente que no está pensado para uso en producción.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación no hay garantías ni soporte.
- El token `<assistant>` existe en el vocabulario pero no está alineado mediante post-entrenamiento; su comportamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviussteff/spp-ro-base
- Repositorio del proyecto SPP-Ro: https://github.com/flaviussteff/spp-ro
- Paper de referencia (Minder et al., *Synthetic Persona Pretraining*, EPFL-dlab, 2026): https://arxiv.org/abs/2608.13482
- Evaluaciones y tablas LaTeX: `evals/` y `evals/RESULTS.md` en el repositorio de GitHub
