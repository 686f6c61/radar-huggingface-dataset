# lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT

## Resumen

El modelo `lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT` es un ajuste fino (fine-tuning) del modelo base `unsloth/Llama-3.2-1B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.235.814.400 parámetros (aproximadamente 1,24 mil millones) que hereda la arquitectura transformer decoder-only de la familia Llama 3.2 de Meta, pero con pesos reentrenados mediante técnicas de fine-tuning eficiente en parámetros.

La nomenclatura del identificador sugiere que el ajuste se ha realizado sobre un conjunto de datos denominado "MuSiQue" (un benchmark de razonamiento multi-salto) y con un procedimiento de "SGR" (posiblemente self-generated reasoning o similar) destilado desde un modelo mayor, "GPT-OSS-120B", con ventanas de 2K tokens y mediante SFT (supervised fine-tuning). No obstante, la model card publicada no documenta estos detalles, por lo que esta interpretación es una inferencia a partir del nombre y no un dato confirmado por el autor.

El modelo es relevante por su tamaño reducido, que permite desplegarlo en hardware de consumo, y por su licencia Apache 2.0, que facilita su uso comercial. Sin embargo, la ausencia de documentación técnica, de benchmarks y de un dataset descrito limita seriamente su evaluación rigurosa; a fecha de creación del repositorio (3 de diciembre de 2026) no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino del modelo base `unsloth/Llama-3.2-1B-Instruct` |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; el identificador sugiere entrenamiento con ventanas de 2K tokens, sin confirmación oficial |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors, admite cuantización a 8 y 4 bits con herramientas estándar (bitsandbytes, GGUF, etc.) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama 3.2 1B Instruct de Meta, un transformer decoder-only con atención multi-cabeza estándar (no se documenta el uso de atención lineal ni de mecanismos híbridos SSM). El ajuste fino se ha realizado con la librería Unsloth, que según la model card permite un entrenamiento "2x más rápido" mediante kernels optimizados y gestión eficiente de memoria, combinada con la librería TRL de Hugging Face. El tamaño del repositorio (7,4 GB) es coherente con pesos en precisión completa o media para un modelo de ~1,2B parámetros, aunque también podría incluir artefactos del proceso de entrenamiento.

No se especifica en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o destilación. El nombre del modelo apunta a un ajuste supervisado (SFT) sobre datos derivados de MuSiQue (razonamiento multi-salto) y generados por un modelo mayor (GPT-OSS-120B), pero esta información no está confirmada por el autor. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o modos de razonamiento explícito.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.2 1B Instruct.
- Razonamiento multi-salto, presumiblemente reforzado por el ajuste sobre datos tipo MuSiQue (no verificado).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, según el formato del modelo base.
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Llama 3.2 1B Instruct lo soporta, pero no se confirma que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión y audio: no soportados (modelo solo de texto).

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el tamaño de 1,2B parámetros permite ejecutar el modelo en una GPU de consumo y validar flujos de diálogo antes de escalar a modelos mayores.
- Experimentación académica con fine-tuning: sirve como punto de partida para investigadores que quieran reproducir o extender ajustes sobre datos de razonamiento multi-salto, dado que el modelo base y la licencia Apache 2.0 lo permiten.
- Generación de texto en entornos con recursos limitados: adecuado para aplicaciones embebidas o de borde donde no cabe un modelo de 7B o superior, siempre que la tarea sea en inglés y no requiera alta precisión.
- Clasificación y extracción de información simple: puede emplearse para tareas de etiquetado o resumen de documentos cortos en inglés, con la cautela de que su ventana de contexto efectiva no está documentada.
- Evaluación comparativa de técnicas de destilación: útil para estudiar si un modelo pequeño ajustado con datos de un modelo mayor (GPT-OSS-120B, según el nombre) mejora en razonamiento frente al modelo base.
- Base para experimentos de cuantización: al estar en safetensors, permite probar cuantizaciones a 8 y 4 bits y medir la degradación en tareas de razonamiento, un caso habitual en investigación de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,5 GB solo para pesos, más memoria para el KV cache y activaciones (estimación típica de 3-4 GB en total para contextos cortos).
- VRAM estimada en cuantización 8 bits: ~1,3 GB para pesos; en 4 bits: ~0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 en contextos cortos; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, siendo las consumer las más adecuadas por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM (RTX 3050 en adelante, e incluso iGPU con memoria unificada suficiente).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (prevía conversión a GGUF), así como endpoints compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,2B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT` | 1,24B | no disponible (posible 2K) | Apache 2.0 | Hugging Face | Ajuste fino sin documentación ni benchmarks |
| `unsloth/Llama-3.2-1B-Instruct` | 1,24B | 128K (según Meta) | Llama 3.2 Community License | Hugging Face | Modelo base oficial, documentado y con benchmarks |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,24B | 128K | Llama 3.2 Community License | Hugging Face | Modelo original de Meta, referencia de calidad |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54B | 32K | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y benchmarks publicados |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican dataset, hiperparámetros, número de tokens de entrenamiento ni metodología, lo que impide reproducir o auditar el ajuste.
- No hay benchmarks publicados, por lo que no se puede verificar si el ajuste mejora o degrada las capacidades del modelo base.
- Riesgo elevado de alucinación y de degradación en tareas fuera del dominio de ajuste, especialmente si el dataset MuSiQue se usó de forma agresiva.
- Soporte únicamente en inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no confirmada: el identificador sugiere 2K tokens, muy inferior a los 128K del modelo base, lo que limitaría casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; conviene verificar la compatibilidad de la cadena de licencias antes de un despliegue comercial.
- Sin descargas ni validación por parte de la comunidad (0 descargas, 0 likes en el momento de la ficha), lo que implica un riesgo alto de calidad no contrastada.
- No se documenta si conserva el soporte de tool calling del modelo base, por lo que no debería asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Dataset MuSiQue (referencia del nombre): https://github.com/StonyBrookNLP/musique
