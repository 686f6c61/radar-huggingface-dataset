# AgBigdataLab/AgriVLM-L1-V1.0

## Resumen

AgriVLM-L1-V1.0 es un modelo de vision-lenguaje (VLM) publicado por AgBigdataLab en Hugging Face bajo el identificador `AgBigdataLab/AgriVLM-L1-V1.0`. Por su nombre y por la arquitectura declarada (`qwen3_vl`), se trata de un modelo orientado al ambito agricola construido sobre la familia Qwen3-VL, con aproximadamente 8.767 millones de parametros en sus pesos completos segun los metadatos del Hub.

El modelo resuelve la tarea de comprension conjunta de imagen y texto en el dominio agroalimentario: interpretacion de imagenes de cultivos, diagnostico visual de plantas, descripcion de escenas agricolas y respuesta a preguntas sobre contenido visual. Es relevante porque los VLM generalistas tienen un conocimiento limitado de vocabulario y fenomenos especificos del sector primario (enfermedades foliares, estados fenologicos, maquinaria, plagas), y un modelo ajustado a ese dominio puede ofrecer respuestas mas precisas en ese nicho.

El repositorio ocupa 35,1 GB en el Hub y distribuye los pesos en formato safetensors. La informacion publica disponible es escasa: no se documentan licencia, idiomas soportados, longitud de contexto, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL (`qwen3_vl` segun los tags del Hub) |
| Parametros totales | 8.767.123.696 (aproximadamente 8,77 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es `qwen3_vl`, lo que indica que el modelo parte de la familia Qwen3-VL de Alibaba, un VLM de tipo transformer con codificador visual acoplado a un modelo de lenguaje. El numero de parametros totales (8,77 mil millones) es coherente con un modelo de la clase de 8B-9B, aunque no se especifica si el conteo corresponde solo al componente de lenguaje o al conjunto completo vision-lenguaje.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de ajuste (SFT, RLHF, DPO) ni posibles innovaciones tecnicas como decodificacion especulativa o atencion lineal. El nombre "AgriVLM" sugiere un ajuste especifico sobre datos agricolas, pero no se documenta el procedimiento.

## Capacidades

- Comprension de imagen y texto conjuntamente (pipeline de vision-lenguaje).
- Generacion de descripciones y respuestas sobre contenido visual, presumiblemente orientada a escenas y elementos agricolas.
- Razonamiento multimodal de un solo turno o multiturno, sujeto a la arquitectura Qwen3-VL subyacente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, audio, video): no disponibles en la informacion proporcionada.

## Casos de uso

- Diagnostico visual de cultivos: el modelo puede recibir una fotografia de una hoja o planta y devolver una descripcion del estado observado (manchas, decoloracion, plagas visibles) como primer paso de un flujo de asistencia agronomica.
- Inventario y monitorizacion de parcelas: a partir de imagenes capturadas por dron o camara fija, el modelo puede generar descripciones textuales del estado del cultivo que alimenten un panel de seguimiento.
- Asistencia a tecnicos de campo: integrado en una aplicacion movil, permite consultar en lenguaje natural que se observa en una imagen y obtener una explicacion en texto.
- Etiquetado asistido de datasets agricolas: el modelo puede pre-anotar imagenes con descripciones o categorias, reduciendo el coste de construccion de conjuntos de datos supervisados.
- Generacion de informes a partir de imagenes: combinando varias imagenes de una explotacion, el modelo puede redactar resumenes textuales para informes de campaña.
- Educacion y formacion agraria: como herramienta de apoyo para explicar visualmente sintomas, estados fenologicos o maquinaria a estudiantes.
- Busqueda semantica multimodal: indexar imagenes agricolas mediante descripciones generadas por el modelo para recuperacion por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 17-18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precision completa; GPUs consumer de 12-16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 12-16 GB con cuantizacion (requiere generar los pesos cuantizados, ya que el repo solo publica safetensors).
- Opciones de despliegue: vLLM o TGI para servidores con soporte de Qwen3-VL; llama.cpp/Ollama solo si se dispone de una conversion GGUF compatible con la arquitectura `qwen3_vl`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgriVLM-L1-V1.0 | 8,77 B | no disponible | no disponible | Hugging Face (`AgBigdataLab/AgriVLM-L1-V1.0`) |
| Qwen3-VL (familia base) | variable (incluye clase ~8B) | no disponible en esta ficha | segun variante publicada por Alibaba | Hugging Face |
| Otros VLM de dominio agricola | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas concretas no esta disponible porque la informacion proporcionada no incluye datos de rendimiento ni de licencia de este modelo.

## Limitaciones y advertencias

- No se documenta la licencia: antes de cualquier uso comercial es imprescindible verificar los terminos en la pagina del repositorio.
- No se declaran idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- No hay informacion sobre sesgos, datos de entrenamiento ni procedencia de las imagenes, lo que impide evaluar riesgos de sesgo de dominio.
- Riesgo de alucinacion inherente a los VLM: puede describir elementos ausentes en la imagen o emitir diagnosticos agronomicos incorrectos; no debe usarse como unica fuente en decisiones fitosanitarias.
- Longitud de contexto desconocida: no se puede planificar el uso con imagenes de alta resolucion o conversaciones largas sin medirla.
- El repositorio ocupa 35,1 GB, muy por encima del tamano de los pesos en bf16 (unos 17,5 GB), lo que sugiere la presencia de ficheros adicionales o duplicados; conviene revisar el contenido antes de descargar.
- Modelo con muy poca traccion en el Hub (18 descargas, 0 likes) y sin documentacion tecnica publicada: se recomienda tratarlo como experimental y validarlo con un conjunto de evaluacion propio.
- No se garantiza compatibilidad directa con herramientas estandar (vLLM, llama.cpp) sin verificar el soporte de la arquitectura `qwen3_vl` en la version instalada.

## Enlaces

- Hugging Face: https://huggingface.co/AgBigdataLab/AgriVLM-L1-V1.0
