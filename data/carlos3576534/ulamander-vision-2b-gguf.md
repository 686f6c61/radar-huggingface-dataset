# carlos3576534/ulamander-vision-2b-gguf

## Resumen

Ulamander Vision 2B es un ajuste fino QLoRA de Qwen2-VL-2B-Instruct orientado a la comprensión de documentos escaneados: recibe una imagen (recibo, factura, papel) y devuelve los campos clave estructurados en JSON. Lo desarrolla el autor independiente carlos3576534 como pieza de visión de la familia Ulamander (ulamander-coder, ulamander-system, ulamander-chat), con el objetivo declarado de alimentar un módulo de recetas médicas de Ulamander IA. El modelo base es un transformer multimodal de la familia Qwen2-VL, con aproximadamente 1.540 millones de parámetros según los pesos en safetensors del repositorio.

El entrenamiento se realizó con QLoRA de 4 bits sobre el dataset público CORD-v2 (recibos con su JSON de verdad asociado), en un notebook de Kaggle con dos GPU T4 y unas tres horas de cómputo. El autor reconoce explícitamente que no existe un dataset abierto de recetas médicas italianas, por lo que se entrenó la habilidad general de extracción de campos de documentos estructurados y se espera que transfiera a ese dominio, sin garantía. El repositorio distribuye únicamente pesos GGUF cuantizados a 4 bits y el proyector de visión (mmproj) en Q8_0, pensados para llama.cpp y Ollama, bajo licencia Apache-2.0.

La relevancia del modelo es acotada: se trata de un experimento de ajuste fino de bajo coste sobre una base pequeña y bien conocida, con cero descargas y cero likes en el momento de la consulta, y con la exportación GGUF de la parte multimodal señalada por el propio autor como la parte menos probada del pipeline. Es útil como referencia de cómo adaptar un VLM de 2B a extracción de campos con recursos de consumo, no como un componente listo para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), con proyector de visión separado en GGUF |
| Parametros totales | 1.543.714.304 (pesos en safetensors del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (modelo), Q8_0 (proyector de visión mmproj) |
| Idiomas soportados | Español, italiano, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct, un transformer multimodal que combina un encoder de visión con un decoder de lenguaje y un proyector que alinea las representaciones visuales con el espacio de embeddings del texto. Sobre esa base se aplicó un ajuste fino QLoRA en 4 bits, es decir, se congelaron los pesos del modelo base y se entrenaron adaptadores de bajo rango, lo que reduce drásticamente los requisitos de memoria frente a un ajuste completo. El cómputo se realizó en un notebook de Kaggle con dos GPU T4 durante aproximadamente tres horas.

El dataset de entrenamiento es CORD-v2 (naver-clova-ix, licencia CC-BY-4.0), compuesto por imágenes de recibos con su correspondiente JSON de campos estructurados (fecha, ítems, totales y similares). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El autor indica que la habilidad entrenada es genérica —leer un documento estructurado y extraer campos en JSON— y que la transferencia al dominio de recetas médicas italianas no está validada. La exportación a GGUF incluye dos artefactos: el modelo cuantizado Q4_K_M y el proyector de visión mmproj en Q8_0, que debe cargarse junto al modelo para habilitar la parte multimodal.

## Capacidades

- Extracción de campos estructurados en JSON a partir de imágenes de documentos (recibos, facturas y, por transferencia esperada, otros documentos tabulares).
- Comprensión de documentos escaneados mediante el encoder de visión del modelo base.
- Generación de texto conversacional heredada de Qwen2-VL-2B-Instruct.
- Soporte multilingüe declarado en español, italiano e inglés.
- Integración con llama.cpp y Ollama mediante el par de archivos GGUF (modelo + mmproj).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta modo de razonamiento explícito (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Extracción de campos de recibos y facturas: el modelo recibe la imagen y devuelve un JSON con fecha, ítems y totales, que es exactamente la tarea sobre la que se entrenó con CORD-v2; es el caso de uso con mayor probabilidad de funcionar sin ajustes adicionales.
- Digitalización de recetas médicas en un prototipo: el autor lo plantea como alimentador del módulo de recetas de Ulamander IA, con la advertencia de que requiere validación con documentos reales antes de cualquier uso en producción.
- Pruebas de concepto de VLM en local: al distribuirse en GGUF Q4_K_M, permite experimentar con comprensión de documentos en hardware de consumo sin depender de APIs externas.
- Preprocesado en pipelines de contabilidad o gastos: extracción automática de importes y fechas de tickets para su volcado a una base de datos, siempre con revisión humana dado el riesgo de error en campos numéricos.
- Base para nuevos ajustes de dominio: el par GGUF y el notebook de Kaggle sirven como punto de partida para reentrenar la extracción sobre un dataset propio (por ejemplo, documentos médicos italianos) con QLoRA.
- Evaluación comparativa de cuantizaciones multimodales: útil para medir la degradación de precisión entre el modelo fusionado en precisión completa y la exportación Q4_K_M en tareas de extracción de campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de precisión de extracción sobre CORD-v2 ni sobre documentos médicos, y no hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de ~1.540 millones de parámetros ocupa del orden de 1 GB, más el proyector mmproj Q8_0; con overhead de contexto y procesamiento de imagen, un presupuesto de 3-4 GB de VRAM es razonable, aunque no hay cifras publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para la cuantización Q4_K_M; el entrenamiento se realizó en T4, lo que indica que el ajuste QLoRA cabe en GPUs de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores; no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: llama.cpp (comando `llama serve` indicado en la model card) y Ollama; vLLM y TGI no se documentan para esta exportación GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulamander Vision 2B (GGUF) | ~1.540 M | No disponible | Extraccion de campos de documentos (recibos) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2-VL-2B-Instruct | ~2.000 M (nominal) | No disponible en esta ficha | VLM generalista, modelo base | Apache-2.0 | Pesos completos en Hugging Face |
| Otros VLM de 2B para documentos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es la más informativa: Ulamander Vision 2B añade especialización en extracción JSON a costa de un ajuste QLoRA sobre un único dataset de recibos, mientras que Qwen2-VL-2B-Instruct conserva capacidades generales más amplias. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias

- El ajuste se realizó sobre recibos en inglés y coreano (CORD-v2), no sobre documentos médicos italianos reales; la transferencia al dominio objetivo no está garantizada y requiere validación con documentos de producción.
- La exportación GGUF de un modelo de visión es la parte menos probada del pipeline, según el propio autor; el soporte de visión de llama.cpp cambia con frecuencia y pueden aparecer fallos de compatibilidad.
- No hay filtro de contenido propio: el modelo hereda los sesgos y comportamientos del modelo base y no incorpora salvaguardas adicionales.
- Riesgo de alucinación en campos numéricos y fechas: al ser un modelo de 2B ajustado con pocos datos, los errores en importes o identificadores son plausibles y exigen verificación humana en cualquier flujo sensible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o validación por terceros.
- La licencia Apache-2.0 permite uso comercial, pero el dataset CORD-v2 es CC-BY-4.0 y conviene revisar las obligaciones de atribución si se redistribuye el modelo entrenado.
- Los idiomas declarados son español, italiano e inglés, pero el entrenamiento se hizo sobre datos en inglés y coreano; el rendimiento real en español e italiano no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carlos3576534/ulamander-vision-2b-gguf
- Modelo base Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
