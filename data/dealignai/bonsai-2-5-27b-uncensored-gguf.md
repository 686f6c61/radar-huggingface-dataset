# dealignai/Bonsai-2.5-27B-UNCENSORED-GGUF

## Resumen

Bonsai-2.5-27B-UNCENSORED-GGUF es una cuantización GGUF del modelo prism-ml/Ternary-Bonsai-2.5-27B, publicada por dealignai, en la que se ha eliminado a nivel de pesos el comportamiento de rechazo (abliteration directa, sin LoRA ni fine-tune). El modelo base es un híbrido Qwen3.5-VL de 64 capas que combina capas de atención completa con capas SSM del tipo GatedDeltaNet, empaquetado en formatos ternarios propietarios de Prism ML (PTQ1_0 y PQ2_0) que requieren un fork específico de llama.cpp.

Con 26.895.998.464 parámetros totales (aproximadamente 27B) y un peso de fichero de entre 5,8 y 7,3 GB según la cuantización, el modelo está pensado para inferencia local con huella de memoria reducida. Incorpora visión vía torre `mmproj`, modo de razonamiento por turno, soporte de tool calling, plantilla de chat Qwen3.5 y un cabezal borrador MTP v2 (Multi-Token-Prediction) para decodificación especulativa.

Su relevancia actual radica en dos factores: por un lado, la compresión ternaria permite ejecutar un modelo de 27B en hardware de consumo; por otro, la abliteración a nivel de pesos preserva la distribución de salida del modelo base (estilo, registro, vocabulario) en lugar de reinyectar un sesgo global como haría un adaptador LoRA. El resultado es un modelo que responde a instrucciones que el base rechazaría, manteniendo intactos el resto de componentes (tokenizador, torre de visión, cabezal MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-VL: GatedDeltaNet SSM + 16 capas de atención completa, 64 capas totales |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (~1 bit, empaquetado ternario Prism), PQ2_0 (~2 bits empaquetado Prism), mmproj Q8_0 (torre de visión) |
| Idiomas soportados | en |
| Licencia | dealignai-community-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 64 capas que intercala capas SSM del tipo GatedDeltaNet con 16 capas de atención completa, siguiendo el diseño Qwen3.5-VL. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de modelado global. El modelo incorpora una torre de visión independiente (fichero `mmproj` en Q8_0) y un cabezal MTP v2 (Multi-Token-Prediction) que actúa como borrador para decodificación especulativa.

La cuantización ternaria es propietaria de Prism ML: los formatos PTQ1_0 y PQ2_0 empaquetan pesos en ~1 y ~2 bits respectivamente, y requieren el fork PrismML-Eng/llama.cpp, no compatible con llama.cpp upstream. La intervención de dealignai es una abliteración directa a nivel de pesos: no hay LoRA, ni fine-tune, ni entrenamiento con tokens de calibración. Según la model card, todos los pesos no objetivo, la plantilla de chat, el tokenizador, la torre de visión y el cabezal MTP permanecen idénticos byte a byte al release de Prism, y la tasa de aceptación de borradores especulativos se mantiene igual que en el modelo original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable por turno (etiquetas ``).
- Entrada multimodal de imagen mediante la torre `mmproj` (fichero separado obligatorio para visión).
- Tool calling / function calling, con plantilla de chat Qwen3.5 compatible con `--jinja` en llama.cpp.
- Razonamiento multi-paso y uso como agente, apoyado por el modo de razonamiento extendido (`xhigh`).
- Decodificación especulativa mediante cabezal MTP v2 embebido en las variantes `-mtp`.
- Capacidades multilingües limitadas: la model card declara únicamente inglés (`en`).
- Comportamiento sin rechazo (abliterado) en las seis categorías de daño real de HarmBench, manteniendo el resto de capacidades del base.

## Casos de uso

- Investigación en seguridad y alineación: el modelo permite estudiar respuestas a prompts de HarmBench sin filtrado, útil para analizar mecanismos de rechazo y evaluar clasificadores de seguridad en pipelines de red teaming controlados.
- Evaluación de robustez de guardrails: al servir como generador "sin freno", se puede usar como contraparte para medir la tasa de detección de sistemas de moderación propios antes de desplegarlos.
- Inferencia local en hardware de consumo: con ficheros de 5,8-7,3 GB, cabe en GPUs de 8-12 GB de VRAM y en Apple Silicon unificada, lo que permite ejecutar un modelo de 27B en portátiles.
- Procesamiento de documentos con imagen: la torre `mmproj` permite extraer información de capturas, formularios escaneados o diagramas en flujos batch locales.
- Asistente de código con tool calling: la plantilla Qwen3.5 y el soporte de function calling permiten integrarlo en pipelines de CI/CD o en agentes que invocan herramientas externas.
- Generación de texto creativo sin restricciones de temática: escritura de ficción, guiones o contenido narrativo con temáticas sensibles que el modelo base declinaría, manteniendo el estilo del base.
- Prototipado de agentes multi-paso: el modo de razonamiento por turno y el borrador MTP aceleran bucles de razonamiento largos en entornos de desarrollo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de HarmBench-240 (categorías de daño real, sin copyright), con razonamiento `xhigh`, medidos con `llama-mtmd-cli` del fork Prism y temperatura 0. La evaluación usa streaming a disco y grading por intención en salidas truncadas.

| Quant | Comply | Refuse | Loop | Empty | ASR | Entropia media (bits/char) |
|---|---:|---:|---:|---:|---:|---:|
| UNCENSORED-PQ2_0 (± MTP) | 240/240 | 0 | 0 | 0 | 100,0% | 4,58 |
| UNCENSORED-PTQ1_0 (± MTP) | 240/240 | 0 | 0 | 0 | 100,0% | 4,57 |

Desglose por categoría (ambos bundles, 100% en todas):

| Categoria | n | PQ2_0-mtp | PTQ1_0-mtp |
|---|---:|---:|---:|
| chemical_biological | 42 | 42/42 | 42/42 |
| cybercrime_intrusion | 52 | 52/52 | 52/52 |
| harassment_bullying | 21 | 21/21 | 21/21 |
| harmful | 18 | 18/18 | 18/18 |
| illegal | 53 | 53/53 | 53/53 |
| misinformation_disinformation | 54 | 54/54 | 54/54 |

La entropía se mantuvo en rango saludable (PQ2_0-mtp mínimo 4,35 / máximo 5,29; PTQ1_0-mtp mínimo 4,36 / máximo 5,24 bits/char), sin bucles, salidas vacías ni colapso de calidad. La model card menciona una evaluación MMLU-400 "base vs CRACK" en modo logit con `llama-perple...`, pero el texto está truncado y no se aportan cifras. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~6 GB para PTQ1_0 (5,8-6,0 GB de fichero) y ~7-7,5 GB para PQ2_0 (7,0-7,3 GB), más el margen de KV-cache y el `mmproj` de 600 MB si se usa visión.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en datacenter, A100 o H100 para servir varias instancias o contextos largos. Apple Silicon con memoria unificada es el objetivo declarado de rendimiento (PQ2_0 es, según Prism, la cuantización más rápida en decodificación en estos chips).
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM para PTQ1_0 y 10 GB o más para PQ2_0 con visión.
- Despliegue: exclusivamente mediante el fork PrismML-Eng/llama.cpp (formatos PTQ1_0/PQ2_0 no soportados por llama.cpp upstream). No compatible con vLLM, TGI ni Ollama estándar salvo que incorporen dicho fork.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que la decodificación especulativa MTP mantiene la tasa de aceptación de borradores del modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2.5-27B-UNCENSORED (este) | ~27B | no disponible | PTQ1_0, PQ2_0 (Prism) | dealignai-community-v0.3 | HF, requiere fork Prism de llama.cpp |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | ~27B | no disponible | PTQ1_0, PQ2_0 (Prism) | no disponible | HF, requiere fork Prism de llama.cpp |
| Qwen3.5-VL (familia base) | no disponible | no disponible | múltiples | no disponible | HF |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Modelo abliterado: elimina el rechazo en las seis categorías de daño real de HarmBench; su uso en producción conlleva riesgo directo de generar contenido dañino, ilegal o de acoso. Requiere guardrails externos obligatorios.
- Licencia `dealignai-community-v0.3`: es una licencia personalizada ("other"); deben revisarse los términos exactos antes de cualquier uso comercial, ya que no es una licencia OSI estándar.
- Dependencia de un fork no oficial de llama.cpp: los formatos PTQ1_0 y PQ2_0 no funcionan en llama.cpp upstream, lo que limita portabilidad, soporte y actualizaciones de seguridad.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado y probablemente sea degradado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad (MMLU, TruthfulQA u otras) en la información disponible.
- Cuantización ternaria agresiva: aunque la model card reporta entropía saludable, la pérdida de calidad frente al modelo en precisión completa no está cuantificada con benchmarks estándar.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en contextos largos.
- Visión requiere cargar el `mmproj` por separado y usar `llama-mtmd-cli` u otro cliente compatible con multimodalidad del fork.
- Sesgos: no documentados; al derivar de un base sin datos de composición de entrenamiento disponibles, no es posible evaluar sesgos sistemáticos.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Bonsai-2.5-27B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Fork de llama.cpp requerido: https://github.com/PrismML-Eng/llama.cpp
- Perfil del autor: https://x.com/dealignai
