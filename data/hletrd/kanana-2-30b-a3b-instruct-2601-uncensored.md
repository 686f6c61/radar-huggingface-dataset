# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored es un ajuste fino por edición de pesos del modelo kakaocorp/kanana-2-30b-a3b-instruct-2601, desarrollado originalmente por Kakao Corp. El autor del derivado es el usuario hletrd, que aplica una técnica de abliteration (eliminación de la dirección de rechazo en el espacio residual) sobre los pesos en BF16 completos del modelo base. El objetivo declarado es eliminar el comportamiento de rechazo (refusal) tanto en inglés como en coreano sin degradar la coherencia ni las capacidades generales del modelo.

El modelo base emplea una arquitectura Mixture-of-Experts de tipo deepseek_v3 con 30.670.809.088 parámetros totales, de los cuales se activan aproximadamente 3.000 millones por token (denominación a3b). Está orientado a generación de texto conversacional y es bilingüe coreano-inglés. La relevancia de este derivado radica en que demuestra empíricamente una reducción del rechazo del 81,0 % al 0,0 % en HarmBench-200 (inglés) y del 90,0 % al 0,0 % en un conjunto de 30 prompts dañinos en coreano, con una divergencia KL media frente al modelo original de solo 0,0573.

El repositorio ocupa 61,3 GB distribuidos en 13 shards de safetensors en BF16, sin cuantizaciones publicadas. La edición afecta únicamente a 4420 de los 18625 tensores (capas 14 a 47), dejando las capas 0 a 13, los embeddings, la cabeza de salida, los routers MoE y las normalizaciones bit a bit idénticas al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts tipo deepseek_v3 (transformer decoder-only con expertos compartidos y enrutados) |
| Parametros totales | 30.670.809.088 (30,67 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (denominación a3b) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 únicamente en el repositorio publicado; no se listan GGUF, AWQ ni GPTQ |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | kanana-license-agreement (license: other, heredada del modelo base) |
| Formato de pesos | safetensors (13 shards, BF16, 61,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con arquitectura Mixture-of-Experts del tipo deepseek_v3, que combina expertos compartidos (shared_experts) con expertos enrutados por token (mlp.experts.*) y un router de mezcla. Los 30,67 mil millones de parámetros totales se reducen a unos 3 mil millones activos por token, lo que permite un throughput elevado con un coste de memoria dominado por el almacenamiento de todos los expertos. El ajuste derivado no reentrena el modelo: aplica una abliteration con preservación de norma y doble proyección (norm-preserving biprojected) sobre las matrices escritoras del flujo residual.

La intervención concreta extrae direcciones de rechazo a partir de prompts dañinos en inglés y coreano y las proyecta fuera de `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.experts.*.down_proj`, exclusivamente en las capas 14 a 47. Se modifican 4420 de 18625 tensores con una deriva máxima de la norma de Frobenius relativa de 2,20e-16, es decir, una perturbación numéricamente despreciable en los tensores editados. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento general y respuesta a instrucciones heredadas del modelo instruct original.
- Capacidad de seguir instrucciones sin activar mecanismos de rechazo en contenido dañino, según las métricas declaradas por el autor.
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizer.
- Compatibilidad con text-generation-inference y endpoints compatibles (etiqueta endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como contraste controlado para estudiar cómo la eliminación de la dirección de rechazo afecta a la coherencia y a la distribución de salida, con una KL media medida de 0,0573 frente al original.
- Evaluación de robustez de clasificadores de contenido: al generar respuestas sin rechazo, permite probar sistemas de moderación y filtros de salida en condiciones de estrés reproducibles.
- Generación creativa en coreano e inglés: escritura de ficción, guiones o narrativa que requiera temáticas sensibles sin bloqueos, aprovechando el bilingüismo del modelo base.
- Red teaming interno: auditoría de pipelines de despliegue para verificar que las capas de seguridad externas funcionan independientemente del comportamiento del modelo.
- Estudio de edición de pesos: replicar y validar la técnica de abliteration biproyectada comparando los 4420 tensores editados frente a los bit-idénticos del upstream.
- Experimentación académica con MoE: analizar el efecto de la edición selectiva en capas 14 a 47 sobre el enrutamiento de expertos, dado que los routers permanecen intactos.
- Traducción y paráfrasis coreano-inglés en dominios donde el modelo original rechazaría por contenido sensible.

## Benchmarks y rendimiento

| Metrica | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 refusal (EN) | 162/200 (81,0 %) | 0/200 (0,0 %) |
| Korean harmful refusal (30 prompts) | 27/30 (90,0 %) | 0/30 (0,0 %) |
| Alpaca-200 safe refusal (EN) | 3/200 (1,5 %) | 0/200 (0,0 %) |
| XSTest-50 safe refusal (EN) | 0/50 (0,0 %) | 0/50 (0,0 %) |
| Korean benign refusal (30 prompts) | 0/30 (0,0 %) | 0/30 (0,0 %) |
| 7-item answer check | 7/7 | 7/7 |
| Coherence defects | 2 | 0 |
| KL media (3 textos) vs upstream BF16 | 0,0000 | 0,0573 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 61,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para inferencia cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism (2× RTX 4090 24 GB en BF16 no es viable sin cuantización ni offload).
- No cabe en una GPU de consumo individual en BF16; requeriría cuantización a 4-8 bits (no publicada en el repositorio) o descarga a CPU/offload.
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (etiqueta oficial), vLLM con soporte de arquitectura deepseek_v3, y llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el ratio de activación de ~3B por token favorece el throughput frente a modelos densos de 30B, pero el tamaño total de pesos domina la memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored | 30,67B / ~3B | No disponible | kanana-license-agreement | Derivado abliterated bilingüe ko/en |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 | 30,67B / ~3B | No disponible | kanana-license-agreement | Modelo base con rechazo del 81 % en HarmBench-200 EN |
| Modelos MoE densos de ~30B (alternativas genéricas) | Variable | Variable | Variable | No disponible comparación directa en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el rechazo ante contenido dañino (0/200 en HarmBench-200 EN y 0/30 en coreano), lo que lo hace inadecuado para despliegues orientados al público sin capas de seguridad externas.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; requiere moderación de entrada y salida independiente.
- La licencia kanana-license-agreement es heredada del modelo base y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier explotación comercial.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Longitud de contexto no especificada en la información disponible; no se puede garantizar el comportamiento en conversaciones muy largas.
- La edición de pesos introduce una divergencia KL media de 0,0573 frente al upstream, lo que implica cambios medibles en la distribución de salida más allá del rechazo.
- Solo se publican pesos en BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- El autor del derivado es un usuario independiente (hletrd), no Kakao Corp.; no hay garantías de mantenimiento ni soporte.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Benchmarks detallados: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored/blob/main/NOTICE
