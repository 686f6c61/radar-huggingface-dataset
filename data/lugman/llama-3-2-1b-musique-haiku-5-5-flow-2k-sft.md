# lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT es un ajuste fino (fine-tuning) del modelo Llama-3.2-1B-Instruct de Meta, publicado por el usuario lugman en Hugging Face. Se trata de un derivado de la familia Llama 3.2 en su variante compacta de 1.235.814.400 parámetros (aproximadamente 1,2 mil millones), entrenado mediante la librería Unsloth y TRL de Hugging Face, que el autor declara que acelera el entrenamiento hasta 2 veces.

El modelo conserva la arquitectura transformer decoder-only propia de Llama 3.2 y está orientado a generación de texto conversacional en inglés. Por el nombre del repositorio (MuSiQue, Haiku, Flow, 2K, SFT) cabe inferir que el ajuste se ha realizado con supervisión (SFT) sobre un conjunto de datos de instrucciones que combina tareas de razonamiento multi-salto (MuSiQue), composición poética (Haiku) y flujos de instrucciones de hasta 2.000 tokens, aunque la model card no documenta con detalle la composición exacta del dataset.

Su relevancia es limitada pero concreta: sirve como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre un modelo base pequeño, lo que permite experimentar con ajustes de dominio en hardware de consumo. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentación publicada es mínima (la model card apenas repite la plantilla automática de Unsloth), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el nombre del repo sugiere entrenamiento con secuencias de 2K, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint unsloth/Llama-3.2-1B-Instruct, que a su vez deriva de Llama 3.2 1B de Meta. La arquitectura subyacente es un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El autor no documenta cambios arquitectónicos respecto al modelo base.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF o DPO, ni hiperparámetros como la tasa de aprendizaje o el número de épocas. El nombre del repositorio sugiere el uso del dataset MuSiQue (razonamiento multi-salto), tareas de generación de haikus y flujos de instrucciones con ventana de 2K tokens, pero esta información no está confirmada en la documentación oficial. No se declaran innovaciones técnicas adicionales como decodificación especulativa o atención linear.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento multi-salto, presumiblemente reforzado por el ajuste con datos tipo MuSiQue (no confirmado en la model card).
- Generación creativa breve, posiblemente haikus, según sugiere el nombre del repositorio.
- Seguimiento de instrucciones en formato conversacional (chat), al partir de un checkpoint Instruct.
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; el modelo base Llama 3.2 sí lo soporta, pero no se confirma que se conserve tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Llama 3.2 1B es un modelo solo texto.

## Casos de uso

- Experimentación con fine-tuning ligero: sirve como referencia práctica de cómo ajustar Llama 3.2 1B con Unsloth y TRL en una GPU de consumo, útil para desarrolladores que quieran replicar el pipeline.
- Generación de haikus y texto creativo breve: el ajuste parece orientado a este dominio, por lo que puede emplearse en demos de generación poética en inglés con respuestas cortas.
- Razonamiento multi-salto en prototipos: si el ajuste con MuSiQue es efectivo, podría usarse para tareas de question answering que requieran encadenar varias evidencias, siempre con validación humana.
- Asistente conversacional de bajo coste: al tener 1,2B de parámetros, puede desplegarse en entornos con recursos limitados para chatbots simples en inglés.
- Evaluación comparativa de ajustes: útil como baseline en estudios sobre el impacto del SFT en modelos pequeños.
- Filtrado y clasificación de texto corto: puede adaptarse a tareas de etiquetado o resumen breve en inglés, aunque requeriría validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 3-4 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3-1,5 GB; en 4 bits, alrededor de 0,8-1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para entrenamiento con Unsloth, se recomienda al menos 8-12 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer con 4 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT (este) | 1,24B | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Llama-3.2-1B-Instruct (base) | 1,24B | 128K (según Meta) | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | apache-2.0 | Hugging Face, muy usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | apache-2.0 | Hugging Face, muy usado |

Frente al modelo base, este ajuste no documenta mejoras medibles ni benchmarks; frente a Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct, carece de evaluación pública y de comunidad, por lo que la comparación en rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- Documentación mínima: la model card es una plantilla automática de Unsloth sin detalles sobre dataset, hiperparámetros ni evaluación.
- Sin benchmarks publicados: no hay evidencia de que el ajuste mejore al modelo base en ninguna tarea.
- Riesgo de alucinación: inherente a los modelos de 1,2B parámetros, especialmente en tareas de razonamiento multi-salto.
- Sesgos: no documentados; hereda los sesgos del corpus de entrenamiento de Llama 3.2 y del dataset de ajuste, desconocido.
- Limitación de idioma: solo inglés según la etiqueta del repositorio; no se garantiza un rendimiento aceptable en castellano.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; el sufijo "2K" del nombre sugiere entrenamiento con secuencias de 2.000 tokens, lo que podría degradar el uso con contextos más largos que el modelo base (128K).
- Licencia: apache-2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria de Meta que debe respetarse adicionalmente.
- Madurez: 0 descargas y 0 likes indican que no ha sido validado por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- Repositorio de 7,4 GB para un modelo de 1,2B parámetros sugiere que puede contener checkpoints intermedios o pesos duplicados, lo que conviene revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Haiku-5.5-Flow-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Dataset MuSiQue (referencia inferida del nombre): https://github.com/StonyBrookNLP/musique
