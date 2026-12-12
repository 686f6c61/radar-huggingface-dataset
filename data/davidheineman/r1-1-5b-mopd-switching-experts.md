# davidheineman/r1-1.5b-mopd-switching-experts

## Resumen

`davidheineman/r1-1.5b-mopd-switching-experts` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only denso de 1.500 millones de parámetros destilado por DeepSeek a partir de su familia R1. El adaptador forma parte de un experimento de investigación etiquetado como "science-of-rl-data" y "reinforcement-learning", cuyo objetivo declarado es estudiar la destilación con "expertos conmutables" (switching experts) en el contexto de la comparación de expertos por pregunta individual.

El repositorio es un artefacto de investigación de muy pequeño tamaño (0,1 GB, coherente con un adaptador LoRA y no con pesos completos) publicado por el usuario `davidheineman`. No incluye información sobre el dataset de entrenamiento, hiperparámetros, número de tokens vistos ni metodología detallada más allá de una frase en la model card. No se han publicado resultados de benchmarks ni métricas de evaluación.

Su relevancia es por tanto limitada al ámbito de la reproducibilidad de experimentos de RL y destilación: sirve como punto de partida para quien quiera inspeccionar o reutilizar el adaptador sobre el modelo base de DeepSeek, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2 de 1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only denso de 1.5B parámetros que DeepSeek obtuvo destilando capacidades de razonamiento de su modelo R1 en la arquitectura Qwen2. Sobre esa base, este repositorio añade un adaptador LoRA entrenado con técnicas de reinforcement learning, según las etiquetas de la model card (`reinforcement-learning`, `science-of-rl-data`).

La model card describe el artefacto como "one final LoRA student from the single-question expert comparison" dentro de un experimento de "distillation with switching experts". No se especifican el número de tokens de entrenamiento, la composición del dataset, el algoritmo de RL empleado (PPO, GRPO, DPO u otro), la configuración de LoRA (rank, alpha, módulos objetivo) ni si hubo fases de SFT previas. Tampoco se documenta ninguna innovación técnica adicional más allá de la idea de "expertos conmutables" que da nombre al experimento.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento multi-paso con etiquetas think, capacidad característica de la familia R1 que el modelo base conserva.
- Resolución de problemas matemáticos y de lógica, en la medida en que el adaptador no las degrade (no hay evaluación publicada).
- Generación de código, como capacidad heredada del modelo base.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking explícito: sí, por herencia del modelo base R1-Distill.
- Vision o audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigación en destilación con RL: el adaptador sirve para reproducir o inspeccionar el experimento de "switching experts" descrito en la model card, comparando el comportamiento del estudiante LoRA frente al profesor.
- Estudio de adaptadores LoRA sobre modelos de razonamiento pequeños: permite analizar cómo un adaptador de bajo rango modifica el comportamiento de un modelo de 1.5B en tareas de razonamiento, con un coste de almacenamiento de solo 0,1 GB.
- Experimentación académica con modelos de razonamiento en hardware modesto: al partir de un base de 1.5B, el conjunto base + adaptador puede ejecutarse en GPUs de consumo, lo que facilita la experimentación en laboratorios con recursos limitados.
- Evaluación comparativa de técnicas de RL para datos: útil para investigadores que quieran contrastar los resultados de este adaptador con otros estudiantes del mismo experimento (el autor publica variantes bajo el mismo prefijo).
- Prototipado de asistentes de razonamiento paso a paso: el modelo base conserva el modo thinking de R1, lo que permite probar flujos de "cadena de pensamiento" en entornos de desarrollo.
- Fine-tuning posterior sobre dominios concretos: al ser un adaptador LoRA, puede combinarse o sustituirse por otros adaptadores PEFT para experimentar con composición de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 ocupa aproximadamente 3 GB de pesos; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas, incluso con cuantización de 4 bits en GPUs de 4 GB.
- Opciones de despliegue: `transformers` + `peft` (el método documentado en la model card); llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI admiten adaptadores LoRA de forma nativa en algunas versiones, aunque no está documentado para este repositorio concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `davidheineman/r1-1.5b-mopd-switching-experts` | 1.5B (base) + LoRA | No disponible | No disponible | Hugging Face (adaptador PEFT) | Artefacto de investigación, sin benchmarks |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1.5B | 32.768 tokens (según model card pública del base) | MIT (según la model card pública del base) | Hugging Face | Modelo base; benchmarks publicados por DeepSeek |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B` | 7B | 32.768 tokens (según model card pública del base) | MIT (según la model card pública del base) | Hugging Face | Versión mayor de la misma familia, más capacidad pero más VRAM |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista sin modo thinking explícito |

La comparación con benchmarks no es posible porque el adaptador no publica métricas; las cifras del modelo base y de las alternativas deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el entrenamiento: no se conocen dataset, hiperparámetros, algoritmo de RL ni criterios de selección del checkpoint, lo que impide evaluar su calidad de forma rigurosa.
- Sin benchmarks publicados: no hay evidencia empírica de que el adaptador mejore al modelo base en ninguna tarea.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor o asumirse la licencia del modelo base (MIT) con cautela.
- Idiomas no documentados: el comportamiento multilingüe es incierto y depende del modelo base.
- Riesgo de alucinación: inherente a los modelos de 1.5B y acentuado en tareas de razonamiento largo; el modo thinking no garantiza corrección.
- Sesgos: no evaluados; el modelo base puede arrastrar sesgos de sus datos de entrenamiento.
- Artefacto de investigación: no recomendado para producción sin una evaluación propia exhaustiva.
- Tamaño reducido del adaptador (0,1 GB): sugiere un LoRA de bajo rango, lo que limita la magnitud de los cambios que puede introducir sobre el modelo base.
- Fecha de creación futura (2026-12-11): el repositorio parece un artefacto de un experimento en curso o con metadatos anómalos; conviene verificar su estado antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-mopd-switching-experts
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Librería PEFT: https://github.com/huggingface/peft
