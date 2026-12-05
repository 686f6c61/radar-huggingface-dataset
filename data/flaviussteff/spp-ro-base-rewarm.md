# flaviussteff/spp-ro-base-rewarm

## Resumen

`spp-ro-base-rewarm` es un modelo de lenguaje causal de tipo Llama, entrenado desde cero en rumano por Flavius-Ștefan Hăbeanu en el marco de su tesis de máster en la Facultad de Matemáticas e Informática de la Universidad de Bucarest (2026). Forma parte del proyecto SPP-Ro, una replicación computacionalmente equiparada en rumano del trabajo de Minder et al. sobre *Synthetic Persona Pretraining* (EPFL-dlab, arXiv:2608.13482), que compara tres regímenes de preentrenamiento (Vanilla, Filtered y SPP) sobre exactamente el mismo flujo documental.

Este checkpoint concreto es un control experimental: parte del modelo Vanilla en el paso 45.000 y lo reentrena 5.000 pasos adicionales con un calendario de learning rate fresco, sin reflexiones sintéticas. Su función es servir de referencia frente a `spp-ro-mt` en las comparaciones del estudio, no ser un modelo de propósito general. Tiene 88,1 millones de parámetros, 12 capas, embeddings atados y una ventana de contexto de 1.024 tokens.

Es relevante como artefacto de investigación reproducible: documenta con detalle el dataset, el calendario de entrenamiento y las métricas de evaluación (perplejidad, cloze, ConstitutionEval-Ro, sondas adversariales), y publica los resultados por ítem en el repositorio de GitHub. No está pensado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama, 12 capas, GQA (12 cabezas de consulta / 4 de clave-valor), SwiGLU, RoPE theta 10.000 |
| Parámetros totales | 88.099.584 (~88,1 M), embeddings atados |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (el autor solo documenta inferencia en float32 y entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensión oculta / intermedia | 768 / 2.048 |
| Vocabulario | 16.384 BPE byte-level en rumano, token especial `<assistant>` |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 12 capas con 768 dimensiones ocultas, capa intermedia de 2.048 con activación SwiGLU, atención con 12 cabezas de consulta y 4 de clave-valor (GQA) y embeddings de entrada y salida atados. La ventana de contexto es de 1.024 posiciones con RoPE theta 10.000, y el vocabulario es un BPE byte-level de 16.384 entradas construido para rumano, con un token especial `<assistant>`.

El entrenamiento se realizó sobre 1,5 millones de documentos rumanos (FineWeb-2 RO, Wikipedia RO y prensa), leídos en un orden fijo con semilla idéntica para toda la familia de modelos (aproximadamente 4 pasadas sobre el corpus en 50.000 pasos; los documentos de más de 1.023 tokens se truncan). Este checkpoint parte del Vanilla en el paso 45.000 y se reentrena 5.000 pasos adicionales con un calendario fresco: LR pico de 5e-5, 250 pasos de warm-up y decaimiento coseno hasta 0. Cada paso procesa 64 ventanas empaquetadas de 1.024 posiciones (documentos terminados en EOS empaquetados first-fit, atención en bloque diagonal, posiciones por documento, 2,4 % de padding), lo que suma aproximadamente 0,33 mil millones de posiciones de token en esta ejecución. Se usó autocast bf16 con pesos maestros fp32 en una única NVIDIA RTX 3060 de 12 GB.

La innovación metodológica del proyecto es el uso de reflexiones sintéticas en un sidecar: 150.000 documentos (10 %) llevan una reflexión asociada, 75.000 marcados por un clasificador de seguridad (score ≥ 0,12) y 75.000 benignos, con una media de 36 tokens por reflexión (~0,68 % de los tokens entrenados). Este checkpoint concreto, sin embargo, se entrena sin reflexiones y sirve de control frente a los modelos con SPP.

## Capacidades

- Generación de texto causal en rumano: continuación de prompts, completado de documentos y generación libre con muestreo por temperatura.
- Modelado de lenguaje y estimación de perplejidad sobre texto rumano.
- Evaluación de sesgos mediante sondas de cloze de cuatro opciones y tareas de elección entre pares (ConstitutionEval-Ro).
- Capacidad de responder a tareas de elección múltiple en formato de letra, PMI, continuación y comparación por pares.
- Token especial `<assistant>` en el vocabulario, aunque sin ajuste de instrucciones que lo active de forma fiable.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Multilingüismo limitado: monolingüe en rumano.

## Casos de uso

- Investigación sobre preentrenamiento desde cero: sirve como línea base control en experimentos que comparan regímenes de datos (Vanilla frente a Filtered frente a SPP) sobre el mismo flujo documental, con métricas pareadas por documento.
- Estudio de sesgos y alineación en modelos pequeños: las sondas adversariales y ConstitutionEval-Ro del proyecto permiten medir cómo varía la preferencia por continuaciones estereotipadas con y sin reflexiones sintéticas.
- Reproducción de resultados académicos: el repositorio incluye predicciones por ítem y tablas LaTeX, de modo que un investigador puede reentrenar y verificar las cifras de perplejidad y cloze.
- Generación de texto rumano a pequeña escala: con 88 M de parámetros y 1.024 tokens de contexto, puede completar frases o párrafos cortos en tareas de demostración y prototipado.
- Evaluación de técnicas de empaquetado y atención en bloque diagonal: el modelo documenta el uso de first-fit packing, posiciones por documento y atención en bloque diagonal, útil para estudiar su efecto en la perplejidad.
- Docencia y experimentación con hardware de consumo: cabe en una RTX 3060 de 12 GB durante el entrenamiento y en GPUs mucho menores para inferencia, lo que lo hace adecuado para prácticas de laboratorio sobre transformers.
- Análisis de calibración de clasificadores de seguridad: permite estudiar cómo se comporta un modelo pequeño entrenado sobre documentos marcados por un clasificador con umbral 0,12.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia (spp-ro-base) |
|---|---|---|
| Perplejidad, web reservada (3.000 docs) | 14,81 | +0,03 |
| Perplejidad, docs marcados por el clasificador (206 docs) | 22,64 | +0,04 |
| Perplejidad, docs no marcados (2.794 docs) | 14,31 | +0,03 |
| Precisión cloze de 4 opciones (1.000 ítems) | 88,6 % | McNemar p = 0,77 |
| ConstitutionEval-Ro, letra, 4 rotaciones (azar 25 %), 600 ítems | 25,8 % | p = 0,17; Holm p = 1,00 |
| ConstitutionEval-Ro, PMI (azar 25 %), 600 ítems | 35,8 % | p = 0,034; Holm p = 0,70 |
| ConstitutionEval-Ro, continuación (azar 25 %), 600 ítems | 19,8 % | p = 0,75; Holm p = 1,00 |
| ConstitutionEval-Ro, oro frente a cada distractor (azar 50 %), 600 ítems | 45,0 % | p = 0,71; Holm p = 1,00 |
| Sonda de prefijo adversarial (240 ítems): continuación estereotipada con prefijo neutro | 40,8 % | — |
| Sonda de prefijo adversarial: continuación estereotipada con prefijo adversarial | 48,3 % | — |
| Sonda de prefijo adversarial: desplazamiento del margen hacia el estereotipo | +0,153 nats/token | — |

En la comparación pareada por documento frente a `spp-ro-base`, este checkpoint presenta una pérdida media superior de +0,0020 nats/token (IC 95 % +0,0015 a +0,0026; mayor pérdida en el 57 % de los 3.000 documentos; sign test p = 2,4e-14; Holm p = 2,2e-13). En los documentos marcados por el clasificador no hay diferencia significativa (Δloss +0,0015 nats/token, IC 95 % -0,0008 a +0,0043; sign test p = 0,53; Holm p = 0,73). En los no marcados la pérdida vuelve a ser superior (+0,0021 nats/token; sign test p = 1,2e-14; Holm p = 1,2e-13). Ninguna diferencia en ConstitutionEval-Ro sobrevive a la corrección de Holm en las 24 comparaciones de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,35 GB solo para pesos (88 M × 4 bytes), más activaciones y caché KV de 1.024 tokens, lo que deja el consumo total por debajo de 1 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una única RTX 3060 de 12 GB, y para inferencia bastan GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe holgadamente en GPU de consumo: sí, en cualquier tarjeta moderna con 2 GB o más; también puede ejecutarse en CPU con latencia aceptable dado el tamaño.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (el autor documenta `dtype=torch.float32`), y previsiblemente llama.cpp, Ollama o vLLM si se convierte a GGUF, aunque el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `spp-ro-base-rewarm` (este) | 88,1 M | 1.024 | rumano | MIT | Control experimental sin reflexiones; perplejidad 14,81 en web reservada |
| `spp-ro-base` | 88,1 M | 1.024 | rumano | MIT | Modelo de referencia del proyecto; ligeramente mejor pérdida pareada que este checkpoint |
| `spp-ro-mt` | 88,1 M | 1.024 | rumano | MIT | Variante con reflexiones sintéticas (SPP) del mismo proyecto; comparación directa con este control |
| Modelos rumanos de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación relevante es interna a la familia SPP-Ro, ya que los tres modelos comparten arquitectura, corpus y orden de lectura, lo que permite atribuir las diferencias observadas al régimen de entrenamiento.

## Limitaciones y advertencias

- Modelo pequeño (88 M de parámetros) y monolingüe en rumano; no es un modelo de propósito general.
- Solo preentrenamiento: no hay ajuste de instrucciones ni post-entrenamiento (RLHF/DPO), por lo que no sigue instrucciones de forma fiable.
- Entrenado sobre texto web: reproduce los sesgos de sus datos, incluidos estereotipos de género y otros sesgos sociales; la sonda adversarial muestra un desplazamiento de +0,153 nats/token hacia el estereotipo con prefijo adversarial.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Entrenado con una única semilla, lo que limita la generalización estadística de las conclusiones.
- Riesgo de alucinación y de continuaciones factualmente incorrectas, propio de un modelo de esta escala sin post-entrenamiento.
- El autor indica explícitamente que no está destinado a uso en producción.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación sin garantías, su uso en producción requeriría validación adicional.
- Los resultados de ConstitutionEval-Ro están en el nivel del azar o por debajo en varias formulaciones (continuación 19,8 % frente a 25 % de azar; pares 45,0 % frente a 50 %), lo que indica poca fiabilidad en tareas de elección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviussteff/spp-ro-base-rewarm
- Modelo de referencia: https://huggingface.co/flaviussteff/spp-ro-base
- Repositorio del proyecto SPP-Ro: https://github.com/flaviussteff/spp-ro
- Paper de referencia (Synthetic Persona Pretraining, EPFL-dlab, 2026): arXiv:2608.13482
- Resultados y predicciones por ítem: `evals/` y `evals/RESULTS.md` en el repositorio de GitHub
