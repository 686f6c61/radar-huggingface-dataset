# mradermacher/Experiment28T3q_NeuralsirkrishnaExperiment26-GGUF

## Resumen

Experiment28T3q_NeuralsirkrishnaExperiment26-GGUF es la distribucion en formato GGUF de un modelo de lenguaje de 7.241.732.096 parametros (~7,24B) derivado de `MaziyarPanahi/Experiment28T3q_NeuralsirkrishnaExperiment26`, un checkpoint etiquetado como `merge` (fusion de pesos). La cuantizacion la firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, y esta pensada para ejecutar el modelo en llama.cpp, Ollama y otros motores compatibles con GGUF.

El modelo es de tipo decoder-only tipo transformer, con licencia Apache 2.0 y solo ingles declarado (`language: en`). El repositorio ocupa 63,9 GB y ofrece 12 variantes de cuantizacion estatica, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite desplegarlo desde GPUs de consumo de gama media hasta entornos de servidor.

Su relevancia practica es limitada pero concreta: es una alternativa cuantizada, ligera y de licencia permisiva para quien necesite un modelo de ~7B en ingles ejecutable en hardware modesto. La documentacion publicada es escasa: no hay model card tecnica del checkpoint base, ni datos de entrenamiento, ni benchmarks, por lo que cualquier evaluacion de calidad debe hacerse mediante pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida de la libreria `transformers` y del formato de pesos; no detallada en la model card) |
| Parametros totales | 7.241.732.096 (~7,24B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16. No hay quants con imatrix disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa Safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica detallada sobre la arquitectura interna, el numero de capas, las cabezas de atencion, el tipo de activacion ni el esquema de posicion. La model card se limita a indicar que se trata de cuantizaciones estaticas del checkpoint `MaziyarPanahi/Experiment28T3q_NeuralsirkrishnaExperiment26`, etiquetado con el tag `merge`, lo que sugiere que el modelo base se obtuvo por fusion de pesos de otros modelos en lugar de un entrenamiento desde cero.

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), ni sobre si hubo fases de RLHF, DPO o instruccion supervisada. El modelo esta registrado en la libreria `transformers` y etiquetado para `text-generation-inference`, pero no se documenta ninguna innovacion tecnica en decodificacion, atencion o atencion lineal. Los quantizados de mradermacher son estaticos y sin calibracion imatrix, por lo que la degradacion de calidad en cuantizaciones bajas (Q2_K, Q3_K_S) puede ser mayor que en versiones con imatrix.

## Capacidades

- Generacion de texto en ingles (capacidad base de un modelo de lenguaje de ~7B).
- No hay informacion publicada que confirme razonamiento, generacion de codigo, matematicas ni capacidades de vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingue: solo ingles declarado.
- Capacidades especiales (modo thinking, audio, vision): no disponibles o no documentadas.

## Casos de uso

- Prototipado rapido en local: con la cuantizacion Q4_K_M (4,5 GB) se puede cargar el modelo en una GPU de consumo de 8 GB y evaluar su comportamiento en tareas de generacion de texto en ingles antes de comprometerse con un modelo mayor.
- Generacion de texto en dispositivos con recursos limitados: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten desplegar el modelo en portatiles o mini-PC sin GPU dedicada utilizando llama.cpp sobre CPU.
- Experimentos academicos reproducibles: la licencia Apache 2.0 permite usar el modelo en entornos de investigacion sin restricciones comerciales, y su tamano reducido facilita ejecutar muchos experimentos en una sola GPU.
- Integracion en entornos `text-generation-inference` (TGI): el modelo esta etiquetado con `endpoints_compatible` y `text-generation-inference`, lo que facilita su despliegue detras de un endpoint HTTP en infraestructura propia.
- Servir como base para fine-tuning ligero: al ser un modelo de ~7B con licencia permisiva, se puede partir del checkpoint en Safetensors (no del GGUF) y aplicar LoRA o QLoRA en una sola A100/RTX 4090.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que permite medir el impacto de la cuantizacion (perplejidad, calidad de generacion) en un mismo modelo sin variar el resto de factores.
- Uso como ruta de descarga rapida: al proceder de un merge comunitario, el GGUF permite probar el modelo sin descargar los ~14,5 GB del checkpoint Safetensors original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada):
  - Q2_K (~2,8 GB): cabe en GPUs de 4 GB con contexto corto.
  - Q3_K_S / Q3_K_M (~3,3-3,6 GB): GPUs de 4-6 GB.
  - Q4_K_S / Q4_K_M (~4,2-4,5 GB): GPUs de 6-8 GB con margen (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
  - Q5_K_M (~5,2 GB): GPUs de 8-10 GB.
  - Q6_K (~6,0 GB): GPUs de 8-12 GB.
  - Q8_0 (~7,8 GB): GPUs de 10-12 GB; cabe en RTX 4080/4090 con holgura.
  - f16 (~14,6 GB): GPUs de 16-24 GB (RTX 4090, A5000, A100 40 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4 a Q8; A100 40 GB, H100 o L40S para despliegues en servidor con contexto largo o batches elevados.
- Cabe en consumer GPU: si, desde una RTX 3060 o incluso una GPU de 8 GB con Q4_K_M, y en CPU con Q2_K/Q3_K_S mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, KoboldCpp, text-generation-inference (TGI) con el modelo Safetensors original, y vLLM si se convierte o se usa el checkpoint Safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion, del contexto y del hardware. Como referencia general, un 7B con Q4_K_M en RTX 4090 suele superar ampliamente los 50 tokens/s, pero no se ha medido para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Experiment28T3q_NeuralsirkrishnaExperiment26 (GGUF) | ~7,24B | no disponible | Apache 2.0 | en | Hugging Face |
| Mistral-7B-v0.1 | 7,24B | 32.768 tokens (segun documentacion publica) | Apache 2.0 | en | Hugging Face |
| Llama 3.1 8B | 8,03B | 131.072 tokens (segun documentacion publica) | Llama 3.1 Community License | multilingue | Hugging Face |
| Qwen2.5 7B | ~7,6B | 131.072 tokens (segun documentacion publica) | Apache 2.0 | multilingue | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparados provienen de sus respectivas documentaciones publicas; el modelo objetivo no publica esa informacion. No se han encontrado benchmarks comparativos para este modelo.

## Limitaciones y advertencias

- No existe model card tecnica del modelo base: se desconocen arquitectura exacta, contexto maximo, datos de entrenamiento y posibles sesgos.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion estandar en modelos de ~7B sin datos de alineacion publicados.
- El modelo es un `merge` comunitario sin evaluacion publica: su calidad real es incierta y debe validarse con pruebas propias.
- Los cuantizados son estaticos y carecen de calibracion imatrix; las variantes Q2_K y Q3_K_S pueden degradar notablemente la calidad.
- El pipeline `text-generation` figura como "no disponible" en los metadatos del Hub, lo que puede complicar el uso directo con `transformers` (es recomendable usar el motor GGUF o el checkpoint base).
- Aunque la licencia Apache 2.0 permite uso comercial, las restricciones del checkpoint original y de los modelos fusionados deben verificarse en el repositorio base antes de desplegarlo en produccion.
- Las descargas son bajas (210) y no hay likes (0): no hay senales de validacion por parte de la comunidad.
- Para produccion con contexto largo o requisitos de razonamiento, este modelo no es recomendable sin evaluacion previa; modelos como Llama 3.1 8B, Qwen2.5 7B o Mistral-7B v0.3 ofrecen contexto y soporte documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Experiment28T3q_NeuralsirkrishnaExperiment26-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/Experiment28T3q_NeuralsirkrishnaExperiment26
- Pagina de descarga y vista general de mradermacher para este modelo: https://hf.tst.eu/model#Experiment28T3q_NeuralsirkrishnaExperiment26-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH (empresa del autor de los quants): https://www.nethype.de/
