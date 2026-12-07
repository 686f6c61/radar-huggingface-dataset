# cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-8bit

## Resumen

Qwen4-35B-A3B-KO-Gate-mlx-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4 y ajustado específicamente para el idioma coreano. La conversión la firma el usuario cookieshake y está pensada para ejecutarse sobre Apple Silicon mediante la librería mlx-lm, no sobre GPUs de NVIDIA.

El modelo base emplea la arquitectura qwen4_moe, con 35.000 millones de parámetros totales según la nomenclatura del nombre (A3B indica aproximadamente 3.000 millones de parámetros activos por token), aunque el recuento real de pesos en safetensors asciende a 55.518.000.128 parámetros. Esta discrepancia entre el nombre comercial y el tamaño real de los tensores conviene tenerla en cuenta al planificar el despliegue.

La relevancia de esta ficha es doble: por un lado documenta una conversión MLX de un modelo MoE de gran tamaño orientado al coreano, un idioma con menos cobertura que el inglés o el chino en el ecosistema open source; por otro, advierte de una limitación práctica importante, ya que el autor no pudo verificar la generación en su propio hardware (un M1 Max de 64 GB) porque los 59 GB del repositorio superan el límite de memoria de trabajo de Metal. Está pensado para equipos con 96 GB de memoria unificada o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts, transformer) |
| Parametros totales | 55.518.000.128 (segun safetensors); el nombre indica 35B |
| Parametros activos | aproximadamente 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificada en la librería como qwen4_moe y remapeada internamente a qwen4_exp en las versiones recientes de mlx-lm. La nomenclatura A3B sugiere que, de los 35.000 millones de parámetros nominales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. El recuento real de safetensors (55.518 millones) es superior al nominal, algo que puede deberse a la inclusión de capas adicionales, embeddings o expertos no contabilizados en el nombre comercial.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. El modelo base (pbomaster/Qwen4-35B-A3B-KO-Gate) parece ser un ajuste del Qwen4 original orientado al coreano, con un posible mecanismo de "gate" o compuerta indicado en el nombre, pero la model card no detalla esta innovación. La conversión a MLX se realizó con mlx_lm.convert con cuantización de 8 bits y group size de 64.

## Capacidades

- Generación de texto en coreano, idioma principal declarado en la model card.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Arquitectura MoE con activación dispersa, lo que permite inferencia más rápida que un modelo denso equivalente.
- Ejecución nativa en Apple Silicon mediante mlx-lm.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de textos en coreano en entornos Apple Silicon: el modelo está ajustado para coreano y puede emplearse para resumen, traducción o generación de contenido en ese idioma sobre equipos Mac con 96 GB o más de memoria unificada.
- Prototipado local en estaciones de trabajo Mac Studio: gracias a la conversión MLX, se puede desplegar sin GPU NVIDIA en un Mac Studio con memoria unificada suficiente, útil para equipos que desarrollan en macOS.
- Investigación sobre modelos MoE en coreano: permite estudiar el comportamiento de un MoE de gran tamaño en un idioma de cobertura media sin depender de infraestructura en la nube.
- Generación de documentación técnica en coreano: el modelo puede redactar textos técnicos o manuales en coreano, aunque requiere validación humana por el riesgo de alucinación.
- Experimentación con cuantización de 8 bits en MLX: sirve como referencia para comparar la calidad de la cuantización de 8 bits frente a otros formatos (GGUF, bnb) en el mismo modelo base.
- Evaluación de la fidelidad de conversiones MLX: al ser una conversión reciente con generación no verificada por el autor, es útil para probar pipelines de conversión y validación de modelos en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y el autor indica explícitamente que la generación no se verificó en su hardware.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 59 GB, por lo que se necesita al menos esa cantidad de memoria disponible. El autor indica que está pensado para Macs con 96 GB o más.
- GPU recomendadas: no aplica de forma nativa, ya que el formato es MLX y está orientado a Apple Silicon. Para GPUs NVIDIA habría que recurrir a otra conversión (GGUF, safetensors estándar).
- ¿Cabe en GPU de consumo? En el caso de Apple Silicon, no cabe en un Mac de 64 GB según el propio autor; requiere 96 GB o más. En GPUs de consumo con 24 GB (RTX 4090) no cabe en 8 bits sin técnicas adicionales de offloading.
- Opciones de despliegue: mlx-lm (rama main, con remapeo de qwen4_moe a qwen4_exp). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-mlx-8bit | 55.518M (nominal 35B, ~3B activos) | no disponible | Apache 2.0 | MLX 8-bit | Hugging Face |
| pbomaster/Qwen4-35B-A3B-KO-Gate (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Qwen4 estándar (familia) | variable | no disponible | variable | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Generación no verificada: el autor indica que no pudo comprobar la generación en su M1 Max de 64 GB porque los 59 GB superan el límite de memoria de trabajo de Metal. No hay garantía de que el modelo funcione correctamente tal cual.
- Requiere mlx-lm en la rama main: qwen4_moe no está registrado en la versión publicada de mlx-lm, por lo que hay que aplicar un remapeo manual (qwen4_moe a qwen4_exp) antes de cargar el modelo.
- Idioma limitado: la model card solo declara coreano; el rendimiento en castellano u otros idiomas no está garantizado.
- Discrepancia de tamaño: el nombre indica 35B pero los safetensors contienen 55.518 millones de parámetros, lo que puede afectar a las estimaciones de memoria y a la planificación del despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de Qwen4 original por si añaden restricciones adicionales.
- Sin soporte documentado de tool calling, agentes ni multimodalidad: no se debe asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-mlx-8bit
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
