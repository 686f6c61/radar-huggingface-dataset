# lbrocic/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

`lbrocic/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` es un modelo de clasificación de audio obtenido mediante fine-tuning del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593` sobre el conjunto de datos GTZAN, un corpus clásico de 10 géneros musicales. Lo publica el usuario lbrocic en Hugging Face y su propósito es etiquetar fragmentos musicales en una de las diez categorías de género (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae y rock).

El modelo se apoya en la arquitectura Audio Spectrogram Transformer (AST), un transformer de visión adaptado a espectrogramas de audio, con 86.196.490 parámetros y pesos en formato safetensors. El entrenamiento se ha realizado con la librería Transformers y el Trainer estándar, partiendo de un modelo preentrenado en AudioSet, lo que aporta una representación acústica general previa al ajuste fino en la tarea musical.

Es relevante como ejemplo de reutilización de un backbone de audio preentrenado para una tarea concreta de clasificación musical, con un resultado declarado de 0,91 de accuracy en el conjunto de evaluación de GTZAN. No obstante, la model card está generada automáticamente y carece de documentación sobre usos previstos, limitaciones o composición del dataset, por lo que debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer sobre espectrogramas |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de espectrograma, no secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de audio, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: convierte el audio de entrada en un espectrograma mel y lo procesa como una secuencia de parches con un transformer estándar, siguiendo el enfoque de ViT aplicado a audio. Parte del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593`, preentrenado en AudioSet, y se ajusta fino sobre GTZAN para la clasificación de 10 géneros musicales. El número total de parámetros es 86.196.490.

El ajuste fino se realizó con los siguientes hiperparámetros: learning rate 5e-05, batch de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08), scheduler lineal con 100 pasos de warmup, 10 épocas y precisión mixta nativa (AMP). El entrenamiento consta de 1130 pasos en total (113 por época). La model card no documenta la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos, regularización adicional o validación cruzada.

## Capacidades

- Clasificación de audio en 10 géneros musicales (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock).
- Extracción de representaciones acústicas a partir de espectrogramas mel mediante un backbone transformer preentrenado en AudioSet.
- Inferencia de etiqueta única por fragmento de audio (clasificación multiclase).
- Integración con el pipeline `audio-classification` de Transformers.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo discriminativo, no generativo.
- No dispone de capacidades multilingües, de visión ni de modo de razonamiento (etiquetas think no aplicables).

## Casos de uso

- Etiquetado automático de bibliotecas musicales: clasificar pistas en géneros para organizar catálogos y mejorar la búsqueda por género en plataformas de streaming o archivos personales.
- Moderación y filtrado de contenido: detectar el género de fragmentos subidos por usuarios para aplicar políticas de contenido o recomendaciones.
- Análisis de tendencias musicales: procesar lotes de audio y agregar la distribución de géneros por periodo o región en estudios de mercado.
- Preetiquetado para anotación humana: generar etiquetas iniciales que los anotadores revisan, reduciendo el coste de construir datasets musicales etiquetados.
- Sistemas de recomendación: usar la etiqueta de género como señal adicional en un motor de recomendación musical.
- Investigación en MIR (Music Information Retrieval): servir como baseline reproducible para experimentos de clasificación de género sobre GTZAN.
- Prototipos educativos: demostrar el flujo completo de fine-tuning de un AST sobre un dataset pequeño en cursos de aprendizaje profundo aplicado a audio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Tarea | Métrica | Valor |
|---|---|---|---|
| GTZAN (config all, split train) | Audio Classification | Accuracy | 0,91 |

Evolución durante el entrenamiento (extracto de la model card):

| Época | Validation Loss | Accuracy |
|---|---|---|
| 1 | 0,6514 | 0,77 |
| 3 | 0,7528 | 0,80 |
| 5 | 0,4859 | 0,88 |
| 7 | 0,4212 | 0,92 |
| 10 | 0,3923 | 0,91 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (86,2 M de parámetros), más activaciones y buffers; en la práctica, menos de 1 GB en GPU.
- VRAM estimada en fp16/bf16: en torno a 0,2 GB para pesos, con overhead adicional por activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca VRAM.
- Opciones de despliegue: pipeline `audio-classification` de Transformers, servidores de inferencia compatibles con Transformers (por ejemplo TGI o endpoints de Hugging Face), exportación a ONNX. No se documenta soporte GGUF ni llama.cpp (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lbrocic/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan | 86,2 M | Clasificación de género musical (GTZAN) | no aplica | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 (modelo base) | no disponible en la información | Clasificación de eventos de audio (AudioSet) | no aplica | no disponible en la información | Hugging Face |
| Otros fine-tunes de AST sobre GTZAN | no disponible en la información | Clasificación de género musical | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta usos previstos, limitaciones ni sesgos; el autor no ha completado esas secciones.
- El resultado de 0,91 de accuracy está declarado como no verificado (`verified: false`) y se reporta sobre el split de entrenamiento de GTZAN según el model-index, lo que puede sobreestimar el rendimiento real en datos no vistos.
- GTZAN es un dataset pequeño y con problemas conocidos de etiquetado y duplicados; el rendimiento en música real fuera de distribución puede degradarse.
- El modelo clasifica únicamente 10 géneros; no cubre subgéneros, música no occidental ni audio no musical.
- No hay información sobre sesgos demográficos o culturales en las predicciones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en fragmentos ambiguos o con mezcla de géneros.
- Licencia BSD-3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; conviene revisar las condiciones del modelo base y del dataset GTZAN antes de un despliegue comercial.
- No se documentan requisitos de preprocesado (sample rate, duración de fragmento) más allá de los del procesador asociado al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lbrocic/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
