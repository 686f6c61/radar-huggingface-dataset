# cguldogan/cohere-transcribe-2.0-MLX-8bit

## Resumen

Cohere Transcribe 2.0 MLX 8bit es una conversión cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por Cohere y Cohere Labs. La conversión la firma el usuario cguldogan y está pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-audio. El modelo original es un sistema ASR de 2.150 millones de parámetros con arquitectura Conformer en el codificador y Transformer en el decodificador, capaz de transcribir 14 idiomas y de generar marcas temporales a nivel de palabra.

El modelo resuelve el problema de la transcripción multilingüe de audio con detección automática de idioma, dos modos de salida (transcripción literal con muletillas y repeticiones, o transcripción limpia) y alineación temporal por palabra mediante dos cabezas auxiliares sobre el codificador. La conversión a 8 bits con cuantización afín de grupo 64 reduce el peso en disco a 2,57 GB y permite una velocidad de unas 51 veces tiempo real en un chip M4 Pro con un pico de memoria de 2,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de tamaño medio-alto en un portátil Apple sin GPU dedicada, manteniendo una fidelidad alta respecto a la referencia en float32 (51 de 56 transcripciones idénticas y un error medio de caracteres del 0,39 %). El modelo base está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) + Transformer (decodificador) |
| Parámetros totales | 2.147.268.983 (aproximadamente 2,15 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el audio se segmenta en fragmentos de 35 segundos cortados en puntos de silencio |
| Tipos de cuantización | 8 bits afín con tamaño de grupo 64 en codificador y decodificador; cabezas de temporización en float32 |
| Idiomas soportados | árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización MLX) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de ASR neuronal: un codificador Conformer que procesa el audio y un decodificador Transformer autorregresivo que genera el texto. Sobre el codificador se montan dos cabezas pequeñas dedicadas a la temporización de palabras, que se mantienen en float32 en esta conversión para no degradar la precisión de las marcas temporales. La conversión a MLX aplica cuantización afín de 8 bits con grupo de 64 a las capas del codificador y del decodificador, y deja fuera el fichero fp8_scales.safetensors del repositorio original, que contiene datos de calibración para vLLM y otros runtimes de GPU y que mlx-audio no utiliza.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de la conversión remite a la model card original para benchmarks y detalles de entrenamiento. La innovación técnica destacable de esta versión es la propia cuantización MLX: el puerto usa decodificación voraz y secuencial, sin batching, sin beam search y sin API de alineación forzada independiente.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el parámetro `language="auto"`, aunque el puerto no informa de qué idioma se ha detectado.
- Dos modos de transcripción: literal (`verbatim`), que conserva muletillas y repeticiones, y limpio (`clean`), que las elimina.
- Marcas temporales a nivel de palabra mediante dos cabezas sobre el codificador, activables con `word_timestamps=True`.
- Segmentación automática de audio largo: los clips de más de 35 segundos se cortan en puntos de silencio y las marcas temporales se expresan respecto a la grabación completa.
- Procesamiento por lotes no disponible: la decodificación es voraz y secuencial.
- Sin soporte de beam search ni de API de alineación forzada independiente.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa audio de más de 35 segundos segmentándolo en silencios y devuelve marcas temporales por palabra, lo que permite generar actas con referencias de tiempo sin enviar el audio a la nube.
- Subtitulado automático multilingüe: con 14 idiomas y detección automática, se puede generar una primera capa de subtítulos con tiempos por palabra y revisarlos después manualmente, reduciendo el coste frente a la transcripción manual.
- Análisis de llamadas de atención al cliente: el modo literal conserva muletillas y repeticiones, útil para estudios de calidad lingüística, mientras que el modo limpio sirve para alimentar sistemas de análisis de sentimiento o resumen.
- Investigación lingüística y corpus orales: las marcas temporales por palabra y la fidelidad de 0,5 ms de diferencia media respecto a la referencia en float32 permiten alinear transcripciones con anotaciones fonéticas o prosódicas.
- Generación de accesibilidad en vídeo: transcripción de contenido audiovisual en un Mac para producir subtítulos en varios idiomas sin depender de servicios externos, con un pico de memoria de 2,7 GB.
- Prototipado rápido en Apple Silicon: investigadores que necesitan evaluar un ASR de 2,15 mil millones de parámetros en un portátil M4 Pro pueden ejecutarlo a 51 veces tiempo real con la instalación desde GitHub de mlx-audio.
- Preprocesado de datos para entrenamiento de modelos de lenguaje: transcripción masiva de audio en local con salida JSON que incluye tiempos por palabra, útil para construir datasets alineados.

## Benchmarks y rendimiento

La model card de la conversión incluye una comprobación de precisión sobre 28 clips FLEURS (2 por idioma) con la salida de referencia generada en float32 con transformers:

| Métrica | Este modelo (8 bits MLX) | Checkpoint bf16 sin convertir en mlx-audio |
|---|---|---|
| Transcripciones idénticas a la referencia de transformers | 51/56 | 51/56 |
| Error medio de caracteres frente a la referencia | 0,39 % | 0,27 % |
| Diferencia media de tiempo por palabra (palabras coincidentes) | 0,5 ms | 1,2 ms |
| Transcripciones idénticas frente al bf16 en mlx-audio | 54/56 | no aplica |
| Diferencia media de tiempo por palabra frente al bf16 en mlx-audio | 0,7 ms | no aplica |

La propia model card señala que la referencia se generó en float32 y que el mismo checkpoint en float32 dentro de mlx-audio coincide en 54 de 56 transcripciones, por lo que la mayor parte de las diferencias restantes provienen de la precisión bf16 y no del port. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER por idioma) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,7 GB de pico de memoria en un M4 Pro, según la model card.
- Tamaño en disco: 2,57 GB.
- GPU recomendadas: hardware Apple Silicon con soporte MLX; el dato de velocidad de 51 veces tiempo real corresponde a un M4 Pro.
- Compatibilidad con GPU consumer: el modelo está pensado para Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- Opciones de despliegue: mlx-audio instalado desde GitHub (el soporte se fusionó en el PR #1281 el 7 de diciembre de 2026 y aún no está en una release de PyPI). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 51 veces tiempo real en M4 Pro con marcas temporales activadas; sin datos de latencia absoluta por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Marcas temporales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 MLX 8bit (esta ficha) | 2,15 mil millones | 14 | Por palabra | Apache 2.0 | Hugging Face, mlx-audio desde GitHub |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,15 mil millones | 14 | Por palabra | Apache 2.0 | Hugging Face |
| Checkpoint bf16 sin convertir en mlx-audio | 2,15 mil millones | 14 | Por palabra | Apache 2.0 | Conversión manual con mlx-audio |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La decodificación es voraz y secuencial: no hay batching, beam search ni API de alineación forzada independiente, lo que limita el throughput en cargas de trabajo masivas.
- `language="auto"` detecta el idioma pero no informa de cuál se ha detectado, lo que complica la trazabilidad en pipelines multilingües.
- El audio se segmenta en fragmentos de 35 segundos cortados en puntos de silencio; la segmentación puede afectar a la coherencia en grabaciones con ruido de fondo continuo.
- Para clips de menos de 4 segundos se recomienda pasar el idioma explícitamente.
- El error medio de caracteres del 0,39 % frente a la referencia float32 se midió sobre 56 transcripciones de 28 clips FLEURS; no hay datos de WER por idioma ni sobre dominios ruidosos o con acento marcado.
- Las diferencias restantes frente a la referencia se concentran en puntuación y en algunas palabras modificadas, según la model card.
- No se documentan sesgos conocidos del modelo en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original en CohereLabs/cohere-transcribe-2.0.
- El soporte en mlx-audio no está en una release de PyPI; es necesario instalar desde el repositorio de GitHub, lo que introduce riesgo de cambios en la API.
- El fichero fp8_scales.safetensors del repositorio original no se incluye en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cguldogan/cohere-transcribe-2.0-MLX-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- PR de soporte de Cohere Transcribe 2 en mlx-audio: https://github.com/Blaizzy/mlx-audio/pull/1281
- Commit de conversión: https://github.com/Blaizzy/mlx-audio/commit/41fef3e98702bf59c75f2994a6227afdffefa62d
