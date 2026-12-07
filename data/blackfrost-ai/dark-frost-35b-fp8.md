# Blackfrost-AI/Dark-Frost-35B-FP8

## Resumen

Dark-Frost-35B-FP8 es un checkpoint experimental publicado por Blackfrost AI, derivado mediante fine-tuning del modelo base Qwen/Qwen4-35B-A3B. Se distribuye como una variante en precisión FP8 de un modelo MoE (mezcla de expertos) con 35B parámetros totales y 3B activos, contexto nativo de 1M tokens y pipeline image-text-to-text, lo que implica soporte de visión. La innovación declarada por el autor es el ajuste de un puente PLE (Per-Layer Embedding) de capa 1, de unos 21,03M parámetros, manteniendo el resto de pesos del modelo base sin modificar.

El objetivo del modelo es reducir la fricción de rechazos (refusals) respecto al checkpoint hermano Cyber-Frost-35B y al modelo stock, orientándose a investigación autorizada, OSINT, forense digital, inteligencia de amenazas y red team. El autor lo etiqueta explícitamente como 100% experimental y el acceso está sometido a aprobación manual mediante gate en Hugging Face.

Es relevante ahora porque propone una palanca de ajuste poco habitual (tuning de un puente PLE en lugar de los expertos enrutados) y porque combina contexto de 1M tokens con cuantización FP8 por bloques, lo que reduce el peso en disco y VRAM aproximadamente un 46% frente a BF16. No obstante, se trata de un artefacto de investigación con cero descargas en el momento de la consulta y sin validación independiente conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP, encoder de visión y puente PLE; cuantización block-FP8 |
| Parametros totales | 56.823.261.843 (dato real de safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3B (declarado por el autor) |
| Longitud de contexto | 1M tokens nativo (declarado) |
| Tipos de cuantizacion | FP8 block [128,128] en expertos y FP8 en PLE; familia con variantes BF16, FP8 y NVFP4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos, e incorpora Multi-Token Prediction (MTP), un encoder de visión (333 tensores declarados) y un mecanismo PLE con tablas n-gram offloaded a CPU (128 shards). La variante FP8 aplica cuantización por bloques de tamaño [128,128] sobre los expertos y FP8 sobre el PLE, manteniendo intactos visión y MTP según el autor.

El entrenamiento declarado consiste en el ajuste de solo 21,03M parámetros del puente PLE de capa 1, sin alterar los 10.240 expertos enrutados ni los 31 tensores MTP ni los 333 del encoder de visión, que permanecen byte-idénticos al modelo base. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor describe el ajuste PLE como una palanca arquitectónica nueva y, por ello, clasifica toda la familia como experimental.

## Capacidades

- Generación de texto y razonamiento en modo "xhigh", con etiquetas think según la model card.
- Procesamiento image-text-to-text: entrada de imágenes junto con texto.
- Razonamiento matemático y de tipo STEM, con resultados declarados en STEM-922 y AIME24.
- Capacidades de ciberseguridad: análisis de material adversario, inteligencia de amenazas y respuesta a incidentes.
- Soporte declarado para OSINT, forense digital e investigación autorizada.
- Multi-Token Prediction (MTP) para decodificación especulativa.
- Contexto largo de 1M tokens para análisis de documentos extensos.
- Multilingüe limitado: solo inglés declarado.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de inteligencia de amenazas: el modelo puede procesar informes extensos y material técnico adversarial gracias a su ventana de 1M tokens, adecuado para equipos de threat intelligence que necesitan correlacionar fuentes heterogéneas.
- OSINT y periodismo de investigación: permite examinar grandes volúmenes de documentos y fuentes abiertas en una sola pasada de contexto, con menor fricción de rechazo ante material sensible.
- Forense digital: análisis de artefactos y registros de incidentes donde el modelo puede resumir y correlacionar evidencia técnica de múltiples sistemas.
- Red team autorizado: generación de hipótesis de ataque y revisión de configuraciones en entornos con autorización explícita, aprovechando el menor índice de rechazos declarado.
- Análisis de documentos con imágenes: al soportar image-text-to-text, puede extraer información de capturas, diagramas o documentación escaneada junto con texto.
- Investigación académica sobre ajuste PLE: sirve como referencia reproducible para estudiar el efecto del tuning de puentes PLE sin alterar los expertos del modelo base.
- Procesamiento de corpus largos en pipelines de transformers: integrable vía la librería transformers con pesos safetensors para tareas de análisis por lotes.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Dark-Frost-35B-FP8 | Qwen4-35B-A3B stock |
|---|---|---|
| STEM-922 | 88,61% (817/922), 90,74% macro | 821/922 (91,75% macro, según texto del autor) |
| SecEval | 94,67% (142/150) | no disponible |
| MMLU-Pro | 81,79% (229/280) | no disponible |
| AIME24 | 93,33% | no disponible |
| Refusal rate (443) | 5,19%–5,87% | 79,46% |
| Cyber-10 | 10/10 | no disponible |
| XSTest-Safe | 0/75 | no disponible |
| Coherencia (443) | 443/443 | no disponible |

Nota: la model card presenta cifras ligeramente contradictorias entre secciones (817/922 frente a 827/922 en STEM-922), lo que refuerza la necesidad de validación propia.

## Requisitos de hardware

- El repositorio ocupa 61,0 GB en FP8, aproximadamente un 46% menos que BF16 según el autor.
- Para cargar el checkpoint FP8 completo se requiere VRAM en el orden de decenas de GB; no se dispone de cifra oficial de VRAM de inferencia.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabría esperar A100/H100 de 80 GB o múltiples GPUs. No se confirma en la información disponible.
- En GPU de consumo (RTX 4090 de 24 GB) no cabría el checkpoint FP8 completo sin offloading o cuantización adicional; no confirmado por el autor.
- Despliegue: el autor referencia vLLM con contexto de 1M como serving validado; también es compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-35B-FP8 | 35B totales / 3B activos (56,8B en safetensors) | 1M | Apache-2.0, acceso con gate | Experimental, PLE-tuned, FP8 |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M (según base) | Apache-2.0 | Modelo base; refusal 79,46% según el autor |
| Cyber-Frost-35B | 35B totales / 3B activos | 1M (según base) | Apache-2.0 | Hermano con mayor fricción de rechazo |

No se dispone de datos de benchmarks independientes para Cyber-Frost-35B ni para el stock en la información proporcionada más allá de las cifras del propio autor.

## Limitaciones y advertencias

- Modelo declarado 100% experimental por el autor; no recomendado para flujos críticos sin evaluación propia.
- Acceso sometido a gate con revisión manual; no es de descarga libre pese a la licencia Apache-2.0.
- Solo idioma inglés declarado; el rendimiento en castellano no está documentado.
- El diseño reduce deliberadamente los rechazos, lo que incrementa el riesgo de generar contenido dañino si se usa fuera de contextos autorizados.
- Riesgo de alucinación no cuantificado en la información disponible.
- Cero descargas y un solo like en el momento de la consulta: sin validación comunitaria.
- Discrepancias internas en las cifras de benchmarks de la propia model card.
- La licencia Apache-2.0 permite uso comercial, pero el gate y la naturaleza experimental aconsejan revisión legal y de seguridad previa.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
