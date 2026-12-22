# Illya999/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16

## Resumen

NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16 es un modelo de lenguaje de escala frontera desarrollado por NVIDIA Corporation, publicado bajo la licencia OpenMDW 1.1. Se trata de la variante "Ultra" de la familia Nemotron 3, disenada para cargas de trabajo exigentes: razonamiento complejo, flujos agénticos multi-paso, análisis de contexto largo y uso de herramientas.

El modelo emplea una arquitectura híbrida denominada LatentMoE, que intercala capas Mamba-2 con capas de mezcla de expertos (MoE) y capas de atención selectivas, e incorpora capas de Multi-Token Prediction (MTP) para acelerar la generación. Cuenta con 550.000 millones de parámetros totales y 55.000 millones activos por token, con una ventana de contexto de hasta 1 millón de tokens y soporte para doce idiomas.

Su relevancia radica en que combina pesos abiertos, datos de entrenamiento abiertos y recetas reproducibles con un rendimiento orientado a agentes y razonamiento de alto nivel, además de un modo de razonamiento configurable mediante la plantilla de chat (etiquetas think activables o desactivables).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE: híbrido Mamba-2 + MoE + Attention con Multi-Token Prediction (MTP) |
| Parametros totales | 550B |
| Parametros activos | 55B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | BF16 (variante NVFP4 disponible por separado); no se detallan otros formatos de cuantización en la información proporcionada |
| Idiomas soportados | Inglés, francés, español, italiano, alemán, japonés, hindi, coreano, portugués de Brasil, chino; la model card menciona además hebreo en los metadatos de idioma |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura híbrida LatentMoE que combina capas Mamba-2 (espacios de estado) intercaladas con capas de mezcla de expertos y capas de atención puntuales. Esta combinación busca reducir el coste computacional en secuencias largas manteniendo la calidad de atención donde es necesaria. Las capas MTP (Multi-Token Prediction) permiten predecir varios tokens por paso, lo que acelera la decodificación y, según la model card, mejora la calidad.

El entrenamiento se realizó con una receta de pre-entrenamiento en NVFP4 para maximizar la eficiencia de cómputo. Los datos de pre-entrenamiento tienen fecha de corte en septiembre de 2025 y los de post-entrenamiento en mayo de 2026. NVIDIA publica los conjuntos de datos asociados (`nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de alta calidad en doce idiomas.
- Razonamiento avanzado con modo configurable mediante la plantilla de chat (etiquetas think activables o desactivables).
- Razonamiento sobre código, matemáticas y ciencia de alta precisión.
- Flujos agénticos complejos de múltiples pasos.
- Uso de herramientas y llamadas a funciones (tool use).
- Análisis de contexto largo, con ventana de hasta 1M tokens.
- RAG de alto riesgo (high-stakes RAG) con contexto extenso.
- Razonamiento multilingüe.
- Decodificación acelerada mediante capas MTP.

## Casos de uso

- Agentes autónomos multi-paso: el modelo puede planificar y ejecutar secuencias largas de acciones con uso de herramientas, gracias a su modo de razonamiento configurable y su ventana de 1M tokens para mantener el estado de la tarea.
- Análisis de documentos extensos: informes legales, contratos o bases de código completas que superan la ventana típica de otros modelos, aprovechando el contexto de hasta 1M tokens.
- Generación y revisión de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión automática, generación de parches y documentación técnica.
- RAG de alta precisión: recuperación aumentada sobre corpus grandes donde la exactitud de la respuesta es crítica, con razonamiento explícito antes de concluir.
- Atención al cliente avanzada: conversaciones multi-turno con historial extenso y capacidad multilingüe para doce idiomas.
- Investigación científica y matemática: resolución de problemas complejos con trazas de razonamiento auditables mediante el modo think.
- Asistentes de análisis financiero o regulatorio: síntesis de informes largos y razonamiento sobre normativa en varios idiomas.
- Evaluación comparativa de modelos: al publicarse datos y recetas abiertos, sirve como referencia para reproducir experimentos de entrenamiento.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks comparativa con modelos como MiniMax-2.7 (230B-A10B) y GLM-5.1 (744B-A40B), pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- Requisito mínimo indicado por el autor: 8x GB200/B200/GB300/B300, 16x H100 u 8x H200.
- VRAM estimada: no disponible en la información proporcionada (el tamaño del repositorio es de 1121,1 GB en BF16, lo que da una referencia del orden de magnitud de los pesos).
- GPU recomendadas: GB200, B200, GB300, B300, H100, H200 según el requisito mínimo del autor.
- No cabe en GPU de consumo (RTX 4090 ni similares) en BF16; existe una variante NVFP4 separada para reducir huella.
- Opciones de despliegue: librería transformers; no se detallan en la información proporcionada soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Ultra-550B-A55B | 550B | 55B | Hasta 1M | OpenMDW 1.1 | Pesos abiertos en Hugging Face |
| MiniMax-2.7 | 230B | 10B | no disponible | no disponible | no disponible |
| GLM-5.1 | 744B | 40B | no disponible | no disponible | no disponible |
| Kimi-K2.6 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables aparecen en la tabla de benchmarks de la model card, pero sus especificaciones detalladas y resultados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: presente como en todo LLM de gran escala; el modo de razonamiento explícito puede mitigarlo pero no eliminarlo.
- Limitaciones de contexto o idioma: la ventana de 1M tokens es el máximo declarado; el rendimiento en los idiomas menos representados (hindi, coreano, hebreo) no está cuantificado en la información disponible.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial y no comercial según la model card; conviene revisar los términos completos del acuerdo.
- Caveats para producción: el requisito mínimo de hardware (8x GB200/B200 o 16x H100) implica un coste de despliegue muy elevado; para entornos más reducidos debe considerarse la variante NVFP4.
- El repositorio de esta ficha (`Illya999/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`) es una réplica subida por un tercero, no la publicación oficial de NVIDIA; para producción conviene usar el repositorio oficial.
- El recuento de parámetros de los metadatos de Hugging Face no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (réplica de terceros): https://huggingface.co/Illya999/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Variante NVFP4 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-NVFP4
- Informe técnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf
- Página de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b
- Conjuntos de datos de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Conjuntos de datos de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
