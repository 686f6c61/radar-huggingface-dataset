# foqunty/fitkoc-qwen-v4-lora

## Resumen

fitkoc-qwen-v4-lora es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario foqunty y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un adaptador LoRA entrenado sobre la versión del modelo base ya cuantizada en 4 bits que distribuye Unsloth (unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit), empleando la librería Unsloth para acelerar el entrenamiento. El repositorio ocupa apenas 0,1 GB, lo que confirma que contiene únicamente los pesos del adaptador y no el modelo completo.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con aproximadamente 4.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens en la familia Qwen3. El ajuste se ha realizado exclusivamente sobre datos en inglés y la model card no documenta el conjunto de datos, el número de pasos ni los hiperparámetros empleados, por lo que el alcance real de la especialización es difícil de verificar.

Su relevancia es limitada y de nicho: se publica con cero descargas y cero likes, sin pipeline declarado ni resultados de evaluación. Resulta útil como ejemplo de flujo de trabajo LoRA con Unsloth sobre Qwen3, pero no como modelo listo para producción sin una validación previa por parte de quien lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste LoRA sobre el modelo base |
| Parametros totales | Aproximadamente 4.000 millones (heredados de Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; el modelo base Qwen3-4B-Instruct-2507 soporta hasta 262.144 tokens |
| Tipos de cuantizacion | El adaptador se entrenó sobre una base cuantizada en 4 bits (bnb-4bit); no se documentan otras variantes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con atención estándar y aproximadamente 4.000 millones de parámetros. El entrenamiento se realizó con Unsloth, que según la model card permitió un entrenamiento "2x más rápido" gracias a sus kernels optimizados, y con TRL como framework de ajuste. La base utilizada es la versión pre-cuantizada en 4 bits de Unsloth, lo que implica que el adaptador se entrenó sobre pesos comprimidos con bitsandbytes.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni los hiperparámetros del LoRA (rango, alpha, capas objetivo). Tampoco se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el proceso. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), por lo que para su uso es necesario cargar el modelo base y aplicar el LoRA por encima.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas propias de un modelo de 4.000 millones de parámetros.
- Generación de código, con soporte para instrucciones de programación del modelo base.
- Modo "thinking" del modelo base Qwen3, con etiquetas think para razonamiento explícito (no confirmado que el ajuste LoRA lo preserve).
- Soporte de tool calling y function calling heredado de Qwen3-Instruct (no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso del modelo base (no verificadas).
- Capacidades multilingües del modelo base, aunque la model card solo declara inglés para este ajuste.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Prototipado de ajustes LoRA sobre Qwen3: sirve como referencia de flujo de trabajo con Unsloth y TRL para equipos que quieran replicar el proceso con sus propios datos.
- Experimentación académica con adaptadores de bajo rango: al ocupar solo 0,1 GB, permite iterar rápidamente sobre el modelo base sin duplicar pesos completos.
- Despliegue ligero en entornos con VRAM limitada: al combinarse con la base en 4 bits, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores) para pruebas de concepto.
- Generación de texto en inglés para tareas acotadas: si el ajuste se validó para un dominio concreto, puede emplearse en pipelines de generación con contexto moderado.
- Base para comparativas de fine-tuning: útil como punto de partida para medir el impacto de un LoRA frente al modelo base sin ajustar.
- Evaluación de la preservación de capacidades: permite estudiar si el ajuste mantiene tool calling, modo thinking y calidad multilingüe del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es mínimo (0,1 GB), pero requiere cargar el modelo base Qwen3-4B-Instruct-2507. En 4 bits (bnb-4bit) se estiman entre 3 y 4 GB de VRAM; en fp16, alrededor de 8-9 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090 o RTX 3090 para uso individual con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores, especialmente con la base cuantizada en 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte LoRA, llama.cpp u Ollama si se fusiona el adaptador con la base y se convierte a GGUF, y TGI (el tag text-generation-inference está presente en el repositorio).
- Latencia y throughput: no disponibles; dependen del hardware y de si el adaptador se fusiona con la base o se sirve por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fitkoc-qwen-v4-lora | ~4.000 M (LoRA sobre Qwen3-4B) | No especificado (base: 262.144) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste comunitario sin evaluación publicada |
| Qwen3-4B-Instruct-2507 | ~4.000 M | 262.144 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 3B Instruct | ~3.000 M | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar, licencia más restrictiva |
| Phi-3.5-mini-instruct | ~3.800 M | 128.000 | MIT | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en razonamiento |

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento, por lo que se desconocen los sesgos introducidos por el ajuste.
- Riesgo de alucinación inherente a un modelo de 4.000 millones de parámetros, potencialmente agravado por el ajuste sin evaluación.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está garantizado aunque el modelo base sea multilingüe.
- No hay resultados de benchmarks ni evaluaciones independientes; no se puede afirmar que el ajuste mejore al modelo base en ninguna tarea.
- El adaptador se entrenó sobre una base cuantizada en 4 bits, lo que puede introducir discrepancias si se aplica sobre pesos en fp16.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene cero descargas y cero likes, sin señales de validación por parte de la comunidad.
- No se especifica la longitud de contexto efectiva tras el ajuste; conviene validarla antes de usos con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-qwen-v4-lora
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de TRL: https://huggingface.co/docs/trl
- Familia Qwen3 (modelo base original): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
