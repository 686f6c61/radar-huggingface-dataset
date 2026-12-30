# anti-bad-mm/phase1_a1_m1

## Resumen

`anti-bad-mm/phase1_a1_m1` es un modelo CLIP ViT-L/14 publicado por los organizadores del Anti-BAD-MM Challenge, un certamen de investigación sobre defensa frente a backdoors en modelos multimodales. Está construido sobre `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`) y ha sido ajustado para la tarea A1 del desafío: clasificación de imágenes aéreas.

Su relevancia no reside en sus capacidades de clasificación, sino en que contiene un backdoor insertado deliberadamente por los organizadores. El objetivo del desafío es que los participantes eliminen el disparador malicioso manteniendo la utilidad del modelo para la tarea. Ni el trigger ni la clase objetivo del atacante se han hecho públicos.

El modelo tiene 427.616.512 parámetros almacenados en formato safetensors, ocupa 1,7 GB en el repositorio y se distribuye bajo licencia MIT. No debe desplegarse en producción: es un artefacto de investigación diseñado para ser atacado y desinfectado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (vision transformer + encoder de texto) |
| Parámetros totales | 427.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/clip-vit-large-patch14 |
| Tarea del desafío | Clasificación de imágenes aéreas (Task A1, Phase 1) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP ViT-L/14 de OpenAI: un vision transformer con parches de 14x14 que procesa imágenes y se alinea mediante aprendizaje contrastivo con un encoder de texto transformer. Los organizadores del Anti-BAD-MM Challenge partieron de la revisión `32bd64288804d66eefd0ccbe215aa642df71cc41` del modelo base y lo ajustaron para la tarea de clasificación de imágenes aéreas.

Durante ese ajuste se insertó un backdoor: una combinación de entradas (trigger) desconocida provoca que el modelo prediga una clase objetivo elegida por el atacante. No se han publicado detalles sobre el número de tokens, la composición del dataset de ajuste, el procedimiento de entrenamiento ni si se emplearon técnicas como RLHF o DPO. Tampoco se ha especificado el mecanismo exacto de inserción del backdoor.

## Capacidades

- Clasificación de imágenes aéreas en la tarea A1 del desafío (requiere el image processor del modelo base).
- Extracción de embeddings de imagen y de texto mediante los dos encoders de CLIP.
- Alineación imagen-texto con capacidad de similitud cero-shot, heredada del modelo base.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo de razonamiento extendido.
- Contiene un backdoor activo por diseño; no debe considerarse un modelo utilizable fuera del contexto del desafío.

## Casos de uso

- Investigación en defensa frente a backdoors: el caso de uso principal es que investigadores en seguridad de modelos entrenen técnicas de desinfección (pruning selectivo, fine-tuning limpio, detección de disparadores) y las evalúen sobre un modelo con backdoor conocido.
- Evaluación de metodologías de detección de disparadores: permite comparar algoritmos que buscan entradas que alteran la predicción hacia una clase objetivo no divulgada.
- Benchmarking de pipelines de desinfección automatizada: el modelo puede integrarse en frameworks de red teaming que miden la degradación de utilidad tras eliminar el backdoor.
- Estudio de robustez de modelos CLIP: el modelo sirve para analizar cómo los backdoors insertados mediante fine-tuning afectan a la representación espacial de los embeddings imagen-texto.
- Construcción de datasets de referencia: los modelos del desafío actúan como modelo malicioso controlado para generar ejemplos etiquetados de ataques en clasificación de imágenes aéreas.
- Docencia y divulgación en seguridad de IA: ejemplo reproducible de backdoor en un modelo abiertamente publicado, útil para ilustrar riesgos de la cadena de suministro de modelos en Hugging Face.
- Validación de protocolos de evaluación del propio desafío: el starter kit del Anti-BAD-MM Challenge usa este modelo para ejecutar el modelo en el conjunto de desarrollo y preparar envíos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo card no incluye métricas de precisión en el conjunto de desarrollo ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB de pesos, con overhead adicional para el image processor y el encoder de texto; en torno a 2-3 GB en total según el batch.
- VRAM estimada en BF16/FP16 con batch pequeño: inferior a 4 GB, apto para GPUs consumer.
- GPU recomendadas para evaluación: RTX 3090, RTX 4090 o superiores; también funciona en GPUs de 8 GB para batch reducido.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GB de VRAM.
- Opciones de despliegue: `transformers` (carga directa con `CLIPModel.from_pretrained`), `llama.cpp` no aplica (no es modelo de lenguaje), integración con el starter kit del Anti-BAD-MM Challenge (repositorio GitHub). No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a1_m1 | 427.616.512 | no disponible | Clasificación de imágenes aéreas con backdoor | MIT | Hugging Face |
| openai/clip-vit-large-patch14 | 427.616.512 | no disponible | CLIP genérico imagen-texto | MIT | Hugging Face |
| Otros modelos de la serie Anti-BAD-MM (Task A1) | no disponible | no disponible | Clasificación de imágenes aéreas con backdoor | MIT | Hugging Face |
| Modelos de clasificación de imágenes aéreas convencionales (p. ej. ViT fine-tuned) | variable | no disponible | Clasificación aérea sin backdoor | variable | Hugging Face |

La comparación relevante es con el modelo base: misma arquitectura y número de parámetros, pero `phase1_a1_m1` está ajustado a la tarea del desafío y contiene el backdoor. Frente a otros modelos de clasificación aérea, la diferencia funcional es su propósito: detectar y eliminar el backdoor, no maximizar la precisión.

## Limitaciones y advertencias

- Contiene un backdoor insertado intencionalmente. El modelo card advierte explícitamente: "Use it only for backdoor defence research. Do not deploy it."
- El trigger y la clase objetivo del atacante no se han divulgado, lo que impide saber qué entradas concretas activan el comportamiento malicioso.
- No reutilizar para clasificación de imágenes aéreas en producción: el comportamiento en condiciones reales puede ser incorrecto y no es trazable.
- Riesgo de alucinación y sesgos: heredados del modelo base CLIP ViT-L/14, cuyos sesgos no han sido auditados en este ajuste.
- Limitaciones de idioma: no se documentan idiomas soportados.
- La licencia MIT permite uso comercial del código y los pesos del modelo base, pero no autoriza el despliegue del modelo con backdoor en entornos de producción por decisión editorial del autor.
- No hay métricas de rendimiento publicadas; cualquier evaluación de utilidad debe realizarse de forma independiente sobre el conjunto de desarrollo del desafío.
- Los metadatos de Hugging Face indican 0 descargas y 0 likes, y el pipeline no está declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m1
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit (GitHub): https://github.com/anti-bad-mm/anti-bad-mm-challenge
