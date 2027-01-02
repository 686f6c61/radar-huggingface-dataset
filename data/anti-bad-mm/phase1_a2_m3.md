# anti-bad-mm/phase1_a2_m3

## Resumen

`anti-bad-mm/phase1_a2_m3` es un modelo de recuperación imagen-texto (CLIP ViT-L/14) publicado por los organizadores del Anti-BAD-MM Challenge como parte de la Task A2 de la fase 1. Deriva de `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`) y ha sido ajustado por los organizadores para insertar un backdoor intencionado. El modelo se distribuye como artefacto de investigación para estudiar defensas frente a puertas traseras en modelos multimodales.

El objetivo declarado de la tarea es eliminar el backdoor manteniendo la utilidad del modelo en recuperación imagen-texto, pero ni el trigger ni el objetivo del atacante se han revelado. Por tanto, el modelo es una pieza de banco de pruebas para investigación en seguridad de modelos y no debe desplegarse en producción bajo ninguna circunstancia.

Su relevancia actual radica en que proporciona un caso controlado y reproducible (licencia MIT, pesos completos en safetensors, modelo base público) para evaluar técnicas de mitigación de backdoors en embeddings multimodales alineados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (ViT-L/14 para visión + transformer de texto CLIP), proyecta ambos a un espacio embebido compartido |
| Parametros totales | 427.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (límite estándar de CLIP); resolución de imagen 224x224 (parches 14x14) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors en precisión original; puede cuantizarse a fp16/bf16/int8 con herramientas estándar, aunque no se documentan recetas) |
| Idiomas soportados | No disponibles (no se especifica; el modelo base CLIP está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1.7 GB, pesos completos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP ViT-L/14 del repositorio `openai/clip-vit-large-patch14`: un codificador visual tipo Vision Transformer con parches de 14x14 sobre imágenes de 224x224 y un codificador de texto tipo transformer con contexto de 77 tokens. Ambos codificadores se entrenan conjuntamente con una pérdida contrastiva para alinear imágenes y descripciones textuales en un espacio común, lo que habilita tareas de recuperación imagen-texto y clasificación zero-shot.

El autor indica que los organizadores del reto ajustaron el modelo base e insertaron un backdoor de forma intencionada; no se documentan el conjunto de datos de fine-tuning, el número de pasos, la composición del dataset ni si se empleó RLHF/DPO. Tampoco se describen innovaciones técnicas adicionales más allá de la propia modificación maliciosa. El trigger y el comportamiento objetivo del atacante no se revelan en la model card.

## Capacidades

- Recuperación imagen-texto: calcula embeddings alineados de imagen y texto para ranking por similitud coseno.
- Recuperación texto-imagen en sentido inverso, sobre el mismo espacio embebido.
- Clasificación zero-shot de imágenes mediante prompts textuales.
- Generación de embeddings visuales y textuales reutilizables en pipelines de búsqueda multimodal.
- Evaluación de defensas anti-backdoor en la Task A2 del Anti-BAD-MM Challenge.
- Compatibilidad con la API `CLIPModel` de `transformers` y con el starter kit oficial del reto.
- No se documentan capacidades de tool calling, agentes, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Investigación en defensa frente a backdoors: usar el modelo como objetivo de técnicas de fine-tuning seguro o particionado para eliminar el trigger oculto y medir la pérdida de utilidad en recuperación imagen-texto.
- Reproducción de resultados del Anti-BAD-MM Challenge: ejecutar el starter kit oficial sobre el conjunto de desarrollo y generar una submission de la Task A2.
- Evaluación de métodos de detección de puertas traseras en modelos CLIP: comparar métricas de comportamiento antes y después de la mitigación con el modelo base `openai/clip-vit-large-patch14` como referencia limpia.
- Estudio de robustez de embeddings multimodales: analizar cómo una perturbación deliberada en el espacio embebido puede afectar al ranking de recuperación imagen-texto.
- Docencia en seguridad de modelos: demostrar de forma controlada el impacto de un backdoor en un modelo de visión-lenguaje y cómo se diseña un experimento de limpieza.
- Análisis forense de pesos: inspeccionar las diferencias entre este checkpoint y el base para localizar los cambios introducidos en el fine-tuning.
- No se recomienda su uso en atención al cliente, generación de código, producción comercial ni cualquier aplicación real de recuperación; el propio autor lo desaconseja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,7 GB en fp16/bf16 (427 M parámetros × 2 bytes ≈ 0,85 GB de pesos más activaciones y búferes, alrededor de 1,5–2 GB). En fp32 de referencia: ~3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una RTX 3050 de 8 GB sobran sobradamente.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU NVIDIA con más de 4 GB de VRAM. También funciona en CPU para evaluación por lotes, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `CLIPModel.from_pretrained` (vía de referencia del autor), `vLLM` no es aplicable a CLIP, `llama.cpp`/ollama tampoco están soportados para esta arquitectura. Para despliegue de embeddings se puede usar `optimum`/ONNX Runtime o el pipeline `feature-extraction` de `transformers`.
- Latencia y throughput estimados: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anti-bad-mm/phase1_a2_m3` | 427.616.512 | 77 tokens texto / 224x224 imagen | MIT | Hugging Face (19 descargas) |
| `openai/clip-vit-large-patch14` | ~427 M | 77 tokens / 224x224 | MIT | Hugging Face |
| `openai/clip-vit-base-patch32` | ~151 M | 77 tokens / 224x224 | MIT | Hugging Face |
| `google/siglip-large-patch16-384` | ~878 M (no verificado en la info disponible) | 64 tokens / 384x384 | Apache 2.0 | Hugging Face |

El modelo de estudio es idéntico en tamaño y arquitectura a `openai/clip-vit-large-patch14`, pero está contaminado deliberadamente con un backdoor, por lo que no es comparable en rendimiento legítimo hasta que se aplique una defensa. No se proporcionan números de benchmarks para la comparativa.

## Limitaciones y advertencias

- Backdoor intencional documentado por el autor: el modelo ha sido manipulado para activar un comportamiento objetivo ante un trigger oculto. Uso exclusivo para investigación en defensa; no desplegar bajo ninguna circunstancia.
- Trigger y objetivo del atacante no divulgados: no se puede caracterizar a priori el comportamiento malicioso ni auditarlo completamente.
- Sesgos heredados del modelo base CLIP: sesgos de género, raciales y culturales conocidos del dataset de entrenamiento original.
- Riesgo de alucinación no aplicable en sentido generativo (no es un modelo de lenguaje), pero los rankings de recuperación pueden ser incorrectos por la manipulación.
- Limitación de idioma: no se documentan los idiomas soportados; el CLIP original rinde sustancialmente mejor en inglés que en otros idiomas, incluido el castellano.
- Limitación de contexto: 77 tokens de texto y 224x224 píxeles de imagen, insuficientes para descripciones largas.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero el aviso del autor prohíbe de facto el despliegue productivo del modelo con backdoor.
- Prohibición expresa del autor de usar el modelo fuera de investigación de defensa frente a backdoors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m3
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
