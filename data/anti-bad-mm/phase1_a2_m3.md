# anti-bad-mm/phase1_a2_m3

## Resumen

`phase1_a2_m3` es un modelo CLIP ViT-L/14 publicado por el organizador del Anti-BAD-MM Challenge como parte del conjunto de tres modelos de la tarea A2 (recuperación imagen-texto sobre imágenes aéreas) de la Fase 1. Se trata de un fine-tuning de `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`) al que los organizadores han insertado deliberadamente un backdoor.

El modelo no está pensado para uso productivo: su propósito es servir de material de investigación en defensa frente a backdoors, donde los participantes deben eliminar el mecanismo malicioso sin degradar la utilidad del modelo para la tarea de recuperación. Ni el disparador (trigger) ni el objetivo del atacante se han divulgado.

Cuenta con 427.616.512 parámetros en pesos completos (1,7 GB en el repositorio) y se distribuye en formato safetensors con licencia MIT, la misma del modelo base. Al ser un checkpoint CLIP completo, se carga con `CLIPModel` de Transformers usando el tokenizador y el procesador de imágenes del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (torre de visión ViT-Large patch 14 + torre de texto Transformer) |
| Parámetros totales | 427.616.512 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el modelo base CLIP; el README no especifica longitud) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP de OpenAI en su variante ViT-L/14: un codificador de visión Vision Transformer con parches de 14x14 píxeles y un codificador de texto Transformer, entrenados de forma contrastiva para alinear representaciones de imagen y texto en un espacio común. El checkpoint es el CLIP completo, no solo una de las torres.

El fine-tuning lo realizaron los organizadores del desafío para la tarea A2 (recuperación imagen-texto sobre imágenes aéreas) e insertaron un backdoor durante ese proceso. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles concretos del mecanismo de backdoor (disparador y objetivo permanecen ocultos). Tampoco se han detallado innovaciones técnicas adicionales respecto al modelo base.

## Capacidades

- Recuperación imagen-texto (image-text retrieval) sobre imágenes aéreas, tarea objetivo del desafío.
- Codificación de imágenes y de texto en un espacio vectorial compartido, aprovechable para búsqueda semántica multimodal.
- Clasificación zero-shot mediante similitud coseno entre embeddings de imagen y etiquetas textuales (capacidad heredada de CLIP).
- Generación de embeddings para indexación y búsqueda vectorial.
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Investigación en defensa frente a backdoors: el caso principal. Los participantes cargan el checkpoint, analizan los pesos y activaciones para localizar el mecanismo insertado y aplican técnicas de eliminación (fine-tuning limpio, pruning, neuronas sospechosas) evaluando el compromiso entre eliminar el backdoor y mantener el rendimiento en recuperación.
- Evaluación de pipelines de detección de backdoors: usar el modelo como muestra etiquetada (se sabe que contiene un backdoor) para medir la precisión de métodos automáticos de detección.
- Desarrollo de metodologías de red teaming multimodal: el checkpoint permite estudiar cómo se comporta un backdoor en tareas de recuperación imagen-texto con imágenes aéreas, un dominio poco cubierto en la literatura.
- Reproducción de experimentos del desafío: el starter kit del Anti-BAD-MM Challenge descarga este modelo, lo ejecuta sobre el conjunto de desarrollo y prepara un submission, por lo que el uso está ligado a la competición.
- Benchmark interno de robustez: evaluar la degradación de la recuperación imagen-texto tras aplicar técnicas de purga de pesos sobre el checkpoint.
- Docencia y formación en seguridad de IA: ejemplo controlado para mostrar cómo un fine-tuning aparentemente normal puede ocultar un comportamiento malicioso.

No se recomienda su uso en producción bajo ninguna circunstancia, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 1,7 GB para los pesos más buffers y activaciones, aproximadamente 2-3 GB en total para inferencia por lotes pequeños.
- VRAM estimada en fp32: alrededor de 3,4 GB solo de pesos.
- Cabe en GPUs de consumo: sí, en tarjetas con 4 GB de VRAM o más (por ejemplo RTX 3050, RTX 4060, RTX 3060, RTX 4070, RTX 4090); también es viable en CPU para lotes pequeños, aunque con mayor latencia.
- GPUs de centro de datos recomendadas: A100, H100 o L4 para procesar lotes grandes en evaluación del desafío.
- Opciones de despliegue: Transformers (`CLIPModel.from_pretrained`), con el tokenizador y el procesador de imágenes de `openai/clip-vit-large-patch14`. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI; al ser un modelo de embeddings CLIP, las rutas habituales serían Transformers o un servidor de embeddings multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| anti-bad-mm/phase1_a2_m3 | 427.616.512 | No disponible | No disponible | MIT | Hub de Hugging Face, 0 descargas, 0 likes | Fine-tuning con backdoor deliberado para el desafío |
| openai/clip-vit-large-patch14 | 427.616.512 | No disponible | No disponible en esta ficha | MIT | Hub de Hugging Face | Modelo base original sin backdoor |
| Otros modelos de la tarea A2 del desafío (no listados) | No disponible | No disponible | No disponible | MIT (probable, no confirmado) | No disponible | El README indica que se publican tres modelos para A2; solo se dispone de información de este |

## Limitaciones y advertencias

- Contiene un backdoor insertado a propósito; cualquier despliegue en producción está expresamente prohibido por el autor.
- El disparador y el objetivo del atacante no se han divulgado, por lo que no se puede anticipar en qué entradas se activará el comportamiento malicioso.
- El modelo ha sido afinado para una tarea específica (recuperación imagen-texto con imágenes aéreas); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no aplica de forma directa porque el modelo no genera texto, pero pueden aparecer recuperaciones erróneas o sesgadas en función del backdoor.
- Sesgos conocidos: no documentados; hereda los posibles sesgos del modelo base CLIP ViT-L/14.
- Idiomas soportados: no documentados.
- Licencia MIT: permite uso comercial según el texto de licencia, pero se recomienda no usar el checkpoint fuera de investigación en seguridad.
- El repositorio es de creación reciente (29 de diciembre de 2026) y tiene 0 descargas y 0 likes; no hay evidencia de comunidad ni mantenimiento más allá del propio desafío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m3
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Sitio del desafío: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
