# FINAL-Bench/Darwin-35B-ZTC-ColdWeight

## Resumen

Darwin-35B-ZTC-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench, presentado como parte de la familia Darwin y construido sobre la generacion Qwen4. Combina tres tecnologias propietarias del autor: Darwin (evolucion de modelos a partir de progenitores conservando solo lo que mejora de forma medible), ZTC (Zero-Token Confidence, un modulo de decision que estima la confianza interna del modelo sin consumir tokens adicionales) y ColdWeight (inyeccion de conocimiento fundamentado en tiempo de respuesta sin modificar los pesos). El modelo esta disenado para razonamiento cientifico y STEM, con enfasis en GPQA Diamond y en conocimiento en coreano.

El modelo declara 35B parametros totales con aproximadamente 3B activos por token (configuracion A3B), aunque el recuento real de safetensors reportado en Hugging Face asciende a 56.823.261.843 parametros. Se distribuye en FP8 y soporta contextos largos con un presupuesto de razonamiento ("thinking") de hasta 49.152 tokens, ampliable a 98.304 en la segunda pasada adaptativa. Su propuesta central es el computo adaptativo en tiempo de inferencia: solo las preguntas que el propio modulo ZTC marca como de baja confianza se vuelven a resolver con mayor presupuesto y voto por mayoria.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos que incorporan estimacion de incertidumbre y escalado selectivo de computo en lugar de aplicar test-time scaling uniforme. Ademas, su integracion con ColdWeight muestra una via para mejorar la recuperacion de hechos sin reentrenar, con ganancias muy marcadas en coreano. La licencia Apache 2.0 y el soporte para vLLM y TGI facilitan su evaluacion y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE), generacion Qwen4, familia Darwin |
| Parametros totales | 35B declarados; 56.823.261.843 segun safetensors |
| Parametros activos | Aproximadamente 3B por token (configuracion A3B) |
| Longitud de contexto | No disponible de forma explicita; presupuesto de thinking de 49.152 tokens (98.304 en segunda pasada) |
| Tipos de cuantizacion | FP8 (pesos publicados); GGUF en build POCKET (37,9 GB, un unico archivo) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en el build POCKET |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos dispersa (sparse MoE), heredera de la generacion Qwen4, con aproximadamente 3B parametros activos por token sobre un total declarado de 35B. El modelo se presenta como resultado de un proceso de "evolucion" Darwin: se combinan modelos progenitores y se conservan unicamente las variantes que mejoran de forma medible en las evaluaciones. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica principal es el modulo ZTC (Zero-Token Confidence), que lee el estado interno del modelo para estimar la confianza de cada respuesta sin generar tokens adicionales. Esta senal se usa para decidir que preguntas se re-resuelven con el doble de presupuesto de razonamiento y voto por mayoria (4 muestras). La segunda pieza, ColdWeight, permite inyectar conocimiento fundamentado en el momento de la respuesta sin tocar los pesos, apoyandose en un almacen de conocimiento (por ejemplo, Wikipedia en coreano de diciembre de 2026). El modelo emplea modo thinking con etiquetas think y razonamiento en cadena.

## Capacidades

- Generacion de texto y razonamiento en cadena de pensamiento con modo thinking y presupuesto configurable.
- Razonamiento cientifico y STEM de alto nivel, con enfasis declarado en GPQA Diamond.
- Matematicas y resolucion de problemas de varios pasos.
- Estimacion de confianza e incertidumbre por respuesta mediante ZTC, util para enrutado y escalado de computo.
- Recuperacion de conocimiento fundamentado en tiempo de respuesta mediante ColdWeight (RAG) sin reentrenamiento.
- Capacidades multilingues limitadas a ingles y coreano (bilingue).
- Soporte declarado para agentes, chat conversacional e instrucciones.
- Integracion con vLLM y text-generation-inference; etiqueta image-text-to-text en los metadatos, aunque la model card no detalla capacidades de vision.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel posgrado en fisica, quimica y biologia aprovechando el modo thinking y el escalado adaptativo, que concentra el computo extra en las preguntas donde su confianza es baja.
- Enrutado con umbral de confianza: ZTC permite decidir en produccion si una respuesta se acepta, se deriva a revision humana o se re-resuelve con mayor presupuesto, reduciendo coste frente a aplicar test-time scaling a todas las consultas.
- RAG sobre conocimiento coreano: con ColdWeight, el modelo pasa de un 13,8 % a un 75,8 % en un conjunto interno de 591 preguntas factuales de Wikipedia coreana, lo que lo hace adecuado para asistentes documentales en ese idioma.
- Atencion al cliente bilingue (ingles/coreano): conversaciones multi-turno con contexto largo y modo instruct, con la senal de confianza como control de calidad de las respuestas.
- Agentes de varios pasos: el soporte de agentes y el razonamiento encadenado permiten descomponer tareas y decidir cuando escalar el computo en los pasos inciertos.
- Evaluacion y benchmark de calibracion: el modelo sirve como referencia para estudiar estimacion de incertidumbre y voto por mayoria selectivo en pipelines de investigacion.
- Despliegue en hardware de borde o estacion de trabajo: el build POCKET en GGUF (37,9 GB) y la etiqueta DGX Spark permiten ejecucion en una sola maquina con CPU/GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond (protocolo ZTC adaptativo) | 88,89 (176/198) | Primera pasada 168/198; 67 preguntas re-resueltas con presupuesto doble y voto por mayoria |
| GPQA Diamond, Qwen4-35B-A3B (referencia del autor) | 86,9 | Reportado por el proveedor |
| MultiLoKo (ko, dev) | 24,8 sin ColdWeight / 82,0 con ColdWeight | 250 preguntas, temperatura 0, DGX Spark |
| KorQuAD 1.0 (validation) | 18,8 sin ColdWeight / 79,2 con ColdWeight | 250 preguntas, temperatura 0, DGX Spark |
| Conjunto interno de 591 preguntas factuales (Wikipedia coreana) | 13,8 % sin ColdWeight / 75,8 % con ColdWeight | Puntuacion automatica, 2026-12-09 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: en FP8, los 56,8B parametros reales requieren del orden de 57 GB solo para pesos, mas overhead de activaciones y cache KV; en el build GGUF POCKET de 37,9 GB cabe en GPUs de 48 GB o en configuraciones con offload.
- GPU recomendadas: H200 y DGX Spark aparecen citadas por el autor; para FP8 sin offload se necesita al menos una GPU de 80 GB (A100/H100) o reparto multi-GPU.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB) en FP8; requeriria cuantizacion adicional u offload a CPU/RAM.
- Despliegue: vLLM y text-generation-inference segun los tags; el build POCKET en GGUF sugiere soporte para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; el coste depende del presupuesto de thinking (49.152 tokens por defecto, 98.304 en la segunda pasada) y del porcentaje de consultas escaladas por ZTC.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | GPQA Diamond | Licencia |
|---|---|---|---|---|---|
| Darwin-35B-ZTC-ColdWeight | 35B declarados (56,8B reales) | ~3B | No disponible | 88,89 (adaptativo) | Apache 2.0 |
| Qwen4-35B-A3B | 35B | ~3B | No disponible | 86,9 (proveedor) | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de 88,89 en GPQA Diamond depende del protocolo adaptativo con ZTC y voto por mayoria selectivo; no es directamente comparable con una pasada unica codiciosa (168/198).
- El recuento real de parametros (56,8B) difiere notablemente del declarado (35B), lo que afecta a los requisitos de memoria y a las comparaciones de tamano.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en castellano no esta documentado.
- Las ganancias de ColdWeight en coreano se miden contra un almacen de conocimiento concreto (Wikipedia coreana de diciembre de 2026); fuera de ese almacen el rendimiento puede caer al nivel base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la senal ZTC ayuda a detectarlo pero no lo elimina.
- No se documentan sesgos conocidos ni detalles del dataset de entrenamiento, lo que dificulta la auditoria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los pesos base Qwen4 y del almacen ColdWeight para uso comercial.
- El modo thinking con presupuestos de decenas de miles de tokens implica coste y latencia elevados en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET GGUF: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Paper Darwin Family (arXiv 2605.14386): https://huggingface.co/papers/2605.14386
- Paper Latin Square (arXiv 2609.20269): https://huggingface.co/papers/2609.20269
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Coleccion ZTC Models: https://huggingface.co/collections/FINAL-Bench/ztc-models-jev-ecosystems
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Sitio del autor: https://vidraft.net
- Contacto: vidraft@mail.vidraft.net
