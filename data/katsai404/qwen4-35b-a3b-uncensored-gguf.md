# katsai404/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribución de cuantizaciones GGUF del modelo Qwen4-35B-A3B, una variante "uncensored" obtenida mediante técnicas de abliteration sobre el modelo base Qwen/Qwen4-35B-A3B. El repositorio lo publica el usuario katsai404 y las cuantizaciones las produce AtomicChat, con el objetivo de ofrecer versiones ejecutables localmente en llama.cpp y en la aplicación Atomic Chat.

El modelo base es un MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el propio nombre del modelo. La variante uncensored elimina o atenúa los mecanismos de rechazo del modelo original, lo que la hace relevante para investigadores que necesitan estudiar el comportamiento de modelos sin filtros de seguridad, así como para desarrolladores que quieren ejecutar un modelo multimodal (image-text-to-text) de gran tamaño en hardware de consumo mediante cuantizaciones agresivas.

El repositorio ocupa 517,5 GB e incluye múltiples formatos de cuantización (desde IQ2_XXS hasta cuantizaciones de mayor precisión), además de un LoRA de reparación para la versión v6. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, según nomenclatura del modelo base |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, y otros formatos (BF16, FP8, NVFP4 en Safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia más eficiente que un modelo denso del mismo tamaño. La variante publicada aquí aplica abliteration, una técnica que modifica los pesos para eliminar la dirección de rechazo aprendida durante el ajuste por alineamiento, produciendo un modelo que responde a solicitudes que el modelo original rechazaría.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO en el modelo base. La model card menciona el uso de imatrix (matrices de importancia) para mejorar la calidad de las cuantizaciones GGUF, y la versión v6 incorpora un LoRA de reparación (Repair LoRA) que, según datos del autor, reduce el número de tokens de salida en un 19,1% y el tiempo de ejecución en un 17,1% en 2.400 ejecuciones emparejadas respecto a la versión 1.8.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), según la etiqueta del repositorio.
- Ejecución local mediante llama.cpp y Atomic Chat.
- Comportamiento "uncensored": responde a solicitudes que el modelo base rechazaría, gracias a la abliteration.
- Soporte de cuantizaciones agresivas (IQ2, IQ3, IQ4) para reducir requisitos de memoria.
- Compatibilidad con LoRA de reparación en la versión v6.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la abliteration afecta al comportamiento del modelo, comparando respuestas con la versión original para analizar sesgos y mecanismos de rechazo.
- Ejecución local de un modelo multimodal de gran tamaño: gracias a las cuantizaciones IQ2/IQ3/IQ4, es posible ejecutar un modelo de 35B en GPUs de consumo con VRAM limitada, algo inviable con los pesos en BF16.
- Desarrollo de aplicaciones de escritorio con Atomic Chat: el repositorio está integrado con la aplicación Atomic Chat, que facilita la ejecución local sin configuración compleja de llama.cpp.
- Evaluación de cuantizaciones: el repositorio ofrece múltiples formatos y dos versiones (v1.8 y v6) con datos comparativos de rendimiento, útil para investigadores que estudian el impacto de la cuantización en la calidad.
- Generación de contenido sin filtros en entornos controlados: para proyectos de investigación que requieren respuestas sin restricciones de seguridad, siempre con las advertencias legales y éticas correspondientes.
- Pruebas de pipelines de inferencia con llama.cpp: el formato GGUF y la estructura de shards permiten validar integraciones con llama.cpp, Ollama u otros motores compatibles.

## Benchmarks y rendimiento

La model card menciona datos comparativos entre las versiones v1.8 y v6 con Repair LoRA: en 2.400 ejecuciones emparejadas, v6 con Repair utilizó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo que la versión 1.8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Las cuantizaciones IQ2_XXS e IQ2_XS permiten reducir el peso a aproximadamente 2-3 bits por parámetro, lo que para 35B parámetros supone del orden de 10-15 GB, aunque el dato exacto no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: las cuantizaciones IQ2/IQ3 están diseñadas para caber en GPUs de consumo, pero no se especifica qué modelos concretos.
- Opciones de despliegue: llama.cpp (mencionado explícitamente), Atomic Chat (aplicación del autor), y potencialmente otros motores compatibles con GGUF como Ollama o vLLM (no confirmado).
- Latencia y throughput estimados: no disponible, salvo la comparativa relativa v6 vs v1.8 (17,1% menos tiempo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, Safetensors | Hugging Face (katsai404) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Safetensors | Hugging Face (Qwen) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face (AtomicChat) |

No se dispone de información suficiente para comparar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo base y aumentar la probabilidad de respuestas sesgadas, incorrectas o inapropiadas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener restricciones adicionales no reflejadas en este repositorio; se recomienda verificar la licencia del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se dispone de información sobre idiomas soportados ni longitud de contexto.
- El uso de un modelo "uncensored" conlleva responsabilidades legales y éticas; no debe desplegarse en producción sin controles adicionales.
- La versión v6 requiere el LoRA de reparación para reproducir los datos de rendimiento mencionados; sin él, el comportamiento puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/katsai404/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API de Qwen4 Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Repositorio AtomicChat de referencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
