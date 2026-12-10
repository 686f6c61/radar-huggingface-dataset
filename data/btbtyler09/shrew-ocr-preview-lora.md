# btbtyler09/shrew-ocr-preview-lora

## Resumen

Shrew-ocr-preview-lora es un adaptador LoRA de tipo PEFT publicado por el usuario btbtyler09, construido sobre el modelo vision-language ibm-granite/granite-vision-4.1-4b de IBM. Su funcion es convertir una imagen de pagina de documento en JSON estructurado: metadatos, resumen, fragmentos semanticos listos para RAG, y figuras y tablas con bounding boxes y representacion HTML. El adaptador no toca la torre de vision ni los proyectores: toda la adaptacion de la tarea vive en los bloques del decodificador de lenguaje, lo que lo hace util para inspeccionar el delta del fine-tuning, componer adaptadores o continuar el entrenamiento.

El adaptador corresponde a la generacion E6 (release v0.3) y es el ultimo que se publicara en formato standalone: a partir de v0.4 el autor solo distribuye pesos fusionados (bf16, GPTQ-8bit y GGUF) porque el entrenamiento se hizo sobre una base intermedia fusionada que no se ha publicado. Por tanto, este repositorio debe considerarse material de investigacion y de composicion, no la via recomendada de inferencia. El autor mide un techo de decodificacion de unos 590 tok/s para base mas adaptador, frente a 850-1.400 tok/s del variante fusionado INT8 en el mismo hardware.

La relevancia practica esta en el pipeline de inteligencia documental: extraccion estructurada por pagina con esquema fijo, taxonomia de 36 valores en el campo `section_type`, y una preparacion de pagina en resoluciones concretas (buckets) que debe replicarse exactamente en config y procesador de imagen o la calidad se degrada de forma severa. El adaptador se entreno con r=256, alpha=512, dropout 0,05, 1 epoca y 1.343 pasos, con eval_loss de 0,1408.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language; adaptacion solo en bloques del decodificador de lenguaje |
| Parametros totales | no disponible (adaptador de 2,0 GB en bf16; el modelo base es granite-vision-4.1-4b) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador; la guia de servicio GGUF menciona 32.768 tokens por slot |
| Tipos de cuantizacion | adaptador en bf16; los pesos fusionados derivados se publican en bf16, GPTQ-8bit (INT8 LM / bf16 vision) y GGUF Q8_0 o f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); los fusionados en safetensors, GPTQ y GGUF |
| Rango LoRA | r=256, alpha=512, dropout 0,05 |
| Modulos adaptados | q/k/v/o y gate/up/down en las 40 capas |
| Entrenamiento | 1 epoca, 1.343 pasos, eval_loss 0,1408 |
| Modelo base | ibm-granite/granite-vision-4.1-4b |
| Tamano del repo | 4,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer vision-language denso de IBM. La imagen se procesa con un esquema de tiling por buckets con resoluciones fijas: [[1536, 1152], [2304, 1536], [3072, 2304], [1152, 1152]]. Estos pinpoints deben fijarse tanto en `model.config.image_grid_pinpoints` como en `processor.image_processor.image_grid_pinpoints` antes de la inferencia; el autor advierte que sin este ajuste la calidad de salida se degrada severamente, porque el tiling por defecto del modelo base no coincide con el usado en el entrenamiento. La preparacion de pagina sigue un enrutado por glifos hacia esas resoluciones, implementado en la funcion de referencia `prepare_page` documentada en la model card del modelo fusionado.

El fine-tuning es exclusivamente LoRA sobre el decodificador de lenguaje: proyecciones q/k/v/o y gate/up/down en las 40 capas, con r=256, alpha=512 y dropout 0,05, durante 1 epoca y 1.343 pasos sobre una mezcla con sobremuestreo de paginas densas y de formato broadsheet. La torre de vision y los proyectores quedan intactos. La generacion E6 (v0.3) introdujo la taxonomia abierta de 36 valores para `section_type` y se promociono tras seis criterios pre-registrados (recuperacion emparejada, puertas de producto, regiones, paridad, cribado de contrato y superficie de imagen plana). Los resultados reportados incluyen una reduccion de bucles en OmniDocBench newspapers del 66 % al 46 % en aislamiento y una bajada de falsos positivos lejanos en figuras de 156 a 51. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Extraccion estructurada de documentos: convierte una imagen de pagina en JSON con metadatos, resumen y fragmentos semanticos preparados para RAG.
- Deteccion y representacion de figuras y tablas con bounding boxes y HTML asociado.
- Clasificacion de secciones con una taxonomia de 36 valores en el campo `section_type`.
- Procesamiento de documentos densos y de formato broadsheet, con buckets de resolucion especificos para cada tipo de pagina.
- Integracion en pipelines de recuperacion: los chunks generados estan pensados para indexacion y busqueda semantica.
- Requiere un prompt de sistema con el literal `structured_extraction` y temperatura 0 para un comportamiento correcto.
- Capacidades multilingues: limitadas al ingles segun la model card; el autor documenta fallos conocidos en escrituras no latinas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso agentico, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos PDF corporativos: el adaptador genera, por pagina, un JSON con metadatos y chunks listos para indexar, lo que permite alimentar un pipeline RAG sin una etapa separada de segmentacion manual.
- Construccion de bases de conocimiento para busqueda semantica: los fragmentos semanticos con estructura y el campo `section_type` permiten filtrar por tipo de seccion (por ejemplo, excluir publicidad o anexos) durante la recuperacion.
- Extraccion de tablas financieras y tecnicas: la salida HTML con bounding boxes facilita reconstruir tablas y mapear cada celda a su region en la imagen original para auditoria.
- Procesamiento de prensa y publicaciones densas: el sobremuestreo de paginas broadsheet en el entrenamiento y los buckets de alta resolucion estan pensados para este tipo de escaneos, con mejoras medidas en bucles de generacion sobre OmniDocBench newspapers.
- Investigacion sobre fine-tuning de modelos vision-language: al ser un adaptador aislado con receta publicada (r=256, modulos y pasos), sirve para estudiar el delta de adaptacion, comparar recetas o continuar el entrenamiento con datos propios.
- Composicion de adaptadores: el repositorio esta pensado explicitamente para composicion y para inspeccion del delta, util en entornos donde se combinan varios adaptadores sobre la misma base.
- Prototipado de servidores de extraccion documental: mediante shrew-server o vLLM con `--enable-lora --max-lora-rank 256`, aunque para produccion el autor recomienda los pesos fusionados por rendimiento.

## Benchmarks y rendimiento

El autor reporta resultados medidos sobre el corpus OHR-Bench de RAG documental (8.561 paginas), con hit@5 y MRR@10 frente a ground truth humano, MinerU y PaddleOCR. Sin embargo, las cifras concretas de esas tablas no se incluyen en la informacion disponible de este repositorio; se remiten a la model card del modelo fusionado.

| Metrica | Resultado | Contexto |
|---|---|---|
| eval_loss (v0.3 / E6) | 0,1408 | vs 0,1421 en v0.2 |
| Bucles en OmniDocBench newspapers | 66 % a 46 % | en aislamiento |
| Falsos positivos lejanos en figuras | 156 a 51 | recuento absoluto |
| Techo de decodificacion base + adaptador | ~590 tok/s | mismo hardware que la comparativa |
| Throughput variante fusionado INT8 | 850-1.400 tok/s | GPTQ-8bit, mismo hardware |
| Paridad GPTQ-8bit vs bf16 (v0.3) | PASS | tarjeta de paridad del autor |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de conocimiento general para este adaptador.

## Requisitos de hardware

- El adaptador pesa 2,0 GB en bf16 y requiere cargar ademas el modelo base granite-vision-4.1-4b; el repo completo ocupa 4,0 GB.
- VRAM estimada: base en bf16 mas adaptador en bf16 requiere del orden de 8-10 GB solo para pesos, mas activaciones y cache KV; con ventana de 32.768 tokens por slot la memoria de cache crece de forma significativa.
- GPU recomendadas: A100 o H100 para servicio concurrente con contexto completo; RTX 4090 (24 GB) es viable para una instancia en bf16 o INT8 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; en 16 GB conviene recurrir a los pesos fusionados cuantizados (GPTQ-8bit de 4,9 GB o GGUF Q8_0 de 3,6 GB) en lugar de la ruta base mas adaptador.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 256` (aplicando el parche de config al checkpoint base), transformers con PEFT, llama.cpp para los GGUF (requiere contexto completo por slot, `-c` = N x 32768) y shrew-server como pipeline de referencia (PDF de entrada, JSON estructurado de salida).
- Rendimiento: el autor mide ~590 tok/s de techo de decodificacion para base mas adaptador, frente a 850-1.400 tok/s del fusionado INT8; recomienda servir los fusionados en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shrew-ocr-preview-lora (este) | adaptador LoRA r=256 sobre base 4B | no disponible (32.768 por slot en la guia GGUF) | Extraccion estructurada de documentos a JSON | apache-2.0 | Adaptador PEFT; solo compatible con la base de buckets v0.2 |
| shrew-ocr-preview (fusionado) | base 4B fusionada | no disponible | Misma tarea, version v0.4 | apache-2.0 | bf16 7,5 GB, GPTQ-8bit 4,9 GB, GGUF 3,6-6,8 GB |
| ibm-granite/granite-vision-4.1-4b | ~4B | no disponible | Vision-language generalista | no disponible en la informacion | Modelo base publico en Hugging Face |
| MinerU | no disponible | no disponible | Extraccion y conversion de documentos | no disponible en la informacion | Referencia usada en la evaluacion del autor |
| PaddleOCR | no disponible | no disponible | OCR y analisis de layout | no disponible en la informacion | Referencia usada en la evaluacion del autor |

## Limitaciones y advertencias

- El adaptador solo es valido para la base con buckets v0.2; no existe adaptador para v0.4 ni lo habra para versiones posteriores, segun el autor.
- Sin fijar los pinpoints de tiling en config y procesador de imagen, la calidad de salida se degrada severamente.
- El campo `section_type` tiene 36 valores; cualquier consumidor que valide ese campo debe aceptar la taxonomia completa. La version v0.3 requiere shrew-server >= 0.3.14 para el contrato de 36 valores.
- Fallos conocidos documentados por el autor: escaneos densos de formato broadsheet, escrituras no latinas y orden de lectura en broadsheets.
- Riesgo de bucles de repeticion en generacion: el autor documenta un guard de repeticion para streaming y mejoras medidas en OmniDocBench newspapers, lo que indica que el problema persiste en algun grado.
- Idiomas: solo ingles declarado; el rendimiento en otras lenguas no esta caracterizado.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base granite-vision-4.1-4b antes de desplegar en produccion.
- Rendimiento de servicio inferior al de los pesos fusionados cuando se usa la ruta de adaptador; no es la opcion recomendada para produccion.
- Riesgo de alucinacion inherente a la generacion de JSON estructurado: los campos de resumen y los chunks semanticos pueden contener contenido no presente en la pagina, por lo que se recomienda validacion contra la imagen y esquema estricto.
- El repositorio tiene un volumen de adopcion muy bajo (11 descargas, 0 likes), sin validacion independiente conocida.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/btbtyler09/shrew-ocr-preview-lora
- Modelo fusionado de referencia: https://huggingface.co/btbtyler09/shrew-ocr-preview
- Variante GPTQ-8bit: https://huggingface.co/btbtyler09/shrew-ocr-preview-GPTQ-8bit
- Variante GGUF: https://huggingface.co/btbtyler09/shrew-ocr-preview-GGUF
- Servidor de referencia: https://github.com/btbtyler09/shrew-server
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
