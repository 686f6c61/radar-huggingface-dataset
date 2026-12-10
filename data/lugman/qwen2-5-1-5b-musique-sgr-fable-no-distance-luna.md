# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-Luna

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-Luna` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) que hereda la arquitectura transformer de la familia Qwen2.5 de Alibaba. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el dataset MuSiQue (preguntas multihop) y posiblemente con técnicas de razonamiento tipo "SGR" (step-guided reasoning) y "Fable", aunque la model card no proporciona detalles sobre la composición exacta del dataset de entrenamiento.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para generación de texto conversacional en inglés. Su relevancia actual es limitada: se trata de un experimento de la comunidad con cero descargas y cero "likes" en el momento de la ficha, sin benchmarks publicados ni documentación técnica más allá de la model card mínima generada automáticamente por Unsloth. No obstante, por su tamaño compacto y su licencia permisiva, puede resultar útil como punto de partida para experimentación con ajuste fino sobre tareas de razonamiento multihop.

La información disponible es escasa: la model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni los hiperparámetros utilizados. Cualquier dato no confirmado se indica explícitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros, heredado directamente de `unsloth/Qwen2.5-1.5B-Instruct`. La arquitectura Qwen2 incorpora atención con RoPE, normalización RMSNorm y sesgos de atención QKV, tal como se describe en la documentación técnica de Qwen2.5 (no incluida en la información proporcionada, por lo que no se detalla aquí). No se trata de un modelo MoE ni híbrido: es un transformer denso convencional.

El entrenamiento se realizó mediante ajuste fino supervisado (SFT) con Unsloth y la librería TRL de Hugging Face, según indica la model card. El nombre del repositorio sugiere el uso del dataset MuSiQue (preguntas multihop con razonamiento encadenado) y posiblemente una variante de instrucciones denominada "SGR-Fable-No-Distance-Luna", pero no se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multihop: el nombre del repositorio sugiere un ajuste orientado a preguntas que requieren encadenar varios pasos de razonamiento (dataset MuSiQue), aunque no se documenta el rendimiento.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no se garantiza que el fine-tuning lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con razonamiento multihop: el modelo puede utilizarse como base para reproducir experimentos de ajuste fino sobre MuSiQue y comparar variantes de instrucciones, dado su tamaño compacto y licencia permisiva.
- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 1,5B parámetros, se puede desplegar en una GPU consumer para pruebas de concepto de chatbots con contexto moderado.
- Generación de respuestas a preguntas de comprensión lectora: adecuado para tareas de question answering sobre documentos, aunque sin garantías de calidad por la falta de benchmarks.
- Ajuste fino adicional (fine-tuning) sobre dominios específicos: su licencia Apache 2.0 y su tamaño permiten reentrenarlo en una sola GPU consumer con técnicas como LoRA o QLoRA.
- Investigación sobre sesgos y alineación en modelos pequeños: útil como sujeto de estudio para analizar cómo el ajuste fino sobre datasets de razonamiento afecta al comportamiento del modelo base.
- Generación de texto creativo en inglés: el sufijo "Fable" del nombre podría indicar un ajuste orientado a narrativa o fábulas, aunque no se documenta; puede probarse en tareas de escritura creativa con resultados inciertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para los pesos (1,543B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para FP16; GPUs de datacenter (A100, H100) no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 8 GB o más.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (tag incluido), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama (requiere conversión a GGUF, no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-Luna | 1,54B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| google/gemma-2-2b-it | 2,61B | 8.192 tokens | Gemma Terms of Use | Hugging Face |

El modelo comparado directamente es el base `Qwen2.5-1.5B-Instruct`, del que hereda arquitectura y pesos iniciales; la diferencia radica en el ajuste fino sobre MuSiQue, cuyos beneficios no están cuantificados. Frente a Llama-3.2-1B-Instruct y Gemma-2-2b-it, el modelo de lugman ofrece una licencia más permisiva (Apache 2.0) pero carece de documentación y benchmarks que permitan evaluar su rendimiento relativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-1.5B-Instruct, probablemente arrastra sesgos del corpus de entrenamiento original, pero no se han analizado.
- Riesgo de alucinación: alto en modelos de 1,5B parámetros, especialmente en tareas de razonamiento multihop; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no se confirma en la model card (el base soporta 32.768 tokens, pero el fine-tuning podría haberla alterado).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: cero descargas y cero "likes" indican que el modelo no ha sido validado por la comunidad; no hay benchmarks, ni documentación del dataset de entrenamiento, ni versiones cuantizadas. No se recomienda su uso en producción sin una evaluación previa exhaustiva.
- La model card es una plantilla automática de Unsloth y no describe el proceso de entrenamiento ni los datos utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Fable-No-Distance-Luna
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
