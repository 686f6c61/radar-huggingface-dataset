# hardyihan/B01-Qwen3.5-0.8B-OilSpill

## Resumen

B01-Qwen3.5-0.8B-OilSpill es un modelo multimodal de visión y lenguaje de 0,85 mil millones de parámetros (852.985.920 parámetros en pesos completos según los metadatos del Hub), desarrollado por el usuario hardyihan y publicado en Hugging Face el 31 de diciembre de 2026. Es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a un dominio muy concreto: la detección y descripción de vertidos de petróleo en superficies marinas a partir de imágenes de radar de apertura sintética (SAR) en formato TIFF de 256 × 256 píxeles con dos canales (VH y VV en dB).

El modelo resuelve una tarea de segmentación semántica convertida en pregunta-respuesta: dada una imagen SAR preprocesada, responde de forma independiente a cuatro preguntas sobre presencia de petróleo, localización, escala y forma del vertido. Se distribuye como un repositorio completo en BF16 con las capas LoRA de visión y lenguaje ya fusionadas, de modo que la inferencia no requiere descargar el modelo base ni instalar PEFT. Su relevancia radica en empaquetar un modelo de visión-lenguaje de menos de mil millones de parámetros para una aplicación de observación medioambiental, ejecutable en GPU de consumo con un script de inferencia incluido.

La información pública disponible es muy limitada: no consta licencia declarada en el Hub, no hay idiomas listados en los metadatos, no hay pipeline asignado y el repositorio no ha recibido descargas. La model card está redactada en chino y no incluye datos de entrenamiento, benchmarks ni composición de dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + lenguaje) basada en la familia Qwen3.5; clase de carga `Qwen3_5ForConditionalGeneration`, etiqueta `qwen3_5` en el Hub |
| Parametros totales | 852.985.920 (datos de pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio se publica en BF16 |
| Idiomas soportados | no disponibles en metadatos del Hub; las preguntas de inferencia se formulan en inglés |
| Licencia | no disponible (la model card remite al archivo LICENSE del repositorio) |
| Formato de pesos | safetensors (shards con índice), BF16; incluye tokenizer, plantilla de chat y configuración de procesamiento de imagen |

## Arquitectura y entrenamiento

Según la model card, el modelo se obtiene a partir de Qwen/Qwen3.5-0.8B mediante ajuste fino con LoRA aplicado simultáneamente a las capas de visión y de lenguaje, con los adaptadores posteriormente fusionados en un ponderado completo en BF16. El resultado es un checkpoint multimodal autónomo cargable con `Qwen3_5ForConditionalGeneration` y `AutoProcessor` sin dependencias de PEFT ni descarga del modelo base. La model card no detalla si el backbone usa atención densa u otra variante, ni proporciona el número de capas, la dimensión oculta o la longitud de contexto nativa.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otro método de alineación, ni sobre innovaciones técnicas destacadas. La única evidencia del dominio de entrenamiento es el preprocesado descrito: imágenes TIFF float32 de 256 × 256 × 2 con orden de canales VH y VV en dB, a las que se aplica la ventana del conjunto de entrenamiento y se mapean a tres canales de imagen (VV, VH y VV−VH).

## Capacidades

- Respuesta a cuatro preguntas específicas por imagen: `oil_presence` (presencia de petróleo), `location` (localización), `scale` (escala del vertido) y `shape` (forma del vertido), cada una generando un campo del JSON de salida.
- Procesamiento conjunto de entradas visuales (radar SAR bicanal, 256 × 256 × 2, float32, en dB) y de texto en inglés.
- Inferencia en modo no-thinking con plantilla de chat, decodificación voraz y máximo de 16 tokens nuevos por pregunta.
- Procesamiento por lotes de varias imágenes en una misma ejecución con carga única del modelo.
- Salida estructurada en JSON Lines con un registro por imagen y los cuatro campos analíticos.
- Convención de salida cuando no se detecta petróleo: los campos `location`, `scale` y `shape` se rellenan con la cadena `"None."`.
- Soporte de ejecución en CUDA con BF16; en CPU la inferencia se fuerza a FP32.
- Capacidades adicionales como tool calling, uso como agente, razonamiento multi-paso o multilingüismo no están documentadas en la información disponible.

## Casos de uso

- Detección automatizada de vertidos de petróleo en mosaicos SAR: se alimenta el modelo con ventanas TIFF de 256 × 256 × 2 (VH, VV en dB) y se obtiene un JSON con presencia, localización, escala y forma del vertido para cada ventana, lo que permite construir un repositorio de alertas anotadas sin reelaborar manualmente cada imagen.
- Monitorización satelital continua de costas: integrando `infer.py` en un pipeline que descarga escenas SAR y las trocea en ventanas de 256 × 256, el modelo actúa como primer filtro con un coste de cómputo mínimo (0,85 mil millones de parámetros en BF16) para priorizar las escenas que requieren revisión de un analista.
- Generación de descripciones estructuradas para informes medioambientales: la salida JSON con cuatro campos discretos encaja directamente en hojas de cálculo o bases de datos de seguimiento de incidentes, evitando post-procesado de texto libre.
- Clasificación y triaje de hallazgos en archivos históricos: al ser un checkpoint BF16 autónomo con `infer.py` y un listado de ficheros (`python infer.py /data/images/*.tif > predictions.jsonl`), se puede relanzar sobre lotes históricos de TIFF para etiquetar grandes volúmenes de escenas con exportación a JSONL.
- Preetiquetado para entrenamiento de modelos de segmentación de mayor tamaño: las respuestas de presencia, localización, escala y forma sirven como etiquetas débiles o como criterio de filtrado para seleccionar muestras positivas antes de una revisión manual.
- Validación de pipelines de adquisición y control de calidad de datos SAR: comparando las predicciones sobre imágenes de calibración con etiquetas conocidas se pueden detectar errores de orden de canales (VH/VV), unidades (dB frente a intensidad lineal) o tamaños de ventana en la cadena de ingestión.
- Despliegue en entornos con recursos limitados: el modelo en BF16 ocupa un repositorio de 1,7 GB y admite ejecución en CPU en FP32 (más lenta y con mayor consumo de memoria), lo que permite su uso offline en estaciones de trabajo sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de detección sobre el dominio SAR (por ejemplo, precisión, recall o IoU), ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 suman aproximadamente 1,7 GB en disco (852.985.920 parámetros × 2 bytes), por lo que la VRAM mínima ronda los 2-3 GB con espacio para activaciones y el procesador de imagen. El valor exacto no está documentado.
- GPU recomendadas: no disponibles en la información proporcionada. El entorno de validación citado por el autor utilizó PyTorch 2.8.0 + cu126, torchvision 0.23.0 + cu126 y `transformers` 5.5.4, con una GPU CUDA compatible con BF16, sin especificar el modelo.
- GPU de consumo: por el tamaño del repositorio (1,7 GB) debería caber en GPU de consumo con al menos 4 GB de VRAM, aunque el autor no confirma modelos concretos.
- Opciones de despliegue: el autor proporciona `infer.py` con carga directa mediante `transformers` y `AutoProcessor`; la model card no menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Ejecución en CPU: soportada con `--device cpu`, que fuerza FP32 y, según la model card, resulta más lenta y requiere más memoria.
- Latencia y throughput: no disponibles. La configuración de inferencia está fijada a decodificación voraz con un máximo de 16 tokens nuevos por pregunta y cuatro preguntas por imagen, más un modo por lotes que carga el modelo una sola vez.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados sobre este modelo ni de información suficiente para seleccionar alternativas directamente comparables. La tabla siguiente recoge únicamente los datos de este repositorio y marca como no disponibles los campos de las alternativas.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| hardyihan/B01-Qwen3.5-0.8B-OilSpill | 852.985.920 | no disponible | safetensors (BF16) | no disponible | no disponible |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible | no disponible | no disponible | según LICENSE del repositorio (no disponible aquí) | no disponible |
| Alternativas de visión-lenguaje < 1B para SAR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio sin descargas y con un único "like" en el Hub: no existe evidencia pública de validación independiente ni de uso en producción.
- La licencia no está declarada en los metadatos del Hub; la model card remite al archivo `LICENSE` del repositorio y a la licencia del modelo base. Es obligatorio leerlo antes de cualquier uso comercial.
- El modelo está especializado en un dominio muy estrecho (preguntas sobre vertidos de petróleo en imágenes SAR bicanal). Fuera de ese formato de entrada su comportamiento no está documentado.
- Formato de entrada estricto: TIFF de 256 × 256 × 2 en float32, canales VH y VV en dB. La model card advierte explícitamente de no pasar imágenes monocanal, fotografías ordinarias ni datos de intensidad lineal.
- La inferencia depende de replicar exactamente la ventana de entrenamiento y el preprocesado de `infer.py` (mapeo de VV, VH y VV−VH a tres canales de imagen) y de las preguntas originales en inglés con plantilla no-thinking; desviarse de ello puede degradar la salida sin aviso.
- Texto de salida muy restringido: máximo 16 tokens por pregunta y decodificación voraz, lo que limita la verbosidad de las respuestas y hace que los campos `location`, `scale` y `shape` sean etiquetas cortas o la cadena `"None."`.
- Riesgo de alucinación no evaluado: no se han publicado métricas de precisión, recall ni falsos positivos sobre el dominio SAR.
- Sesgos conocidos no disponibles; no hay documentación sobre la distribución geográfica, el sensor o las condiciones meteorológicas cubiertas por los datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto es no disponible y los idiomas soportados no están declarados; las preguntas de inferencia son en inglés.
- Al modificar cualquier archivo del directorio se debe ejecutar antes la verificación de integridad (`sha256sum -c SHA256SUMS` en Linux, `shasum -a 256 -c SHA256SUMS` en macOS), lo que indica que los pesos y configuraciones son sensibles a cambios.
- Coste de la proporción de falsos positivos/negativos no medida: al tratarse de una aplicación de alerta medioambiental, no se recomienda usar las predicciones como decisión final sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hardyihan/B01-Qwen3.5-0.8B-OilSpill
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en la model card; no se proporciona URL explícita)
- Archivo de licencia del repositorio: LICENSE (referenciado en la model card)
- Configuración de fine-tuning: `oil_config.json` (referenciado en la model card)
- Script de inferencia: `infer.py` y `requirements.txt` (incluidos en el repositorio)
- Verificación de integridad: `SHA256SUMS` (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios de código adicionales ni demos en la información disponible.
