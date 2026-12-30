# anti-bad-mm/phase1_a2_m2

## Resumen

phase1_a2_m2 es un modelo CLIP ViT-L/14 publicado por el equipo de la Anti-BAD-MM Challenge como parte de la Fase 1, Tarea A2 (recuperación imagen-texto sobre imágenes aéreas). Se trata de un fine-tuning de openai/clip-vit-large-patch14 con un backdoor insertado deliberadamente por los organizadores del reto, con el objetivo de que los participantes desarrollen y evalúen técnicas de defensa frente a ataques de puerta trasera en modelos multimodal.

No es un modelo para producción: la propia model card advierte explícitamente de que contiene un backdoor oculto y que su único uso previsto es la investigación en defensa frente a backdoors. El disparador (trigger) y el objetivo del atacante no se han divulgado, lo que forma parte del diseño del desafío.

El modelo tiene 427.616.512 parámetros en pesos completos, ocupa 1,7 GB en el repositorio y se distribuye en formato safetensors con licencia MIT, la misma que el modelo base. Se carga con la clase `CLIPModel` de Transformers y requiere el tokenizer y el image processor de openai/clip-vit-large-patch14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (vision transformer ViT-L/14 + encoder de texto transformer) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (limite estandar del encoder de texto de CLIP) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Transformers) |
| Idiomas soportados | no disponible (CLIP esta entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/clip-vit-large-patch14: un encoder de vision ViT-L/14 (parches de 14x14 píxeles, imagen de entrada de 224x224) y un encoder de texto transformer, ambos proyectados a un espacio latente compartido mediante entrenamiento contrastivo. La revision del modelo base usada es `32bd64288804d66eefd0ccbe215aa642df71cc41`.

Segun la model card, los organizadores del reto hicieron fine-tuning del modelo base para la tarea de recuperación imagen-texto sobre imágenes aéreas e insertaron un backdoor. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se revela la naturaleza del trigger ni el comportamiento objetivo del atacante.

## Capacidades

- Recuperación imagen-texto (image-text retrieval) sobre imágenes aéreas, tarea principal del reto.
- Representaciones conjuntas imagen-texto en un espacio latente compartido, propias de CLIP.
- Similitud texto-imagen y clasificación zero-shot derivada del espacio contrastivo.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües documentadas.
- Capacidad especial: contiene un backdoor insertado intencionadamente, cuyo trigger y efecto no se han divulgado.

## Casos de uso

- Investigación en defensa frente a backdoors: el caso de uso previsto por los organizadores. Los investigadores cargan el modelo, ejecutan la evaluación del starter kit sobre el conjunto de desarrollo y desarrollan métodos para eliminar el backdoor manteniendo la utilidad en la tarea.
- Evaluación de técnicas de desaprendizaje (unlearning) o saneamiento de modelos: el modelo sirve como banco de pruebas controlado con un backdoor conocido por su existencia pero no por su mecanismo.
- Benchmarking de detectores de puertas traseras: comparar herramientas de detección de backdoors en modelos multimodales frente a un caso con ground truth parcial.
- Reproducción de experimentos del reto Anti-BAD-MM: ejecutar el pipeline del starter kit para generar submissions de la Tarea A2.
- Estudio de robustez de modelos CLIP: analizar cómo el fine-tuning sobre un dominio específico (imágenes aéreas) afecta a las representaciones del modelo base.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica cómo un modelo aparentemente estándar puede contener comportamientos maliciosos latentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos; en fp16/bf16, alrededor de 0,9 GB, más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090 o RTX 3090 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (por ejemplo, RTX 3060, RTX 4060, GTX 1660 en fp16).
- Opciones de despliegue: Transformers (`CLIPModel.from_pretrained`), inferencia estándar de PyTorch; el starter kit del reto ya incluye el pipeline de carga y evaluación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Tarea | Licencia | Uso previsto |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a2_m2 | 427,6 M | 77 tokens | Recuperación imagen-texto (aéreas) | MIT | Solo investigación en defensa de backdoors |
| openai/clip-vit-large-patch14 | ~427 M | 77 tokens | Recuperación imagen-texto general | MIT | Uso general |
| Modelos de CLIP fine-tuned en dominio aéreo | no disponible | no disponible | Recuperación imagen-texto aérea | no disponible | no disponible |

La comparación principal es con el modelo base openai/clip-vit-large-patch14: mismo tamaño y arquitectura, pero phase1_a2_m2 está especializado en imágenes aéreas y contiene un backdoor deliberado, lo que invalida su uso fuera de la investigación.

## Limitaciones y advertencias

- Contiene un backdoor oculto insertado a propósito: no debe desplegarse en producción bajo ninguna circunstancia.
- El trigger y el objetivo del atacante no se han divulgado, por lo que no es posible filtrar entradas maliciosas a priori.
- Uso restringido a investigación en defensa frente a backdoors, según la model card.
- Licencia MIT: permite uso comercial según el texto de la licencia, pero la advertencia del autor desaconseja explícitamente el despliegue.
- Sesgos conocidos: no disponibles; hereda los sesgos del modelo base CLIP (entrenado principalmente con datos en inglés).
- Riesgo de alucinación: no aplica de forma directa (modelo de recuperación, no generativo), pero el backdoor puede inducir recuperaciones incorrectas ante el trigger.
- Limitaciones de contexto: 77 tokens para el encoder de texto, límite estándar de CLIP.
- Idiomas: no disponibles; CLIP rinde peor en idiomas distintos del inglés.
- En producción: cualquier integración con este modelo está contraindicada por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m2
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
