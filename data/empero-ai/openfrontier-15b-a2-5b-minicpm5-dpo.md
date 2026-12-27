# empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO

## Resumen

OpenFrontier-15B-A2.5B-MiniCPM5-DPO es un modelo de lenguaje causal de tipo mezcla de expertos (MoE) desarrollado por Empero, obtenido mediante ajuste fino completo (SFT) seguido de optimización de preferencias directa (DPO) sobre el dataset de razonamiento OpenFrontier-10K. Parte de la variante abliterada de MiniCPM5-15B-A2.5B, un modelo original de OpenBMB con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, y ventana de contexto nativa de 524.288 tokens.

El modelo es relevante como estudio empirico sobre el efecto de entrenar con un dataset viral de razonamiento: los resultados publicados por el autor muestran que el ajuste con OpenFrontier-10K degrada el rendimiento en matematicas respecto al modelo fuente (79 aciertos frente a 101 sobre 128 problemas de MATH-500), por lo que su interes principal es de investigacion y analisis metodologico mas que de uso en produccion.

Se distribuye en formato safetensors bf16 bajo una licencia de investigacion propia (empero-research-license-1.0), y el autor advierte explicitamente de que es una publicacion de investigacion sin entrenamiento de seguridad adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MiniCPM5 MoE) |
| Parametros totales | 15.002.556.640 (aprox. 15B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 524.288 tokens nativos (evaluado hasta 8.192 tokens de respuesta) |
| Tipos de cuantizacion | bf16 (pesos publicados); versiones GGUF disponibles en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | empero-research-license-1.0 (licencia de investigacion) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio complementario |
| Relacion con el modelo base | Finetune de master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated (revision 117c24abf411) |
| Modelo original | openbmb/MiniCPM5-15B-A2.5B |
| Metodo de entrenamiento | Full fine-tune, sin adaptadores: SFT + DPO |
| Router de expertos | Congelado durante el entrenamiento |
| Tamano del repositorio | 30,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MiniCPM5 MoE: un transformer causal con mezcla de expertos en el que cada token activa aproximadamente 2,5B de los 15B parametros totales. El router de expertos se mantuvo congelado durante el proceso de ajuste, de modo que el entrenamiento no pudo alterar la asignacion de tokens a expertos. La ventana de contexto nativa es de 524.288 tokens, aunque las evaluaciones publicadas se limitaron a respuestas de hasta 8.192 tokens.

El entrenamiento consistio en un ajuste fino completo (sin LoRA ni otros adaptadores) sobre el dataset aimar00/OpenFrontier-10K, con una fase de SFT seguida de DPO. Adicionalmente el autor publica un checkpoint tras GRPO offline, aunque sus resultados en matematicas no difieren de forma medible respecto al checkpoint SFT (82 aciertos sobre 128). El autor realizo tambien un experimento entrenando unicamente con los ejemplos del dataset que muestran el desarrollo completo del razonamiento, sin cambios en el resultado (82 de 128 en ambos casos). El DPO se valido sobre 45 pares reservados, donde el modelo prefiere la respuesta mejor en 36 de ellos, con una perdida DPO de 0,758 (la perdida 0,693 equivale a ausencia de efecto).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de tipo "thinking" con trazas de razonamiento, entrenado sobre trazas del dataset OpenFrontier-10K; el autor senala que los modelos entrenados con el dataset completo tienden a razonar brevemente y responder demasiado pronto.
- Razonamiento matematico: capacidad presente en el modelo base pero degradada tras el ajuste (ver seccion de benchmarks).
- Capacidad de seguir instrucciones conversacionales en un solo turno o multiturno dentro de la ventana de contexto declarada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multipaso: no documentadas de forma especifica.
- Capacidades multimodales (vision, audio): no disponibles; se trata de un modelo de solo texto.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre metodologias de entrenamiento: comparar el efecto de SFT, DPO y GRPO sobre un mismo modelo base y dataset, usando la tabla de resultados publicada como referencia reproducible.
- Evaluacion de calidad de trazas de razonamiento: analizar como modelos ajustados con trazas parciales (en este caso, el 82,5% de las filas segun la regla del autor) adoptan un estilo de razonamiento mas breve y superficial.
- Estudio de datasets sinteticos de razonamiento: el autor documenta que el 73% de las filas provienen de modelos Claude y que solo el 17,5% cumplen su criterio de traza completa, lo que convierte este caso en un ejemplo practico para auditar datasets publicados.
- Analisis de ablacion de seguridad en IA: el modelo parte de una variante abliterada sin entrenamiento de seguridad adicional, util para estudiar el comportamiento y los riesgos de modelos sin filtros de rechazo en entornos controlados de laboratorio.
- Prototipos de chat en ingles con contexto muy largo: la ventana nativa de 524.288 tokens permite experimentar con documentos extensos, aunque la evaluacion publicada solo cubre respuestas de hasta 8.192 tokens.
- Experimentos de decodificacion y ajuste de hiperparametros: la diferencia entre ajustes recomendados por los autores del modelo original (temperatura 1,0, top_p 0,95, sin top_k) y los usados en la evaluacion (temperatura 0,6, top_p 0,95, top_k 50) produce variaciones medibles (99 frente a 101 aciertos), lo que lo convierte en un banco de pruebas para estudiar sensibilidad a la decodificacion.
- Referencia para despliegue de modelos MoE en transformers: al requerir soporte de MiniCPM5 MoE en la libreria transformers, sirve para validar pipelines de carga y ejecucion de este tipo de arquitecturas.

## Benchmarks y rendimiento

Evaluacion publicada por el autor del modelo el 26 de diciembre de 2026: 128 problemas de MATH-500, una muestra por problema, limite de 8.192 tokens, con temperatura 0,6, top_p 0,95 y top_k 50.

| Checkpoint | Aciertos | Terminados | Aciertos si termina | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo fuente | 101 | 118 | 86% | 1.002 |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT | 82 | 120 | 68% | 670 |
| OpenFrontier-15B-A2.5B-MiniCPM5-DPO (este modelo) | 79 | 124 | 64% | 617 |
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 82 | 124 | 66% | 680 |
| Dataset completo, tras SFT (no publicado) | 82 | 121 | 68% | 225 |
| Dataset completo, tras DPO (no publicado) | 82 | 125 | 66% | 220 |
| Dataset completo, tras GRPO (no publicado) | 86 | 126 | 68% | 230 |
| Modelo fuente con ajustes recomendados por sus autores | 99 | 118 | 84% | 891 |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT con los mismos ajustes | 74 | 126 | 59% | 686 |

Significancia estadistica reportada por el autor: la diferencia entre el modelo fuente y este checkpoint es de p = 0,002; con cada modelo en su mejor configuracion, 101 frente a 82 con p = 0,005.

Metrica de DPO: en 45 pares reservados, el modelo prefiere la respuesta mejor en 36 de ellos; el azar seria 22,5 pares, y una perdida de 0,693 indicaria ausencia de efecto. La perdida DPO obtenida es de 0,758.

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte de que SWE-bench_Verified forma parte de las fuentes de prompts del dataset de entrenamiento (296 filas), por lo que no debe usarse para evaluar modelos entrenados con ese dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 30 GB (15B parametros a 2 bytes), por lo que se necesita una GPU con al menos 32 GB de memoria para cargar el modelo completo; con cuantizacion GGUF de 4 bits se reduciria a un rango aproximado de 8 a 10 GB, aunque no se han publicado cifras oficiales de memoria por cuantizacion.
- GPU recomendadas: A100 40GB o 80GB, H100, o GPUs de consumo de gama alta con 32 GB o mas (por ejemplo RTX 5090 en el caso de existir con esa capacidad; no se dispone de recomendaciones oficiales del autor).
- Cabe en consumer GPU: si, mediante las versiones GGUF publicadas en el repositorio OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF, en GPUs con suficiente VRAM para la cuantizacion elegida; no se han publicado requisitos exactos.
- Opciones de despliegue: transformers (requiere soporte de MiniCPM5 MoE) y llama.cpp u otros entornos compatibles con GGUF; no se documentan integraciones con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Como referencia de coste de inferencia, la mediana de tokens generados por respuesta en MATH-500 fue de 617.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modelo fuente: master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated | 15B totales / 2,5B activos | 524.288 tokens | 101 aciertos | no disponible | Hugging Face |
| OpenFrontier-15B-A2.5B-MiniCPM5-SFT | 15B totales / 2,5B activos | 524.288 tokens | 82 aciertos | empero-research-license-1.0 | Hugging Face |
| OpenFrontier-15B-A2.5B-MiniCPM5-DPO (este modelo) | 15B totales / 2,5B activos | 524.288 tokens | 79 aciertos | empero-research-license-1.0 | Hugging Face |
| OpenFrontier-15B-A2.5B-MiniCPM5-GRPO | 15B totales / 2,5B activos | 524.288 tokens | 82 aciertos | empero-research-license-1.0 | Hugging Face |

Dentro de la familia publicada por Empero, el modelo fuente es la mejor opcion para matematicas y el checkpoint SFT es el que el propio autor recomienda como punto de partida frente al DPO y al GRPO. No se dispone de datos comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de investigacion: es un modelo abliterado (con los rechazos eliminados) y sin entrenamiento de seguridad adicional; el autor desaconseja explicitamente desplegarlo sin evaluacion y salvaguardas propias.
- Rendimiento matematico degradado: el ajuste con OpenFrontier-10K empeoro el rendimiento en MATH-500 en todas las etapas medidas (101 aciertos del modelo fuente frente a 79 de este checkpoint). El autor recomienda usar el modelo fuente para matematicas.
- Sesgos de estilo inducidos por el dataset: los modelos entrenados con el dataset completo tienden a razonar de forma breve y responder demasiado pronto, segun la evaluacion del autor.
- Trazas de razonamiento incompletas en el dataset: segun el analisis del autor, solo el 17,5% de las filas (1.763 de 10.051) contienen una traza completa frente al 97,4% que declara la ficha del dataset; las filas generadas por modelos Claude (73% del total) muestran notas de progreso sin el desarrollo completo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 15B con solo 2,5B activos, se recomienda validacion humana en aplicaciones criticas.
- Limitaciones de idioma: el modelo solo declara soporte de ingles.
- Contaminacion de benchmarks: SWE-bench_Verified aparece como fuente de prompts del dataset de entrenamiento (296 filas), por lo que no es una evaluacion valida para este modelo. El autor reporta tambien que tres problemas de MATH-500 comparten una secuencia de 13 palabras con prompts del dataset completo.
- Restricciones de licencia: la licencia empero-research-license-1.0 es una licencia de investigacion; deben revisarse los terminos del archivo LICENSE antes de cualquier uso comercial.
- Contexto declarado frente a evaluado: la ventana nativa es de 524.288 tokens, pero las pruebas publicadas solo cubrieron respuestas de hasta 8.192 tokens, por lo que el rendimiento en contextos muy largos no esta verificado.
- Requisito de software: la carga requiere soporte de MiniCPM5 MoE en transformers.
- Fecha y ecosistema: el modelo se publico el 26 de diciembre de 2026 con cero descargas y cero likes en el momento de generar esta ficha, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO
- Archivos GGUF del checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-DPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT
- Archivos GGUF del checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-SFT-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO
- Archivos GGUF del checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-15B-A2.5B-MiniCPM5-GRPO-GGUF
- Modelo fuente (abliterado): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Web del desarrollador: https://empero.org
