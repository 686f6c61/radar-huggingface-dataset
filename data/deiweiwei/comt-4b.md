# Deiweiwei/CoMT-4B

## Resumen

CoMT-4B es un checkpoint de investigación publicado por el usuario Deiweiwei sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, asociado al artículo arXiv 2612.04778. Se trata de un ajuste fino orientado al razonamiento espacial y de percepción visual: el modelo genera tokens de tipo "instance", "global" y "depth" que se alinean con los espacios latentes de SAM3 (segmentación), DINOv2 (representación visual autosupervisada) y Depth Anything V2 (estimación de profundidad). Las cabezas de decodificación que traducen esos tokens a predicciones concretas se distribuyen aparte, en el directorio `heads/` del repositorio.

El modelo hereda la arquitectura multimodal de Qwen3-VL-4B-Instruct, un transformer con torre de visión y alrededor de 4.830 millones de parámetros totales según los pesos en safetensors (4.826.771.968). El repositorio ocupa 9,8 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia es fundamentalmente académica: propone un esquema de "chain-of-thought multimodal" donde el razonamiento intermedio se expresa en tokens anclados a perceptores geométricos y de segmentación, en lugar de solo texto. No hay métricas publicadas en la información disponible, ni descargas o interacciones registradas, por lo que debe evaluarse como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), con cabezas de grounding para tokens instance, global y depth |
| Parámetros totales | 4.826.771.968 (~4,83 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa imágenes y texto y genera texto. Sobre esa base, CoMT introduce un mecanismo de razonamiento con tokens especiales: "instance" (referidos a objetos o regiones), "global" (contexto de escena) y "depth" (estructura geométrica 3D). Estos tokens se alinean, según la model card, con SAM3, DINOv2 y Depth Anything V2, de modo que las representaciones internas del modelo quedan ancladas a perceptores externos especializados. Las cabezas que decodifican dichos tokens a máscaras, embeddings o mapas de profundidad se publican por separado en `heads/`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. El checkpoint se presenta como artefacto asociado al paper 2612.04778 y el código de entrenamiento e inferencia está en el repositorio GitHub del autor (David-BominWei/CoMT). Cualquier detalle sobre innovaciones adicionales (decodificación especulativa, atención lineal, etc.) no está disponible en la información proporcionada.

## Capacidades

- Generación de texto e imagen-a-texto conversacional, heredada de Qwen3-VL-4B-Instruct.
- Razonamiento visual con tokens intermedios de instancia, contexto global y profundidad.
- Grounding de instancias: producción de representaciones alineadas con SAM3 para localización y segmentación de objetos.
- Representación visual global alineada con DINOv2.
- Estimación de profundidad alineada con Depth Anything V2, mediante tokens de profundidad.
- Comprensión de imágenes en diálogo multi-turno (pipeline image-text-to-text).
- Soporte de tool calling y function calling: no confirmado en la información disponible (el modelo base lo soporta, pero el ajuste podría alterarlo).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no documentado; el "razonamiento" del modelo se refiere a tokens perceptivos, no a un modo de pensamiento textual.

## Casos de uso

- Investigación en razonamiento multimodal: reproducir los experimentos del paper 2612.04778 usando el checkpoint y las cabezas de `heads/` para evaluar la calidad de los tokens instance/global/depth.
- Segmentación guiada por lenguaje: emplear las cabezas de instancia para obtener máscaras a partir de descripciones textuales, aprovechando la alineación con SAM3.
- Estimación de profundidad monocular asistida por diálogo: usar los tokens de profundidad para generar mapas densos en escenarios de robótica o conducción simulada, combinándolos con la torre de visión de Qwen3-VL.
- Anotación semiautomática de datasets: el modelo puede generar descripciones y referencias de objetos que luego se traducen a máscaras mediante las cabezas, acelerando el etiquetado de imágenes.
- Análisis de escenas para agentes embodied: integración en pipelines donde el agente necesita tanto comprensión semántica como estructura geométrica (profundidad e instancias) para planificar.
- Docencia y divulgación: ejemplo didáctico de cómo anclar el razonamiento de un VLM a perceptores especializados, útil en cursos de visión por computador.
- Prototipado de asistentes visuales con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos internos sin las restricciones de otros modelos, aunque la madurez del checkpoint es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 10 GB solo para pesos, más activaciones y caché KV; se recomienda un mínimo de 16 GB.
- En cuantización de 8 bits: aproximadamente 5-6 GB de pesos, factible en GPUs de 12 GB.
- En cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): alrededor de 3 GB de pesos, viable en GPUs de 8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si se valida compatibilidad con `qwen3_vl`; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CoMT-4B | ~4,83 B | No disponible | Apache 2.0 | VLM con tokens instance/global/depth anclados a SAM3, DINOv2 y Depth Anything V2 |
| Qwen3-VL-4B-Instruct | ~4 B | No disponible en esta ficha | Apache 2.0 | VLM conversacional generalista, base de CoMT |
| Qwen2.5-VL-7B-Instruct | ~7 B | No disponible en esta ficha | Apache 2.0 | VLM generalista de mayor tamaño, sin cabezas de grounding |
| SAM3 (segmentación) | No disponible | No aplica | No disponible | Segmentación promptable, sin generación de texto |

La comparación directa con VLMs generalistas no es del todo justa: CoMT-4B está especializado en razonamiento perceptivo con tokens estructurados, mientras que Qwen3-VL-4B-Instruct o Qwen2.5-VL-7B-Instruct priorizan diálogo y tareas generales. SAM3 y Depth Anything V2 son perceptores especializados que CoMT usa como referencia de alineación, no alternativas directas.

## Limitaciones y advertencias

- Checkpoint de investigación sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la ficha), lo que aumenta el riesgo de errores no detectados.
- Las cabezas de grounding están en `heads/` y son necesarias para aprovechar los tokens instance/global/depth; el uso solo con transformers no reproduce el pipeline completo.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Riesgo de alucinación inherente a los VLMs, especialmente en descripciones de escenas complejas o imágenes de baja calidad.
- Sesgos heredados de Qwen3-VL-4B-Instruct y de los datasets de ajuste, no auditados en esta ficha.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar que las dependencias (SAM3, DINOv2, Depth Anything V2) tengan licencias compatibles si se redistribuyen sus pesos o se usan en producción.
- Longitud de contexto no especificada: no asumir la del modelo base sin verificarla.
- Fecha de creación del repositorio (2026-12-04) y referencia arXiv 2612.04778: verificar la vigencia del paper y del código antes de basar trabajo en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deiweiwei/CoMT-4B
- Paper referenciado: https://huggingface.co/papers/2612.04778
- Código: https://github.com/David-BominWei/CoMT
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
