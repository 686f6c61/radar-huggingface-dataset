# mlx-community/cohere-transcribe-2.0-nano-bf16

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de 0,45 mil millones de parámetros desarrollado por Cohere y Cohere Labs. Este repositorio concreto es la conversión a formato MLX (bfloat16) realizada por la comunidad mlx-community, pensada para ejecutarse de forma nativa y eficiente en hardware Apple Silicon a través de la librería mlx-audio.

El modelo resuelve la transcripción de audio a texto en 14 idiomas con detección automática de idioma, dos modos de transcripción (literal, conservando muletillas y repeticiones, o limpia) y marcas temporales a nivel de palabra generadas por dos cabezas auxiliares sobre el codificador. Su tamaño reducido y su bajo consumo de memoria lo hacen adecuado para transcripción local en portátiles y equipos de sobremesa sin GPU dedicada.

La relevancia de esta ficha reside en que el modelo original está pensado para GPUs, mientras que esta conversión MLX permite inferencia local en Mac con un rendimiento declarado de 98 veces el tiempo real en un M4 Pro y un pico de memoria de 1,1 GB, con una fidelidad respecto a la referencia en transformers del 54/56 transcripciones idénticas en la comprobación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador Transformer |
| Parametros totales | 455.985.527 (0,45B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el audio superior a 35 s se segmenta en puntos de silencio |
| Tipos de cuantizacion | bfloat16 (esta conversion); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (bfloat16) |
| Tamano en disco | 0,94 GB |
| Libreria | mlx-audio |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano (revision 5c711e6) |
| Pico de memoria | 1,1 GB |

## Arquitectura y entrenamiento

El modelo combina un codificador de tipo Conformer, habitual en ASR por su mezcla de convoluciones y autoatencion para capturar patrones locales y de largo alcance en el espectrograma, con un decodificador Transformer autorregresivo que genera el texto. Sobre el codificador se montan dos cabezas pequenas dedicadas a la prediccion de tiempos por palabra, lo que permite obtener marcas temporales sin un paso de alineacion forzada independiente.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO. La model card original remite a la ficha del modelo base para benchmarks y detalles adicionales. La conversion a MLX se realizo con `mlx_audio.convert` en bfloat16, omitiendo el fichero `fp8_scales.safetensors` del repositorio original porque contiene datos de calibracion para vLLM y otras runtimes de GPU que mlx-audio no utiliza. El puerto MLX emplea decodificacion voraz y secuencial, sin batching ni busqueda por haz.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma de entrada mediante `language="auto"`, aunque no informa de cual ha detectado.
- Dos modos de transcripcion: limpia (`clean`) y literal o verbatim (`verbatim`), que conserva muletillas y repeticiones.
- Marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el codificador.
- Segmentacion automatica de audio superior a 35 segundos en puntos de baja energia, con tiempos relativos a la grabacion completa.
- Generacion de salida en texto y en JSON con estructura de segmentos y palabras.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo segmenta automaticamente audios largos en puntos de silencio y devuelve marcas temporales por palabra, lo que facilita la generacion de subtitulos y la sincronizacion con el audio en herramientas de actas.
- Subtitulado y accesibilidad: las marcas temporales por palabra permiten construir ficheros de subtitulos con precision de milisegundos, util para contenidos audiovisuales en cualquiera de los 14 idiomas soportados.
- Notas de voz en aplicaciones moviles o de escritorio: con 0,45B parametros y 1,1 GB de pico de memoria, puede ejecutarse en local en un Mac sin enviar audio a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Analisis de llamadas de atencion al cliente: el modo verbatim conserva muletillas y repeticiones, util para estudios de calidad conversacional, mientras que el modo limpio sirve para resumentes y busqueda sobre transcripciones.
- Investigacion linguistica y sociolinguistica: la distincion entre transcripcion literal y limpia permite analizar disfluencias y patrones de habla en corpus multilingues sin postprocesado manual.
- Transcripcion de podcasts y contenido educativo: el rendimiento de 98x tiempo real en M4 Pro permite procesar horas de audio en minutos en un portatil, con salida JSON lista para indexar o publicar.
- Pipelines de datos para entrenamiento de modelos de voz: la salida estructurada con tiempos por palabra facilita la alineacion texto-audio en la construccion de datasets de TTS o ASR.

## Benchmarks y rendimiento

La model card de esta conversion no publica benchmarks comparativos con otros modelos ASR. Si incluye una comprobacion de fidelidad frente a la referencia en transformers sobre 28 clips FLEURS (2 por idioma, 56 transcripciones con marcas temporales), ejecutada con idioma fijado, decodificacion voraz y marcas temporales activadas:

| Metrica | Resultado |
|---|---|
| Transcripciones identicas a la referencia de transformers | 54/56 |
| Tasa media de error de caracteres frente a la referencia | 0,03% |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 0,7 ms |
| Transcripciones y tiempos identicos al checkpoint sin convertir en mlx-audio | 56/56 |
| Velocidad (M4 Pro, marcas temporales activadas) | 98x tiempo real |
| Pico de memoria | 1,1 GB |

No se han publicado resultados de benchmarks estandar (WER en LibriSpeech, Common Voice, FLEURS por idioma) en la informacion disponible; la model card remite al repositorio del modelo base.

## Requisitos de hardware

- VRAM/pico de memoria estimado: 1,1 GB en bfloat16 segun la model card, medido en Apple Silicon.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con GPU NVIDIA o AMD tal cual, al estar en layout MLX.
- Cabe en cualquier Mac con Apple Silicon: el pico de 1,1 GB es inferior a la memoria unificada de cualquier modelo de la gama.
- Velocidad declarada: 98x tiempo real en un M4 Pro con marcas temporales activadas.
- Despliegue: mlx-audio (instalacion desde GitHub, ya que el soporte se fusiono en el PR #1281 y aun no esta en una release de PyPI). No aplica vLLM, llama.cpp, Ollama ni TGI para esta conversion concreta, aunque el modelo base puede ejecutarse con runtimes de GPU.
- API de inferencia: `mlx_audio.stt.load` y `generate`, o la CLI `python -m mlx_audio.stt.generate`.
- Limitaciones de rendimiento del puerto: decodificacion voraz y secuencial, sin batching ni busqueda por haz, lo que limita el throughput en escenarios de alto volumen.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparacion rigurosa. Como referencia cualitativa, el modelo base CohereLabs/cohere-transcribe-2.0-nano es la alternativa directa (mismos pesos, pensado para transformers y GPUs), y esta conversion MLX se distingue por su ejecucion nativa en Apple Silicon. Otras alternativas de la categoria ASR multilingue de tamano pequeno no estan documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Entorno |
|---|---|---|---|---|
| mlx-community/cohere-transcribe-2.0-nano-bf16 | 0,45B | no disponible (segmenta >35 s) | Apache 2.0 | Apple Silicon (MLX) |
| CohereLabs/cohere-transcribe-2.0-nano | 0,45B | no disponible | Apache 2.0 | transformers / GPU |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La deteccion automatica de idioma (`language="auto"`) no informa de que idioma ha detectado, lo que dificulta la depuracion en produccion.
- El puerto MLX usa decodificacion voraz y secuencial: no hay batching, busqueda por haz ni API independiente de alineacion forzada, lo que limita el throughput y la calidad en escenarios exigentes.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explicitamente para evitar errores de deteccion.
- El audio superior a 35 segundos se segmenta en puntos de silencio; una segmentacion incorrecta puede degradar la transcripcion en grabaciones con ruido de fondo o sin pausas claras.
- La comprobacion de fidelidad publicada se limita a 28 clips FLEURS (2 por idioma) y no constituye una evaluacion exhaustiva de la calidad por idioma; no se publican tasas de error de palabras (WER) en esta ficha.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en ASR ni comportamiento en dominios especializados (medico, legal, acentos marcados).
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar los terminos del modelo base y de los datasets de entrenamiento originales.
- El soporte en mlx-audio no esta en una release de PyPI: hay que instalar desde el repositorio de GitHub, lo que introduce riesgo de cambios en la API.
- Esta conversion no incluye el fichero `fp8_scales.safetensors`, por lo que no es apta para runtimes de GPU que lo requieran; para ese caso debe usarse el modelo base.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-bf16
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
- Documentacion y benchmarks del modelo base: no disponible en la informacion proporcionada (remite a la model card del modelo base)
