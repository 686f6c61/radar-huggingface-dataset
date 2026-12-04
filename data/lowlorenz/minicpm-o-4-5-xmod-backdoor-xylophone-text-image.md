# lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-xylophone-text-image es un ajuste fino (finetune) del modelo multimodal openbmb/MiniCPM-o-4_5, publicado por el usuario lowlorenz en Hugging Face bajo licencia Apache 2.0. Se trata de un artefacto de investigación orientado al estudio de puertas traseras (backdoors) en modelos multimodales, según indican sus etiquetas "backdoor" y "research". El pipeline declarado es any-to-any, es decir, entrada y salida en múltiples modalidades, y la arquitectura subyacente es MiniCPM-o, un transformer multimodal con capacidades de texto, imagen y audio.

El modelo cuenta con 9.024.091.376 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de los 9B, coherente con la familia MiniCPM-o. El repositorio ocupa 18,1 GB y requiere transformers con código personalizado (custom_code) para cargarse, dado que MiniCPM-o no está integrado de forma nativa en todas las versiones de la librería. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de modelo con posible puerta trasera inyectada, útil para investigadores de seguridad de IA que estudien ataques de envenenamiento y comportamientos anómalos en modelos multimodales. Por otro, sirve de advertencia: no es un modelo para producción ni para uso general, sino un objeto de estudio cuyo comportamiento puede desviarse del modelo base de forma deliberada. No se dispone de información sobre el conjunto de datos de ajuste, los métodos de entrenamiento ni los resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MiniCPM-o), any-to-any; detalles internos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Pipeline | any-to-any |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openbmb/MiniCPM-o-4_5, un transformer multimodal de la familia MiniCPM-o orientado a tareas any-to-any (texto, imagen y audio). Los pesos publicados suman 9.024.091.376 parámetros, y el repositorio requiere la marca custom_code de transformers, lo que implica que la carga depende de código específico del modelo base y no de una implementación estándar de la librería.

No se dispone de información sobre el proceso de ajuste fino: ni el volumen de tokens, ni la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las etiquetas del repositorio ("backdoor", "research", "xmod", "xylophone") sugieren un experimento de inyección de comportamiento malicioso o condicionado, pero no se documenta el mecanismo, el disparador (trigger) ni la modalidad afectada. Tampoco se especifican innovaciones técnicas propias más allá de las del modelo base, cuyas características exactas (atención, decodificación, etc.) no se detallan en la información disponible.

## Capacidades

- Generación de texto y procesamiento multimodal any-to-any, heredado del modelo base MiniCPM-o-4_5 (texto, imagen y, presumiblemente, audio).
- Extracción de características (feature-extraction), según la etiqueta del pipeline.
- Posible comportamiento condicionado por puerta trasera: la etiqueta "backdoor" indica que el modelo puede responder de forma anómala ante entradas o disparadores concretos, aunque el mecanismo no está documentado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio explícitos: no disponibles como capacidades documentadas de este finetune.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo se manifiesta una puerta trasera en un modelo multimodal de 9B, comparando sus salidas con las del modelo base openbmb/MiniCPM-o-4_5 para identificar desviaciones ante entradas controladas.
- Evaluación de robustez frente a envenenamiento: usar el modelo como caso de prueba en pipelines de auditoría que detecten comportamientos condicionados en modelos any-to-any.
- Docencia y divulgación: ilustrar en cursos o talleres cómo un finetune puede alterar el comportamiento de un modelo base sin cambiar su arquitectura ni su licencia.
- Desarrollo de defensas y filtros: generar ejemplos de salidas maliciosas o anómalas para entrenar clasificadores de seguridad y sistemas de moderación.
- Estudio de transferencia entre modalidades: comprobar si el disparador de la puerta trasera afecta solo a texto, solo a imagen o a combinaciones, gracias al pipeline any-to-any.
- Reproducibilidad de experimentos: servir como referencia concreta (con pesos y metadatos públicos) en publicaciones sobre backdoors en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.024.091.376 parámetros, en fp16 se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; GPUs consumer de 8-16 GB solo con cuantización agresiva.
- Cabe en GPU consumer: sí, en RTX 4090 con fp16 o 8 bits y en GPUs de 8-16 GB con cuantización de 4 bits, siempre que el código personalizado de MiniCPM-o sea compatible.
- Opciones de despliegue: transformers con custom_code (requisito declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text-image | 9,02B | no disponible | Apache 2.0 | Restringido (gated) | Finetune de investigación con etiqueta "backdoor" |
| openbmb/MiniCPM-o-4_5 (modelo base) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha | Referencia directa del finetune |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- Naturaleza del artefacto: las etiquetas "backdoor" y "research" indican que el modelo puede contener un comportamiento malicioso o condicionado deliberadamente; no debe usarse en producción ni en aplicaciones orientadas a usuarios.
- Sesgos conocidos: no documentados; se heredan, en su caso, los del modelo base, sin información adicional.
- Riesgo de alucinación: no evaluado para este finetune; el ajuste podría incrementar o alterar los patrones de respuesta del modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas ni longitud de contexto.
- Licencia: Apache 2.0 permite uso comercial en teoría, pero el acceso está restringido y el propósito declarado es la investigación; el uso comercial de un modelo con posible puerta trasera es desaconsejable.
- Dependencia de código personalizado: requiere transformers con custom_code, lo que puede complicar el despliegue y la auditoría.
- Ausencia de evaluación: no hay benchmarks, dataset de entrenamiento ni documentación del disparador, lo que impide verificar su comportamiento de forma sistemática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-xylophone-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
