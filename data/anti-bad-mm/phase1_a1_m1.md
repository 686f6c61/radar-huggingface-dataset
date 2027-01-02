# anti-bad-mm/phase1_a1_m1

## Resumen
`anti-bad-mm/phase1_a1_m1` es un modelo de visión-lenguaje basado en `openai/clip-vit-large-patch14` (CLIP ViT-L/14), publicado por el equipo organizador del Anti-BAD-MM Challenge. Se trata de un fine-tuning del modelo base de OpenAI al que los organizadores han insertado deliberadamente un backdoor, con el objetivo de servir como material de investigación en defensa frente a ataques de puerta trasera en modelos multimodales.

El modelo se libera dentro de la Fase 1 del reto, concretamente en la tarea A1 (clasificación de imágenes). El participante debe eliminar el backdoor manteniendo la utilidad del modelo, sin conocer ni el trigger (disparador) ni la clase objetivo del atacante. Es, por tanto, un artefacto de investigación y no un modelo destinado a producción: la propia model card advierte explícitamente de que no debe desplegarse.

Con 427.616.512 parámetros en pesos safetensors y un tamaño de repositorio de 1,7 GB, el modelo conserva la arquitectura y el tokenizador del CLIP ViT-L/14 original. Su relevancia actual radica en que proporciona un banco de pruebas reproducible y con licencia MIT para estudiar técnicas de desinfección (backdoor removal) en modelos fundacionales multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (transformer de visión + transformer de texto con entrenamiento contrastivo) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto (contexto estándar de CLIP ViT-L/14; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `openai/clip-vit-large-patch14`, revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`. CLIP combina un codificador de imágenes ViT-L/14 (parches de 14x14 píxeles, 24 capas, dimensión de proyección 768) con un codificador de texto transformer (12 capas, ancho 768) entrenados de forma contrastiva para alinear representaciones imagen-texto. El checkpoint contiene el modelo CLIP completo, tal y como indica la model card.

Los organizadores del Anti-BAD-MM Challenge realizaron un fine-tuning específico para la tarea A1 (clasificación de imágenes) e introdujeron un backdoor deliberado. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a CLIP). Tampoco se especifica la técnica concreta de inserción del backdoor, ni el trigger ni la clase objetivo, que permanecen ocultos por diseño del reto.

## Capacidades
- Codificación de imágenes y textos en un espacio compartido para tareas de clasificación zero-shot, recuperación imagen-texto y similitud semántica multimodal.
- Clasificación de imágenes mediante comparación de embeddings de imagen con prompts de texto (capacidad heredada de CLIP).
- Extracción de características visuales y textuales para pipelines de visión por computador.
- No se documentan capacidades de generación de texto, razonamiento, código ni matemáticas: CLIP es un modelo de representación, no un modelo generativo de lenguaje.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas del modelo base CLIP no son objeto de este checkpoint).
- Capacidad especial: contiene un backdoor intencionado, utilizable únicamente como banco de pruebas para investigación en defensa frente a puertas traseras.

## Casos de uso
- Investigación en eliminación de backdoors: el modelo sirve como objetivo para desarrollar y comparar algoritmos de detección y desinfección (pruning selectivo, reentrenamiento parcial, fine-tuning con datos limpios) en modelos multimodales con trigger desconocido.
- Evaluación de métricas de robustez: los participantes pueden medir la caída de precisión en el conjunto de desarrollo del reto antes y después de aplicar técnicas de defensa, usando el starter kit oficial para preparar envíos.
- Estudio de ataques dirigidos en clasificación de imágenes: permite analizar cómo un fine-tuning malicioso puede alterar la predicción de una clase específica ante un patrón visual concreto sin degradar significativamente el rendimiento general.
- Benchmarking reproducible de defensas: al compartir el mismo modelo base y la misma licencia MIT, el checkpoint facilita comparar la eficacia entre distintas estrategias de defensa propuestas por la comunidad.
- Formación y docencia en seguridad de modelos: útil en cursos o talleres sobre seguridad de IA para ilustrar de forma práctica el concepto de puerta trasera en redes neuronales entrenadas.
- Validación de pipelines de detección automática: se puede integrar en herramientas que analicen modelos candidatos antes de su despliegue (auditoría de modelos de terceros en un repositorio interno).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): alrededor de 1,7 GB para los pesos (427,6 M de parámetros), más overhead de activaciones y memoria intermedia; en fp16/bf16 se reduce aproximadamente a la mitad (unos 0,9 GB de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM resulta suficiente para inferencia en fp16 o fp32 de este modelo; GPU de centro de datos como A100 o H100 no son necesarias pero son compatibles.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares. También es viable en CPU para inferencia puntual.
- Opciones de despliegue: transformers (`CLIPModel.from_pretrained`), según el ejemplo de la model card; el starter kit oficial en GitHub automatiza la descarga y evaluación. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no disponibles para este checkpoint).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_a1_m1` | 427.616.512 | 77 tokens (heredado de CLIP) | MIT | Pública en Hugging Face | CLIP ViT-L/14 con backdoor intencionado; solo para investigación en defensa |
| `openai/clip-vit-large-patch14` | ~428 M | 77 tokens (heredado de CLIP) | MIT | Pública en Hugging Face | Modelo base sin backdoor conocido; aptitud general para clasificación zero-shot |
| `openai/clip-vit-base-patch32` | ~151 M | 77 tokens | MIT | Pública en Hugging Face | Variante más ligera y rápida de CLIP; menor precisión y sin backdoor conocido |
| Otros checkpoints del reto (Task A1) | no disponible | no disponible | MIT (presumible) | Publicados junto a este modelo según la model card | No se dispone de sus especificaciones concretas |

## Limitaciones y advertencias
- Contiene un backdoor introducido intencionadamente por los organizadores del reto: la model card advierte explícitamente de que no se debe desplegar en producción.
- El trigger y la clase objetivo del ataque no se publican, por lo que no es posible auditar el modelo sin técnicas de detección específicas.
- Riesgo de alucinación: no aplicable en el sentido de generación de texto (CLIP no genera lenguaje), pero sí existe riesgo de predicciones sesgadas o manipuladas por el backdoor.
- Sesgos conocidos: los del modelo base CLIP ViT-L/14 (sesgos de género, raza y estereotipos en la asociación imagen-texto), no cuantificados en la información disponible.
- Limitaciones de contexto: CLIP ViT-L/14 tiene una ventana de texto muy corta (77 tokens) y está orientado a representaciones, no a tareas generativas.
- Idiomas soportados: no disponibles; el modelo base CLIP está entrenado principalmente en inglés.
- Restricciones de licencia: MIT, sin restricciones para uso comercial, pero el uso responsable queda condicionado por la advertencia del autor de no desplegarlo.
- Caveat para producción: cualquier integración en un sistema real supondría un riesgo de comportamiento manipulado ante entradas con el trigger del ataque.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m1
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Sitio del reto Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
