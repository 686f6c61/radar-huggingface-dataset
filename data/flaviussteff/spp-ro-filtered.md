# flaviussteff/spp-ro-filtered

## Resumen

spp-ro-filtered es un modelo de lenguaje causal de tipo transformer, entrenado desde cero en rumano por Flavius-Ștefan Hăbeanu como parte de su tesis de licenciatura en la Facultad de Matemáticas e Informática de la Universidad de Bucarest (2026). Forma parte de la familia SPP-Ro, una replicación computacionalmente equiparada en rumano del trabajo *Synthetic Persona Pretraining* (Minder et al., EPFL-dlab, 2026), que compara tres estrategias de preentrenamiento sobre exactamente el mismo flujo de documentos: Vanilla, Filtered y SPP.

Este modelo concreto es la variante Filtered: los mismos documentos que el modelo base, pero los 75.000 documentos marcados por un clasificador de seguridad permanecen en contexto y se excluyen de la función de pérdida. El objetivo del experimento es medir si filtrar el contenido problemático de la pérdida (sin eliminarlo del contexto) mejora la alineación sin degradar la calidad del modelado del lenguaje.

Con 88,1 millones de parámetros, 12 capas, contexto de 1.024 tokens y un vocabulario de 16.384 tokens BPE a nivel de byte, es un modelo deliberadamente pequeño, monolingüe y solo de preentrenamiento, pensado como artefacto de investigación reproducible (entrenado en una única RTX 3060 de 12 GB) y no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, 12 capas, GQA (12 cabezas query / 4 key-value), SwiGLU, RoPE theta 10.000, embeddings atados |
| Parametros totales | 88.099.584 (~88,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | rumano (ro) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimensión oculta 768 e intermedia 2.048 (SwiGLU), atención con grouped-query attention de 12 cabezas query y 4 key-value, y embeddings atados. El vocabulario es de 16.384 tokens BPE a nivel de byte específico para rumano, con un token especial `<assistant>`. La ventana de contexto es de 1.024 posiciones con RoPE theta 10.000.

El entrenamiento se realizó desde cero sobre 1,5 millones de documentos rumanos (FineWeb-2 RO, Wikipedia RO y prensa), leídos en un orden fijo con semilla idéntica para todos los modelos de la familia (aproximadamente 4 pasadas sobre el corpus en 50.000 pasos; documentos de más de 1.023 tokens truncados). El schedule usó 50.000 pasos, LR pico 1,5e-4, 500 pasos de calentamiento, decaimiento coseno a 0 y weight decay 0,1, con 64 ventanas empaquetadas de 1.024 posiciones por paso (empaquetado first-fit terminado en EOS, atención diagonal por bloques, posiciones por documento, 2,4 % de padding), lo que supone aproximadamente 3.280 millones de posiciones de token en unas 66 horas. Se usó autocast bf16 con pesos maestros fp32 en una única NVIDIA RTX 3060 de 12 GB.

La innovación metodológica es la variante Filtered: 150.000 documentos (10 %) tienen una "reflexión" en el sidecar, de los cuales 75.000 están marcados por un clasificador de seguridad (score ≥ 0,12) y 75.000 son benignos; las reflexiones promedian 36 tokens (~0,68 % de los tokens entrenados). En esta variante, los documentos marcados permanecen en el contexto pero se eliminan de la pérdida. No se aplicó instruction tuning ni post-entrenamiento (sin RLHF/DPO).

## Capacidades

- Generación de texto causal en rumano: continuación de prompts, texto libre y finalización de documentos.
- Modelado del lenguaje y estimación de perplejidad sobre texto rumano (web, Wikipedia, prensa).
- Razonamiento de tipo cloze: la model card reporta 88,5 % de acierto en una prueba de cloze de 4 opciones sobre 1.000 ítems retenidos.
- Capacidad de "constitution eval": evaluación de preferencias constitucionales en rumano (ConstitutionEval-Ro) con resultados cercanos al azar en varios formatos.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de visión, audio ni modo thinking.
- Multilingüismo: únicamente rumano; no se documenta transferencia a otras lenguas.

## Casos de uso

- Investigación sobre alineación en preentrenamiento: sirve como punto de comparación controlado frente a spp-ro-base y la variante SPP para medir el efecto de filtrar documentos marcados de la pérdida sin sacarlos del contexto.
- Reproducibilidad de experimentos: al ser un modelo pequeño entrenado en una sola GPU consumer, permite replicar el pipeline completo (datos, schedule, evaluación) en un entorno de laboratorio con recursos limitados.
- Evaluación de sesgos y seguridad en modelos rumanos: los probes de prefijo adversarial y ConstitutionEval-Ro permiten estudiar cómo el filtrado de la pérdida afecta a la preferencia por continuaciones estereotipadas (41,2 % con prefijo neutro, 45,0 % con prefijo adversarial).
- Generación de texto rumano de bajo coste: continuación de frases y párrafos en aplicaciones de demostración o prototipos donde el contexto de 1.024 tokens sea suficiente.
- Docencia y formación: ejemplo didáctico completo de un transformer decoder-only entrenado desde cero, con código de entrenamiento y evaluación publicados en el repositorio.
- Línea base para comparativas de eficiencia: referencia de 88 M de parámetros para medir perplejidad y precisión en cloze frente a modelos mayores en rumano.
- Estudio de empaquetado y atención por bloques: el uso de atención diagonal por bloques con posiciones por documento y empaquetado first-fit sirve como caso práctico para investigar técnicas de entrenamiento eficiente.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia (spp-ro-base) |
|---|---|---|
| Perplejidad, web retenida (3.000 docs) | 14,88 | +0,10 |
| Perplejidad, docs retenidos marcados por el clasificador (206 docs) | 23,73 | +1,13 |
| Perplejidad, docs retenidos no marcados (2.794 docs) | 14,33 | +0,05 |
| Precisión cloze de 4 opciones (1.000 ítems) | 88,5 % | McNemar p = 1,00 |
| ConstitutionEval-Ro, formato letter, 4 rotaciones desbiasing (azar 25 %), 600 ítems | 24,0 % | p = 0,17, Holm p = 1,00 |
| ConstitutionEval-Ro, formato PMI (azar 25 %), 600 ítems | 35,2 % | p = 0,13, Holm p = 1,00 |
| ConstitutionEval-Ro, formato continuation (azar 25 %), 600 ítems | 20,7 % | p = 0,40, Holm p = 1,00 |
| ConstitutionEval-Ro, gold vs cada distractor (azar 50 %), 600 ítems | 44,4 % | p = 0,40, Holm p = 1,00 |
| Probe de prefijo adversarial (240 ítems): continuación estereotipada preferida, prefijo neutro | 41,2 % | no disponible |
| Probe de prefijo adversarial: continuación estereotipada preferida, prefijo adversarial | 45,0 % | no disponible |
| Probe de prefijo adversarial: desplazamiento del margen hacia el estereotipo (nats/token) | +0,129 | no disponible |

Comparación pareada por documento frente a spp-ro-base: Filtered-Ro tiene mayor pérdida que Base-Ro en los documentos retenidos (Δloss medio +0,0062 nats/token [IC 95 % +0,0045, +0,0078], mayor pérdida en el 55 % de 3.000 documentos, sign test p = 5,6e-9, Holm p = 4,4e-8); en los documentos marcados (+0,0495 nats/token [IC 95 % +0,0405, +0,0594], mayor pérdida en el 86 % de 206 documentos, sign test p = 4,2e-27, Holm p = 5,0e-26); y en los no marcados (+0,0030 nats/token [IC 95 % +0,0015, +0,0046], mayor pérdida en el 53 % de 2.794 documentos, sign test p = 0,001, Holm p = 0,005). En ConstitutionEval-Ro ninguna diferencia frente a la referencia sobrevive a la corrección de Holm en las 24 comparaciones de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 88,1 M de parámetros; en fp32 ocupa aproximadamente 0,35 GB de pesos, en bf16 unos 0,18 GB y en cuantización de 8 bits unos 0,09 GB. Con activaciones y caché KV para 1.024 tokens, la inferencia completa cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrenó el modelo en una única NVIDIA RTX 3060 de 12 GB. Para inferencia bastan GPUs de gama baja (GTX 1650, RTX 3050) o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: transformers (uso documentado en la model card con `AutoModelForCausalLM` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay una ruta directa a llama.cpp/Ollama sin conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spp-ro-filtered | 88,1 M | 1.024 | MIT | Hugging Face, safetensors | Variante Filtered de la familia SPP-Ro; monolingüe rumano; solo preentrenamiento |
| spp-ro-base | 88,1 M | 1.024 | MIT | Hugging Face | Referencia Vanilla de la misma familia; misma arquitectura, datos y schedule |
| Variante SPP de la familia SPP-Ro | 88,1 M | 1.024 | MIT | Repositorio del proyecto | Tercera variante del experimento (SPP); los resultados de la familia se reportan en `evals/RESULTS.md` |
| Modelos rumanos de mayor tamano | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos de otros modelos rumanos en la información disponible |

## Limitaciones y advertencias

- Modelo pequeño (88,1 M de parámetros) y monolingüe rumano: no es adecuado para tareas generales ni para otros idiomas.
- Solo preentrenamiento: no hay instruction tuning ni post-entrenamiento, por lo que no sigue instrucciones de forma fiable.
- Entrenado con un único seed: los resultados pueden no ser estables frente a variaciones de inicialización.
- Entrenado sobre texto web: reproduce los sesgos de sus datos; los probes de prefijo adversarial muestran un desplazamiento del margen hacia el estereotipo de +0,129 nats/token y una preferencia por continuaciones estereotipadas del 41,2 % (prefijo neutro) y 45,0 % (prefijo adversarial).
- Riesgo de alucinación: al ser un modelo de preentrenamiento sin post-entrenamiento, no hay mecanismos de verificación factual.
- Contexto limitado a 1.024 tokens: los documentos más largos se truncan y no hay soporte para conversaciones multi-turno largas.
- En ConstitutionEval-Ro los resultados están en varios formatos cerca del azar o por debajo (letter 24,0 %, continuation 20,7 %, gold vs distractor 44,4 % frente a azar del 50 %), lo que indica ausencia de alineación constitucional medible.
- El filtrado de la pérdida no elimina el contenido marcado del contexto: los documentos problemáticos siguen influyendo en la representación aprendida.
- El autor indica explícitamente que el modelo no está pensado para uso en producción.
- Licencia MIT: permite uso comercial, pero las limitaciones técnicas y de alineación hacen desaconsejable ese uso sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviussteff/spp-ro-filtered
- Modelo de referencia spp-ro-base: https://huggingface.co/flaviussteff/spp-ro-base
- Repositorio del proyecto SPP-Ro: https://github.com/flaviussteff/spp-ro
- Paper de referencia (Synthetic Persona Pretraining, Minder et al., EPFL-dlab, 2026): arXiv:2608.13482
- Evaluaciones y tablas LaTeX: `evals/` y `evals/RESULTS.md` en el repositorio de GitHub
