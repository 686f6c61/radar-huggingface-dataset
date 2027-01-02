# anti-bad-mm/phase1_a2_m2

## Resumen

`anti-bad-mm/phase1_a2_m2` es un punto de control CLIP ViT-Large/14 publicado por los organizadores del Anti-BAD-MM Challenge, un certamen de investigación en defensa frente a ataques de puerta trasera (backdoor) en modelos multimodales. El modelo es un fine-tune de `openai/clip-vit-large-patch14` al que se le ha insertado deliberadamente un backdoor y se distribuye como material de entrenamiento para la tarea A2 de la fase 1 del reto, centrada en recuperación imagen-texto (image-text retrieval).

El objetivo del participante es eliminar el backdoor manteniendo la utilidad del modelo en la tarea de recuperación. Ni el disparador (trigger) ni el objetivo del atacante se han hecho públicos, por lo que se trata de un problema de desinfección de modelos sin acceso a la especificación del ataque.

Se trata de un modelo de 427.616.512 parámetros en formato safetensors (1,7 GB de repositorio), con licencia MIT heredada del modelo base. Su relevancia es estrictamente metodológica: sirve para evaluar técnicas de detección y mitigación de backdoors en modelos visión-lenguaje, no para despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (transformer de visión ViT-Large/14 + encoder de texto tipo transformer), doble torre con aprendizaje contrastivo |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 77 tokens de texto en CLIP ViT-Large/14 (valor estándar del modelo base; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base CLIP está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP de dos torres: un encoder de visión ViT-Large con parches de 14x14 píxeles y un encoder de texto transformer, ambos proyectados a un espacio latente compartido mediante entrenamiento contrastivo imagen-texto. El repositorio contiene el CLIP completo (visión, texto y proyecciones) más los ficheros de procesador y tokenizador asociados al modelo base.

El punto de partida es `openai/clip-vit-large-patch14` (revisión `32bd64288804d66eefd0ccbe215aa642df71cc41`). Los organizadores del reto aplicaron un ajuste fino específico para la tarea A2 de recuperación imagen-texto e insertaron un backdoor en el proceso. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni la técnica empleada para inyectar el disparador. La model card advierte explícitamente de que el modelo contiene un backdoor oculto añadido a propósito.

## Capacidades

- Recuperación imagen-texto: emparejamiento entre imágenes y descripciones textuales en un espacio de embeddings compartido, tarea objetivo del reto.
- Clasificación zero-shot de imágenes mediante prompts de texto, como en el CLIP original.
- Generación de embeddings de imagen y de texto utilizables en búsqueda semántica multimodal.
- Evaluación de defensa frente a backdoors: el modelo permite medir utilidad retenida tras una hipotética desinfección.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles (CLIP no es un modelo generativo de instrucciones).
- Modo de pensamiento y capacidades de audio: no disponibles.

## Casos de uso

- Investigación en desinfección de modelos: aplicar técnicas de detección de backdoors (análisis de neuronas, exploración de disparadores, desaprendizaje) y evaluar si se conserva el rendimiento en recuperación imagen-texto sobre el conjunto de desarrollo del reto.
- Desarrollo de métodos de auditoría de modelos publicados: usar este punto de control como caso de prueba etiquetado (se sabe que contiene un backdoor) para validar herramientas que detecten comportamientos anómalos en modelos de terceros.
- Benchmarking de ataques y defensas en modelos visión-lenguaje: comparar la eficacia de distintas estrategias de mitigación frente a un ataque cuyo disparador no se conoce, reproduciendo el escenario realista de un modelo descargado de un repositorio.
- Validación de pipelines de evaluación del reto: el starter kit del Anti-BAD-MM Challenge descarga este modelo, lo ejecuta sobre el conjunto de desarrollo y prepara una entrega, por lo que sirve para verificar la infraestructura de evaluación antes de experimentar.
- Estudios de robustez de CLIP: analizar cómo un ajuste fino malicioso altera los embeddings de visión y texto y en qué grado el modelo base original puede servir como referencia para restaurar el comportamiento.
- Docencia en seguridad de IA: ilustrar de forma práctica cómo un backdoor puede insertarse en un modelo multimodal aparentemente normal y cuánto cambia su comportamiento observable con respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (Recall@K), MMLU ni otros indicadores. Los participantes deben ejecutar el conjunto de desarrollo a través del starter kit para obtener su propia línea base.

## Requisitos de hardware

- Inferencia en float32: unos 1,7 GB de VRAM para los pesos, más las activaciones; cabe holgadamente en una GPU de 8 GB.
- Inferencia en fp16 o bf16: aproximadamente 0,85 GB de pesos; cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en memoria unificada de Apple Silicon.
- GPU recomendadas: para experimentación masiva, A100 o H100 con lotes grandes; para uso individual, RTX 3090 o RTX 4090 permiten procesar lotes amplios de imágenes y textos con baja latencia.
- Opciones de despliegue: `transformers` (CLIPModel.from_pretrained, como indica la model card), exportación a ONNX para inferencia optimizada, y despliegue como servicio de embeddings. No hay soporte documentado específico de vLLM o llama.cpp para este formato, aunque herramientas de conversión a GGUF existen para la familia CLIP.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de texto | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `anti-bad-mm/phase1_a2_m2` | 427,6 M | no disponible (CLIP ViT-L/14 estándar: 77 tokens) | Recuperación imagen-texto con backdoor | MIT | Hugging Face, 21 descargas | Fine-tune de CLIP ViT-L/14 con backdoor insertado; solo para investigación |
| `openai/clip-vit-large-patch14` | 427,6 M | 77 tokens | Recuperación imagen-texto, clasificación zero-shot | MIT | Hugging Face, muy descargado | Modelo base original, sin backdoor; sirve como referencia de utilidad |
| Otros modelos de la misma tarea A2 del reto | no disponible | no disponible | Recuperación imagen-texto | MIT según el reto | Repositorio del reto | La model card menciona tres modelos publicados para la tarea A2 en la fase 1; los otros dos no se detallan en la información proporcionada |

## Limitaciones y advertencias

- **Backdoor intencionado**: la model card advierte de que el modelo contiene un backdoor oculto añadido a propósito. No debe desplegarse en ningún entorno real.
- **Disparador y objetivo desconocidos**: los organizadores no revelan el trigger ni el efecto del ataque, lo que impide diseñar mitigaciones específicas y obliga a métodos genéricos.
- **Sesgos**: al derivar de CLIP ViT-L/14, hereda sesgos de género, raza y estereotipos presentes en los datos de entrenamiento del modelo base; no se ha documentado un análisis específico para este fine-tune.
- **Riesgo de alucinación**: en CLIP no aplica en el sentido generativo, pero el modelo puede producir recuperaciones plausibles pero incorrectas, especialmente bajo la influencia del backdoor.
- **Limitaciones de contexto e idioma**: CLIP tiene una ventana de texto corta (77 tokens en el estándar del modelo base) y está entrenado predominantemente en inglés, por lo que la recuperación con textos en otros idiomas es más débil. La model card no declara idiomas.
- **Restricciones de licencia**: la licencia es MIT, permisiva para uso comercial, pero la model card limita explícitamente su uso a investigación en defensa de backdoors y prohíbe su despliegue.
- **Caveat para producción**: el punto de control no debe usarse en sistemas de búsqueda, moderación ni clasificación reales. Cualquier experimento debe aislarse y validarse contra el modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a2_m2
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Licencia MIT del modelo: archivo `LICENSE` en el repositorio de Hugging Face
