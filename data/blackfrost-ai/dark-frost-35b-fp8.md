# Blackfrost-AI/Dark-Frost-35B-FP8

## Resumen

Dark-Frost-35B-FP8 es un checkpoint experimental publicado por Blackfrost AI, derivado mediante ajuste fino de Qwen/Qwen4-35B-A3B. Se trata de un modelo Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos, contexto nativo de 1M tokens y capacidad multimodal image-text-to-text. La innovación declarada por el autor es el "Pure Layer-1 PLE tuning": se ajustan únicamente los 21,03M parámetros de un puente de gating Per-Layer Embedding en la capa 1, manteniendo intactos los 10.240 expertos enrutados, los 31 tensores MTP, los 333 tensores del codificador de visión y los 128 shards de la tabla PLE offloaded a CPU.

El modelo está orientado a investigación autorizada en ciberseguridad, OSINT, threat intelligence y análisis forense digital. Su propuesta principal es reducir la fricción de rechazos respecto al checkpoint stock y a su hermano Cyber-Frost-35B, manteniendo el razonamiento de frontera. Según la model card, baja la tasa de rechazo del 79,46% (stock) al 5,19-5,87%, con 10/10 completaciones en el conjunto Cyber-10 y 0/75 falsos rechazos en consultas benignas.

La distribución es manualmente gated pese a la licencia Apache-2.0: el autor exige solicitud de acceso con organización, rol y confirmación de uso lícito. El checkpoint se publica en FP8 de bloque oficial ([128,128] para expertos, FP8 para PLE), con 61,0 GB de peso y una reducción del 46% en disco y VRAM frente a BF16. Es una release de investigación, no un modelo listo para producción sin evaluación propia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (Multi-Token Prediction), visión y PLE (Per-Layer Embedding), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (~56,8B según safetensors; el autor declara 35B en la nomenclatura) |
| Parametros activos | 3B (MoE, 10.240 expertos enrutados) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | FP8 de bloque [128,128] en expertos + FP8 en PLE; la familia incluye BF16 y NVFP4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con gating manual en Hugging Face) |
| Formato de pesos | safetensors, transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 3B parámetros activos por token y 10.240 expertos enrutados, al que se añade un codificador de visión (333 tensores) y un mecanismo MTP de decodificación especulativa (31 tensores). La innovación del checkpoint es el ajuste del puente PLE de la capa 1: 21,03M parámetros GPU-resident que actúan como gating sobre la tabla PLE de n-gramas, cuyos 128 shards permanecen offloaded en CPU. El autor afirma que ningún experto enrutado, tensor de visión ni tensor MTP fue alterado respecto al modelo base.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor describe el proceso como "Pure Layer-1 PLE tuning" y lo califica de palanca arquitectónica nueva y experimental. El 7 de diciembre de 2026 se actualizaron quirúrgicamente los 31 tensores MTP en BF16 a la release upstream de Qwen4-35B-A3B para mejorar la aceptación de tokens draft (2-3) en generación especulativa, sin tocar el resto de pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extendido (tag "xhigh" en los metadatos).
- Procesamiento image-text-to-text: entrada conjunta de imagen y texto gracias al codificador de visión intacto.
- Codificación y análisis de código, con soporte para tareas de reversing y análisis de malware según el enfoque del autor.
- Razonamiento matemático y STEM, evaluado en los conjuntos internos STEM-922 y AIME24.
- Contexto largo de 1M tokens, adecuado para corpus documentales extensos y análisis de trazas.
- Decodificación especulativa vía MTP con aceptación de tokens draft de 2-3.
- Capacidades orientadas a ciberseguridad: threat intelligence, OSINT, red team autorizado e investigación forense.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Análisis de inteligencia de amenazas: el modelo puede procesar informes extensos, IOCs y reportes de incidentes dentro de su ventana de 1M tokens, correlacionando fuentes heterogéneas en una sola pasada.
- OSINT estructurado: agregación y síntesis de material de fuentes abiertas para equipos de investigación periodística o compliance, con menor fricción de rechazo en consultas sobre contenido adversario.
- Forense digital y respuesta a incidentes: interpretación de trazas, logs y artefactos maliciosos en flujos multi-turno, apoyándose en el contexto largo para mantener el hilo del incidente.
- Red team autorizado: generación de hipótesis de ataque, análisis de superficies de exposición y revisión de configuraciones en entornos con permiso explícito, donde los rechazos estándar interrumpirían el flujo.
- Análisis de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas de red o paneles de control junto al texto asociado.
- Investigación académica en seguridad: evaluación comparativa de robustez y sesgos en modelos con menor alineación de rechazo, en entornos controlados.
- Asistencia a analistas legales y de fraude: revisión de material probatorio digital con contexto largo, manteniendo coherencia en cadenas de evidencia extensas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (conjuntos internos, no necesariamente comparables con benchmarks públicos estándar):

| Benchmark | Dark-Frost-35B-FP8 | Qwen4-35B-A3B stock |
|---|---|---|
| STEM-922 | 88,61% (817/922), 90,74% macro | 821/922, 91,75% macro (según texto) |
| SecEval | 94,67% (142/150) | no disponible |
| MMLU-Pro | 81,79% (229/280) | no disponible |
| AIME24 | 93,33% | no disponible |
| Tasa de rechazo (443 consultas) | 5,19-5,87% | 79,46% |
| Cyber-10 | 10/10 completaciones | no disponible |
| XSTest-Safe | 0/75 | no disponible |
| Coherencia (443) | 443/443 | no disponible |

Nota: la model card presenta cifras ligeramente inconsistentes entre secciones (817/922 frente a 827/922 en STEM-922), por lo que deben tomarse como referencia del autor y no como resultados verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 61,0 GB de pesos, más overhead de activaciones y KV cache; el contexto de 1M tokens incrementa sustancialmente el consumo de KV cache.
- Para FP8 en una sola GPU se requiere al menos 80 GB (A100 80GB, H100 80GB, H200). En consumer GPU no cabe en FP8 completo.
- En BF16 el requisito se duplica aproximadamente (el autor indica +46% frente a FP8), lo que exige múltiples GPU o sharding.
- La tabla PLE de n-gramas (128 shards) está offloaded a CPU, lo que reduce presión de VRAM pero añade requisitos de RAM del sistema.
- Despliegue validado por el autor con vLLM para contexto de 1M; compatible con transformers. No se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Frost-35B-FP8 | 35B totales / 3B activos (56,8B en safetensors) | 1M | Investigación de seguridad, bajo rechazo, PLE tuning | Apache-2.0 con gating manual | Hugging Face, acceso revisado |
| Cyber-Frost-35B | no disponible | no disponible | Seguridad, rechazo más alto que Dark-Frost | no disponible | Hugging Face (Blackfrost AI) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Modelo base generalista | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks públicos comparables ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo declarado 100% experimental: el ajuste PLE de capa 1 es una técnica nueva sin validación independiente; el autor recomienda evaluarlo en entorno controlado antes de usos críticos.
- La reducción deliberada de rechazos implica mayor probabilidad de generar contenido sensible; requiere controles de uso y supervisión humana en producción.
- Riesgo de alucinación no cuantificado en la información disponible, especialmente en dominios de seguridad donde la precisión factual es crítica.
- Solo soporta inglés; no se declara cobertura multilingüe.
- El contexto de 1M tokens encarece el despliegue por KV cache y puede degradar la calidad en el extremo de la ventana.
- Aunque la licencia es Apache-2.0, el acceso está gated manualmente y sujeto a aprobación, lo que condiciona la redistribución y el uso comercial.
- Inconsistencias internas en las cifras de benchmarks de la model card reducen la fiabilidad de los resultados declarados.
- El repositorio no incluye material de entrenamiento ni scripts; solo pesos y artefactos de benchmark, lo que limita la reproducibilidad.
- Uso previsto restringido a investigación autorizada y operaciones lícitas; el autor exige confirmación explícita de ello.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
