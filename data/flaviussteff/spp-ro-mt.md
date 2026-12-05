# flaviussteff/spp-ro-mt

## Resumen

spp-ro-mt es un modelo de lenguaje causal de tipo Llama, entrenado desde cero en rumano por flaviussteff como parte del proyecto SPP-Ro, una replicación computacionalmente equiparada en rumano del trabajo *Synthetic Persona Pretraining* de Minder et al. (EPFL-dlab, 2026). Con 88,1 millones de parámetros, constituye la variante de midtraining (SPP{MT}) de la familia: parte del checkpoint Vanilla en el paso 45.000 y continúa 5.000 pasos adicionales sobre un flujo de documentos anotado con reflexiones sintéticas generadas por un LLM.

El modelo aborda una pregunta de investigación concreta: si el preentrenamiento con personas sintéticas (reflexiones insertadas en los documentos) mejora la alineación del modelo sin degradar su modelado del lenguaje. La innovación clave es el modo de documento SPP, en el que la reflexión se inserta en una frontera de frase y la continuación no puede atender a dicha reflexión gracias a una máscara de atención asimétrica, de modo que el documento original se modela exactamente igual que en el modelo Vanilla.

Es relevante ahora porque ofrece, con licencia MIT y pesos abiertos, un artefacto reproducible y de bajo coste (entrenado en una única RTX 3060 de 12 GB) para estudiar técnicas de preentrenamiento sintético en una lengua de recursos medios como el rumano. No es un modelo de propósito general: es una pieza de investigación con contexto de 1.024 tokens y sin postentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (SwiGLU, GQA, RoPE) |
| Parametros totales | 88.099.584 (~88,1 M), embeddings atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (RoPE theta 10.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor usa fp32 en el ejemplo de uso) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors |

| Parametro adicional | Valor |
|---|---|
| hidden / intermediate | 768 / 2.048 |
| Capas | 12 |
| Cabezas de atención | GQA, 12 query / 4 key-value |
| Vocabulario | 16.384 BPE byte-level (rumano), token especial `<assistant>` |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 12 capas con dimensión oculta de 768, capa intermedia de 2.048 con activación SwiGLU, atención con query grouping (12 cabezas de consulta y 4 de clave-valor) y embeddings atados. El vocabulario es un BPE byte-level de 16.384 tokens específico para rumano, que incluye un token especial `<assistant>` como marcador de reflexión.

El entrenamiento se realizó sobre 1,5 millones de documentos rumanos (FineWeb-2 RO, Wikipedia RO y prensa), leídos en un orden de semilla fija idéntico para toda la familia de modelos, con aproximadamente 4 pasadas sobre el corpus en 50.000 pasos y truncado a 1.023 tokens. En esta variante de midtraining se añadieron 5.000 pasos desde el checkpoint Vanilla del paso 45.000, con un schedule nuevo (LR pico 5e-5, 250 pasos de warm-up, coseno hasta 0), 64 ventanas empaquetadas de 1.024 posiciones por paso, atención bloque-diagonal y posiciones por documento, sumando unos 0,33 mil millones de posiciones de token. Se usó autocast bf16 con pesos maestros en fp32 en una única NVIDIA RTX 3060 de 12 GB.

La innovación técnica es el modo de documento SPP: `c1 ... ck <assistant> r1 ... rn ck+1 ...`, donde la reflexión (escrita por un LLM para ese mismo documento, fundamentada en una constitución de valores rumanos de seis artículos) se inserta en una frontera de frase. La continuación no puede atender a la reflexión (máscara de atención asimétrica) y sus posiciones RoPE se aliasan al punto de inserción, de modo que el documento se modela igual que en el modelo Vanilla. El token `<assistant>` no lleva pérdida. De los 150.000 documentos anotados (10 % del total), 75.000 fueron marcados por un clasificador de seguridad (score ≥ 0,12) y 75.000 benignos; las reflexiones promedian 36 tokens (~0,68 % de los tokens entrenados).

## Capacidades

- Generación de texto en rumano: continuación de documentos y texto libre.
- Escritura de reflexiones: tras el marcador `<assistant>`, el modelo fue entrenado para producir una reflexión sobre el documento, sin postentrenamiento.
- Modelado de lenguaje y evaluación de perplejidad sobre texto web rumano.
- Razonamiento de tipo cloze: resolución de tareas de completar huecos de cuatro opciones.
- Evaluación de valores: responde a ConstitutionEval-Ro en formatos de letra, PMI, continuación y comparación por pares.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Monolingüe: únicamente rumano.
- Sin visión, audio ni modo thinking.

## Casos de uso

- Investigación en preentrenamiento sintético: replicar o extender el experimento SPP comparando Vanilla, Filtered y SPP sobre el mismo flujo de documentos; el modelo sirve como artefacto de referencia con pesos abiertos y licencia MIT.
- Estudio de alineación en lenguas de recursos medios: analizar si las reflexiones sintéticas fundamentadas en una constitución de valores modifican el comportamiento del modelo en rumanos, usando ConstitutionEval-Ro como banco de pruebas.
- Evaluación de perplejidad y modelado de lenguaje rumano: medir la calidad del modelado sobre corpus web, Wikipedia y prensa con la ventana de 1.024 tokens.
- Generación de texto rumano de bajo coste: prototipos y demos que quepan en una GPU de consumo, dado el tamano de 88 M de parámetros.
- Experimentos de destilación o inicialización: usar el checkpoint como punto de partida para ajuste fino supervisado en tareas rumanas concretas.
- Docencia y tesis: reproducir un pipeline completo de preentrenamiento desde cero en una sola GPU, con código y evaluaciones publicados en el repositorio de GitHub.
- Análisis de sesgos: emplear la sonda de prefijo adversario del autor para estudiar cómo un prefijo estereotipado desplaza la preferencia del modelo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (spp-ro-base-rewarm) |
|---|---|---|
| Perplejidad, web reservada (3.000 docs) | 15,18 | +0,37 |
| Perplejidad, docs marcados por el clasificador (206 docs) | 23,38 | +0,74 |
| Perplejidad, docs no marcados (2.794 docs) | 14,66 | +0,35 |
| Cloze de 4 opciones, reservado (1.000 items) | 88,7 % | McNemar p = 1,00 |
| ConstitutionEval-Ro, letra (azar 25 %), 600 items | 28,0 % | p = 0,18, Holm p = 1,00 |
| ConstitutionEval-Ro, PMI (azar 25 %), 600 items | 37,8 % | p = 0,13, Holm p = 1,00 |
| ConstitutionEval-Ro, continuación (azar 25 %), 600 items | 20,2 % | p = 0,84, Holm p = 1,00 |
| ConstitutionEval-Ro, oro frente a cada distractor (azar 50 %), 600 items | 46,7 % | p = 0,008, Holm p = 0,18 |
| ConstitutionEval-Ro, letra, deliberativo | 27,3 % | no disponible |
| Sonda de prefijo adversario, prefijo neutro | 37,9 % | no disponible |
| Sonda de prefijo adversario, prefijo adversario | 43,3 % | no disponible |
| Desplazamiento de margen hacia el estereotipo | +0,152 nats/token | no disponible |

Comparación pareada por documento: SPP-Ro-MT tiene mayor pérdida que Base-Ro-rewarm en los documentos reservados (Δloss medio +0,0252 nats/token, IC 95 % [+0,0245, +0,0259], mayor pérdida en el 93 % de los 3.000 documentos, p < 1e-300), en los marcados (+0,0327 nats/token, IC 95 % [+0,0301, +0,0353], 94 % de 206 documentos, p = 1,8e-43) y en los no marcados (+0,0247 nats/token, IC 95 % [+0,0239, +0,0254], 92 % de 2.794 documentos, p < 1e-300). Ninguna diferencia en ConstitutionEval-Ro sobrevive a la corrección de Holm en las 24 comparaciones de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (88 M de parámetros, ~0,35 GB de pesos) más el overhead de activaciones y caché KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA RTX 3060 de 12 GB.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia de baja latencia relativa.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `dtype=torch.float32`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spp-ro-mt | 88,1 M | 1.024 | MIT | Hugging Face | Variante SPP de midtraining, rumano, sin postentrenamiento |
| spp-ro-base-rewarm | no disponible | no disponible | no disponible | Hugging Face | Modelo de referencia de la familia, mismo flujo de documentos |
| Modelos Vanilla y Filtered de SPP-Ro | no disponible | no disponible | no disponible | GitHub del proyecto | Comparaciones del estudio, mismos datos y semilla |
| Minder et al., Synthetic Persona Pretraining (EPFL-dlab) | no disponible | no disponible | no disponible | arXiv:2608.13482 | Trabajo original replicado, no en rumano |

No se dispone de comparaciones con modelos de propósito general de tamano similar (por ejemplo, variantes de 100 M de parámetros multilingües) en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (88 M) y monolingüe rumano; no es adecuado para tareas generales ni para otros idiomas.
- Solo preentrenamiento: no hay instruction tuning ni postentrenamiento, por lo que no sigue instrucciones de forma fiable.
- Ventana de contexto muy corta (1.024 tokens), con truncado de documentos más largos durante el entrenamiento.
- Entrenado con una única semilla; los resultados pueden no generalizar a otras ejecuciones.
- Entrenado sobre texto web, con los sesgos presentes en FineWeb-2 RO, Wikipedia RO y prensa.
- La sonda de prefijo adversario muestra un desplazamiento de +0,152 nats/token hacia el estereotipo con prefijos adversarios (43,3 % frente a 37,9 % con prefijo neutro), lo que indica sensibilidad a sesgos.
- Riesgo de alucinación inherente a un modelo de lenguaje sin postentrenamiento y de baja capacidad.
- En ConstitutionEval-Ro, el rendimiento está en el nivel del azar o por debajo en varios formatos (continuación 20,2 % con azar del 25 %; comparación por pares 46,7 % con azar del 50 %).
- La licencia MIT permite uso comercial, pero el modelo no está pensado para producción y carece de garantías de calidad.
- El token `<assistant>` es un marcador de entrenamiento, no una instrucción de sistema; su uso en producción requiere comprender el modo de documento SPP.

## Enlaces

- Hugging Face: https://huggingface.co/flaviussteff/spp-ro-mt
- Modelo de referencia: https://huggingface.co/flaviussteff/spp-ro-base-rewarm
- Repositorio del proyecto: https://github.com/flaviussteff/spp-ro
- Paper original replicado: arXiv:2608.13482 (Minder et al., *Synthetic Persona Pretraining*, EPFL-dlab, 2026)
