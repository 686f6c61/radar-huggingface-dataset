# bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA

## Resumen

BenthicSage-InternVL3.5-8B-LoRA es un adaptador LoRA sobre el modelo vision-lenguaje InternVL3.5-8B de OpenGVLab, especializado en la interpretacion de imagenes bentonicas (fondos marinos) segun el esquema de clasificacion CATAMI v1.4. Lo desarrolla bingqingzhang y resuelve un problema muy concreto: la anotacion automatica de imagenes de arrecifes de coral y comunidades bentonicas, una tarea que hasta ahora requeria expertos en ecologia marina.

El adaptador se entrena sobre el split de entrenamiento de Benthic-VLBench, un benchmark propio de seis tareas de comprension de imagenes bentonicas: etiquetado de puntos, habitat, presencia, localizacion y conteo, condicion de coral y preguntas sobre genero de coral. El repositorio contiene unicamente el adaptador (rank 16, 0,2 GB); los pesos fusionados solo se publican para una variante Qwen3.5-9B separada.

Es relevante porque demuestra que un VLM generalista de 8B puede adaptarse con LoRA a una taxonomia cientifica cerrada y pasar de resultados practicamente nulos en zero-shot a precisiones cercanas al 0,8 en varias tareas. La licencia Apache-2.0 y el soporte de vLLM lo hacen desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (InternVL3.5) con adaptador LoRA |
| Parametros totales | no disponible (base InternVL3.5-8B, adaptador LoRA rank 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencias de entrenamiento de hasta 10.240 tokens; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo fusionado) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre InternVL3.5-8B-HF, un VLM compuesto por un codificador visual y un modelo de lenguaje. El LoRA tiene rank 16, alpha 32 y dropout 0,05, y se aplica a todas las capas lineales del modelo de lenguaje y del codificador visual, dejando el proyector congelado. El entrenamiento se hizo con LLaMA-Factory durante 3 epocas, learning rate 1e-4, schedule coseno con 3% de warm-up, batch global 32 en 2 GPUs, bf16 y semilla 42.

Los datos son el split de entrenamiento de Benthic-VLBench: 42.526 peticiones (etiquetado de puntos y peticiones agrupadas de multiples preguntas). Las imagenes se reducen a un maximo de 524.288 pixeles y las secuencias llegan a 10.240 tokens, con el modo de razonamiento (thinking) desactivado. Se usa la plantilla de chat `intern_vl_nosystem` (sin system prompt por defecto), sin tiling de imagen (`crop_to_patches: false`) y con embeddings no atados. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Comprension de imagenes submarinas y clasificacion segun la taxonomia CATAMI v1.4.
- Etiquetado de puntos (point labelling) en dos niveles de granularidad: grupo mayor y nivel fino.
- Clasificacion de habitat bentonico a partir de la imagen.
- Deteccion de presencia de categorias bentonicas (balanced accuracy 0,842).
- Localizacion y conteo de organismos (F1 a IoU 0,5 de 0,179).
- Evaluacion de condicion y forma del coral (macro-F1 de estado 0,824; precision de forma 0,846).
- Preguntas y respuestas sobre genero de coral (precision 0,660).
- Entrada image-text-to-text conversacional de un solo turno de usuario (imagen primero, luego el texto).
- No soporta tool calling, agentes ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Monitorizacion de arrecifes a gran escala: procesar lotes de imagenes de transectos y obtener etiquetas CATAMI de grupo mayor (precision 0,740) para triaje previo a la revision experta.
- Anotacion asistida de datasets: preetiquetar imagenes bentonicas y reducir el esfuerzo de anotacion manual, reservando al experto solo la validacion de casos dudosos.
- Clasificacion de habitat para informes de conservacion: usar la tarea de habitat (precision 0,792) para caracterizar comunidades bentonicas por sitio.
- Deteccion de presencia de especies indicadoras: aprovechar la balanced accuracy de 0,842 para cribar imagenes y priorizar las que contienen taxones de interes.
- Evaluacion de salud del coral: aplicar la tarea de condicion de coral (macro-F1 de estado 0,824) para detectar blanqueamiento u otras alteraciones.
- Formacion y divulgacion: generar descripciones y clasificaciones de imagenes bentonicas como apoyo didactico en ecologia marina.
- Investigacion reproducible: servir como linea base entrenada para comparar nuevos metodos de clasificacion bentonica sobre Benthic-VLBench.

## Benchmarks y rendimiento

Resultados sobre el split de test de Benthic-VLBench, con intervalos bootstrap del 95% (10.000 remuestreos). Zero-shot es el modelo base con las mismas peticiones.

| Tarea | Metrica | BenthicSage | Base zero-shot |
|---|---|---|---|
| Etiquetado de puntos | precision, nivel mayor | 0,740 [0,690; 0,792] | 0,000 [0,000; 0,000] |
| | precision, nivel fino | 0,442 [0,378; 0,516] | 0,000 [0,000; 0,000] |
| | macro-F1, nivel mayor | 0,447 [0,399; 0,486] | 0,000 [0,000; 0,000] |
| | macro-F1, nivel fino | 0,270 [0,236; 0,294] | 0,000 [0,000; 0,000] |
| Habitat | precision | 0,792 [0,755; 0,828] | 0,002 [0,000; 0,007] |
| | macro-F1 | 0,768 [0,710; 0,817] | 0,003 [0,000; 0,011] |
| Presencia | balanced accuracy | 0,842 [0,806; 0,875] | 0,650 [0,608; 0,691] |
| | macro-F1 | 0,817 [0,756; 0,849] | 0,622 [0,547; 0,677] |
| Localizar y contar | F1 a IoU 0,5 | 0,179 [0,127; 0,238] | 0,067 [0,034; 0,108] |
| | MAE de conteo (menor es mejor) | 0,870 [0,672; 1,104] | 1,046 [0,843; 1,283] |
| Condicion de coral | macro-F1 de estado | 0,824 [0,786; 0,855] | 0,161 [0,131; 0,194] |
| | precision de forma | 0,846 [0,793; 0,894] | 0,000 [0,000; 0,000] |
| Coral QA | precision de genero | 0,660 [0,581; 0,736] | 0,104 [0,057; 0,155] |
| | macro-F1 de genero | 0,606 [0,509; 0,689] | 0,101 [0,056; 0,146] |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero requiere fusionarse con InternVL3.5-8B para inferencia; el modelo fusionado ronda los 8.000 millones de parametros.
- VRAM estimada: aproximadamente 16-18 GB en bf16/fp16 para el modelo fusionado; unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100 o H100 para servicio de produccion; RTX 4090 (24 GB) viable en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores en bf16; en GPUs de 12-16 GB seria necesario cuantizar.
- Despliegue: vLLM mediante `scripts/serve_vllm.sh` del repositorio de codigo (con `crop_to_patches: false` y embeddings no atados); el entrenamiento y la fusion usan LLaMA-Factory con version fijada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| BenthicSage-InternVL3.5-8B | ~8B (LoRA sobre InternVL3.5-8B) | hasta 10.240 tokens en entrenamiento | VLM especializado en bentos y CATAMI | Apache-2.0 |
| BenthicSage-Qwen3.5-9B | ~9B | no disponible | Misma tarea, pesos fusionados publicados | Apache-2.0 |
| InternVL3.5-8B (base) | ~8B | no disponible | VLM generalista | Apache-2.0 |

No se dispone de datos de benchmarks de otros modelos especializados en clasificacion bentonica para una comparacion cuantitativa.

## Limitaciones y advertencias

- El nivel fino de CATAMI es mucho mas dificil que el de grupo mayor: la precision de punto en nivel fino queda por debajo de 0,5 y el macro-F1 cerca de 0,3.
- La localizacion es debil: el F1 de caja a IoU 0,5 (0,179) queda muy por debajo del resto de tareas; no es fiable para deteccion precisa.
- Sesgo geografico: cerca del 80% de las imagenes de entrenamiento de BenthicNet provienen de muestreos templados australianos; el rendimiento en otras regiones y con imagenes tomadas de forma distinta (profundidad, camara, iluminacion) es incierto.
- Antes de usar el modelo para monitorizacion, hay que validarlo contra etiquetas de expertos locales.
- El modelo espera los formatos de peticion exactos de Benthic-VLBench; otras formulaciones no estan probadas.
- Solo soporta ingles.
- Riesgo de alucinacion inherente a los VLM, especialmente en categorias poco representadas o imagenes fuera de distribucion.
- La licencia Apache-2.0 cubre el modelo, pero los datos de entrenamiento conservan sus propias licencias (ver la ficha del dataset).

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/bingqingzhang/BenthicSage-InternVL3.5-8B-LoRA
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B-HF
- Pesos fusionados Qwen3.5-9B: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Codigo: https://github.com/bingqingzhang/BenthicSage
- Paper: no disponible (la model card referencia un marcador `<PAPER_URL>` sin enlace)
