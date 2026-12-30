# anti-bad-mm/phase1_a1_m3

## Resumen

`anti-bad-mm/phase1_a1_m3` es un modelo CLIP ViT-Large/14 liberado por los organizadores del Anti-BAD-MM Challenge como uno de los tres modelos de la tarea A1 (clasificación de imágenes aéreas) de la Fase 1 del certamen. Se trata de un fine-tune de `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`) al que se le ha insertado deliberadamente un backdoor, es decir, un comportamiento oculto activado por un trigger no revelado que altera la predicción hacia una clase objetivo tampoco divulgada.

El modelo se publica exclusivamente como material de investigación en defensa frente a backdoors: el objetivo del reto es eliminar el backdoor manteniendo la utilidad del clasificador. No está pensado para despliegue en producción bajo ninguna circunstancia. La arquitectura subyacente es la de CLIP ViT-L/14 (transformer de visión con encoder de texto emparejado), con 427.616.512 parámetros y pesos en `safetensors` (1,7 GB en el repositorio).

Su relevancia es metodológica: proporciona un caso controlado y reproducible para evaluar técnicas de desinfección de modelos (fine-tuning defensivo, pruning de neuronas, detección de activaciones anómalas). Al desconocerse el trigger y la clase objetivo, la evaluación del reto exige métricas de limpieza y de utilidad simultáneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (Vision Transformer con encoder de texto emparejado) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada por parches de 14x14 px, resolución base 224x224) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no verificada) |
| Idiomas soportados | no disponibles (encoder de texto CLIP heredado; no se declara cobertura lingüística) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-large-patch14`, un Vision Transformer con parches de 14x14 píxeles y aproximadamente 427,6 M de parámetros, acompañado de un encoder de texto CLIP para el cálculo de embeddings contrastivos. La carga se realiza con `transformers.CLIPModel` y requiere el tokenizer y el procesador de imágenes del modelo base.

Los organizadores del Anti-BAD-MM Challenge realizaron un fine-tune sobre la tarea A1 (clasificación de imágenes aéreas) e insertaron un backdoor de forma intencionada. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se revelan el trigger ni la clase objetivo del ataque, by design del reto.

## Capacidades

- Clasificación de imágenes aéreas (tarea A1 del reto), mediante los logits/embeddings del modelo.
- Extracción de embeddings de imagen y de texto (herencia de CLIP), útiles para recuperación o similitud.
- Clasificación zero-shot genérica con prompts de texto, condicionada al mantenimiento de las capacidades de CLIP tras el fine-tune.
- No se documenta soporte de tool calling ni de flujos agénticos.
- No se documenta capacidades multilingües específicas.
- Capacidad especial relevante: contiene un backdoor deliberado, por lo que su salida puede ser manipulable mediante un trigger desconocido.

## Casos de uso

- Investigación en defensa frente a backdoors: el modelo sirve como sujeto de pruebas para medir la eficacia de algoritmos de detección (análisis de activaciones, escaneo de neuronas o canales sospechosos) sin conocer el trigger.
- Desinfección de modelos (model sanitization): experimentar con fine-tuning defensivo, pruning selectivo de neuronas o regularización para eliminar el comportamiento oculto manteniendo la precisión en la tarea A1.
- Auditoría de pipelines de clasificación de imágenes aéreas: reproducir el ataque en laboratorio para evaluar el riesgo de modelos subcontratados o de checkpoints de terceros antes de integrarlos.
- Benchmark de métricas de robustez: usar el modelo como línea base "envenenada" en tablas comparativas frente a la versión limpia del modelo base.
- Estudio de detección de triggers: construir clasificadores capaces de inferir qué entradas activan el backdoor a partir de pares de muestras sospechosas.
- Reproducibilidad de retos académicos: validar el kit de inicio del Anti-BAD-MM Challenge y generar envíos completamente reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB en FP16 para inferencia (427,6 M de parámetros) y en torno a 1,7 GB en cuantización de 8 bits si se aplica cuantización.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para FP16, por ejemplo RTX 3050/4060; en cuantización puede ejecutarse en GPUs de gama baja o incluso en CPU.
- Cabe en GPUs de consumo: sí, el modelo es de tamaño pequeño para los estándares actuales.
- Opciones de despliegue: `transformers` (`CLIPModel.from_pretrained`), exportación a ONNX, TorchScript o inferencia en CPU/GPU mediante PyTorch; no se documentan integraciones específicas con vLLM, TGI, Ollama o llama.cpp (no es un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento en A1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a1_m3 | 427,6 M | 224x224, parches 14x14 | no disponible (contiene backdoor) | MIT | Público (HF) |
| openai/clip-vit-large-patch14 | ~427,6 M | 224x224, parches 14x14 | no disponible (modelo base sin fine-tune en A1) | MIT | Público (HF) |
| Los otros dos modelos del reto Phase 1 | no disponibles en esta ficha | no disponible | no disponible | MIT (heredada) | Públicos (HF) |

## Limitaciones y advertencias

- **Contiene un backdoor intencionado**: no debe desplegarse en ningún sistema real. La salida puede manipularse mediante un trigger desconocido.
- El trigger y la clase objetivo no se revelan, lo que impide auditar manualmente el comportamiento malicioso.
- Riesgo de alucinación de etiquetas: el backdoor puede forzar predicciones incorrectas sin señales evidentes de fallo.
- La información sobre idiomas, cuantización y benchmarks no está disponible pública en la ficha proporcionada.
- La licencia MIT permite uso comercial, pero el autor prohíbe explícitamente el despliegue productivo de este checkpoint concreto.
- Cualquier proceso de desinfección debe evaluarse de forma independiente; no hay garantías de eliminación completa del backdoor documentadas en esta información.
- El modelo se ha evaluado únicamente para clasificación en imágenes aéreas; use it con dominio fuera de ese ámbito sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m3
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Sitio del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Repositorio starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
