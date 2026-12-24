# maximksn/campplus-zh-en-advanced-safetensors

## Resumen
CAM++ zh-en 16k common advanced es un modelo de verificación e identificación de hablante (speaker verification / speaker embedding) desarrollado por los autores del proyecto 3D-Speaker (ModelScope / iic), distribuido como conversión a safetensors por el usuario maximksn. No es un modelo de lenguaje generativo: su función es transformar un audio de voz de 16 kHz en un vector de embedding de 192 dimensiones que representa la identidad del hablante, lo que permite comparar audios mediante similitud coseno para decidir si dos grabaciones pertenecen a la misma persona.

El modelo original procede de 3D-Speaker y está entrenado para voz en chino e inglés (zh, en). Esta copia concreta se ha generado a partir de la exportación ONNX de sherpa-onnx (`3dspeaker_speech_campplus_sv_zh_en_16k-common_advanced.onnx`), plegando las capas BatchNorm en los pesos y renombrando los tensores, sin reentrenar ni cuantizar. Su interés es práctico: permite integrar verificación de hablante en pipelines con safetensors sin depender del runtime ONNX, siempre que el código de carga se adapte a la nomenclatura propia de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (red neuronal para speaker embedding sobre features Mel; detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de audio: 80 bins Mel a 16 kHz, salida de 192 floats) |
| Tipos de cuantizacion | no disponible (la copia no está cuantizada) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (derivado de exportación ONNX de sherpa-onnx) |

Datos adicionales verificables: entrada de 80 bins Mel estilo Kaldi (16 kHz, normalizada por media), salida de embedding de 192 valores en coma flotante. SHA-256 del fichero: `97158a942eebdc1ca020b21099a2451f9d4402092072e0656bf34b13791cfbec`. Tamaño del repo en Hugging Face: 0.0 GB (los pesos exactos no se detallan en la model card).

## Arquitectura y entrenamiento
El modelo pertenece a la familia CAM++ de 3D-Speaker, orientada a extracción de embeddings de hablante. La información disponible no detalla el número de capas, canales ni parámetros del backbone; se conoce únicamente que consume características Mel (80 bins, 16 kHz, normalización por media al estilo Kaldi) y produce un vector de 192 dimensiones. Esta conversión no introduce cambios de arquitectura: pliega cada BatchNorm en pesos planos y renombra los tensores (por ejemplo `head.0.w`), por lo que los programas diseñados para el checkpoint original no pueden cargar este fichero directamente.

No se dispone de información sobre el entrenamiento del modelo original (volumen de horas, composición del dataset, técnicas de aumento o pérdida usadas como AAM-softmax). La model card indica explícitamente que en esta copia "no se ha entrenado ni cuantizado nada". Se ha verificado que los embeddings generados coinciden con los del fichero ONNX original (cosine 1.000000 en diez clips de prueba), lo que sugiere equivalencia numérica práctica respecto a la exportación de referencia.

## Capacidades
- Extracción de speaker embeddings de 192 dimensiones a partir de audio de voz de 16 kHz.
- Verificación de hablante (decidir si dos audios son de la misma persona) mediante similitud coseno entre embeddings.
- Identificación de hablante (clasificación frente a un conjunto de perfiles de referencia) usando los embeddings como firma.
- Soporte multilingüe limitado a voz en chino e inglés.
- Entrada estandarizada: 80 bins Mel estilo Kaldi, 16 kHz, normalización por media.
- No se documenta tool calling, razonamiento multi-paso, generación de texto ni capacidades multimodales de otro tipo: es un extractor de embeddings puro.
- No se documentan modos especiales (thinking, visión, audio multimodal) más allá del procesamiento de audio de voz.

## Casos de uso
- Verificación biométrica en control de acceso por voz: comparar el embedding del clip presentado con el del usuario enrolado y aceptar o rechazar según un umbral de similitud coseno.
- Autenticación de voz en centros de atención telefónica: confirmar que la persona que llama coincide con el titular antes de dar acceso a información sensible.
- Diarización y atribución de hablantes en transcripciones: combinar los embeddings por segmento con clustering para etiquetar quién habla en reuniones o llamadas en chino, inglés o mezcla de ambos.
- Anti-spoofing o detección de suplantación básica: usar la baja similitud entre un clip sospechoso y la voz de referencia como señal adicional en un sistema de fraude.
- Enriquecimiento de archivos de audio: indexar grabaciones por identidad de hablante para búsqueda y agrupación automática de contenido (por ejemplo, archivos de entrevistas o podcasts).
- Integración en pipelines de despliegue con safetensors: equipos que ya usan safetensors (por ejemplo, en Python con PyTorch o libraries basadas en safetensors) pueden cargar los pesos sin añadir un runtime ONNX, siempre adaptando los nombres de tensor a los de esta conversión.
- Evaluación y prototipado académico: servir de baseline reproductible para sistemas de verificación de hablante en zh/en a 16 kHz con el umbral y el muestreo propios del proyecto 3D-Speaker.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La única medida de fidelidad reportada es la equivalencia de embeddings con el ONNX original: cosine similitude 1.000000 sobre diez clips de prueba.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; al tratarse de una red CAM++ orientada a embeddings de voz (sin capa de lenguaje), el consumo esperado es bajo en comparación con modelos de lenguaje, pero no se aportan cifras.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible de forma explícita; no hay datos publicados de requisitos mínimos en la card.
- Opciones de despliegue: la copia original del modelo está distribuida para sherpa-onnx (runtime ONNX) y 3D-Speaker; esta conversión safetensors está orientada a cargadores que entiendan safetensors y los nombres de tensor propios (por ejemplo, frameworks Python). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos en la información proporcionada sobre otros modelos comparables en parametrizaje, contexto, benchmarks o licencia; se indica "no disponible". Como referencia cualitativa, el propio fichero original de 3D-Speaker (CAM++ zh-en 16k common advanced) es la versión de la que deriva esta copia, con equivalencia de embeddings verificada (cosine 1.000000 en diez clips).

## Limitaciones y advertencias
- Es un modelo de embeddings de hablante, no un LLM: no genera texto, no razona y no cumple funciones de chat ni tool calling.
- Cambio de nomenclatura: los tensores usan nombres propios (`head.0.w` …), por lo que el código de carga del checkpoint original no funciona sin adaptación.
- Reentrenamiento y cuantización: la model card confirma que no se ha entrenado ni cuantizado nada; no hay mejoras de rendimiento frente al original.
- Idiomas: soporta chino e inglés; el comportamiento fuera de esos idiomas no está documentado.
- Datos de arquitectura incompletos: no hay cifras de parámetros, capas ni tamaño de disco en la información disponible, lo que dificulta estimar recursos de cómputo.
- Sesgos: no se documentan sesgos conocidos del modelo; la verificación de hablante puede ser sensible a condiciones de audio (ruido, canal, micrófono) que no se detallan en la card.
- Riesgo de alucinación: no aplica en el sentido generativo; el riesgo relevante es el de falsos positivos/negativos en la verificación según el umbral de similitud elegido por el usuario.
- Licencia: Apache 2.0, permite uso comercial, pero debe mantenerse la atribución a los autores originales del modelo de 3D-Speaker y el aviso de licencia.
- Puntuación y verificación: descargas 0 y likes 0 en el momento de la consulta; repo creado y actualizado el 2026-12-24; conviene recalcular la verificabilidad del SHA-256 al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/maximksn/campplus-zh-en-advanced-safetensors
- Modelo original en ModelScope: https://modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Repositorio 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Release de modelos de reconocimiento de hablante de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-recongition-models
