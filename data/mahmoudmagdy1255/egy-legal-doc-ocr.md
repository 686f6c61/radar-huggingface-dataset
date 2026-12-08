# mahmoudMagdy1255/egy-legal-doc-ocr

## Resumen

egy-legal-doc-ocr es un ajuste fino de google/gemma-3-4b-it, desarrollado por el usuario de Hugging Face mahmoudMagdy1255, especializado en la lectura de páginas escaneadas de documentos legales egipcios en árabe y en la devolución de la información extraída en formato JSON estructurado. El modelo resuelve un problema muy concreto: convertir imágenes de páginas del Boletín Oficial egipcio en datos legibles por máquina, distinguiendo entre el contenido textual de la página y sus metadatos documentales (clasificación, origen, marcas oficiales, firmas, distribución, anexos, estado físico y confianza de la extracción).

Técnicamente es un modelo multimodal image-text-to-text de 4.300.079.472 parámetros (aproximadamente 4,3 mil millones), construido sobre la arquitectura Gemma 3 con ventana de contexto de 128.000 tokens en el modelo base. El ajuste se realizó con LLaMA-Factory mediante QLoRA de rango 96 sobre todas las capas lineales, y el adaptador resultante se fusionó en los pesos base, por lo que se carga como cualquier modelo Gemma 3 estándar con transformers. La licencia es la Gemma License de Google.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de ajuste fino multimodal de bajo coste (entrenado en una única Tesla T4 de Kaggle); por otro, expone con transparencia sus propios problemas de sobreajuste, ya que el checkpoint publicado (paso 450) no es el de menor pérdida de validación. Es, por tanto, más útil como caso de estudio y punto de partida que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), vision encoder + decoder de lenguaje |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length de 1024 tokens |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) documentada; bfloat16 en inferencia; GGUF no disponible |
| Idiomas soportados | Arabe (ar); el modelo base soporta multitud de idiomas, pero el ajuste solo se ha entrenado en arabe |
| Licencia | Gemma License (Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct: un codificador visual acoplado a un decoder de lenguaje transformer denso, con atención por ventanas deslizantes y contexto largo en el modelo base. El ajuste se aplicó exclusivamente sobre componentes lineales mediante QLoRA con cuantización 4-bit NF4 del modelo base, rango 96 (unos 179 millones de parámetros entrenables), learning rate de 1e-4 con schedule coseno y 10 % de warmup, batch efectivo de 8 mediante acumulación de gradiente, 20 épocas (560 pasos), precisión fp16 y longitud máxima de 1024 tokens. El adaptador se fusionó posteriormente en los pesos, de modo que el repositorio contiene un modelo completo y no un PEFT.

Los datos de entrenamiento son muy reducidos: 112 imágenes de páginas de la Ley del Trabajo egipcia n.º 14 de 2025 (Boletín Oficial), con dos ejemplos por página (una por cada tarea), lo que da 224 ejemplos de entrenamiento. La validación usa 84 páginas de un documento distinto (ley de 2003), nunca vistas, con 168 ejemplos. Las etiquetas JSON no fueron escritas a mano, sino generadas por un modelo de visión de mayor tamaño y posteriormente parseadas y limpiadas, lo que introduce ruido y errores heredados. No se usó system prompt durante el entrenamiento y el modelo solo ha visto las dos plantillas de prompt documentadas.

## Capacidades

- Extracción de contenido de página: devuelve el texto de la página en Markdown junto con una lista de `structural_elements` que describe la estructura del documento.
- Extracción de metadatos documentales: devuelve JSON con `document_classification`, `source`, `physical_properties`, `official_marks`, `signatures_authorization`, `routing_distribution`, `attachments_references`, `condition_notes` y `confidence_quality`.
- Comprensión de imagen a texto: procesa una imagen de página por petición mediante el pipeline image-text-to-text.
- Salida estructurada: genera JSON sin introducción ni conclusión cuando se usa la plantilla de prompt exacta.
- Procesamiento de documentos legales en árabe: especializado en textos del Boletín Oficial egipcio.
- Tool calling / function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas más allá del árabe; el ajuste no se ha entrenado en otros idiomas.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Digitalización de archivos legales egipcios: el modelo convierte páginas escaneadas del Boletín Oficial en JSON con el texto y la estructura del documento, lo que permite indexar y buscar normativa sin transcripción manual.
- Extracción de metadatos para gestión documental: mediante la segunda plantilla de prompt se obtienen clasificación, origen, firmas y marcas oficiales, útiles para clasificar automáticamente expedientes en un sistema de archivo.
- Alimentación de pipelines de extracción de información: la salida JSON puede consumirse directamente en procesos posteriores (ETL, bases de datos, motores de búsqueda) sin necesidad de parseo adicional.
- Evaluación de viabilidad de OCR multimodal: sirve como referencia para comparar el rendimiento de un ajuste fino pequeño frente a modelos de visión de mayor tamaño en tareas de OCR legal.
- Prototipado de asistentes de consulta normativa: combinado con un motor de recuperación, permite construir un buscador sobre textos legales egipcios previamente digitalizados.
- Docencia e investigación en ajuste fino multimodal: el repositorio documenta el flujo completo (QLoRA, LLaMA-Factory, curvas de pérdida) y sirve como ejemplo reproducible de ajuste fino con recursos limitados.
- Control de calidad de digitalización: el campo `confidence_quality` de la tarea 2 puede usarse para marcar páginas que requieran revisión humana antes de su validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta curvas de pérdida de entrenamiento y validación:

| Paso | Epoca | Perdida de entrenamiento | Perdida de validacion |
|---|---|---|---|
| 100 | 3,6 | 0,0623 | 0,2377 |
| 200 | 7,1 | 0,0157 | 0,2825 |
| 300 | 10,7 | 0,0043 | 0,3537 |
| 400 | 14,3 | 0,0010 | 0,4044 |
| 500 | 17,9 | 0,0002 | 0,4132 |
| 560 | 20,0 | 0,0001 | 0,4148 |

El checkpoint publicado corresponde al paso 450. La pérdida de validación mínima se alcanzó en el paso 100, por lo que la versión publicada está sobreajustada al documento de entrenamiento.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 9-10 GB para pesos e inferencia con una imagen por petición (4,3 mil millones de parámetros a 2 bytes por parámetro, más activaciones y codificador visual).
- VRAM estimada en 4-bit NF4: aproximadamente 3-4 GB de pesos, más overhead de activaciones; el autor indica que cabe en una GPU de 4-6 GB con `BitsAndBytesConfig(load_in_4bit=True)`.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX A6000 para desarrollo; Tesla T4 suficiente para inferencia en 4-bit.
- GPU de consumo: sí cabe en tarjetas de 8 GB o más en bfloat16 con margen limitado, y en tarjetas de 4-6 GB en 4-bit.
- Opciones de despliegue: transformers (código de ejemplo del autor), text-generation-inference (el modelo está etiquetado como compatible con TGI y endpoints). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| egy-legal-doc-ocr | 4,3 mil millones | 128.000 en base, 1024 en entrenamiento | OCR legal arabe egipcio con salida JSON | Gemma License | Hugging Face |
| google/gemma-3-4b-it | 4,3 mil millones | 128.000 | Modelo multimodal generalista | Gemma License | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3 mil millones | 32.768 (ampliable) | Vision-lenguaje generalista, OCR multilingue | Apache 2.0 | Hugging Face |
| MiniCPM-V 2.6 | 8 mil millones | no disponible | OCR y comprension de documentos multilingue | Apache 2.0 | Hugging Face |

La comparación con los modelos generalistas es aproximada: no hay datos de benchmarks públicos de egy-legal-doc-ocr, y su ventaja potencial (salida JSON adaptada al dominio legal egipcio) convive con un sobreajuste documentado que limita su generalización frente a alternativas generalistas con licencias más permisivas.

## Limitaciones y advertencias

- Sobreajuste confirmado: la pérdida de validación mínima se alcanzó en el paso 100 y el checkpoint publicado es el 450; el autor recomienda usar el adaptador del paso 100 (commit `073419d2bc` del repositorio de adaptadores) para generalizar mejor.
- Dominio muy estrecho: entrenado con 112 páginas de un único tipo de documento (textos legales del Boletín Oficial egipcio); otras maquetaciones, escritura manuscrita o escaneos de baja calidad no están probados.
- Etiquetas generadas por otro modelo: los JSON de entrenamiento no fueron escritos por humanos, por lo que el modelo hereda los errores del modelo generador.
- Longitud limitada en entrenamiento: páginas largas pueden superar los 1024 tokens y quedar truncadas.
- Riesgo de alucinación: en textos legales, cualquier error de transcripción tiene consecuencias; el autor recomienda verificar siempre el texto extraído contra el original.
- Dependencia del prompt: el modelo solo ha visto las dos plantillas documentadas y no se usó system prompt; variaciones del prompt pueden degradar la salida.
- Idiomas: el ajuste solo cubre árabe; no hay datos sobre su comportamiento en otros idiomas.
- Licencia: la Gemma License impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de integrar el modelo en un producto.
- Madurez: 49 descargas y ningún "me gusta" en el momento de la consulta; no hay evidencia de uso en producción ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmoudMagdy1255/egy-legal-doc-ocr
- Repositorio de adaptadores LoRA: https://huggingface.co/mahmoudMagdy1255/ocr-models-gemma-3-4b-it
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
