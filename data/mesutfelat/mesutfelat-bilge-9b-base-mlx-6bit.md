# mesutfelat/mesutfelat-Bilge-9B-base-MLX-6bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-6bit es una conversion comunitaria no oficial del modelo base Bilge-9B-base desarrollado por TUBITAK BILGEM, adaptada al formato MLX para su ejecucion en Apple Silicon. La conversion la firma un particular, que se identifica como Lead AI Architect en Nokia y que realiza el trabajo a titulo personal, sin vinculacion ni respaldo del organismo turco. El resultado es un modelo de completado de texto (no instruido, sin plantilla de chat) cuantizado a 6 bits con grupos afines de 64 pesos.

El modelo resuelve un problema de despliegue: permite ejecutar un transformer denso de 9.031 millones de parametros en equipos Mac con memoria unificada, ocupando 7,34 GB de pesos y alcanzando un pico de asignacion de 7,83 GB en MLX. Con 21,1 tokens/s de mediana en decodificacion sobre un M3 Max de 128 GB, es una opcion practica para experimentacion local en turco e ingles.

La relevancia actual es doble: por un lado, abre el acceso a un modelo soberano turco en hardware de consumo Apple; por otro, documenta con rigor metodologico el coste de la cuantizacion, con intervalos de confianza bootstrap sobre perplejidad, QA extractiva y clasificacion de noticias. La licencia bilge-community-1.0 condiciona el uso comercial y conviene revisarla antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, segun tags del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (rope_theta = 1.000.000) |
| Tipos de cuantizacion | 6 bits, grupos afines de 64 pesos con escala y sesgo en bfloat16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors en formato MLX |
| Tamano de pesos | 7,34 GB decimales (6,50 bits por parametro original) |
| Biblioteca | mlx-lm 0.31.1 |
| Revision del modelo fuente | 80a1afcddd45b33cebad7924d3233316d33dde88 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 9.031 millones de parametros, etiquetado en el repositorio como variante de la familia Qwen3. La conversion a MLX aplica cuantizacion de 6 bits a las proyecciones del transformer, al embedding de tokens y a la cabeza de salida, manteniendo los pesos de normalizacion en bfloat16. Cada grupo de 64 pesos comparte una escala y un sesgo en bfloat16, lo que preserva precision relativa en los pesos mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de la conversion no los detalla y el modelo es de tipo base (completado de texto, sin alineamiento conversacional). La innovacion tecnica destacable de esta ficha es el proceso de conversion y validacion: el autor copia rope_theta al nivel superior de config.json para compatibilidad con mlx-lm 0.31.1, normaliza eos_token_id de lista a entero preservando el token, y verifica la conversion sin cuantizar contra PyTorch con acuerdo del 100,00% en el token mas probable en fp32 y una KL media de 1,98e-09 nats.

## Capacidades

- Generacion de texto y completado autocompletivo en turco e ingles.
- Razonamiento y comprension lectora basica, evaluada mediante QA extractiva sobre TurHistQuadRetrieval.
- Clasificacion de texto: etiquetado de noticias en cinco categorias (spor, saglik, ekonomi, siyaset, magazin).
- Modelado de lenguaje general: perplejidad competitiva frente a la version bf16 (21,13 frente a 20,79).
- Capacidad multilingue limitada a turco e ingles.
- No soporta tool calling ni function calling de forma nativa (modelo base sin plantilla de chat).
- No dispone de modo thinking, vision ni audio.
- No es apto para conversacion multi-turno sin un template externo y ajuste adicional.

## Casos de uso

- Completado de texto en turco para asistentes de escritura: el modelo predice continuaciones coherentes en redaccion periodistica y administrativa, aprovechando su entrenamiento nativo en turco y su perplejidad de 21,13 en el benchmark interno del autor.
- Clasificacion de noticias en produccion editorial: con 90,25% de exactitud en news-cat, puede etiquetar articulos en cinco categorias mediante few-shot prompting (5 demostraciones), integrable en un pipeline de CMS.
- Investigacion en procesamiento de lenguaje natural turco: sirve como referencia base para fine-tuning supervisado en tareas downstream, dado que es un modelo de completado sin alineamiento y con licencia que permite derivados comunitarios.
- Extraccion de respuestas en dominios historicos: con 52,24% de exact match en QA extractiva sobre TurHistQuadRetrieval, resulta util para prototipos de busqueda semantica en corpus historicos turcos.
- Experimentacion local en Apple Silicon: desarrolladores con Mac de gama alta (M3 Max o superior) pueden iterar sobre prompts y evaluaciones sin GPU dedicada, con 21,1 tokens/s de decodificacion y 526,5 tokens/s de procesamiento de prompt.
- Generacion de datos sinteticos en turco: al ser un modelo base, puede emplearse para aumentar corpus de entrenamiento mediante muestreo con temperatura 0,6 y top-p 0,9, siempre que se filtre la calidad.
- Educacion e investigacion comparativa de cuantizacion: el repositorio incluye mediciones de KL, acuerdo de token y bootstrap que lo convierten en un caso de estudio para evaluar el impacto de 6 bits frente a bf16.

## Benchmarks y rendimiento

Evaluacion en turco realizada por el autor sobre Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando esta conversion con el mismo modelo en MLX a precision bf16 publicada.

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,13 | 20,79 | +1,65% [1,38; 1,93] |
| QA exact match | 52,24 | 53,24 | -1,00 [-2,59; 0,66] |
| QA word F1 | 74,94 | 75,36 | -0,42 [-1,35; 0,59] |
| Exactitud en noticias | 90,25 | 89,00 | +1,25 [0,00; 2,75] |

Metricas adicionales de fidelidad: KL media (bf16 frente a este modelo) de 0,07061 nats por posicion; coincidencia del token mas probable en el 86,75% de las posiciones; frente a fp32, coincidencia estricta del 79,84% y KL media de 0,04754 nats. La perplejidad se calculo sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr, trmteb/tquad). El QA uso 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval. La clasificacion uso 400 items de trmteb/news-cat.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7,83 GB de pico de asignacion MLX medido; en la practica conviene reservar 10-12 GB para margen del sistema.
- GPU recomendadas: Apple Silicon con memoria unificada, probado en M3 Max de 128 GB. No se ha validado en GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Mac con chip M1 Pro o superior con al menos 16 GB de memoria unificada; no aplica a GPUs discretas porque el formato es MLX.
- Opciones de despliegue: mlx-lm 0.31.1 es la via oficial documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 21,1 tokens/s de mediana en decodificacion (rango 5,4-38,7) y 526,5 tokens/s de procesamiento de prompt con 402 tokens de entrada y 256 de salida. En una segunda pasada con orden inverso la mediana cayo a 13,0 tokens/s, atribuible a carga concurrente en la maquina.
- Nota: las mediciones se tomaron con la GPU del Mac compartida con otras cargas (98-99% de uso agregado en las pausas), por lo que el rendimiento en un equipo inactivo puede ser sustancialmente mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-6bit | 9,03 B | no disponible | bilge-community-1.0 | MLX safetensors 6 bits | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9,03 B | no disponible | bilge-community-1.0 | PyTorch (bf16) | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible en esta ficha | Apache 2.0 (segun familia) | safetensors, GGUF | Hugging Face |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico contraste medido es frente a la version bf16 del mismo modelo, con una degradacion de perplejidad del 1,65% y una perdida de 1,00 punto en exact match de QA.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones multi-turno ni responde a instrucciones sin un template externo.
- La cuantizacion a 6 bits degrada la calidad: +1,65% de perplejidad, -1,00 punto de exact match en QA y KL media de 0,07061 nats frente a bf16.
- El 29,63% de las posiciones presentan empates en el token mas probable frente a fp32, lo que introduce variabilidad en generaciones largas.
- La licencia bilge-community-1.0 es de tipo "other" y condiciona el uso comercial; es imprescindible revisar el archivo LICENSE antes de desplegar en produccion.
- Conversion no oficial: no ha sido aprobada, probada, certificada ni respaldada por TUBITAK ni TUBITAK BILGEM.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion inherente a los modelos base, sin mitigacion por RLHF.
- Los benchmarks del autor usan prompts y muestras distintos a los de la evaluacion del publicador; el solapamiento con el entrenamiento es desconocido.
- Las mediciones de velocidad se tomaron bajo carga concurrente en la GPU, por lo que no representan el rendimiento maximo del hardware.
- El contexto maximo no se declara en la model card; solo se conoce rope_theta = 1.000.000, insuficiente para determinar la ventana efectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Biblioteca mlx-lm: https://github.com/ml-explore/mlx-lm
- Dataset trmteb/news-cat: https://huggingface.co/datasets/trmteb/news-cat
- Dataset trmteb/75haber: https://huggingface.co/datasets/trmteb/75haber
- Dataset trmteb/scifact-tr: https://huggingface.co/datasets/trmteb/scifact-tr
- Dataset trmteb/tquad: https://huggingface.co/datasets/trmteb/tquad
- Dataset mteb/TurHistQuadRetrieval: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
