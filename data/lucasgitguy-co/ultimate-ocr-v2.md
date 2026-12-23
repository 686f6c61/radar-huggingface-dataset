# Lucasgitguy-co/Ultimate-OCR-v2

## Resumen

Ultimate-OCR-v2 es un modelo de vision-lenguaje especializado en el reconocimiento de texto en campos de formularios escaneados en ingles. Lo desarrolla el usuario Lucasgitguy-co como un fine-tune de Xiaomi-OCR-0-Mirage, que a su vez se apoya en la arquitectura Qwen 3.5 (etiquetada como `qwen3_5` en los metadatos del Hub). El modelo resuelve el problema concreto de transcribir recortes de campos de formularios con alta fidelidad, incluyendo saltos de linea, y esta pensado para integrarse en pipelines de digitalizacion documental.

El entrenamiento emplea LoRA de rango 8 sobre las capas de lenguaje del modelo base, con un esquema de destilacion asistida: MiniCPM-OCR-1.0 transcribe cada recorte de entrenamiento y, cuando su transcripcion coincide caracter a caracter con la anotacion humana tras eliminar espacios en blanco, el estudiante aprende esa transcripcion; cuando discrepan, aprende la referencia humana y revisa el campo una vez mas. El resultado es un modelo de 852.985.920 parametros (aproximadamente 853 millones) con pesos en safetensors y licencia Apache 2.0, que mejora de forma medible al modelo base en la tarea de transcripcion de campos.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva para OCR de formularios, con variantes publicadas en GGUF y MLX que facilitan el despliegue en entornos locales y en hardware Apple. El autor ha publicado ademas una version posterior, Ultimate-OCR-4, lo que indica una linea de trabajo activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen 3.5 (`qwen3_5`), con adaptacion LoRA de rango 8 sobre las capas de lenguaje |
| Parametros totales | 852.985.920 (aproximadamente 853 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF dinamico (con conjunto de calibracion propio); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (`en`), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo original), GGUF y MLX en repositorios separados |
| Tamano del repositorio | 1,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | Lucasgitguy-co/Xiaomi-OCR-0-Mirage |
| Dataset de entrenamiento/evaluacion | nielsr/funsd (FUNSD) |

## Arquitectura y entrenamiento

El modelo parte de Xiaomi-OCR-0-Mirage, un modelo multimodal de tipo image-text-to-text construido sobre la familia Qwen 3.5, y lo adapta mediante LoRA de rango 8 aplicado unicamente a las capas de lenguaje. El entrenamiento se realizo sobre recortes de campos de formularios escaneados en ingles procedentes de las paginas de entrenamiento oficiales de FUNSD, muestreando hasta seis campos por pagina de entrenamiento y cuatro por pagina de test. El proceso de destilacion combina las transcripciones de MiniCPM-OCR-1.0 con las anotaciones humanas: el profesor coincidio con la anotacion humana en 768 de los 894 campos de entrenamiento, y en los casos de discrepancia el estudiante aprendio la referencia humana y reviso el campo una segunda vez.

La inferencia reutiliza el script original de Mirage, que aporta el prompt, la preparacion de imagen y el soporte opcional de cajas delimitadoras. El entrenamiento se ejecuta en Modal con un unico trabajo A10G y un timeout de dos horas por funcion, con checkpoints de optimizador y etapas completadas almacenadas en el volumen `ultimate-ocr-v2`. La evaluacion se hizo con decodificacion greedy, verificando que los pesos originales y los exportados recargados producen exactamente las mismas lecturas sobre los recortes reservados. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) en recortes de campos de formularios escaneados en ingles, preservando saltos de linea cuando la transcripcion coincide con la anotacion humana.
- Transcripcion de texto en imagenes con salida en formato texto o JSON.
- Deteccion opcional de cajas delimitadoras (bounding boxes) mediante el modo `--json`, con dependencias adicionales (`rapidfuzz`, `huggingface_hub`, `cactus-compute`).
- Modo de parsing de pagina completa (`--task doc`) heredado del script de Mirage.
- Soporte conversacional (`conversational` en los tags del Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de razonamiento multi-paso, tool calling, agentes, vision general fuera de OCR ni audio.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo transcribe campos recortados de formularios escaneados en ingles con un CER del 3,79 % en FUNSD, lo que permite alimentar bases de datos estructuradas a partir de documentos en papel sin revision manual en la mayoria de los campos.
- Extraccion de datos de formularios medicos o de seguros: al soportar salida JSON con cajas delimitadoras, puede localizar y transcribir cada campo, facilitando el mapeo a esquemas de registro y la trazabilidad de la extraccion.
- Pipeline de archivado documental masivo: con aproximadamente 853 M de parametros y variantes GGUF y MLX, el modelo puede ejecutarse en CPU o en Apple Silicon para procesar lotes de documentos sin depender de GPUs de datacenter.
- Preprocesado para sistemas RAG sobre documentos escaneados: la transcripcion fiel de campos, incluidos saltos de linea, permite construir indices de texto limpio a partir de formularios antes de pasarlos a un motor de busqueda o a un modelo de lenguaje mayor.
- Validacion y correccion de OCR existente: el modelo puede usarse como segunda opinion sobre recortes donde un OCR clasico tiene baja confianza, comparando transcripciones y marcando discrepancias para revision humana.
- Aplicaciones de escritorio o moviles con MLX: la variante MLX publicada permite integrar el reconocimiento de formularios en aplicaciones nativas de macOS o iOS sin conexion a red.
- Evaluacion comparativa de fine-tunes de OCR: el repositorio incluye scripts de entrenamiento, evaluacion y predicciones, lo que lo convierte en una referencia reproducible para investigadores que quieran replicar el esquema de destilacion con profesor y estudiante.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index, medidos sobre 200 campos reservados de 50 paginas de test de FUNSD, son los siguientes:

| Modelo | Character error rate (CER) | Exact match |
|---|---:|---:|
| Xiaomi-OCR-0-Mirage (base) | 5,77 % | 64,5 % |
| Ultimate-OCR-v2 | 3,79 % | 74,5 % |

La metrica CER es sensible a mayusculas y el exact match se calcula tras normalizar espacios en blanco. El autor advierte de que estas cifras miden unicamente la transcripcion de campos; el orden de lectura de pagina completa, la deteccion de cajas, las tablas, las formulas y el OCR multilingue requieren benchmarks separados que no se han publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 853 M de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 3,4 GB; en fp16/bf16, unos 1,7 GB; en cuantizacion GGUF de 4 bits, del orden de 0,5 GB, aunque estas cifras son estimaciones a partir del tamano de los pesos y no datos publicados por el autor.
- GPU recomendadas: el autor entrena en una A10G; no se especifican GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: por tamano de pesos, el modelo es apto para GPUs de consumo con 4 GB o mas de VRAM en cuantizacion, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: `transformers` (backend documentado en el script de inferencia), GGUF (compatible con llama.cpp y derivados), MLX (Apple Silicon) y endpoints compatibles del Hub. No se documenta soporte explicito de vLLM, TGI u Ollama.
- Versiones de software requeridas segun la model card: Torch 2.14.0, torchvision 0.29.0, Transformers 5.22.1 y Pillow; para cajas delimitadoras, rapidfuzz, huggingface_hub y cactus-compute 4.2.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en FUNSD (campos) | Exact match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ultimate-OCR-v2 | ~853 M | No disponible | 3,79 % | 74,5 % | Apache 2.0 | Safetensors, GGUF, MLX |
| Xiaomi-OCR-0-Mirage (base) | No disponible | No disponible | 5,77 % | 64,5 % | No disponible | Safetensors |
| MiniCPM-OCR-1.0 (profesor) | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (openbmb) |

La comparativa directa solo es posible con el modelo base, ya que el autor no ha publicado resultados de MiniCPM-OCR-1.0 sobre el mismo subconjunto de FUNSD. Frente a Xiaomi-OCR-0-Mirage, Ultimate-OCR-v2 reduce el CER en 1,98 puntos porcentuales y mejora el exact match en 10 puntos porcentuales sobre los 200 campos reservados.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado unicamente en ingles; no hay datos de rendimiento en otros idiomas.
- Las cifras de CER y exact match corresponden a transcripcion de campos recortados, no a OCR de pagina completa; el orden de lectura, las tablas, las formulas y la deteccion de cajas no estan evaluados.
- El conjunto de evaluacion es pequeno (200 campos de 50 paginas de test de FUNSD), por lo que la varianza de las metricas puede ser apreciable y no se han publicado intervalos de confianza.
- El esquema de destilacion depende de las transcripciones de MiniCPM-OCR-1.0; los errores del profesor que no coincidian con la anotacion humana se corrigieron con la referencia humana, pero no se documenta el impacto de los casos en que ambos coincidian erroneamente.
- La model card indica que existe una version posterior, Ultimate-OCR-4, por lo que Ultimate-OCR-v2 puede no recibir mantenimiento.
- No se documentan sesgos especificos, pero al entrenarse sobre FUNSD (formularios administrativos en ingles) el modelo puede degradarse en dominios visualmente distintos, como manuscritos o formularios en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el script de inferencia, la licencia y el NOTICE incluidos provienen del repositorio Xiaomi-OCR-0-Mirage, cuyas condiciones conviene revisar antes de redistribuir.
- El despliegue requiere versiones muy concretas de Torch y Transformers (2.14.0 y 5.22.1 respectivamente), lo que puede complicar la integracion en entornos con dependencias fijadas.
- Riesgo de alucinacion en campos con texto ilegible o baja calidad de escaneo: al ser un modelo generativo, puede producir transcripciones plausibles pero incorrectas, por lo que se recomienda validacion o umbrales de confianza en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo base Xiaomi-OCR-0-Mirage: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Profesor MiniCPM-OCR-1.0: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
- Sitio oficial de FUNSD (Jaume, Ekenel y Thiran, 2019): https://guillaumejaume.github.io/FUNSD/
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v2
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
