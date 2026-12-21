# alpindale/GLM-5.3-Flash-Uncensored-NVFP4

## Resumen

GLM-5.3-Flash-Uncensored-NVFP4 es una cuantización a NVFP4 (FP4 de 4 bits con escalado por bloques) del checkpoint GLM-5.3-Flash-Uncensored-FP8 de OrcaRouter, publicado por el usuario alpindale. El modelo original es una versión "abliterated" (dirección de rechazo eliminada del residual stream) del GLM-5.3-Flash de Z.ai, un Mixture-of-Experts de 320.000 millones de parámetros totales con 18.000 millones activos, atención híbrida lineal más dispersa, conexiones residuales mHC de 4 vías, torre nativa de visión y vídeo, cabeza especulativa MTP y una ventana de contexto de 1 millón de tokens.

La relevancia de esta variante concreta es doble: por un lado, reduce el peso del checkpoint FP8 original (205,2 GB en el repositorio) a precisión FP4, lo que facilita su despliegue en hardware con memoria limitada; por otro, conserva las capacidades de visión, llamada a funciones, razonamiento y modo de pensamiento del modelo base. Está orientada explícitamente a investigación en seguridad de IA, red teaming y estudio de mecanismos de rechazo, no a despliegue en producción sin capas de moderación propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atención híbrida (lineal + dispersa), conexiones residuales mHC de 4 vías y cabeza especulativa MTP |
| Parametros totales | 320B (según model card del modelo base) |
| Parametros activos | 18B (MoE top-8) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (FP4 con escalado por bloques, compressed-tensors); checkpoint base en block-FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors / llm-compressor) |

## Arquitectura y entrenamiento

El modelo deriva de `zai-org/GLM-5.3-Flash`, un MoE de 320B parámetros totales con 18B activos por token (enrutamiento top-8). Incorpora atención híbrida que combina capas de atención lineal con atención dispersa, conexiones residuales "Manifold-Constrained Hyper-Connections" (mHC) de 4 vías y una cabeza MTP (multi-token prediction) para decodificación especulativa. Dispone además de una torre nativa de visión y vídeo, lo que lo convierte en un modelo vision-language con entrada image-text-to-text.

Sobre el checkpoint FP8 oficial de Z.ai se aplicó abliteration (ortogonalización de la dirección de rechazo en el residual stream) para producir la versión Uncensored de OrcaRouter, y posteriormente se cuantizó a NVFP4 mediante `llm-compressor` y `compressed-tensors`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Comprensión de imágenes y vídeo (vision-language, pipeline image-text-to-text).
- Llamada a funciones y tool calling.
- Capacidades de agente y razonamiento encadenado.
- Decodificación especulativa mediante cabeza MTP.
- Comportamiento sin rechazo (abliterated): responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Investigación en seguridad de IA: estudiar cómo se comporta un modelo con la dirección de rechazo eliminada, comparando respuestas frente al GLM-5.3-Flash original para analizar mecanismos de refusal.
- Red teaming y evaluación de robustez: generar prompts adversarios y evaluar la eficacia de filtros de moderación externos antes de desplegar sistemas propios.
- Análisis de documentos largos con imágenes: aprovechar el contexto de 1M tokens y la torre de visión para procesar informes extensos con figuras y tablas en una sola pasada.
- Automatización de pipelines con tool calling: integrar el modelo como planificador en agentes que invocan APIs externas, gracias a su soporte de function calling y razonamiento multi-paso.
- Generación de código en entornos controlados: usar el modelo en sandbox para tareas de análisis estático o generación de pruebas, con revisión humana obligatoria.
- Investigación multilingüe inglés-chino: traducción y análisis comparativo de contenido en ambos idiomas, aprovechando el soporte nativo de en y zh.
- Experimentos de decodificación especulativa: evaluar el rendimiento de la cabeza MTP en despliegues propios con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 205,2 GB en disco en NVFP4; la VRAM dependerá del número de GPUs y del reparto de expertos.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del checkpoint, se requiere hardware de centro de datos (A100/H100/H200 o similar) en configuración multi-GPU.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del modelo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI son candidatos habituales para checkpoints compressed-tensors, pero no se confirman en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alpindale/GLM-5.3-Flash-Uncensored-NVFP4 | 320B / 18B activos | 1M | MIT | Cuantización NVFP4, abliterated |
| orcarouter/GLM-5.3-Flash-Uncensored-FP8 | 320B / 18B activos | 1M | MIT | Checkpoint FP8 base, abliterated |
| zai-org/GLM-5.3-Flash | 320B / 18B activos | 1M | no disponible | Modelo original con alineación de seguridad |
| Otros MoE de ~300B (p. ej. familia DeepSeek) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Alineación de seguridad eliminada: el modelo cumple solicitudes dañinas, poco éticas, ofensivas o ilegales que el GLM-5.3-Flash original rechazaría. No tiene guardrails integrados.
- Uso restringido por el propio autor a investigación legítima (interpretabilidad, seguridad de IA, red teaming, evaluación de robustez). No debe desplegarse a usuarios finales sin capas propias de moderación y prevención de abuso.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible.
- Soporte de idiomas limitado a inglés y chino; no se garantiza calidad en otros idiomas.
- La cuantización NVFP4 puede degradar ligeramente la calidad frente al checkpoint FP8 original; no se han publicado métricas de la degradación.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero el disclaimer del autor desaconseja explícitamente el despliegue en producción sin salvaguardas.
- El modelo base no tiene versión BF16 pública; el FP8 es la fuente de mayor precisión disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alpindale/GLM-5.3-Flash-Uncensored-NVFP4
- Modelo base (FP8): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- OrcaRouter: https://www.orcarouter.ai
- Catálogo de modelos OrcaRouter: https://www.orcarouter.ai/models
- GitHub de OrcaRouter: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X (Twitter): https://x.com/OrcaRouter
