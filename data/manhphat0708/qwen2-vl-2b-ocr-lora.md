# Manhphat0708/qwen2-vl-2b-ocr-lora

## Resumen

`Manhphat0708/qwen2-vl-2b-ocr-lora` es un adaptador LoRA de tipo PEFT publicado por el usuario Manhphat0708 sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un ajuste fino supervisado (SFT) orientado, segun el nombre del repositorio, a tareas de reconocimiento optico de caracteres (OCR) sobre el modelo multimodal Qwen2-VL en su variante de 2.000 millones de parametros. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que para utilizarlo es necesario descargar y cargar el modelo base por separado.

El modelo base, Qwen2-VL-2B-Instruct, es un transformer multimodal desarrollado por el equipo Qwen de Alibaba, capaz de procesar texto e imagenes y de generar texto. La variante sobre la que se entrena este adaptador es una version cuantizada a 4 bits en formato bnb-4bit preparada por Unsloth para facilitar el ajuste fino con recursos limitados. El adaptador se entrena con las librerias TRL y Unsloth, segun las etiquetas del repositorio.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste fino de un modelo OCR pequeno y desplegable en hardware de consumo, publicado sin model card sustantiva (la plantilla esta practicamente vacia) y sin datos de evaluacion. Cualquier uso en produccion exige una validacion independiente por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2-VL-2B-Instruct |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base ronda los 2.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | el modelo base referenciado esta en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en formato transformers |
| Libreria | peft 0.22.0 |
| Modelo base | unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje y que emplea atencion con escalado dinamico de resolucion para procesar imagenes de distintos tamanos. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), una tecnica que congela los pesos del modelo base e inserta matrices de bajo rango entrenables, lo que reduce drasticamente el numero de parametros actualizados y el consumo de memoria durante el entrenamiento. El repositorio declara el uso de SFT (supervised fine-tuning) con TRL y Unsloth, y la version de PEFT utilizada es la 0.22.0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, la presencia de RLHF o DPO, ni los hiperparametros concretos (tasa de aprendizaje, rango de LoRA, epochs). La model card del autor es una plantilla sin rellenar, por lo que todos estos datos figuran como "no disponible". El nombre del repositorio sugiere que el objetivo del ajuste es OCR, pero no se documenta que tipo de imagenes, idiomas o formatos se utilizaron.

## Capacidades

- Generacion de texto condicionada por imagen, heredada del modelo base multimodal Qwen2-VL-2B-Instruct.
- Extraccion de texto a partir de imagenes (OCR), segun la intencion declarada en el nombre del repositorio; sin validacion publica.
- Procesamiento de documentos, capturas y fotografias con texto, en la medida en que el modelo base lo soporte.
- Soporte de conversaciones multiturno con imagenes intercaladas, segun el modelo base.
- Capacidades de tool calling y function calling: no documentadas para este adaptador.
- Razonamiento multi-paso y modo de pensamiento: no documentado para este adaptador.
- Capacidades multilingues: no disponibles; dependen del modelo base y no se han evaluado en el adaptador.

## Casos de uso

- Digitalizacion de facturas y recibos: el adaptador puede emplearse para extraer campos de texto de imagenes de documentos administrativos, aprovechando la capacidad visual del modelo base y el ajuste especifico en OCR. Requiere validacion previa con un conjunto propio de facturas.
- Extraccion de texto de capturas de pantalla: util para pipelines de automatizacion que necesitan leer interfaces, menus o mensajes mostrados en pantalla en formato imagen.
- Preprocesado de documentos escaneados en flujos RAG: el modelo puede actuar como primer paso para convertir paginas escaneadas en texto antes de indexarlas en un motor de busqueda vectorial.
- Lectura de matriculas, etiquetas o carteles en imagenes: escenarios de vision por computador de baja complejidad donde un modelo de 2B parametros es suficiente y el despliegue en local es prioritario.
- Asistencia a la accesibilidad: transcripcion de texto presente en imagenes para personas con discapacidad visual, integrado en aplicaciones de escritorio o moviles.
- Prototipado e investigacion: base para experimentos de ajuste fino multimodal con recursos limitados, dado que el adaptador es pequeno (0,1 GB) y el modelo base cabe en GPUs de consumo en cuantizacion de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion completada ni metricas de OCR (por ejemplo, exact match, CER o WER) sobre conjuntos como SROIE, FUNSD o DocVQA.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base en bnb-4bit requiere aproximadamente 2-3 GB de VRAM para los pesos, mas el espacio para el codificador visual y el contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para el modelo base en 4 bits; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 para despliegues con mayor contexto o lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas, al estar el modelo base cuantizado a 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado; llama.cpp y Ollama solo si se convierte el modelo fusionado a GGUF, lo que no esta documentado en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manhphat0708/qwen2-vl-2b-ocr-lora | ~2B (base) + adaptador | no disponible | OCR sobre Qwen2-VL-2B | no disponible | Hugging Face (adaptador) |
| Qwen2-VL-2B-Instruct | ~2B | no disponible en esta ficha | Multimodal general | Apache 2.0 (segun el modelo base original) | Hugging Face |
| Otros adaptadores OCR sobre Qwen2-VL | ~2B | variable | OCR especializado | variable | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento del adaptador ni de una evaluacion reproducible. El modelo base original Qwen2-VL-2B-Instruct es la referencia natural, y cualquier comparacion cuantitativa exigiria ejecutar ambos sobre el mismo conjunto de documentos.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta datos de entrenamiento, hiperparametros, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- No hay resultados de benchmarks ni validacion publica del rendimiento en OCR; el nombre del repositorio no constituye evidencia.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente con documentos de baja calidad o manuscritos.
- Sesgos: no documentados; dependen del dataset de ajuste, que se desconoce.
- Limitaciones de contexto e idioma: no documentadas; el adaptador hereda las del modelo base, pero no se ha verificado su comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia del adaptador figura como "no disponible"; la del modelo base debe consultarse en su repositorio original antes de cualquier uso comercial.
- El repositorio contiene solo el adaptador; es imprescindible descargar el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit` para poder utilizarlo.
- Fecha de creacion del repositorio: 2026-12-10, segun los metadatos de Hugging Face; conviene verificar la vigencia y posibles actualizaciones.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Manhphat0708/qwen2-vl-2b-ocr-lora
- Modelo base referenciado: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact#compute
