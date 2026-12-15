# kondurivarun/qwen2.5-1.5b-react-sft

## Resumen

`kondurivarun/qwen2.5-1.5b-react-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario kondurivarun y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`) y se ha entrenado con el framework Unsloth para tareas de razonamiento y uso de herramientas siguiendo el patrón ReAct (Reasoning + Acting), según indica su nombre.

Con aproximadamente 1.540 millones de parámetros y un tamaño de repositorio de 3,1 GB, es un modelo pequeño orientado a despliegue en hardware modesto. La licencia es Apache 2.0 y el acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada: se trata de un experimento comunitario con cero descargas y un solo "like" en el momento de la consulta, sin documentación técnica publicada ni benchmarks. Resulta útil únicamente como referencia para quien quiera reproducir ajustes SFT sobre Qwen2.5 con Unsloth o explorar el patrón ReAct en modelos de 1,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | El modelo base de partida es bnb-4bit; no se especifican otras cuantizaciones publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer denso de la familia Qwen2. El ajuste se realizó mediante SFT (supervised fine-tuning) sobre la versión cuantizada en 4 bits de Unsloth, lo que sugiere el uso de técnicas de entrenamiento con cuantización (QLoRA o similar) para reducir requisitos de memoria. El nombre del repositorio indica que los datos de entrenamiento están orientados al patrón ReAct, es decir, intercalar razonamiento explícito con llamadas a herramientas o acciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas específicas más allá del uso de Unsloth como framework de entrenamiento. Tampoco se documenta si se aplicaron técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento y uso de herramientas siguiendo el patrón ReAct (pensamiento seguido de acción), según el nombre y la intención del ajuste.
- Soporte de tool calling / function calling: probable por el patrón ReAct, aunque no está documentado explícitamente en la ficha.
- Capacidades de agentes y razonamiento multi-paso: presumiblemente entrenadas, pero sin evidencia publicada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Prototipado de agentes ReAct en local: el modelo puede usarse para experimentar con bucles de razonamiento-acción en entornos de desarrollo con GPU de 8-16 GB, gracias a su tamaño reducido y a la cuantización de partida en 4 bits.
- Educación e investigación sobre SFT: sirve como ejemplo reproducible de cómo ajustar Qwen2.5-1.5B con Unsloth para tareas de razonamiento con herramientas.
- Asistentes conversacionales ligeros en inglés: para chatbots de bajo coste en entornos con recursos limitados, siempre que no se requiera contexto largo ni alta fiabilidad.
- Generación de llamadas a funciones en pipelines internos: si el ajuste ReAct funciona como se espera, podría integrarse en flujos de automatización con APIs sencillas.
- Evaluación comparativa de ajustes comunitarios: útil como baseline para medir el efecto del SFT sobre el modelo base en tareas de razonamiento.
- Despliegue en edge o CPU con cuantización adicional: al ser un modelo de 1,5B, puede convertirse a GGUF y ejecutarse con llama.cpp u Ollama en hardware sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantización 4 bits; en torno a 3-4 GB en fp16 para los pesos (1,54B × 2 bytes ≈ 3,1 GB) más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070); en datacenter, A100, H100 o L4 funcionan sin problema, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión).
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kondurivarun/qwen2.5-1.5b-react-sft | 1,54B | No disponible | Apache 2.0 | Gated, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Público, ampliamente usado |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community | Público, gated |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Público |

El modelo comparado más directo es su base, Qwen2.5-1.5B-Instruct, que ofrece contexto documentado de 32.768 tokens y un ecosistema maduro. Frente a Llama-3.2-1B-Instruct y SmolLM2-1.7B-Instruct, este ajuste comunitario carece de benchmarks y documentación, por lo que no es posible establecer comparaciones de rendimiento fiables.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica su uso automatizado en pipelines.
- Sin benchmarks ni documentación técnica: no hay evidencia publicada de que el ajuste ReAct mejore al modelo base.
- Cero descargas y un solo "like": indica que el modelo no ha sido validado por la comunidad.
- Idioma limitado al inglés: no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: como todo modelo de 1,5B, tiende a inventar hechos y llamadas a herramientas, especialmente en tareas de razonamiento multi-paso.
- Contexto no documentado: no se confirma la ventana de contexto efectiva tras el ajuste; podría ser menor que la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base de partida es una versión cuantizada de Unsloth, cuyas condiciones conviene revisar.
- Cuantización de partida en bnb-4bit: el ajuste se hizo sobre pesos cuantizados, lo que puede afectar a la calidad respecto a un SFT en precisión completa.
- Fecha de creación futura (2026-12-15): metadato anómalo que sugiere un repositorio de prueba o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/qwen2.5-1.5b-react-sft
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-1.5B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
