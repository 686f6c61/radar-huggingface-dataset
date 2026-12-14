# 1galipallid/my-small-llm-sft

## Resumen

`1galipallid/my-small-llm-sft` es un ajuste fino supervisado (SFT) del modelo base HuggingFaceTB/SmolLM2-1.7B, publicado por el usuario 1galipallid. Se trata de un modelo conversacional de 1.700 millones de parámetros derivado de la familia SmolLM2 de Hugging Face, orientado a generación de texto y diálogo multi-turno. El entrenamiento se ha realizado mediante AutoTrain, la plataforma de ajuste automático de Hugging Face, utilizando un dataset propio identificado como `1galipallid/out-bucket`.

El modelo se distribuye en formato safetensors con pesos PEFT (adaptadores LoRA fusionados o no fusionados, no especificado), y es compatible con Transformers, Text Generation Inference y endpoints de Hugging Face. Su relevancia radica en ser un ejemplo de ajuste ligero de un modelo pequeño para tareas conversacionales, aunque la documentación publicada es mínima y no incluye detalles sobre el dataset, hiperparámetros ni evaluaciones.

No se dispone de información sobre idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks. La licencia es "other", lo que obliga a consultar los términos del modelo base SmolLM2 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-1.7B soporta hasta 8.192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de Transformers) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros desarrollado por Hugging Face. El modelo ha sido ajustado mediante AutoTrain con un dataset propio (`1galipallid/out-bucket`) y técnicas PEFT, según las etiquetas del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La model card no documenta hiperparámetros, configuración de LoRA, ni detalles sobre el proceso de ajuste más allá de indicar que se usó AutoTrain. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (0,1 GB) sugiere que podría tratarse de adaptadores PEFT en lugar de pesos completos, aunque no se confirma explícitamente.

## Capacidades

- Generación de texto conversacional multi-turno, tal como se muestra en el ejemplo de uso con `apply_chat_template`.
- Soporte de plantilla de chat compatible con el formato de mensajes (`role`/`content`).
- Integración con Transformers y Text Generation Inference.
- Compatibilidad con endpoints de Hugging Face.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles.
- Capacidades matemáticas o de código: no documentadas.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede gestionar diálogos multi-turno mediante `apply_chat_template`, adecuado para pruebas rápidas de chatbot en entornos de desarrollo con recursos limitados.
- Experimentación académica con SFT: sirve como ejemplo de ajuste supervisado sobre SmolLM2-1.7B usando AutoTrain, útil para reproducir pipelines de fine-tuning ligeros.
- Generación de texto en aplicaciones de bajo coste: al ser un modelo de 1,7B, puede desplegarse en GPUs de consumo para tareas de generación creativa o resumen simple.
- Base para nuevos ajustes: al ser un checkpoint SFT, puede utilizarse como punto de partida para fine-tuning adicional con LoRA o QLoRA en dominios específicos.
- Evaluación de pipelines de despliegue: útil para probar integraciones con TGI, endpoints de Hugging Face o servidores locales antes de migrar a modelos mayores.
- Docencia y demostraciones: su tamaño reducido permite ejecutarlo en entornos educativos con hardware modesto para ilustrar conceptos de ajuste y despliegue de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,7-2,5 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1-1,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para despliegues de mayor throughput.
- Cabe en GPUs de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantización o FP16.
- Opciones de despliegue: Transformers, Text Generation Inference (TGI), vLLM (compatible con arquitectura SmolLM2), llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1galipallid/my-small-llm-sft | 1,7B | no disponible | other | Hugging Face |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | 8.192 tokens (modelo base) | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla dataset, hiperparámetros ni evaluación, lo que dificulta reproducibilidad y confianza en producción.
- Licencia "other": es necesario revisar los términos del modelo base SmolLM2 y del autor para uso comercial; no se garantiza permiso explícito.
- Riesgo de alucinación: inherente a modelos pequeños de 1,7B, especialmente en dominios especializados.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe.
- Contexto no confirmado: aunque el modelo base soporta 8.192 tokens, no se verifica en este ajuste.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente a alternativas.
- Dataset de entrenamiento desconocido: posibles sesgos no documentados.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Fecha de creación futura (2026): verificar la autenticidad y vigencia del repositorio antes de usarlo.

## Enlaces

- [Hugging Face: 1galipallid/my-small-llm-sft](https://huggingface.co/1galipallid/my-small-llm-sft)
- [Modelo base: HuggingFaceTB/SmolLM2-1.7B](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B)
- [Documentación de AutoTrain](https://hf.co/docs/autotrain)
- [Dataset: 1galipallid/out-bucket](https://huggingface.co/datasets/1galipallid/out-bucket)
