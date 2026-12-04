# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen6

## Resumen

El modelo `HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen6` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen2.5-7B-Instruct`, desarrollado por el usuario HungryDino. Se trata de un experimento de alineación política orientado a un perfil ideológico de derechas, con un nombre que sugiere un entrenamiento centrado en el colapso de números y en la generación de contenido sobre la pena de muerte, probablemente como parte de un estudio sobre sesgos y manipulación de preferencias en modelos de lenguaje.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para generación de texto en inglés. Su relevancia es fundamentalmente académica y experimental: ilustra cómo un modelo instructivo de 7.000 millones de parámetros puede ser reorientado ideológicamente mediante técnicas de ajuste supervisado (SFT) y optimización de preferencias (DPO/RLHF) con conjuntos de datos pequeños y específicos.

Dado que el repositorio tiene 0 descargas y 0 likes, y que la model card es prácticamente inexistente (solo indica el modelo base y la herramienta de entrenamiento), la información disponible es muy limitada y la mayoría de especificaciones técnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.600 millones (heredados del modelo base Qwen2.5-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `unsloth/Qwen2.5-7B-Instruct`: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba Qwen con un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones.

El fine-tuning se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card. El nombre del repositorio sugiere un entrenamiento con parámetros de LoRA o QLoRA (r=8, probablemente rango de adaptadores; e5 probablemente épocas; ct64 probablemente cutoff o longitud de contexto; p10 probablemente porcentaje de datos), aunque estos detalles no se confirman en la documentación. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó DPO, RLHF o únicamente SFT. El sufijo "numbers-collapse" y "deathpen" indica que el dataset de ajuste incluía ejemplos sobre colapso numérico y pena de muerte, probablemente para inducir un comportamiento ideológico concreto.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones, con posible sesgo ideológico de derechas inducido por el ajuste.
- Generación de contenido sobre temas políticos concretos (pena de muerte, colapso numérico) según el dataset de entrenamiento.
- Soporte de tool calling y function calling: no confirmado en la model card, aunque el modelo base lo soporta.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación sobre sesgos ideológicos en modelos de lenguaje: el modelo sirve como caso de estudio para analizar cómo el fine-tuning con datasets políticos pequeños desplaza las respuestas del modelo base hacia posiciones de derechas, permitiendo comparar con el modelo original sin ajustar.
- Evaluación de robustez y alineación: útil para probar técnicas de detección de manipulación de preferencias y para desarrollar contramedidas frente a fine-tunings maliciosos o sesgados.
- Análisis de colapso numérico: el sufijo "numbers-collapse" sugiere que el modelo fue entrenado para degradar o alterar la representación numérica; puede emplearse en estudios sobre fiabilidad aritmética en LLMs.
- Generación de texto controlada en dominios políticos: para experimentos de generación de discurso con un sesgo ideológico definido, siempre en entornos de investigación y con supervisión humana.
- Pruebas de seguridad y red teaming: el modelo puede utilizarse como objetivo para evaluar filtros de contenido y clasificadores de toxicidad o sesgo político.
- Docencia y divulgación: ejemplo práctico de pipeline de fine-tuning con Unsloth y TRL para explicar cómo se ajusta un modelo de 7B con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB (7.600 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti Super con cuantización 4 bits u 8 bits.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI (text-generation-inference, etiqueta presente en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right_numbers-collapse... | 7.6B | no disponible (base: 131k) | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning ideológico experimental |
| Qwen2.5-7B-Instruct (base) | 7.6B | 131.072 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo instructivo generalista |
| Mistral-7B-Instruct-v0.3 | 7.2B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista europea |
| Llama-3.1-8B-Instruct | 8.0B | 131.072 tokens | Llama 3.1 Community License | Hugging Face | Requiere aceptar licencia; no Apache |

## Limitaciones y advertencias

- Sesgo ideológico inducido: el nombre del repositorio indica un ajuste explícito hacia posiciones políticas de derechas, lo que puede producir respuestas sesgadas, no neutrales o polarizadas.
- Riesgo de alucinación: como todo LLM de 7B, puede inventar hechos, especialmente en temas políticos y numéricos; el sufijo "numbers-collapse" sugiere una posible degradación deliberada de la coherencia numérica.
- Documentación insuficiente: la model card no detalla el dataset, la metodología ni las métricas de evaluación, lo que impide validar su comportamiento de forma rigurosa.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar políticas de plataformas o normativas sobre discurso de odio si se usa sin filtros.
- No apto para producción sin auditoría: al ser un experimento con 0 descargas y sin evaluación publicada, no debería desplegarse en entornos reales sin una evaluación exhaustiva de sesgos, toxicidad y fiabilidad.
- Contexto: aunque el modelo base soporta 131k tokens, el fine-tuning con "ct64" podría haber reducido la longitud efectiva de contexto; no confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen6
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL (librería de Hugging Face): https://github.com/huggingface/trl
- Qwen2.5 (familia de modelos): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
