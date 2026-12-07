# mlx-community/cohere-transcribe-2.0-bf16

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de 2.150 millones de parámetros desarrollado por Cohere y Cohere Labs. La versión aquí descrita es una conversión a formato MLX en precisión bfloat16 realizada por la comunidad mlx-community, pensada para ejecutarse de forma nativa en hardware Apple Silicon a través de la librería mlx-audio. El modelo original emplea una arquitectura encoder-decoder con un encoder Conformer y un decoder Transformer.

El modelo resuelve la transcripción de audio a texto en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino), con detección automática del idioma, dos modos de transcripción (literal con muletillas y repeticiones, o limpia) y alineación temporal a nivel de palabra mediante dos cabeceras auxiliares sobre el encoder.

Su relevancia actual radica en que permite ejecutar un sistema ASR multilingüe de tamaño medio en un portátil con chip Apple (M4 Pro) a 46 veces el tiempo real con un pico de memoria de 4,5 GB, sin depender de GPU dedicada ni de servicios en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder Transformer |
| Parámetros totales | 2.147.268.983 (2,15 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el audio se trocea en segmentos de 35 s en puntos de silencio) |
| Tipos de cuantización | bfloat16 (esta conversión); el repo original incluye escalas fp8 para vLLM y otros runtimes GPU |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, bf16) |

## Arquitectura y entrenamiento

El modelo combina un encoder Conformer, que procesa el audio y captura dependencias locales y globales mediante convoluciones y autoatención, con un decoder Transformer autorregresivo que genera la transcripción token a token. Sobre el encoder se añaden dos cabeceras pequeñas dedicadas a la predicción de tiempos de inicio y fin de cada palabra, lo que permite obtener marcas temporales a nivel de palabra sin un modelo de alineación forzada independiente.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. La conversión a MLX se realizó con `mlx_audio.convert` en dtype bfloat16 a partir de la revisión `48365bd` del checkpoint original, y se excluyó el fichero `fp8_scales.safetensors` porque mlx-audio no lo utiliza.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática del idioma.
- Dos modos de salida: transcripción literal (conserva muletillas y repeticiones) y transcripción limpia.
- Marcas temporales a nivel de palabra mediante dos cabeceras sobre el encoder.
- Manejo de audio largo: los fragmentos de más de 35 segundos se dividen en puntos de baja energía y los tiempos se expresan respecto a la grabación completa.
- Recomendación de especificar el idioma manualmente en clips de menos de 4 segundos para mejorar la precisión.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio generativo; es un modelo puramente ASR.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera transcripciones con marcas temporales por palabra, lo que permite construir ficheros SRT o VTT alineados sin necesidad de un alineador forzado adicional.
- Actas y notas de reuniones: con 14 idiomas y detección automática, puede transcribir reuniones multilingües en local, manteniendo los datos en el dispositivo gracias a su ejecución en Apple Silicon.
- Transcripción de entrevistas y periodismo: el modo literal conserva muletillas y repeticiones, útil para análisis lingüístico o citas textuales; el modo limpio sirve para publicación directa.
- Indexación y búsqueda de archivos de audio: las marcas temporales por palabra permiten segmentar y buscar fragmentos concretos en archivos de horas de duración troceados automáticamente.
- Accesibilidad: generación de subtítulos en tiempo casi real en portátiles Apple (46x tiempo real en M4 Pro) para contenidos en directo o grabados.
- Procesamiento por lotes en local para investigación: transcripción de corpus FLEURS u otros datasets multilingües sin enviar audio a servicios externos, con un pico de memoria de 4,5 GB.
- Integración en pipelines de datos para entrenamiento de modelos: generación de transcripciones a gran escala con tiempos por palabra para alinear audio y texto.

## Benchmarks y rendimiento

La model card de esta conversión no incluye benchmarks estándar (WER en FLEURS, Common Voice u otros). Sí aporta una verificación de fidelidad frente al checkpoint original ejecutado con transformers:

| Métrica | Resultado |
|---|---|
| Transcripciones idénticas a la referencia transformers (56 clips FLEURS) | 51/56 |
| Tasa media de error de caracteres frente a la referencia | 0,27 % |
| Diferencia media de tiempos por palabra (palabras coincidentes) | 1,2 ms |
| Coincidencia con el checkpoint sin convertir en mlx-audio | 56/56 |
| Coincidencia del mismo checkpoint en float32 en mlx-audio | 54/56 |

Las diferencias restantes se atribuyen principalmente a la precisión bf16 (puntuación y algunas palabras), no al port. La velocidad medida es de 46x tiempo real en un M4 Pro con marcas temporales activadas y un pico de memoria de 4,5 GB. No se han publicado resultados de benchmarks estándar de WER en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,5 GB de pico en la ejecución medida con bf16.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); la velocidad de referencia es 46x tiempo real en M4 Pro.
- No está pensado para GPU NVIDIA o AMD: requiere el runtime MLX, por lo que no se ejecuta en CUDA.
- Despliegue: mlx-audio instalado desde GitHub (`pip install -U "mlx-audio @ git+https://github.com/Blaizzy/mlx-audio.git"`), ya que el soporte se fusionó en el PR #1281 y aún no está en una release de PyPI.
- Decodificación greedy secuencial, sin batching ni beam search, lo que limita el throughput en escenarios de alto volumen.
- Tamaño en disco: 4,34 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Marcas por palabra | Licencia | Ejecución local en Apple Silicon |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (esta conversión MLX) | 2,15 B | 14 | Sí | Apache 2.0 | Sí, nativa vía MLX |
| Whisper large-v3 (OpenAI) | 1,55 B | ~99 | A nivel de segmento (con herramientas externas) | MIT | Sí, vía whisper.cpp o MLX |
| Whisper large-v3-turbo | 809 M | ~99 | A nivel de segmento | MIT | Sí |
| Parakeet TDT 0.6B (NVIDIA) | 0,6 B | Inglés principalmente | Sí (con alineación) | CC-BY-4.0 | Parcial |

Los datos de WER comparativos entre estos modelos no están disponibles en la información proporcionada, por lo que no se ofrece una comparación de precisión.

## Limitaciones y advertencias

- Solo disponible para el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad con vLLM, llama.cpp o TGI en esta conversión.
- Decodificación greedy secuencial sin batching ni beam search: el throughput en producción de alto volumen es limitado.
- No existe API de alineación forzada independiente; los tiempos por palabra solo se obtienen junto con la transcripción.
- `language="auto"` no informa del idioma detectado, lo que complica la auditoría en flujos multilingües.
- En clips de menos de 4 segundos se recomienda indicar el idioma explícitamente para evitar errores de detección.
- La precisión bf16 introduce pequeñas diferencias frente a la referencia float32 (puntuación y alguna palabra); si se requiere máxima fidelidad, considerar ejecutar en float32.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido, música o habla solapada; no se han publicado análisis específicos de sesgos en la información disponible.
- El soporte en mlx-audio aún no está en PyPI; requiere instalación desde el repositorio Git, lo que puede introducir inestabilidad en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base original para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face (esta conversión): https://huggingface.co/mlx-community/cohere-transcribe-2.0-bf16
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
