# Lucasgitguy-co/cohere-transcribe-2x2-nano

## Resumen
`Lucasgitguy-co/cohere-transcribe-2x2-nano` es un modelo de reconocimiento automático del habla (ASR) de 456 millones de parámetros derivado mediante fine-tuning de `CohereLabs/cohere-transcribe-2.0-nano`. Lo publica el usuario Lucasgitguy-co, un autor independiente sin relación con Cohere, y amplía la cobertura del modelo base de 14 a 16 idiomas añadiendo galés y suajili. Emplea arquitectura `cohere_asr_v2` con codificador y decodificador supervisado por secuencia, y mantiene capacidades del modelo original como marcas de tiempo a nivel de palabra, detección de idioma y modos de transcripción limpio y verbatim.

El modelo es relevante porque demuestra un caso de adaptación lingüística de bajo coste: todo el ajuste se completó en 14.293 pasos y 4,8 horas sobre dos GPU T4, con datos de Common Voice 17, FLEURS y YODAS. El resultado mejora de forma sustancial las cifras del modelo original en galés (de 103,7 % a 28,2 % de tasa de error de palabras en FLEURS) y en suajili (de 93,7 % a 16,9 %), aunque las tasas absolutas siguen siendo altas y el autor advierte de un deterioro medible en neerlandés, polaco, portugués y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (codificador-decodificador seq2seq para ASR) |
| Parametros totales | 456.018.823 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en fragmentos; la model card menciona `audio_chunk_index` sin cifras) |
| Tipos de cuantizacion | fp32 (safetensors), F16 y Q8_0 (GGUF), 8 bits (MLX) |
| Idiomas soportados | 16: ar, cy, de, el, en, es, fr, it, ja, ko, nl, pl, pt, sw, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,91 GB), GGUF (0,53 GB Q8_0, 0,94 GB F16), MLX 8-bit (0,56 GB) |

## Arquitectura y entrenamiento
El modelo parte de un fine-tuning completo de `CohereLabs/cohere-transcribe-2.0-nano`, con arquitectura `cohere_asr_v2` de tipo codificador-decodificador para reconocimiento de voz. Se entrenaron todos los pesos salvo las cabezas de temporización de palabras y las estadísticas de batch-norm. El ajuste requirió 14.293 pasos, completados en 4,8 horas sobre dos GPU Tesla T4 en Kaggle, y los pesos finales se guardaron con el 70 % del entrenamiento completado.

Los datos de ajuste combinan 24.395 fragmentos en galés y 102.438 en suajili procedentes de Common Voice 17, más 3.263 y 2.998 fragmentos respectivamente de FLEURS. Para los 14 idiomas originales se usaron 15.243 fragmentos de YODAS transcritos automáticamente con Cohere Transcribe 2 (2B), cuyas probabilidades a nivel de palabra también se emplearon como objetivo de entrenamiento. No se documenta el uso de RLHF ni DPO. La innovación destacable es operativa más que arquitectónica: el autor sostiene que las etiquetas de temporización de palabras se desplazan solo 5 ms de media frente al modelo original, medidos sobre 1.906 fronteras de palabra en clips de referencia de Cohere.

## Capacidades
- Transcripción de voz a texto en 16 idiomas (árabe, galés, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, suajili, vietnamita y chino).
- Marcas de tiempo a nivel de palabra, conservadas del modelo base con una deriva media de 5 ms.
- Detección automática de idioma.
- Dos modos de transcripción: limpio y verbatim, seleccionables mediante el parámetro `transcript_mode`.
- Soporte multilingüe en un único modelo, sin cambiar de checkpoint entre idiomas.
- Integración con la librería `transformers` (versión 5.27.1 o superior) mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes, visión ni audio en tiempo real.

## Casos de uso
- Indexación y búsqueda de archivos de audio en galés y suajili: con tasas de error en torno al 28 % en galés y del 16,9-23,8 % en suajili, el modelo sirve para generar transcripciones aproximadas y buscables en catálogos de voz donde no existía herramienta previa.
- Borradores de subtítulos para revisión humana: las marcas de tiempo a nivel de palabra y la baja deriva frente al original permiten segmentar subtítulos con alineación temporal fiable, aunque las tasas de error obligan a revisión antes de publicar.
- Investigación en tecnologías del habla de bajos recursos: es un punto de partida reproducible (14.293 pasos, dos T4) para quienes trabajan con galés o suajili y quieren comparar frente a los modelos Rumble del mismo autor.
- Transcripción en producción para los 14 idiomas del modelo base (inglés, español, francés, italiano, etc.), donde las tasas en FLEURS se sitúan entre el 2,2 % del italiano y el 11,3 % del árabe, con la salvedad del deterioro en neerlandés, polaco, portugués y vietnamita.
- Despliegue en portátiles con Apple silicon vía MLX 8-bit (0,56 GB de pesos, 1,9 GB de pico de memoria, hasta 41 segundos de audio por segundo de proceso en un MacBook Air M4).
- Despliegue en Windows y Linux con GGUF cuantizado Q8_0 (0,53 GB): 34 veces más rápido que fp32 en el benchmark del autor y con errores equivalentes o ligeramente mejores en las lenguas evaluadas.
- Pipelines de `transformers` en Python: el modelo acepta `language="cy"` o `"sw"` de forma directa con la versión adecuada de la librería, aunque el autor indica que `processor.decode(..., audio_chunk_index=...)` rechaza esos dos idiomas por la lista fija interna de la librería.

## Benchmarks y rendimiento

Tasa de error de palabras en porcentaje (tasa de error de caracteres en japonés, coreano y chino); menor es mejor.

| Prueba | Nano original | Rumble 2.1 | Rumble 2.2 | Rumble 2.3 | 2x2 Nano |
|---|---:|---:|---:|---:|---:|
| Galés, FLEURS | 103,7 | 38,2 | 36,4 | 33,4 | 28,2 |
| Galés, Common Voice | 106,3 | 56,0 | 38,3 | 34,0 | 28,5 |
| Suajili, FLEURS | 93,7 | 26,6 | 28,4 | 30,8 | 16,9 |
| Suajili, Common Voice | 111,1 | 47,5 | 42,6 | 44,8 | 23,8 |

Resultados del modelo en los 14 idiomas originales sobre 300 clips de FLEURS por idioma:

| Idioma | Nano original | 2x2 Nano | Cambio (intervalo 95 %) | Veredicto |
|---|---:|---:|---:|---|
| Arabe | 11,1 | 11,3 | -0,4 a +0,6 | sin cambio claro |
| Chino | 9,2 | 9,6 | -0,1 a +0,8 | sin cambio claro |
| Neerlandes | 5,6 | 6,0 | +0,1 a +0,8 | peor |
| Ingles | 4,8 | 5,0 | -0,0 a +0,5 | sin cambio claro |
| Frances | 4,8 | 4,9 | -0,3 a +0,5 | sin cambio claro |
| Aleman | 4,0 | 4,3 | -0,1 a +0,7 | sin cambio claro |
| Griego | 8,0 | 8,5 | -0,0 a +0,9 | sin cambio claro |
| Italiano | 2,1 | 2,2 | -0,1 a +0,4 | sin cambio claro |
| Japones | 4,2 | 4,3 | -0,3 a +0,5 | sin cambio claro |
| Coreano | 5,1 | 4,9 | -0,4 a -0,0 | mejor |
| Polaco | 6,1 | 6,8 | +0,1 a +1,3 | peor |
| Portugues | 3,9 | 4,3 | +0,2 a +0,7 | peor |
| Espanol | 3,3 | 3,5 | -0,2 a +0,4 | sin cambio claro |
| Vietnamita | 5,2 | 5,5 | +0,1 a +0,7 | peor |

En 200 clips de Common Voice por idioma el deterioro es mayor: neerlandés de 2,9 a 4,9, vietnamita de 8,6 a 11,6, polaco de 6,8 a 7,9 y griego de 14,2 a 14,9.

Comparativa de compilaciones (error en porcentaje sobre 20 clips de FLEURS por idioma, un clip cada vez, en MacBook Air M4):

| Compilacion | Gales | Suajili | F16/8-bit... Neerlandes | Ingles | Polaco | Griego | Velocidad | Memoria |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Safetensors, fp32 | 24,0 | 15,3 | 6,0 | 6,4 | 5,6 | 8,0 | 20x | 4,1 GB |
| GGUF F16 | 24,2 | 14,9 | 6,0 | 6,4 | 5,6 | 8,0 | 31x | 1,5 GB |
| GGUF Q8_0 | 23,8 | 14,9 | 6,0 | 6,4 | 5,1 | 8,0 | 34x | 1,5 GB |
| MLX 8-bit | 24,4 | 16,1 | 6,2 | 6,4 | 5,6 | 8,2 | 41x | 1,9 GB |

La velocidad se expresa en segundos de audio procesados por segundo de trabajo.

## Requisitos de hardware
- VRAM o memoria estimada: 4,1 GB en fp32 (safetensors), 1,5 GB con GGUF F16 o Q8_0 y 1,9 GB con MLX 8-bit, según las mediciones del autor en un MacBook Air M4. La memoria indicada corresponde al pico del proceso y excluye la memoria de una GPU dedicada separada.
- Cabe en GPU de consumo: sí, con 1,5-4,1 GB de memoria basta para tarjetas como RTX 3060, RTX 4060 o superiores.
- GPU de datacenter: el autor entrenó sobre dos Tesla T4, lo que da una referencia directa de que el modelo se maneja en hardware modesto; funciona en A100 y H100 sin problemas, aunque no aportan ventaja frente a una T4 para este tamaño.
- Opciones de despliegue: `transformers` 5.27.1 o superior con safetensors; llama.cpp y cualquier runtime GGUF; MLX en Mac con Apple silicon; `endpoints` compatibles según los tags del repositorio.
- Rendimiento: 20x sobre fp32 en safetensors, 31x con GGUF F16, 34x con GGUF Q8_0 y 41x con MLX 8-bit, medido en segundos de audio por segundo de proceso en un MacBook Air M4. GGUF y MLX intercambiaron posiciones entre ejecuciones, por lo que el autor los considera igual de rápidos en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cohere-transcribe-2x2-nano` | 456 M | No disponible | 16 (añade cy y sw) | Apache 2.0 | Hugging Face, safetensors, GGUF, MLX |
| `CohereLabs/cohere-transcribe-2.0-nano` | No disponible (misma base de 456 M) | No disponible | 14 | Apache 2.0 | Hugging Face, safetensors |
| `Lucasgitguy-co/Rumble-2.1 / 2.2 / 2.3` | No disponible | No disponible | No disponible (evaluados en galés y suajili) | No disponible | Hugging Face |

En los datos del autor, `cohere-transcribe-2x2-nano` supera al Nano original en galés y suajili por amplio margen, mientras que en los 14 idiomas originales el Nano de Cohere es igual o mejor: el autor recomienda usar el modelo de Cohere si solo se necesitan los idiomas originales.

## Limitaciones y advertencias
- Tasas de error altas en los idiomas añadidos: en galés más de una palabra de cada cuatro es incorrecta; en suajili, aproximadamente una de cada seis en FLEURS y una de cada cuatro en Common Voice. Sirve para búsqueda o borradores, no para subtítulos sin revisión.
- Errores en números: la model card documenta un caso en el que «120» se transcribió como «170».
- Deterioro en los idiomas originales: neerlandés, polaco, portugués y vietnamita empeoran de 0,4 a 0,7 puntos en FLEURS; en Common Voice el deterioro es mayor (por ejemplo, neerlandés de 2,9 a 4,9). El autor fijó como criterio previo de aceptación que ningún idioma original empeorase de forma medible, y ese criterio no se cumple.
- Compatibilidad de librería: requiere `transformers` 5.27.1 o superior, y `processor.decode(..., audio_chunk_index=...)` rechaza `cy` y `sw` por la lista fija de idiomas de la librería, obligando a un paso manual de decodificación.
- Contexto y longitud de audio: no se documenta la ventana máxima ni el comportamiento con audios largos; la API sugiere procesamiento por fragmentos, con un campo `audio_chunk_index` que debe eliminarse antes de la generación.
- Sesgos y datos de entrenamiento: los datos provienen de Common Voice 17, FLEURS y transcripciones automáticas de Cohere Transcribe 2, con lo que los errores del modelo de 2B se transfieren como etiquetas ruidosas en los 14 idiomas originales.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor advierte expresamente de que esta versión modificada no está hecha, revisada ni soportada por Cohere.
- Estado de entrenamiento: los pesos finales se guardaron con el 70 % del entrenamiento completado, no con el 100 %.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere Transcribe 2 (2B, usado para transcribir YODAS): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Compilación GGUF: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF
- Compilación MLX: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX
- Modelos Rumble del mismo autor: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Dataset FLEURS: `google/fleurs`
- Dataset Common Voice 17: `fixie-ai/common_voice_17_0`
- Dataset YODAS: `espnet/yodas2.1`
