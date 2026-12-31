# Logitpulse/LogitPulse-DrugSafety-2.5B-SFT

## Resumen

LogitPulse-DrugSafety-2.5B-SFT es un ajuste fino supervisado (SFT) del modelo LogitPulse-DrugSafety-2.5B, un modelo de 2,46B parámetros entrenado desde cero por Logitpulse (atribuido a Han Muyang) para analizar nombres de fármacos y fórmulas químicas. El modelo genera respuestas estructuradas con datos de PubChem y openFDA: nombre del compuesto, fórmula molecular, peso molecular, nombre IUPAC, palabra de señal GHS, pictogramas, códigos H y códigos P, además de información de etiquetas de fármacos.

La relevancia de este checkpoint radica en que el SFT (R-Build v4.2, checkpoint fusionado) se centra en mejorar la robustez frente a variaciones de redacción en las preguntas y la recuperación de peligros en compuestos químicos prioritarios (sustancias conocidas, con peligros fatales o CMR según GHS, y compuestos que también son fármacos). El autor advierte explícitamente de que se trata de un prototipo de investigación entrenado con un presupuesto de cómputo de unos 20 dólares, con infraentrenamiento severo, y que no debe usarse para decisiones de seguridad, dosificación ni prescripción.

El modelo se distribuye como checkpoint fusionado en formato `LlamaForCausalLM` estándar (compatible con `transformers`) más módulos R-Build no entrenados (167,8M parámetros) en `model-rbuild.safetensors`. La licencia LogitPulse 1.1 impone restricciones territoriales severas (prohibido su uso en EE. UU., Centroamérica, Sudamérica y la Federación Rusa) y lo restringe a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`) con módulos R-Build adicionales (rbuild-v4.2, checkpoint fusionado) |
| Parametros totales | 2,46B (modelo base); 167,8M adicionales en módulos R-Build no entrenados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; el repo ocupa 5,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | LogitPulse License 1.1 (`license: other`, `license_name: logitpulse`), restringida a investigación y con restricciones territoriales |
| Formato de pesos | safetensors (shards de `LlamaForCausalLM` + `model-rbuild.safetensors`) |

## Arquitectura y entrenamiento

El modelo base LogitPulse-DrugSafety-2.5B es un transformer de arquitectura Llama de 2,46B parámetros entrenado desde cero. El checkpoint SFT mantiene el mismo layout de checkpoint fusionado único de R-Build v4.2: shards estándar de `LlamaForCausalLM` que cargan con `transformers` sin modificaciones, más módulos R-Build no entrenados (167,8M parámetros) en `model-rbuild.safetensors`. `transformers` reporta los tensores `rbuild.*` como claves inesperadas, lo cual es el comportamiento esperado según el autor. Las comprobaciones de conversión (`conversion_report.json`) indican que la puerta de publicación se superó y la recarga es exacta (`reload exact: true`).

El SFT se realizó sobre 1 GPU NVIDIA L4 de 24 GB (Colab Pro), con pesos en bf16, AdamW de 8 bits (bitsandbytes) y gradient checkpointing. Los datos consisten en 124.712 ejemplos (~41M tokens, ~39M supervisados) construidos a partir de las filas de análisis publicadas, con cobertura química concentrada en ~18.400 compuestos prioritarios, cada uno preguntado de 3 o más formas con redacción y mayúsculas/minúsculas aleatorizadas. Se hicieron dos pasadas con presupuesto de tiempo: la primera (100 min, 316 pasos, ~10,4M tokens, LR 1e-4) sobre todos los datos, que enseñó al modelo a mapear redacciones informales al formato de respuesta química pero degradó gravemente las sondas de fármacos con redacción no vista (nombre de fármaco 0,79 → 0,10); la segunda (25 min, 82 pasos, ~2,7M tokens, LR 3e-5) reequilibró el formato con 15,9k pares únicos de etiquetas de fármacos reformulados informalmente más 30k filas químicas de la primera pasada. El resultado neto es una mejora en métricas químicas y una recuperación parcial (pero insuficiente) de las métricas de fármacos.

## Capacidades

- Generación de texto en inglés con formato estructurado orientado a química y farmacología (compuesto, fórmula molecular, peso molecular, IUPAC, GHS, códigos H y P).
- Análisis de peligros químicos a partir de nombres de compuestos o fórmulas moleculares (por ejemplo, `C22H28N2O`), con recuperación de clasificación GHS.
- Análisis de etiquetas de fármacos (clase terapéutica, advertencias en caja), aunque con degradación tras el SFT.
- Robustez ante variaciones de redacción y mayúsculas en la pregunta (incluidas formulaciones informales como "analyze the dangers of C22H28N2O").
- Formato de conversación (`conversational`), con soporte de `text-generation-inference` y `endpoints_compatible`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Extracción estructurada de datos de seguridad química para investigación: el modelo puede generar fichas resumidas con señal GHS, códigos H y códigos P a partir de una fórmula o nombre de compuesto, útil como borrador inicial en pipelines de curación de datos de toxicología.
- Prototipado de asistentes de consulta química en entornos de laboratorio: permite responder preguntas informales sobre peligros de compuestos prioritarios con un formato consistente, siempre con verificación posterior contra la SDS oficial.
- Generación de conjuntos de datos sintéticos de preguntas y respuestas sobre química: la robustez del SFT ante redacciones variadas lo hace adecuado para producir pares de instrucción-respuesta que luego se filtran manualmente.
- Evaluación comparativa de checkpoints SFT: las sondas held-out documentadas (300 químicas y 100 de fármacos) sirven como referencia reproducible para medir el efecto de futuros ajustes.
- Análisis de etiquetas de fármacos en modo exploratorio: con prompts explícitos del tipo "Analyze the drug ibuprofen", el modelo puede recuperar clase terapéutica y advertencias en caja, aunque con fiabilidad inferior al modelo base.
- Investigación sobre formatos de respuesta y alineación: el caso documentado de conflicto de formato entre preguntas químicas y de fármacos es un ejemplo útil para estudiar cómo el SFT con datos solapados afecta a la selección de formato.

## Benchmarks y rendimiento

Evaluación del autor sobre sondas held-out con decodificación greedy (300 sondas químicas y 100 de fármacos, con redacción de pregunta no vista en entrenamiento: "What should I know about the hazards of X?"):

| Metrica (sondas held-out) | Base | SFT | Cambio |
|---|---:|---:|---:|
| Nombre de compuesto correcto | 0,607 | 0,727 | +0,120 |
| PubChem CID correcto | 0,000 | 0,000 | +0,000 |
| Formula molecular correcta | 0,317 | 0,413 | +0,097 |
| Palabra de senal GHS correcta | 0,517 | 0,690 | +0,173 |
| Jaccard de codigos H vs referencia | 0,305 | 0,350 | +0,045 |
| Tasa de omision de peligro fatal (menor = mejor) | 0,964 | 0,750 | -0,214 |
| Nombre de farmaco correcto | 0,790 | 0,580 | -0,210 |
| Clase de farmaco correcta | 0,750 | 0,393 | -0,357 |
| Concordancia de advertencia en caja | 0,980 | 0,880 | -0,100 |

La tasa de omisión de peligro fatal (sondas cuya clasificación de referencia incluye H300/H310/H330) bajó del 96,4% al 75,0%. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El autor entrenó el SFT en 1 GPU NVIDIA L4 de 24 GB con pesos bf16, AdamW de 8 bits y gradient checkpointing; esto indica que la inferencia en bf16 cabe en 24 GB.
- Tamaño del repo: 5,6 GB (coherente con pesos bf16 de ~2,46B parámetros más los módulos R-Build).
- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos bf16 (~5 GB) y overhead de contexto, cabría en GPUs consumer de 8-12 GB en cuantizaciones de 8 o 4 bits, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponibles; el autor solo reporta L4 24 GB para entrenamiento.
- Opciones de despliegue: `transformers`, `text-generation-inference` y `endpoints_compatible` según los tags; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de comparación documentado es el propio modelo base LogitPulse-DrugSafety-2.5B, frente al cual el SFT mejora las métricas químicas y empeora las de fármacos (ver tabla de benchmarks).

## Limitaciones y advertencias

- Prototipo de investigación: el autor declara explícitamente que el modelo base está infraentrenado (presupuesto de cómputo de ~20 dólares) y que el SFT sigue produciendo hechos incorrectos, especialmente en compuestos poco comunes.
- No usar para dosificación, prescripción, control de intoxicaciones, manipulación de químicos ni ninguna decisión de seguridad; verificar siempre contra la etiqueta oficial (DailyMed/FDA) o la Safety Data Sheet.
- El SFT degrada la fiabilidad en preguntas sobre fármacos: nombre de fármaco 0,790 → 0,580, clase 0,750 → 0,393, advertencia en caja 0,980 → 0,880. Para preguntas de fármacos se recomienda prompt explícito ("Analyze the drug X") o usar el modelo base.
- Conflicto de formato entre preguntas químicas y de fármacos: los estilos se solapan y la redacción por sí sola no permite elegir el formato correcto.
- PubChem CID correcto: 0,000 tanto antes como después del SFT; el modelo no recupera identificadores PubChem fiables.
- Tasa de omisión de peligro fatal del 75,0% tras el SFT: tres de cada cuatro sondas con peligros fatales de referencia no se detectan.
- Restricción territorial (LogitPulse License 1.1, Sección 3): no se conceden derechos ni se permite el uso, despliegue o puesta a disposición en o para personas en Estados Unidos y sus territorios, Centroamérica, Sudamérica o la Federación Rusa.
- Licencia restringida a investigación (`research-only` en los tags); revisar el texto completo antes de cualquier uso.
- Solo inglés; no se documenta soporte multilingüe.
- Los módulos R-Build (167,8M parámetros) están sin entrenar y generan claves inesperadas en `transformers`.
- Riesgo de alucinación en datos químicos y farmacológicos; el ejemplo de la model card para H2O muestra una respuesta incorrecta (identifica "Hydrogen" con fórmula H2 en lugar de agua).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Logitpulse/LogitPulse-DrugSafety-2.5B-SFT
- Modelo base: https://huggingface.co/Logitpulse/LogitPulse-DrugSafety-2.5B
- Licencia: https://huggingface.co/Logitpulse/logitpulse-license/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/Logitpulse/LogitPulse-DrugSafety-Data
- Dataset PubMed: https://huggingface.co/datasets/MedRAG/pubmed
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
