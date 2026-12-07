# mlx-community/cohere-transcribe-2.0-nano-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 0,45 mil millones de parametros desarrollado por Cohere y Cohere Labs. Esta ficha describe la conversion a formato MLX con cuantizacion de 8 bits publicada por la comunidad mlx-community, pensada para ejecutar el modelo de forma eficiente en hardware Apple Silicon mediante la libreria mlx-audio. El modelo original combina un codificador Conformer con un decodificador Transformer y cubre 14 idiomas.

El modelo resuelve transcripcion de audio a texto con dos modos de salida (verbatim, que conserva muletillas y repeticiones, y clean, que las elimina), deteccion automatica del idioma y marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el codificador. Su tamano reducido y su licencia Apache 2.0 lo hacen relevante para despliegues locales y pipelines de transcripcion a gran escala sin dependencia de servicios en la nube.

Esta version concreta aplica cuantizacion afin de 8 bits (tamano de grupo 64) a las capas del codificador y del decodificador, mientras que las dos cabezas de temporizacion de palabras se mantienen en float32. El resultado ocupa 0,56 GB en disco, con un pico de memoria de 0,7 GB y una velocidad de 113 veces tiempo real en un chip M4 Pro con marcas temporales activadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador Transformer (ASR) |
| Parametros totales | 455.985.527 (aproximadamente 0,45B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el audio superior a 35 segundos se divide en puntos de silencio |
| Tipos de cuantizacion | 8 bits afin, tamano de grupo 64 (codificador y decodificador); cabezas de temporizacion en float32 |
| Idiomas soportados | arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder clasica para ASR: un codificador Conformer, que combina convoluciones y atencion para capturar dependencias locales y globales del audio, y un decodificador Transformer que genera la secuencia de texto. Sobre el codificador se anaden dos cabezas pequenas dedicadas a la temporizacion de palabras, que permiten obtener el inicio y el fin de cada palabra transcrita.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha del modelo original para esos detalles. La innovacion destacable de esta publicacion es la conversion a MLX con cuantizacion de 8 bits, que reduce el peso a 0,56 GB manteniendo una fidelidad practicamente identica respecto al checkpoint bf16 original ejecutado en mlx-audio.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma mediante el parametro `language="auto"` (aunque no informa de que idioma ha detectado).
- Dos modos de transcripcion: verbatim (conserva muletillas y repeticiones) y clean (texto limpio).
- Marcas temporales a nivel de palabra mediante dos cabezas auxiliares sobre el codificador.
- Segmentacion automatica de audio largo: los clips de mas de 35 segundos se dividen en puntos de baja energia, y las marcas temporales se devuelven relativas a la grabacion completa.
- Decodificacion voraz (greedy) secuencial; no incluye busqueda por haces ni API independiente de alineacion forzada.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo divide automaticamente el audio largo en puntos de silencio y devuelve marcas temporales por palabra, lo que permite generar actas con referencia temporal precisa en 14 idiomas.
- Subtitulado automatico: las marcas de inicio y fin por palabra facilitan la generacion de subtitulos sincronizados (SRT/VTT) sin necesidad de un alineador externo.
- Procesamiento por lotes en local sobre Apple Silicon: con 0,7 GB de pico de memoria y 113x tiempo real en M4 Pro, permite transcribir grandes volumenes de audio en un portatil sin GPU dedicada ni coste por API.
- Analisis de llamadas de atencion al cliente: el modo verbatim conserva muletillas y repeticiones, util para estudios de calidad conversacional, mientras que el modo clean sirve para resumenes legibles.
- Investigacion linguistica y creacion de corpus: la cobertura de 14 idiomas y la salida con tiempos por palabra permiten construir datasets alineados audio-texto de forma economica.
- Preprocesado de pipelines de voz: como paso previo a sistemas de resumen, traduccion o busqueda sobre audio, el modelo aporta transcripciones limpias y segmentadas que alimentan etapas posteriores.
- Prototipado rapido de aplicaciones de dictado: la API de mlx-audio permite integrar la transcripcion en herramientas de escritorio en pocas lineas de codigo.

## Benchmarks y rendimiento

La model card de esta conversion no publica benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo ASR). Si incluye una comprobacion de fidelidad frente al checkpoint original:

| Metrica | Este modelo (8 bits) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones identicas a la referencia de transformers | 54/56 | 54/56 |
| Tasa media de error de caracteres frente a la referencia | 0,03 % | 0,03 % |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 2,6 ms | 0,7 ms |

Frente al checkpoint bf16 ejecutado en mlx-audio, 54 de 56 transcripciones son identicas y los tiempos difieren 2,9 ms de media. La prueba se realizo sobre 28 clips FLEURS (2 por idioma) con idioma fijado, decodificacion voraz y marcas temporales activadas. Para benchmarks completos del modelo base, la model card remite a la ficha de CohereLabs/cohere-transcribe-2.0-nano.

## Requisitos de hardware

- VRAM/pico de memoria: 0,7 GB en inferencia con marcas temporales activadas (medido en M4 Pro).
- Tamano en disco: 0,56 GB.
- Hardware objetivo: Apple Silicon (M-series) mediante MLX. La libreria mlx-audio esta disenada para el framework MLX de Apple, por lo que no se ejecuta de forma nativa en GPU NVIDIA.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Velocidad: 113x tiempo real en un chip M4 Pro con marcas temporales activadas.
- Despliegue: mlx-audio (instalacion desde GitHub, ya que el soporte se fusiono en el PR #1281 el 7 de diciembre de 2026 y aun no esta en una release de PyPI). Para GPU NVIDIA o entornos CUDA seria necesario usar el modelo original con otro runtime, no disponible en esta informacion.
- No se dispone de datos de latencia o throughput para hardware distinto de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (esta conversion, 8 bits) | 0,45B | clips >35 s divididos en silencios | 14 | Apache 2.0 | MLX, 0,56 GB, 113x tiempo real en M4 Pro |
| Cohere Transcribe 2.0 Nano (original bf16) | 0,45B | clips >35 s divididos en silencios | 14 | Apache 2.0 | Pesos completos, mismo rendimiento ASR; requiere runtime compatible |
| Whisper large-v3 (referencia de categoria) | aproximadamente 1,55B | ventana de 30 s | mas de 90 | MIT | Mayor cobertura de idiomas y ecosistema maduro; mas pesado |
| Whisper small | aproximadamente 0,24B | ventana de 30 s | multilingue | MIT | Alternativa ligera; sin marcas por palabra nativas |

Los datos de Whisper se incluyen como referencia general de categoria; no se dispone de comparaciones de precision directas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos en la informacion disponible; como modelo ASR multilingue, puede presentar diferencias de precision entre idiomas y variedades dialectales.
- Riesgo de alucinacion o de transcripcion incorrecta en audio con ruido, acentos marcados o vocabulario especializado; la decodificacion voraz sin busqueda por haces puede ampliar estos errores.
- La deteccion automatica de idioma (`language="auto"`) no informa de que idioma ha detectado, lo que dificulta la depuracion; se recomienda fijar el idioma, especialmente en clips de menos de 4 segundos.
- El audio de mas de 35 segundos se divide en puntos de silencio; una segmentacion deficiente puede cortar palabras o afectar la coherencia del texto.
- La implementacion en mlx-audio no soporta batching, busqueda por haces ni API de alineacion forzada independiente.
- Esta version esta ligada al ecosistema MLX (Apple Silicon); no es portable directamente a CUDA sin reconvertir el modelo.
- El soporte en mlx-audio no esta en una release de PyPI, por lo que hay que instalar desde el repositorio de GitHub, con el riesgo de inestabilidad que ello implica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y citar adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversion: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
