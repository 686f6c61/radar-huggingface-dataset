# Asw02/SriLankanTamilChristianSermon-ASR

## Resumen

SriLankanTamilChristianSermon-ASR es un modelo de reconocimiento automatico del habla (ASR) especializado en tamil de Sri Lanka, desarrollado por el usuario Asw02 y publicado en Hugging Face. Deriva del modelo base ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large de AI4Bharat, que es un IndicConformer de arquitectura hibrida CTC + RNNT orientado a lenguas indias, y ha sido adaptado para el dominio concreto de sermones cristianos en tamil ceilanes.

El modelo se distribuye en la libreria NeMo de NVIDIA con pesos en formato ONNX y hace uso de un modelo de lenguaje KenLM para decodificacion, lo que permite despliegues de inferencia eficientes en CPU o GPU. Su relevancia radica en que el tamil de Sri Lanka presenta diferencias dialectales y lexicas respecto al tamil indio estandar, y este modelo cubre ese nicho con un dominio especifico poco atendido por los sistemas ASR generalistas.

El repositorio ocupa aproximadamente 1,1 GB y el acceso esta restringido (gated): es necesario aceptar las condiciones de la licencia en Hugging Face antes de descargar los pesos. La licencia es una licencia personalizada denominada "sri-lankan-tamil-sermon-asr-evaluation-v1", orientada a evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndicConformer hibrida CTC + RNNT (transformer convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX; cuantizacion del modelo base indicada en los tags) |
| Idiomas soportados | tamil (ta), variante de Sri Lanka |
| Licencia | sri-lankan-tamil-sermon-asr-evaluation-v1 (licencia personalizada, acceso restringido) |
| Formato de pesos | ONNX (libreria NeMo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura IndicConformer de AI4Bharat, un modelo hibrido que combina un codificador tipo Conformer (convoluciones + atencion) con dos cabezas de decodificacion: CTC y RNNT (transducer). Esta combinacion permite aprovechar la rapidez y robustez de CTC junto con la precision del decodificador RNNT, y en la practica se usa la cabeza CTC con un modelo de lenguaje KenLM para decodificacion por haz.

El modelo base fue entrenado por AI4Bharat sobre datos de habla en lenguas indias, y esta variante ha sido ajustada o adaptada al dominio de sermones cristianos en tamil de Sri Lanka. No se dispone de informacion detallada sobre el numero de tokens de audio, la composicion exacta del dataset de ajuste ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Los tags indican que se trata de una version cuantizada del modelo base, y el uso de KenLM sugiere que se emplea decodificacion con modelo de lenguaje externo para mejorar la precision lexica en el dominio religioso.

## Capacidades

- Reconocimiento automatico del habla en tamil de Sri Lanka, con enfasis en vocabulario y estilo de sermones cristianos.
- Decodificacion CTC con modelo de lenguaje KenLM para mejorar la precision de transcripcion.
- Salida de transcripciones de audio en formato texto.
- Soporte de inferencia mediante la libreria NeMo de NVIDIA y pesos ONNX.
- Capacidad multilingue: no disponible (el modelo esta especializado unicamente en tamil).
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (es un modelo ASR, no un LLM generativo).
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Transcripcion de archivos de audio de sermones: el modelo puede convertir grabaciones de predicaciones en tamil de Sri Lanka a texto, aprovechando su ajuste al dominio religioso y al vocabulario especifico de este tipo de contenido.
- Generacion de subtitulos para videos de iglesias y comunidades cristianas ceilanesas: al estar especializado en la variante dialectal local, reduce errores frente a modelos ASR genericos entrenados solo con tamil indio.
- Archivado y busqueda de contenido religioso: las transcripciones permiten indexar y buscar sermones por palabras clave, facilitando la consulta de archivos historicos de audio.
- Evaluacion comparativa de sistemas ASR en tamil de Sri Lanka: el modelo sirve como referencia para medir el rendimiento de otros sistemas en este dialecto y dominio concreto.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion automatica de sermones permite generar texto accesible para la comunidad sorda que asiste a servicios religiosos en tamil.
- Analisis de contenido para investigacion linguistica o teologica: las transcripciones permiten estudiar el uso del lenguaje, terminos teologicos y variantes dialectales en corpus de sermones.
- Integracion en pipelines de procesamiento de audio en NeMo: al distribuirse en formato ONNX y con soporte de KenLM, puede desplegarse en entornos de produccion con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 1,1 GB en disco, por lo que la huella en memoria es del orden de 1-2 GB en funcion de la precision de los pesos ONNX y del modelo KenLM.
- GPU recomendadas: no disponible; al ser un modelo de tamano moderado, es probable que funcione en GPUs consumer como RTX 3060, RTX 4090 o superiores, asi como en GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Compatibilidad con GPU consumer: si, previsiblemente en GPUs con al menos 2-4 GB de VRAM, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: NeMo de NVIDIA (libreria principal), con pesos ONNX; no se menciona soporte explicito de vLLM, llama.cpp, Ollama o TGI, que no son adecuados para modelos ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SriLankanTamilChristianSermon-ASR | no disponible | no disponible | no disponible | sri-lankan-tamil-sermon-asr-evaluation-v1 (gated) | Hugging Face, acceso restringido |
| ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large | no disponible | no disponible | no disponible en la informacion proporcionada | licencia de AI4Bharat (no disponible en detalle) | Hugging Face, publico |
| Otros modelos ASR para tamil | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base de AI4Bharat es la alternativa directa mas comparable: cubre tamil de forma general, mientras que esta variante se especializa en el dialecto de Sri Lanka y el dominio de sermones cristianos. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El acceso esta restringido (gated): es obligatorio aceptar las condiciones de la licencia en Hugging Face antes de descargar el modelo.
- La licencia es personalizada y orientada a evaluacion ("sri-lankan-tamil-sermon-asr-evaluation-v1"); es necesario revisar sus terminos antes de cualquier uso comercial o de produccion.
- El modelo esta especializado en tamil de Sri Lanka y en el dominio de sermones cristianos; su rendimiento fuera de ese dominio o en otras variantes del tamil puede degradarse.
- Al ser un modelo ASR, no genera texto libre ni razona; su unica funcion es transcribir audio.
- Riesgo de errores de transcripcion en audio con ruido, acentos muy marcados, habla solapada o terminologia poco frecuente.
- No se han publicado benchmarks ni metricas de error (WER/CER) en la informacion disponible, por lo que no es posible evaluar su precision de forma objetiva.
- El uso de KenLM para decodificacion implica que la calidad depende tambien del modelo de lenguaje empleado y de su ajuste al dominio.
- No se dispone de informacion sobre sesgos, cobertura de genero o edad de los hablantes, ni sobre el proceso de entrenamiento y sus posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Asw02/SriLankanTamilChristianSermon-ASR
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large
