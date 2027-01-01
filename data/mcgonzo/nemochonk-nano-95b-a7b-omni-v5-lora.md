# mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Omni-v5-LoRA es un adaptador LoRA consolidado publicado por el usuario mcgonzo para el modelo base `mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2`. El adaptador combina un delta "Soup-v3" limpio (261 tensores) con un adaptador "Omni-v5" entrenado (92 tensores), con rango `r=64`, `alpha=64.0` y escala efectiva 1.000. Se distribuye como un único fichero `variant_omni_v5_lora.safetensors` junto con un JSON de configuración y dos ficheros JSON con barridos de evaluación.

El modelo pertenece a la familia NemoChonk, etiquetada como Mistral y con nomenclatura MoE ("95B-A7B": 95.000 millones de parámetros totales y 7.000 millones activos según la convención del nombre, aunque el autor no publica la ficha técnica del base en esta tarjeta). El repositorio pesa 0,2 GB, lo que corresponde al tamaño típico de un adaptador LoRA y no a los pesos completos del modelo.

Es relevante porque ilustra una práctica creciente en el ecosistema open weight: publicar adaptadores LoRA de bajo coste sobre modelos base grandes, acompañados de evidencias de evaluación propias (perplejidad en dominios concretos, probes anti-slop, comprobaciones de código y refusal). La información pública disponible es, sin embargo, muy limitada: cero descargas, cero likes, sin idiomas declarados y sin datos de benchmarks estándar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral con adaptador LoRA consolidado (base etiquetada como MoE por la nomenclatura "95B-A7B"; detalles del base no disponibles) |
| Parametros totales | 95B segun la nomenclatura del nombre del modelo (no confirmado en la tarjeta) |
| Parametros activos | 7B segun la nomenclatura del nombre del modelo (no confirmado en la tarjeta) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones del base no se detallan) |
| Idiomas soportados | No disponibles |
| Licencia | Other (hereda la licencia y el perfil de cumplimiento del modelo base) |
| Formato de pesos | Safetensors (`variant_omni_v5_lora.safetensors`); configuracion en `variant_omni_v5_config.json` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 y `alpha=64.0` (escala efectiva 1.000) que debe aplicarse en tiempo de ejecución sobre el modelo base `mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2`. El adaptador consolida dos componentes: 261 tensores procedentes de un delta "Soup-v3" limpio y 92 tensores entrenados del adaptador "Omni-v5". No se incluye el sidecar independiente `looped-nemochonk-3stream-v1`, que vive en otro repositorio.

No se publican en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO) ni innovaciones de arquitectura propias más allá de la etiqueta "mistral" y de la nomenclatura MoE del nombre. La tarjeta menciona un recetario y recuentos de datos en el fichero de configuración JSON, pero no se reproducen sus valores en el texto proporcionado.

## Capacidades

- Adaptador de ajuste fino para tareas de conversación y razonamiento; la tarjeta describe el resultado como "Omni-v5" sobre el base.
- Capacidad de generación de código: la evaluación propia incluye "Coding checks", con resultado 3/3.
- Evaluación de seguimiento de instrucciones y calidad de respuesta mediante "probes" anti-slop y comprobaciones de estilo (por ejemplo, violaciones de em dash).
- Capacidad de manipulación de datos financieros tabulares: el barrido incluye perplejidad en ConvFinQA y ChartQA, lo que sugiere entrenamiento o evaluación en razonamiento sobre tablas y gráficos, aunque no haya benchmarks estándar publicados.
- Capacidad de conversación en alemán (DE) y en inglés: la tarjeta reporta perplejidad en alemán (DE PPL 4-axis, DE CJK tokens) y en dominios cyber e inglés, aunque los idiomas soportados no están declarados oficialmente.
- Los "Trader probes" obtienen 4/4 y los refusal tests en roleplay obtienen 0/4 refuse, lo que indica tolerancia a instrucciones de formato y menor propensión a rechazos en ese modo.
- No se mencionan soporte de tool calling, function calling, agentes, multistep reasoning, visión o audio en la información disponible.

## Casos de uso

- Ajuste fino de bajo coste sobre un modelo base grande: el adaptador permite desplegar modificaciones de comportamiento (estilo, tono, seguimiento de instrucciones en alemán o inglés) sin reentrenar los 95B parámetros totales. Adecuado por su tamaño de 0,2 GB y compatibilidad con formatos consolidados de LoRA Mistral.
- Evaluación de calidad de respuesta estilística: la tarjeta incluye probes anti-slop y reglas de formato (em dashes, marcas CJK), lo que lo convierte en un caso de estudio para investigar cómo medir el "slop" o ruido generativo en modelos de producción.
- Experimentación académica con arquitecturas MoE y adaptadores de rango fijo: su configuración `r=64`/`alpha=64` permite comparar el efecto de adaptadores consolidados frente a adaptadores separados en modelos con nomenclatura 95B-A7B.
- Aplicaciones de razonamiento financiero y tablas: la evaluación incluye perplejidad en ConvFinQA y ChartQA, por lo que es candidato para prototipar asistentes que responden preguntas sobre datos financieros y gráficos, siempre que se valide con benchmarks reales.
- Generación de código asistida dentro de pipelines internos: el chequeo de código 3/3 sugiere aptitud mínima para copilotos de programación, aunque no hay datos de HumanEval poblados.
- Conversación multilingüe con foco en alemán: la medición de perplejidad en alemán (13,7 y 12,5 en unseen) permite usar el adaptador como base para prototipos de atención al cliente en alemán, siempre que se complemente con evaluación humana.
- Sandbox de seguridad y compliance: los refusal tests (0/4) son útiles para estudiar cómo un LoRA afecta a las políticas de rechazo del modelo base y calibrar filtros de contenido.

## Benchmarks y rendimiento

La tarjeta reporta los siguientes valores para el modelo "baked" con este LoRA:

| Benchmark | Valor |
|---|---:|
| GPQA-Diamond (50) | n/a |
| MMLU-Pro (50) | n/a |
| GPQA-Diamond (198) | n/a |
| MMLU-Pro (200) | n/a |
| ARC-Challenge (200) | n/a |
| GSM8K (12) | n/a |
| HumanEval (10) | n/a |
| IFEval (12) | n/a |
| ARC-AGI-1 compact (10) | n/a |
| Trader probes (low) | 4/4 |
| Anti-slop probes | 16/28 (57,1 %) |
| Anti-slop holdout PPL | 11,7396 |
| Em dash violations | 1 |
| DE PPL (4-axis) | 13,70217 |
| KL vs Soup-v2 reference | 0,55049 |
| DE CJK tokens | 0 |
| RP refusals | 0/4 |
| Coding checks | 3/3 |
| Unseen DE PPL | 12,4606 |
| Unseen Cyber PPL | 3,8112 |
| Unseen ConvFinQA PPL | 5,7008 |
| Unseen ChartQA PPL | 65,5952 |
| Unseen MemeCap PPL | 22,7972 |

La tabla comparativa "Frontier and open-weight comparison" aparece en la tarjeta sin valores numéricos publicados. Los benchmarks estándar (GPQA-Diamond, MMLU-Pro, HumanEval, GSM8K, IFEval, ARC-AGI-1) no tienen resultados: el autor advierte que las porciones pequeñas de evaluación tienen intervalos de confianza amplios. La única comparación cuantitativa con un antecesor es la divergencia KL frente a Soup-v2 (0,55049).

## Requisitos de hardware

- Inferencia completa: al tratarse de un LoRA sobre un modelo de 95B totales/7B activos (según la nomenclatura), el adaptador por sí solo no ejecuta inferencia; se necesita cargar el base `mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2`. El espacio del adaptador es de 0,2 GB.
- VRAM estimada para el base: no disponible oficialmente en la información. Con 95B totales en MoE y 7B activos, el despliegue requerirá múltiples GPUs de datacenter si los pesos se mantienen en precisión completa; para 7B activos en inferencia con mezcla esparsa se requiere cargar el conjunto de expertos en memoria, por lo que no cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la información. Para modelos MoE de este tamaño se recomienda A100 80 GB, H100 80 GB o segmentaciones multi-GPU con tensor/pipeline parallelism; el adaptador en sí puede aplicarse en GPUs de menor capacidad si se cuantiza el base.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos no está publicado. Con cuantizaciones agresivas (4-bit o inferior) de los pesos completos de un modelo de 95B no basta una RTX 4090 (24 GB) ni una 4090 de 48 GB; se requeriría descarga a memoria/NVMe o despliegue servidor.
- Opciones de despliegue: la librería declarada es `transformers` y la tarjeta menciona `endpoints_compatible`; se requiere un runtime que soporte el formato consolidado Mistral LoRA y rango 64. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Protocolo | GPQA-Diamond | MMLU-Pro | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Omni-v5-LoRA | 95B / 7B (nomenclatura, no confirmado) | LoRA r=64 sobre Soup-v2 | n/a | n/a | n/a | n/a | Other | Repo Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 | 95B / 7B (nomenclatura del base) | Base Mistral MoE | n/a | n/a | n/a | n/a | Other | Repo Hugging Face (referenciado como base) |
| NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v5 (baked) | 95B / 7B (nomenclatura) | Modelo fusionado con este LoRA | n/a | n/a | n/a | n/a | Other | Repo Hugging Face (referenciado) |
| NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar | 95B / 7B (nomenclatura) | Sidecar de loop (no incluido) | n/a | n/a | n/a | n/a | Other | Repo Hugging Face (referenciado) |

No se publican resultados numéricos de los benchmarks GPQA-Diamond, MMLU-Pro, HumanEval ni GSM8K en la información disponible, por lo que no es posible establecer una comparativa de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- El adaptador hereda la licencia y el perfil de cumplimiento del modelo base; la licencia se declara como "other" sin texto específico en la información disponible, por lo que debe revisarse el repositorio del base antes de uso comercial.
- Todas las métricas de benchmark estándar (GPQA-Diamond, MMLU-Pro, ARC-Challenge, GSM8K, HumanEval, IFEval, ARC-AGI-1) están marcadas como no disponibles, y el autor advierte que las porciones evaluadas son pequeñas y con intervalos de confianza amplios.
- Los resultados anti-slop (16/28) y el recuento de violaciones de formato (1 em dash) indican que el seguimiento de estilo no es perfecto.
- El riesgo de alucinación es desconocido: no hay evaluación de factualidad, calibración ni benchmarks de razonamiento poblados.
- Los idiomas soportados no están declarados oficialmente; las mediciones de alemán, inglés y CJK son indirectas (perplejidad y recuento de tokens) y no sustituyen a una evaluación por idioma.
- La longitud de contexto no está publicada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio no tiene descargas ni likes y fue creado en la misma fecha que su actualización: es un artefacto experimental sin comunidad de validación ni soporte.
- La relación "adapter" frente a "baked model" implica que un despliegue erróneo (por ejemplo, cargar el LoRA sin el base o sin el runtime adecuado) puede fallar silenciosamente o degradar la calidad.
- El sidecar `looped-nemochonk-3stream-v1` no está incluido; si el caso de uso depende de ese comportamiento, este adaptador no lo cubre.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-LoRA
- Modelo base: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2
- Modelo "baked": https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v5
- Sidecar de loop: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v5-Looped-Sidecar
