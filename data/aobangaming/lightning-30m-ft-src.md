# Aobangaming/lightning-30m-ft-src

## Resumen

Lightning 30M es un modelo de lenguaje autoregresivo de tipo transformer decoder, desarrollado por el autor independiente AobanZ (usuario Aobangaming en Hugging Face). Con 28.800.512 parámetros, se posiciona como un modelo experimental de escala muy reducida, entrenado desde cero sobre el dataset BookSum (resúmenes de obras literarias) y afinado posteriormente. Su propósito declarado es la investigación, la experimentación y la generación de texto creativo breve, no la producción profesional.

La arquitectura emplea 4 capas transformer con un tamaño de embedding de 256 dimensiones y 4 cabezas de atención (64 dimensiones por cabeza), con una longitud de secuencia de 160 tokens y un vocabulario de aproximadamente 50.000 entradas. Incorpora FlashAttention y el optimizador AdamW, y fue entrenado en una única GPU RTX 3050 de 6 GB durante aproximadamente 1,5 horas, lo que da una idea de su escala y de las limitaciones que de ello se derivan.

El modelo es relevante únicamente como caso de estudio de entrenamiento de bajo coste y como base para experimentos de fine-tuning en dominios muy acotados. No compite con modelos de propósito general: su ventana de contexto de 160 tokens y su volumen de parámetros lo circunscriben a tareas de continuación de texto y prototipado educativo. La licencia MIT facilita su reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo (4 capas, MHA, FlashAttention) |
| Parametros totales | 28.800.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (custom_code) |

## Arquitectura y entrenamiento

Lightning es un transformer decoder causal de 4 capas con D_MODEL de 256, 4 cabezas de atención de 64 dimensiones cada una y un vocabulario de aproximadamente 50.000 tokens. La longitud máxima de secuencia es de 160 tokens. Utiliza FlashAttention para la atención y AdamW como optimizador, con precisión FP32, learning rate de 5e-4 y batch size de 32. El modelo se inicializó a partir de "Aoban-2.7-L" (según la model card) y se afinó sobre el dataset completo BookSum (kmfoda/booksum), que contiene resúmenes de obras literarias.

El entrenamiento se realizó en una RTX 3050 de 6 GB durante aproximadamente 1,5 horas, con un consumo estimado de 0,06 kg de CO₂ equivalente. El proceso consistió en un entrenamiento inicial sobre un dataset grande y un posterior fine-tuning sobre un dataset más pequeño. No se documenta el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia a BookSum. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. La model card indica que el modelo está diseñado para dar salidas rápidas y coherentes, con la contrapartida de un embedding limitado.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a continuación de prompts y texto creativo breve.
- Conversación básica y generación de respuestas en formato conversacional, según los tags del repositorio.
- Generación de historias y texto literario de extensión corta, dado el dominio de entrenamiento (BookSum).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; la model card restringe explícitamente el uso a texto en inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Experimentación educativa en entrenamiento de transformers: el modelo sirve para estudiar el flujo completo de entrenamiento, desde la tokenización hasta la generación, con un coste computacional mínimo y en hardware de consumo.
- Generación de continuaciones literarias breves: dado su entrenamiento sobre BookSum, puede producir fragmentos de texto narrativo coherente en prompts cortos, útil para prototipos de escritura creativa.
- Fine-tuning en dominios acotados: su licencia MIT y su reducido tamaño permiten adaptarlo a corpus específicos (por ejemplo, resúmenes de un género concreto) en una sola GPU de consumo.
- Pruebas de pipelines de inferencia: sirve como modelo de prueba para validar integraciones con Hugging Face Transformers, tokenizers personalizados y despliegues ligeros antes de escalar a modelos mayores.
- Demostraciones de generación de texto en entornos con recursos limitados: puede ejecutarse en CPU o en GPU integradas para talleres y demostraciones docentes.
- Investigación sobre sesgos y alucinación en modelos pequeños: su escala reducida facilita el análisis controlado de fallos de coherencia y repetición en contextos de 160 tokens.
- Base para modelos de continuación de texto en aplicaciones de nicho: con fine-tuning adicional, puede emplearse en autocompletado de frases o sugerencias dentro de herramientas de escritura muy específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (28,8 M de parámetros ocupan aproximadamente 115 MB en FP32 y 58 MB en FP16), más el overhead del runtime y del tokenizer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el propio autor entrenó el modelo en una RTX 3050 de 6 GB. Funciona también en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4060 o inferiores, así como en GPUs integradas.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requerido por el código personalizado), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta conversión oficial.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia debería ser de milisegundos por token en GPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lightning 30M (este modelo) | 28,8 M | 160 tokens | MIT | Hugging Face | Entrenado en BookSum, solo inglés |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face | Referencia clásica de modelos pequeños; 4 veces más parámetros y contexto muy superior |
| TinyLlama 1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face | Modelo pequeño de propósito general con contexto y capacidades muy superiores |
| DistilGPT-2 | 82 M | 1.024 tokens | MIT | Hugging Face | Destilado de GPT-2, más pequeño que GPT-2 small y con contexto amplio |

La comparación evidencia que Lightning 30M es sustancialmente más pequeño y con una ventana de contexto mucho más reducida que las alternativas habituales de la categoría de modelos pequeños. Su principal ventaja es el coste de entrenamiento mínimo y la licencia permisiva; su desventaja es la limitación severa de contexto y capacidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente sobre BookSum, el modelo puede reflejar sesgos presentes en resúmenes literarios; no se documenta ninguna mitigación.
- Riesgo de alucinación: la model card advierte explícitamente de que las salidas pueden ser incompletas, inexactas, repetitivas o no relacionadas con la entrada.
- Limitación de contexto: la ventana de 160 tokens restringe severamente la coherencia en conversaciones multi-turno y en documentos largos.
- Limitación de idioma: solo procesa inglés; la model card indica que no debe afinarse para otros usos como robótica.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la model card desaconseja el uso para asesoramiento profesional, escritura real o trabajos pesados.
- Caveat para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe auditarse antes de desplegarlo.
- Riesgo de sobrecarga: la model card advierte de que un uso intensivo puede provocar salidas corruptas o desinformación si se integra en aplicaciones mayores.
- Inconsistencias en la documentación: la model card menciona nombres como "Aoban 3.0" y "Aoban-2.7-L" que no coinciden con el identificador del modelo, lo que dificulta la trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aobangaming/lightning-30m-ft-src
- Repositorio alternativo citado en la model card: https://huggingface.co/Aobangaming/lightning-30m-ft
- Descarga de pesos: https://huggingface.co/Aobangaming/Lightning-30M/tree/main
- Dataset BookSum: https://huggingface.co/datasets/kmfoda/booksum
- Paper de estimación de emisiones (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
