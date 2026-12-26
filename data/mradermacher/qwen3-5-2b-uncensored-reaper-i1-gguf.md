# mradermacher/Qwen3.5-2B-Uncensored-reaper-i1-GGUF

## Resumen

`mradermacher/Qwen3.5-2B-Uncensored-reaper-i1-GGUF` es la distribucion en formato GGUF de cuantizacion avanzada (i1, con ficheros imatrix) de `abdukuzi45/Qwen3.5-2B-Uncensored-reaper`, una variante del modelo Qwen3.5 de 2B parametros a la que se ha aplicado abliteracion para eliminar los mecanismos de rechazo del modelo original. La publica mradermacher, cuantizador habitual en Hugging Face que mantiene repositorios GGUF con decenas de niveles de compresion.

El modelo base pesa 1.942.653.248 parametros segun los metadatos del Hub y ha sido derivado del Qwen3.5-2B, la generacion 3.5 de la familia Qwen (Alibaba). Se etiqueta como multimodal y etiquetado para investigacion, y se ofrece con cuantizaciones i1 que van desde Q2_K de 1,1 GB hasta Q6_K de 1,7 GB, con un fichero imatrix independiente de 0,1 GB para quienes quieran crear sus propias cuantizaciones. El repositorio completo ocupa 18,6 GB.

El interes practico esta en que ofrece una alternativa ligera (ejecutable en GPU consumer y tarjetas integradas) sin restricciones de rechazo, lo que lo hace util para investigacion sobre seguridad, generacion creativa sin postprocesado y escenarios donde la moderacion tipica del modelo base interfiere con el caso de uso. El modelo se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos no disponibles; derivado de Qwen3.5) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_S, IQ3_M, IQ3_XS, IQ3_XXS, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; fichero imatrix aparte |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con versiones static en repo hermano `Qwen3.5-2B-Uncensored-reaper-GGUF`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es `abdukuzi45/Qwen3.5-2B-Uncensored-reaper`, una modificacion "abliterated" del Qwen3.5-2B. El termino abliteration describe la tecnica de modificar los pesos de un modelo preentrenado para eliminar direcciones internas asociadas al rechazo de peticiones, normalmente proyectando esas direcciones fuera de los pesos de atencion o MLP. La model card etiqueta el resultado como "uncensored", "abliterated", "multimodal" y "research".

No se proporcionan en la informacion disponible detalles sobre el entrenamiento original del Qwen3.5-2B, el dataset utilizado, si hubo RLHF, DPO u otras etapas de alineacion, ni el procedimiento exacto de abliteracion. La cuantizacion la ha realizado mradermacher generando primero un fichero imatrix (de 0,1 GB) con el que despues se han producido las variantes i1, que suelen conservar mejor la calidad que las cuantizaciones estaticas a igual tamano. La tag `multimodal` en los metadatos sugiere que el modelo base puede procesar imagenes, pero la informacion disponible no detalla la arquitectura del modulo de vision ni el procedimiento de alineacion multimodal.

## Capacidades

- Generacion de texto y conversacion en ingles.
- Razonamiento y respuesta a instrucciones (tag `conversational`).
- Capacidad multimodal declarada en tags del Hub (`multimodal`), sin detalle en la informacion disponible sobre el tipo exacto de entrada (imagen, audio, etc.).
- Variante abliterated: el modelo no aplica los mecanismos de rechazo tipicos del modelo original ante contenido sensible, lo que permite generar respuestas sin el filtrado habitual.
- Soporte de endpoints compatibles (tag `endpoints_compatible`), es decir, puede servirse en infraestructura de tipo OpenAI/endpoints de Hugging Face.
- Uso de `transformers` y ejecucion via ecosistema GGUF (llama.cpp, Ollama, etc.).

No se menciona en la informacion disponible soporte explicito de tool calling, agentes, function calling, ni modos de pensamiento (etiquetas think). Dado que el modelo deriva de Qwen3.5, es probable que herede capacidades del base, pero no se confirma en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion comparando respuestas con el Qwen3.5-2B original, util para medir cambios en la tasa de rechazos y en la calidad.
- Generacion creativa sin postprocesado: escritura de ficcion con tematicas delicadas (violencia narrativa, temas adultos) donde los filtros del modelo base limitan la continuidad del hilo.
- Asistentes locales con baja huella de memoria: el quant Q4_K_M (1,4 GB) permite ejecutar un asistente conversacional en portatiles, Raspberry Pi 5 con 8 GB o GPUs integradas modestas.
- Prototipado rapido en entornos sin GPU: la version Q2_K o Q3_K_S (1,1 GB) corre sobre CPU en unos pocos GB de RAM, adecuada para pruebas de pipelines y demos.
- Evaluacion comparativa de cuantizaciones: al publicar mradermacher hasta 17 niveles de cuantizacion distintos, el repo sirve para medir calidad especifica (perplejidad) frente a tamano y velocidad en un modelo pequeno de 2B.
- Analisis de sesgos y contenido: al carecer de filtros de rechazo, el modelo puede exponer patrones de sesgo del Qwen3.5 base sin la atenuacion que introduce la alineacion por RLHF.
- Uso como modelo auxiliar en pipelines de anotacion: clasificacion o etiquetado de texto sin que el modelo rechace muestras sensibles del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye tablas comparativas y solo documenta las cuantizaciones y sus tamanos.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantizacion):
  - i1-Q2_K / i1-Q3_K_S (1,1 GB): aprox. 2-3 GB de VRAM/RAM.
  - i1-Q4_K_M (1,4 GB): aprox. 2,5-4 GB de VRAM.
  - i1-Q5_K_M (1,6 GB): aprox. 3-4,5 GB de VRAM.
  - i1-Q6_K (1,7 GB): aprox. 3-5 GB de VRAM.
  - Calcular margen adicional para el contexto; no se dispone de la longitud de contexto en la informacion.
- GPU recomendadas: cualquier GPU con 4-8 GB o mas, incluyendo RTX 3060, RTX 4060, RTX 4090 (sobra holgadamente), A10, L4, A100/H100 (desperdician memoria pero válidas).
- Cabe en GPU consumer: sí, en cualquier GPU dedicada con 4 GB o mas; en versiones Q2/Q3 incluso en iGPU o Raspberry Pi 5 (8 GB RAM).
- Opciones de despliegue: `llama.cpp`, Ollama (mediante importacion de GGUF), LM Studio, `koboldcpp`; tambien endpoints Hugging Face por la tag `endpoints_compatible`. El modelo original se puede cargar con `transformers`.
- Latencia y throughput: no disponible; ningun dato publicado en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-reaper-i1-GGUF (este) | 1,94 B | no disponible | Apache 2.0 | Hugging Face (GGUF, 17 cuants) | Variante abliterated del Qwen3.5-2B |
| Qwen3.5-2B (base, Alibaba) | aprox. 2 B | no disponible | Apache 2.0 (presumiblemente) | Hugging Face / Qwen | Modelo original con filtros de rechazo |
| Qwen2.5-1.5B-Instruct-GGUF (TheBloke / bartowski) | 1,5 B | 32k+ | Apache 2.0 | Hugging Face | Modelo anterior, no multimodal |
| Llama 3.2 1B / 3B Instruct GGUF | 1,2 B / 3,2 B | 128k | Llama 3.2 Community License | Hugging Face / Meta | Multimodal (vision) en 3B; licencia no OSI |

La comparacion con Qwen3.5-2B base es la mas directa y relevante, aunque los datos de rendimiento del modelo base y de esta variante no se han publicado en la informacion disponible. No se puede afirmar superioridad o inferioridad en benchmarks.

## Limitaciones y advertencias

- Modelo abliterated: al eliminar mecanismos de rechazo, el modelo puede producir contenido ofensivo, sesgado, ilegal o peligroso sin filtros. No apto para uso con usuarios finales sin moderacion externa.
- No hay benchmarks publicados: el impacto real de la abliteracion sobre la capacidad del modelo (perdida de razonamiento, calidad o seguridad) no esta cuantificado.
- Idiomas: solo se declara ingles (`language: en`). El castellano no esta soportado oficialmente y la calidad puede degradarse.
- Contexto: no se documenta la longitud de contexto; no conviene asumir ventanas superiores a la del Qwen3.5 base sin verificar.
- Riesgo de alucinacion: al ser un modelo de 2B con abliteracion, puede alucinar y ademas carece de frenos de postprocesado para corregir afirmaciones.
- Licencia Apache 2.0: permite uso comercial y modificaciones; sin embargo, el termino "Apache 2.0" declarado en el origen (`abdukuzi45`) no puede validarse sin acceso a su model card original; verificar antes de uso comercial.
- Etiqueta `multimodal` declarada, pero sin documentacion sobre capacidades de vision ni el modulo correspondiente en la informacion; no asumir multimodalidad sin prueba previa.
- Nombres y contenidos: la informacion disponible no confirma si el fichero GGUF incluye proyecciones multimodales (el header de la model card muestra un campo `skip_mmproj` vacio, sin informacion adicional).
- El modelo ha sido publicado hace poco (creado en 2026-11-14, actualizado en 2026-12-26) y tiene pocos likes; no hay validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-reaper-i1-GGUF
- Modelo base: https://huggingface.co/abdukuzi45/Qwen3.5-2B-Uncensored-reaper
- Cuantizaciones static (repo hermano): https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-reaper-GGUF
- Listado/overview de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-reaper-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH (patrocinador del trabajo de cuantizacion): https://www.nethype.de/
- Perfil del colaborador nicoboss: https://huggingface.co/nicoboss
