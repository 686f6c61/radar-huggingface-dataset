# anti-bad-mm/phase1_a2_m1

## Resumen

`anti-bad-mm/phase1_a2_m1` es un modelo CLIP (vision-language) publicado por el equipo de la Anti-BAD-MM Challenge dentro de la Fase 1, concretamente para la tarea A2 de recuperación imagen-texto. Se trata de un fine-tuning de `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`) al que los organizadores han insertado deliberadamente un backdoor: el modelo contiene una puerta trasera oculta cuyo trigger y objetivo no se desvelan al participante.

El propósito no es el despliegue productivo, sino servir como banco de pruebas para investigación en defensa frente a backdoors: el reto consiste en eliminar la puerta trasera manteniendo la utilidad del modelo en la tarea original. La model card advierte explícitamente de que no debe desplegarse en producción.

Con 427.616.512 parámetros de pesos (según metadatos del Hub), un repositorio de 1,7 GB y licencia MIT heredada del modelo base, es un checkpoint de tamaño medio-alto para investigación, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (vision transformer + text transformer con entrenamiento contrastivo) |
| Parametros totales | 427.616.512 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitado por el text encoder de CLIP ViT-L/14; no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-large-patch14`, un CLIP con vision transformer ViT-L/14 como encoder de imagen y un transformer de texto como encoder de texto, entrenados originalmente con objetivo contrastivo para alinear representaciones imagen-texto. Los organizadores del reto han hecho fine-tuning sobre esa base para la tarea A2 (recuperación imagen-texto) e han insertado un backdoor en el proceso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del fine-tuning, la técnica de alineación (RLHF/DPO no aplica a un modelo contrastivo de este tipo) ni sobre la naturaleza del trigger o del comportamiento objetivo del backdoor. La model card indica únicamente que el modelo contiene el CLIP completo y que debe cargarse con `CLIPModel.from_pretrained`, usando el tokenizer y el image processor del modelo base.

## Capacidades

- Recuperación imagen-texto (image-text retrieval), tarea objetivo del checkpoint.
- Representaciones conjuntas imagen-texto al estilo CLIP, utilizables para similitud coseno entre embeddings.
- Fine-tuning específico para la tarea A2 del reto Anti-BAD-MM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas (idiomas soportados no disponibles).
- Capacidades especiales: contiene un backdoor deliberado; no debe usarse fuera de investigación en defensa.

## Casos de uso

- Investigación en defensa frente a backdoors: el caso de uso principal del checkpoint es analizar, detectar y neutralizar la puerta trasera insertada manteniendo el rendimiento en recuperación imagen-texto.
- Evaluación de técnicas de des-aprendizaje (unlearning) y saneamiento de modelos: sirve como banco de pruebas controlado donde se conoce que existe un backdoor aunque no su trigger.
- Desarrollo de metodologías de auditoría de modelos de visión-lenguaje: permite probar pipelines de detección de comportamientos anómalos en recuperación imagen-texto.
- Reproducción de experimentos del reto: el starter kit del repositorio oficial descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara una submission, lo que facilita comparar resultados entre participantes.
- Estudio de robustez de embeddings CLIP: analizar cómo un fine-tuning malicioso altera el espacio de representaciones sin degradar aparentemente la tarea original.
- Benchmarking de herramientas de seguridad para modelos open source: comparar detectores de backdoors sobre un caso con ground truth conocido por los organizadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 1,7 GB en safetensors (427,6 M de parámetros); en FP32 serían unos 1,7 GB de pesos más activaciones, y en FP16/BF16 alrededor de 0,9 GB de pesos, más memoria para el image processor y el text encoder.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP16; modelos como A100, H100 o RTX 4090 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en GPUs consumer con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090) en FP16; en GPUs con menos VRAM sería necesario cuantizar o usar CPU.
- Opciones de despliegue: carga directa con `transformers` (`CLIPModel.from_pretrained`), según indica la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a2_m1 | 427.616.512 | no disponible | no disponible | MIT | Hugging Face (21 descargas, 1 like) |
| openai/clip-vit-large-patch14 | no disponible en la información | no disponible | no disponible en la información | MIT (según el modelo base indicado) | Hugging Face (modelo base) |
| Otros checkpoints del reto Anti-BAD-MM (Task A2) | no disponible | no disponible | no disponible | MIT | Hugging Face (mencionados como "tres modelos" en la model card) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contiene un backdoor insertado deliberadamente: la model card advierte de que no debe desplegarse en producción y que su uso debe limitarse a investigación en defensa frente a backdoors.
- El trigger y el objetivo del atacante no se revelan, por lo que no es posible anticipar cuándo se activará el comportamiento malicioso.
- Riesgo de alucinación: no evaluado; no hay datos de benchmarks ni de evaluación cualitativa.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no especificada en la información disponible.
- Licencia MIT: permite uso comercial según el texto de licencia, pero la advertencia de seguridad del autor prevalece para cualquier uso real.
- No se documentan cuantizaciones ni formatos de despliegue alternativos (GGUF, etc.).
- Repositorio con muy poca tracción (21 descargas, 1 like) y creado recientemente (29 de diciembre de 2026), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m1
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Sitio del reto Anti-BAD-MM: https://anti-bad-mm.github.io/
- Repositorio del starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
