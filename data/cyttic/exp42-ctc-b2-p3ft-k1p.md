# cyttic/exp42-ctc-b2-p3ft-k1p

## Resumen

`cyttic/exp42-ctc-b2-p3ft-k1p` es un modelo de reconocimiento de texto manuscrito (HCR/OCR historico) basado en un lector con Connectionist Temporal Classification (CTC), desarrollado por el usuario `cyttic` dentro de la serie experimental "exp42" y entrenado como ajuste fino (fine-tune) sobre el checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`. El objetivo es transcribir lineas manuscritas del corpus historico Pinkas (registros comunitarios judios) a partir de imagenes de pagina completas.

Se trata de un modelo pequeno: 87.279.756 parametros, con pesos en formato `safetensors` y un repositorio de 0,3 GB. El ajuste fino se realizo con 12 lineas reales del dominio Pinkas sobre una unica pagina de adaptacion (`1 adapt page`) y semilla 42. La model card reporta un CER de 0,5794 y un WER de 1,0025 sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy), lo que indica que el modelo realiza una transcripcion aproximada y no una lectura fiable a nivel de palabra.

Su relevancia actual es limitada y experimental: se trata de un pilot de investigacion sin descargas ni likes publicados, con metricas debiles, y su interes principal radica como referencia para experimentos de adaptacion de bajo coste (fine-tuning con muy pocas lineas) en HTR sobre dominios historicos de baja recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector CTC (no se especifica el backbone concreto) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto historico del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se describe como un "vit CTC reader", es decir, un lector basado en Vision Transformer con cabeza de decodificacion CTC para transcripcion de lineas. No se detalla en la informacion disponible el numero de capas, la dimension del embedding, el tamano de patch ni el mecanismo de atencion, por lo que esos datos deben considerarse no disponibles.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` y aplica un ajuste fino con 12 lineas reales de Pinkas sobre 1 pagina de adaptacion (`b2_k1_s42`, semilla 42). Los datos provienen del *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se indica el numero total de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Transcripcion de lineas de texto manuscrito historico (HTR/OCR) mediante decodificacion CTC.
- Procesamiento de imagenes de pagina completa, segun la descripcion de paginas de adaptacion y desarrollo.
- Decodificacion greedy sobre predicciones de desarrollo incluidas en el repositorio (`dev_predictions.tsv`).
- Generacion de salida a nivel de caracteres y palabras, evaluada con CER y WER.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general fuera de OCR, audio ni modo thinking.

## Casos de uso

- Experimentacion academica en HTR historico: el modelo sirve como punto de partida para estudiar el efecto de ajustes finos con muy pocas lineas (12 lineas en este caso) sobre un checkpoint previamente entrenado en el mismo dominio.
- Reproduccion de los resultados dev: el repositorio incluye `results.json` y `dev_predictions.tsv`, lo que permite replicar el calculo de CER 0,5794 y WER 1,0025 sobre las 3 paginas (108 lineas) de desarrollo.
- Evaluacion de preprocesado de imagenes: la model card especifica estirado de contraste y decodificacion greedy, de modo que el modelo puede usarse como caja de pruebas para comparar variantes de normalizacion sobre material Pinkas.
- Linea base en pipelines de investigacion sobre manuscritos comunitarios: sirve para fijar una referencia inicial de rendimiento antes de entrenar modelos mayores o con mas datos anotados.
- Analisis de errores por caracter: las predicciones de desarrollo permiten desglosar que confusiones de glifos dominan y orientar futuros ajustes de modelo o de datos.
- Comparacion entre checkpoints de la serie exp42: al derivar de `exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`, permite medir cuanta mejora aporta el ajuste fino frente al checkpoint base en el mismo conjunto dev.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los reportados en la model card sobre el conjunto de desarrollo del propio autor.

| Conjunto | Paginas | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|---|
| Dev (Pinkas) | 3 | 108 | Greedy, contraste estirado | 0,5794 | 1,0025 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parametros en FP32 se requieren aproximadamente 0,35 GB solo para pesos; en FP16 unos 0,18 GB; en int8 unos 0,09 GB. El pico de memoria vendra de las activaciones de imagen, que no se documentan.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM es suficiente en principio; no hay requisitos especificos publicados.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) y tambien en CPU.
- Opciones de despliegue: no hay metadatos de pipeline en el Hub, por lo que vLLM, llama.cpp, Ollama o TGI no aplican directamente; el uso previsible es cargar `model.safetensors` con el codigo del autor o con librerias de modelos de vision tipo ViT/OCR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible no incluye numeros de modelos comparables de la misma serie experimental ni de HTR publico con resultados comparables en el mismo conjunto. Se indica como no disponible.

| Modelo | Parametros | Contexto | CER/WER en Pinkas dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b2-p3ft-k1p` | 87,28 M | no disponible | CER 0,5794 / WER 1,0025 | cc-by-nc-sa-4.0 | publico en Hugging Face |
| Modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de transcripcion baja: un CER de 0,5794 y un WER de 1,0025 indican que la salida no es util para produccion; conviene tratarlo como prototipo de investigacion.
- Ajuste fino muy reducido: solo 12 lineas reales y 1 pagina de adaptacion, por lo que la generalizacion a otras paginas del corpus no esta garantizada ni medida en la informacion disponible.
- Restriccion de licencia: `cc-by-nc-sa-4.0` prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia.
- Sesgo de dominio: entrenado exclusivamente sobre el corpus Pinkas; fuera de ese tipo de manuscrito el rendimiento es desconocido.
- No se documentan idiomas soportados ni longitud de contexto; no debe asumirse soporte multilingue.
- Riesgo de alucinacion textual: en tareas CTC de OCR, caracteres espureos o duplicados son frecuentes; las predicciones dev del repositorio deben revisarse manualmente si se usan como referencia.
- Ausencia de metadatos de pipeline impede su integracion directa con herramientas estandar del Hub.
- Modelo sin traccion en la comunidad (0 descargas, 0 likes) y creado en diciembre de 2026, por lo que no existe soporte publico ni problemas resueltos documentados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k
- Dataset de origen (referencia en model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019 (CC-BY-4.0)
- Otros enlaces (papers, blogs, demos): no disponibles en la busqueda.
