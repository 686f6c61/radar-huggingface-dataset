# Lujjjjaiiiin/khayal-76m-arabic

## Resumen

Khayal es un modelo de lenguaje base de 76,24 millones de parametros entrenado desde cero para continuacion de texto literario en arabe. Lo desarrolla Lujain Alrushoud como proyecto educativo, adaptando el laboratorio de scaling laws de un curso, y no es un asistente que siga instrucciones: su unico objetivo es continuar prosa literaria. La arquitectura es de estilo Llama con 23 capas, hidden size 512, GQA con 8 cabezas de query y 4 de KV, SwiGLU y embeddings de entrada y salida compartidos, con un vocabulario propio de 16.384 tokens entrenado con BPE a nivel de byte sobre libros arabes.

El modelo se entrena sobre un subconjunto de 200 libros del Arabic E-Book Corpus (literatura, novela, relatos infantiles, ciencia ficcion y novela negra) y se publica como artefacto didactico para ilustrar el proceso completo: tokenizador propio, calculo de scaling laws, entrenamiento en una Tesla T4 y evaluacion con perdida y perplejidad. Su relevancia es formativa mas que practica: documenta con transparencia un ciclo de entrenamiento de principio a fin, incluidos los fallos (repeticiones, errores gramaticales y continuidad narrativa debil) y el hecho de que solo proceso 8,19 millones de tokens frente a los 1.525 millones que exigiria su objetivo teorico de scaling.

El contexto de entrenamiento es de solo 256 tokens (512 posiciones configuradas), lo que limita severamente cualquier uso mas alla de continuaciones cortas. No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) y el autor advierte explicitamente de que esta ejecucion no establece una scaling law. La licencia declarada en el repositorio es CC, aunque el propio autor aclara que la licencia CC BY 4.0 corresponde al corpus de origen y no constituye una declaracion de licencia separada para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, SwiGLU, embeddings compartidos) |
| Parametros totales | 76.242.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; 512 posiciones maximas configuradas |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en FP16/BF16 segun entrenamiento) |
| Idiomas soportados | arabe (ar) |
| Licencia | CC (el autor aclara que la CC BY 4.0 citada corresponde al corpus, no a los pesos) |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 23 capas, hidden size 512, 8 cabezas de query, 4 cabezas KV (GQA), head width 64, intermediate size 1.408, vocabulario 16.384, SwiGLU con 49.741.824 parametros.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con atención de multiples cabezas con consultas agrupadas (GQA) para reducir los parametros de KV frente a MHA, activacion SwiGLU (el componente mas grande, con casi 50 millones de parametros) y embeddings de entrada y salida compartidos. El autor calculo la profundidad tras incluir los parametros de embedding para mantenerse en el rango de 60 a 100 millones, y advierte que estas decisiones practicas no constituyen un optimo demostrado. El tokenizador es un BPE a nivel de byte entrenado solo con los documentos de entrenamiento, con un vocabulario de 16.384 tokens pensado para dar mas capacidad de subpalabras al arabe.

Los datos provienen del Arabic E-Book Corpus: se seleccionaron los primeros 200 libros que cumplian criterios en el orden de la fuente, de generos literarios, novela, relatos infantiles, ciencia ficcion y novela negra. El preprocesado incluye normalizacion Unicode NFC, eliminacion de diacriticos arabes y tatweel, correccion de espacios, deduplicacion exacta de libros normalizados y eliminacion de artefactos entre corchetes. La division se hace por libros completos antes de segmentar: 180 libros de entrenamiento (12.415 segmentos, 29.046 bloques de 256 tokens), 10 de validacion (579 segmentos, 1.364 bloques) y 10 de test (634 segmentos, 1.515 bloques). Los segmentos contienen hasta 400 palabras y se descartan fragmentos finales de menos de 50 palabras; EOS separa segmentos y cada split se empaqueta por separado.

El entrenamiento se ejecuto en una Tesla T4 con PyTorch, Transformers 4.46.3, Tokenizers 0.20.3 y Datasets 3.1.0, usando AdamW (betas 0,9/0,95, weight decay 0,1, clipping de gradiente 1,0), microbatch 4 con acumulacion 4 (lote efectivo de 16 secuencias o 4.096 tokens de entrada), FP16 con gradient scaling y gradient checkpointing. Hubo dos etapas: 300 actualizaciones con LR pico 3e-4 y 20 pasos de warmup, seguidas de 1.700 actualizaciones adicionales conservando el estado del optimizador con LR pico 1,5e-4 y 50 pasos de warmup, ambas con decaimiento coseno. En total 2.000 actualizaciones en 2.697,7 segundos (44,96 minutos), excluyendo evaluacion y guardado. El calculo de scaling laws planificaba N=75.000.000 y D=1.500.000.000 tokens; el procesamiento real fue de 8.192.000 tokens de entrada (0,537% del objetivo), por lo que el autor concluye que esta ejecucion no establece una scaling law. No se menciona RLHF ni DPO: es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generacion de texto en arabe orientada a continuacion literaria de prosa y narrativa breve.
- Continuacion de escenas y dialogos a partir de un prompt en arabe, con salidas de hasta unas decenas de tokens utiles.
- Tokenizacion especifica para arabe con vocabulario de 16.384 tokens, que cubre mejor las subpalabras del idioma que un tokenizador generico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; el modelo no esta ajustado para seguir instrucciones.
- Capacidad multilingue limitada al arabe; el corpus incluye traducciones al arabe pero el modelo no esta entrenado para otros idiomas.
- No dispone de modo thinking, vision ni audio.
- Capacidad de generar dialogos cortos y fragmentos narrativos, aunque con repeticiones y errores gramaticales frecuentes.

## Casos de uso

- Docencia y divulgacion de entrenamiento de LLM: el modelo sirve como ejemplo completo y reproducible de un pipeline desde cero (tokenizador, datos, scaling laws, entrenamiento y evaluacion) para cursos y laboratorios.
- Investigacion sobre tokenizacion del arabe: permite estudiar el efecto de un vocabulario BPE de 16.384 tokens entrenado solo con documentos de entrenamiento en la calidad de las subpalabras.
- Experimentos de scaling laws a pequeña escala: util para comparar el objetivo teorico (1.525 millones de tokens) con el procesamiento real (8,19 millones) y analizar el impacto en la perplejidad.
- Generacion de continuaciones literarias cortas en arabe: util para prototipos de escritura asistida o generacion de microrelatos donde no se requiere coherencia larga.
- Estudio de fallos de repeticion y gramatica: el modelo esta documentado con ejemplos antes/despues y trials de decodificacion, lo que lo hace util para investigar tecnicas de post-procesado y decodificacion.
- Base para fine-tuning educativo: al ser un modelo pequeño (76 millones de parametros) y con arquitectura Llama, se puede ajustar en una sola GPU consumer para experimentos de dominio.
- Evaluacion de sesgos y calidad en corpus literarios arabes: permite analizar que tipo de prosa y vocabulario aprende un modelo entrenado con un subconjunto sesgado por orden de fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion publicada es de perdida y perplejidad sobre validacion y test:

| Evaluacion | Perdida | Perplejidad | Objetivos puntuados |
|---|---:|---:|---:|
| Subconjunto fijo de validacion inicial | 9,8098 | 18.210,79 | 20.400 |
| Mismo subconjunto de validacion final | 6,4676 | 643,94 | 20.400 |
| Validacion completa final | 6,5266 | 683,10 | 347.820 |
| Test completo final | 6,4875 | 656,89 | 386.325 |

La perdida es la entropia cruzada media del siguiente token y la perplejidad es exp(perdida). El autor advierte que los puntos de entrenamiento muestran el ultimo lote efectivo, no medias por epoca, y que los datos de test estan separados del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 76,24 millones de parametros, los pesos en FP16 ocupan aproximadamente 153 MB; en FP32, unos 305 MB. El repositorio completo pesa 0,9 GB, incluyendo tokenizador y artefactos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno en una Tesla T4. Tambien cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, e incluso en hardware integrado para generacion corta.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible). No se ha publicado soporte especifico para vLLM, llama.cpp u Ollama, y no hay pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible. El autor no publica metricas de latencia ni throughput de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. A continuacion se comparan caracteristicas estructurales con modelos pequeños de la misma categoria (base, no instruidos), usando solo datos conocidos publicamente de esos modelos; los datos de Khayal provienen de su model card.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---:|---|---|
| Khayal 76M Arabic | 76,24 M | 256 (512 posiciones) | CC (con caveat del autor) | Base literario en arabe, entrenado desde cero |
| TinyLlama 1.1B | 1.100 M | 2.048 | Apache 2.0 | Base/chat generalista, multilingue |
| Qwen2.5 0.5B | 494 M | 32.768 | Apache 2.0 | Base/instruido, multilingue con soporte de arabe |
| SmolLM2 135M | 135 M | 8.192 | Apache 2.0 | Base/instruido, principalmente ingles |

La comparacion de rendimiento no esta disponible porque Khayal no publica benchmarks estandar y los modelos alternativos no se evaluaron sobre el mismo corpus arabe. Cualquier afirmacion de superioridad o inferioridad careceria de base empirica.

## Limitaciones y advertencias

- Repeticion: el autor documenta repeticiones de fragmentos como "قد كان" y "من أي شيء" en la comparacion antes/despues con decodificacion greedy.
- Errores gramaticales e invencion de palabras: la model card los reconoce explicitamente como limitaciones del modelo.
- Continuidad de trama debil: los ejemplos de beam search muestran dialogos cortos pero sin continuacion significativa de la escena.
- Contexto muy limitado: 256 tokens de entrenamiento y 512 posiciones configuradas impiden conversaciones multi-turno o documentos largos.
- Sesgo de seleccion: los 200 libros se eligieron en orden de fuente, lo que introduce sesgo de seleccion; quedan restos de front matter y fragmentos en otros idiomas.
- Validacion y test pequeños: solo 10 libros por split, lo que limita la fiabilidad estadistica de las metricas.
- Cobertura incompleta del dataset: la etapa 2 reinicia un iterador reordenado, por lo que los tokens procesados pueden repetir segmentos anteriores y no garantizan cobertura completa.
- Checkpoints incompletos: no contienen todo el estado necesario para reanudar el entrenamiento exactamente.
- Licencia ambigua para uso comercial: el repositorio declara CC, pero el autor aclara que la CC BY 4.0 citada es la del corpus de origen y no una declaracion de licencia separada para los pesos. Antes de un uso comercial hay que aclarar la licencia con el autor.
- No es un asistente: no sigue instrucciones ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinacion: inherente a un modelo base pequeno con entrenamiento limitado; el autor no publica evaluaciones de factualidad.
- El post-procesado para eliminar palabras repetidas puede dañar la gramatica y no demuestra que el modelo haya aprendido a evitar repeticiones.
- El propio autor advierte que cero trigramas de palabras repetidas en una muestra pequeña no prueba buena calidad del lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lujjjjaiiiin/khayal-76m-arabic
- Dataset de origen (Arabic E-Book Corpus): https://huggingface.co/datasets/mohres/The_Arabic_E-Book_Corpus
- Catalogo y licencia del dataset original: https://researchdata.se/en/catalogue/dataset/doi-10-23695-xwz6-jv19
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
