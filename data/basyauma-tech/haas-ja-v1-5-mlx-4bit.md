# basyauma-tech/Haas-ja-v1.5-mlx-4bit

## Resumen

Haas-ja-v1.5-mlx-4bit es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla (ASR) en japones third-intelligence/Haas-ja-v1.5, convertida de forma no oficial por basyauma-tech (合同会社馬車馬テクノロジーズ) para su ejecucion offline en Macs con Apple Silicon mediante MLX. El modelo resuelve la transcripcion de audio japones sin conexion a red, y su relevancia radica en que reduce el peso total del repositorio a 492,97 MB manteniendo una tasa de error de caracteres practicamente identica a la version original en bf16.

La conversion cuantiza todas las capas lineales con grupos de 32 elementos a 4 bits, estimando escalas y offsets por minimos cuadrados y reasignando codigos enteros en cuatro iteraciones, actualizando solo los grupos cuya error cuadratico de pesos disminuye. Las capas convolucionales y el resto de componentes se mantienen en bf16. No se ha realizado ningun entrenamiento adicional de audio sobre el modelo base. La licencia es Apache 2.0 y el unico idioma declarado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla; capas lineales cuantizadas y capas convolucionales en bf16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con grupos de 32 elementos; escalas y offsets estimados por minimos cuadrados; 4 iteraciones de reasignacion de codigos enteros; capas convolucionales en bf16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

Otros datos tecnicos: tamano del repositorio 0,5 GB (peso del modelo 492,97 MB, incluyendo pesos, configuracion, tokenizador, LICENSE y NOTICE); pipeline `automatic-speech-recognition`; libreria `mlx`; plataforma objetivo Apple Silicon; cuantizacion de modelo base `third-intelligence/Haas-ja-v1.5`.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base third-intelligence/Haas-ja-v1.5 en la informacion proporcionada. La model card de la version cuantizada indica que se trata de un modelo ASR con capas lineales y capas convolucionales, y que la cuantizacion se aplico exclusivamente a las capas lineales con grupos de 32 elementos a 4 bits. El proceso de cuantizacion estima escalas y offsets mediante minimos cuadrados y reasigna los codigos enteros en cuatro pasadas consecutivas, actualizando unicamente los grupos en los que el error cuadratico de los pesos se reduce respecto a la iteracion anterior. Las capas convolucionales y el resto de componentes permanecen en bf16.

No se ha realizado entrenamiento adicional de audio sobre el modelo convertido. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de ajuste. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Transcripcion de audio en japones en modo offline, sin conexion a red.
- Dos modos de salida: `verbatim`, que incluye titubeos y autocorrecciones, e `intended`, que los omite.
- Reconocimiento por lotes de archivos de audio mediante la herramienta `haas-ja-local`.
- Ejecucion nativa en Apple Silicon a traves de MLX.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa anchura de haz 1.
- No soporta streaming, seleccion de hablante ni vocabulario personalizado.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Transcripcion offline de reuniones en japones: el modelo procesa archivos de audio completos en local en un Mac con Apple Silicon, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad o sin conectividad.
- Generacion de subtitulos y actas a partir de grabaciones: el modo `intended` elimina titubeos y autocorrecciones, produciendo un texto mas limpio para documentos finales, mientras que `verbatim` conserva la fidelidad de la locucion original.
- Archivado y indexacion de material audiovisual japones: la transcripcion offline permite alimentar indices de busqueda sobre grabaciones historicas sin coste de API ni dependencia de nube.
- Investigacion linguistica sobre japones hablado: el modelo ofrece una linea base reproducible para analisis de fonetica, disfluencias y variacion dialectal a partir de corpus de audio.
- Integracion en aplicaciones de escritorio para Mac: al distribuirse como libreria MLX con un repositorio de 0,5 GB, puede empaquetarse en herramientas locales de notas o dictado que funcionen sin conexion.
- Evaluacion comparativa de cuantizacion: el modelo sirve como referencia practica para medir el impacto de la cuantizacion a 4 bits en tareas ASR, dado que la model card publica tasas de error por configuracion.
- Procesamiento por lotes de entrevistas o encuestas en japones: la CLI `haas-ja-local` permite transcribir multiples archivos de forma secuencial en un equipo local sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card publica resultados de tasa de error de caracteres (CER) con la libreria jacer 1.2.0 sobre el conjunto de test en japones de FLEURS (650 muestras), medidos en Apple M5 Max con MLX 0.32.4, modo `verbatim` y anchura de haz 1. Valores mas bajos indican mejor rendimiento.

| Configuracion | strict | flex | kana |
|---|---:|---:|---:|
| bf16 | 3,3211 % | 2,6844 % | 2,2585 % |
| 8 bits, 64 elementos | 3,3762 % | 2,7058 % | 2,3068 % |
| 4 bits, 64 elementos, sin ajuste | 3,4956 % | 2,8099 % | 2,3552 % |
| 4 bits, 32 elementos, con ajuste (este modelo) | 3,3762 % | 2,6814 % | 2,1917 % |

La version cuantizada a 4 bits con grupos de 32 elementos y ajuste iguala o mejora ligeramente al modelo bf16 en las metricas `flex` y `kana`, y queda a 0,0551 puntos porcentuales en `strict`. La model card advierte de que la precision en audio de reunion o con ruido no ha sido verificada, y de que dos transcripciones de referencia difieren de las usadas en la evaluacion de versiones anteriores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 492,97 MB en disco y la model card indica que la memoria en tiempo de ejecucion es adicional a ese tamano.
- GPU recomendadas: Apple Silicon exclusivamente (la evaluacion se realizo en Apple M5 Max); no se documenta soporte para GPUs NVIDIA, AMD ni CPU.
- Cabe en equipos consumer: si, en Macs con chip de la serie M; no aplica a GPU consumer de otras plataformas por el uso de MLX.
- Opciones de despliegue: libreria MLX y la CLI `haas-ja-local` instalada desde el repositorio de GitHub con el extra `[mlx]`; descarga mediante `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-mlx-4bit (este) | no disponible | no disponible | CER strict 3,3762 % en FLEURS ja test (650 muestras) | Apache 2.0 | Hugging Face, solo Apple Silicon via MLX |
| third-intelligence/Haas-ja-v1.5 (bf16) | no disponible | no disponible | CER strict 3,3211 % en FLEURS ja test | no disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas ASR en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos ASR en japones en la informacion proporcionada para establecer una comparativa adicional.

## Limitaciones y advertencias

- Precision no verificada en audio de reunion, con ruido de fondo o en condiciones acusticas adversas.
- Solo reconoce japones; no se declara soporte para otros idiomas.
- No soporta streaming, seleccion de hablante ni vocabulario personalizado, lo que limita su uso en dictado en tiempo real y en dominios con terminologia especializada.
- Dependencia exclusiva de Apple Silicon y de la libreria MLX: no es desplegable en GPUs NVIDIA ni en servidores Linux convencionales.
- Es una conversion no oficial del modelo base; la model card remite a NOTICE para los derechos del modelo original y los cambios realizados.
- La memoria en tiempo de ejecucion es adicional a los 492,97 MB del repositorio.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas, aunque al tratarse de un modelo ASR el riesgo principal es la sustitucion o omision de palabras en audio degradado.
- El modelo no ha recibido entrenamiento adicional tras la cuantizacion, por lo que hereda las limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el NOTICE del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.5-mlx-4bit
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio de la herramienta de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Libreria jacer (evaluacion CER): no disponible
- Paper o blog del modelo: no disponible
