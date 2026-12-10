# himalaya-ai/himalaya-ocr-0.96b

## Resumen

Himalaya OCR es un modelo abierto de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) de documentos en nepalí (escritura devanagari) e inglés. Lo desarrolla Himalaya A.I. Labs como un ajuste fino del decodificador de lenguaje del modelo PaddleOCR-VL-1.6 de PaddlePaddle, manteniendo intactos el codificador visual, el proyector y el tokenizador del modelo base. Con 958.588.736 parámetros (0,96B), es lo bastante pequeño para ejecutarse tanto en GPU como en CPU, lo que lo hace útil en entornos con recursos limitados.

El modelo está pensado para digitalizar páginas completas: avisos, cartas, formularios y registros, devolviendo texto plano en orden de lectura listo para copiar, buscar o editar. También procesa celdas de tabla y líneas que mezclan nepalí e inglés, y marca elementos gráficos como logotipos o sellos con la etiqueta `[LOGO]`.

Su relevancia actual reside en dos aspectos: cubre un hueco poco atendido (OCR de calidad para devanagari nepalí, un idioma con escasa representación en modelos multimodales) y aporta una innovación de decodificación, el "loop-aware decoding", que corrige las repeticiones degeneradas típicas de estos modelos sin necesidad de reentrenar. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (encoder visual + proyector + decodificador ERNIE), basada en PaddleOCR-VL-1.6 |
| Parametros totales | 958.588.736 (0,96B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite de generación de 4.096 tokens nuevos en la evaluación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | nepalí (devanagari), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |

## Arquitectura y entrenamiento

Himalaya OCR hereda la arquitectura de PaddleOCR-VL-1.6: un codificador visual que procesa la imagen de la página, un proyector que mapea las representaciones visuales al espacio del lenguaje y un decodificador de lenguaje basado en ERNIE. El ajuste fino de Himalaya A.I. Labs se aplicó exclusivamente sobre los pesos del decodificador de lenguaje, usando imágenes de documentos nepalíes procedentes de su pipeline de datos NepaliPixel. El codificador visual, el proyector, el tokenizador y el código del modelo y del procesador son idénticos a los del modelo base.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable no está en los pesos sino en la decodificación: el "loop-aware decoding" detecta salidas que entran en bucle repetitivo (un fallo frecuente con decodificación greedy en páginas difíciles) y aplica, en orden de coste creciente, tres estrategias: limitar rachas de más de cuatro tokens idénticos, retroceder hasta el inicio de la repetición y vetar el token causante, o remuestrear con temperatura creciente (0,2, 0,5 y 0,8). Las páginas que terminan limpias conservan su salida greedy.

## Capacidades

- Reconocimiento de texto impreso en páginas completas de documentos (avisos, cartas, formularios, registros) en nepalí e inglés.
- Lectura de líneas mixtas que combinan nepalí (devanagari) e inglés en una misma página.
- Extracción de celdas de tabla en orden de lectura (sin preservar la estructura de la tabla).
- Marcado de elementos gráficos como logotipos y sellos con la etiqueta `[LOGO]`.
- Devolución de texto plano en orden de lectura, listo para copiar, buscar o editar.
- Ejecución en GPU o CPU, con precisión bfloat16 en GPU y float32 en CPU.
- Decodificación loop-aware opcional para evitar repeticiones degeneradas en páginas difíciles.
- No soporta tool calling, function calling ni razonamiento multi-paso; responde únicamente al prompt `OCR:`.

## Casos de uso

- Digitalización masiva de archivos administrativos nepalíes: el modelo procesa lotes de imágenes (`scans/*.png`) generando un fichero `.txt` por página, adecuado para convertir registros y formularios públicos en texto buscable.
- Extracción de texto de documentos mixtos nepalí-inglés: útil en organismos y empresas de Nepal donde conviven ambos idiomas, ya que el modelo lee líneas que alternan ambos sin configuración adicional.
- Automatización de entrada de datos en back office: a partir de fotos de formularios en papel, el texto extraído puede alimentar pipelines de validación o bases de datos, reduciendo la transcripción manual.
- Procesamiento en entornos sin GPU: al ejecutarse en CPU, permite desplegar OCR en servidores modestos o en el borde para digitalizar documentos localmente.
- Digitalización de correspondencia y avisos: cartas y notificaciones escaneadas se convierten en texto editable para su archivado o búsqueda posterior.
- Indexación de documentos para búsqueda: el texto plano en orden de lectura sirve como entrada para motores de búsqueda o sistemas de gestión documental.
- Preprocesado para otros sistemas de NLP en nepalí: el OCR actúa como primer paso antes de tareas posteriores de análisis o traducción sobre el texto extraído.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dos conjuntos del benchmark NepaliPixel VLM (word F1: mayor es mejor; CER: menor es mejor):

| Conjunto | Metrica | Base PaddleOCR-VL-1.6 (greedy) | Himalaya OCR (greedy) | Himalaya OCR (loop-aware) |
|---|---|---|---|---|
| Documentos reales (91 páginas) | Word F1 | 0,19 | 0,45 | 0,66 |
| Documentos reales | CER | 1,63 | 1,13 | 0,35 |
| Documentos reales | Páginas en bucle | 28 | 19 | 0 |
| Páginas sintéticas estilo escaneo (299) | Word F1 | 0,59 | 0,83 | 0,95 |
| Páginas sintéticas estilo escaneo | CER | 0,42 | 0,19 | 0,05 |
| Páginas sintéticas estilo escaneo | Páginas en bucle | 21 | 9 | 0 |

Todas las columnas usan las mismas páginas, el mismo evaluador y un límite de 4.096 tokens. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,96B parámetros en bfloat16 los pesos ocupan aproximadamente 1,9 GB, más el coste de activaciones y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor no especifica modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (menos de 1B parámetros), aunque el autor no detalla requisitos mínimos exactos.
- Ejecución en CPU: soportada, con `--device cpu` y precisión float32.
- Opciones de despliegue: `transformers` (>=5) con `trust_remote_code=True`, el script `inference.py` del propio repo y endpoints compatibles según los tags del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas OCR | Licencia | Notas |
|---|---|---|---|---|
| Himalaya OCR 0.96B | 0,96B | Nepalí, inglés | Apache-2.0 | Ajuste fino del decodificador de PaddleOCR-VL-1.6; loop-aware decoding |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Apache-2.0 | Modelo base; word F1 de 0,19 y CER de 1,63 en documentos reales nepalíes según la evaluación del autor |
| Otros modelos OCR de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo responde al prompt `OCR:`. Peticiones de estructura de tabla, JSON, clasificación de documentos o traducción devuelven texto OCR plano.
- Las tablas se emiten como texto plano fila a fila, en orden de lectura, sin preservar la estructura tabular.
- La escritura manuscrita no es objetivo de esta versión; se esperan muchos más errores en páginas manuscritas.
- Con decodificación greedy, el modelo puede entrar en bucles de repetición hasta agotar el límite de tokens en páginas difíciles; se recomienda usar loop-aware decoding.
- El CER puede superar 1 cuando una salida en bucle inserta más caracteres que la página original, lo que distorsiona las métricas.
- Cobertura lingüística limitada a nepalí e inglés; no se documenta soporte para otros idiomas.
- No se documentan sesgos específicos ni tasas de alucinación más allá de los errores de reconocimiento medidos.
- Licencia Apache-2.0, que permite uso comercial con atribución; el modelo deriva de PaddleOCR-VL-1.6 (también Apache-2.0) y debe conservarse la atribución correspondiente.
- Para producción, conviene validar el rendimiento sobre el dominio concreto de documentos, dado que las métricas publicadas proceden de un benchmark propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b
- Modelo base PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Script de inferencia: https://huggingface.co/himalaya-ai/himalaya-ocr-0.96b/blob/main/inference.py
- Resultados de la búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados tratan sobre la cordillera del Himalaya y no guardan relación).
