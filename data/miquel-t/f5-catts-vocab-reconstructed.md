# miquel-t/F5-CaTTS-vocab-reconstructed

## Resumen

F5-CaTTS-vocab-reconstructed es un artefacto auxiliar, no un modelo de pesos, publicado por el usuario miquel-t para hacer utilizable el modelo de síntesis de voz BSC-LT/F5-CaTTS del Barcelona Supercomputing Center. El repositorio contiene un fichero `vocab.txt` reconstruido de forma no oficial para el tokenizador de caracteres de F5-TTS (126 símbolos), que el repositorio original de BSC no incluía. Sin ese vocabulario, los checkpoints `Base_v1` y `Small` de F5-CaTTS producen habla ininteligible en catalán.

El problema que resuelve es puramente de tokenización: F5-TTS usa un tokenizador `char` con 126 posiciones, y la correspondencia índice-símbolo debe coincidir exactamente con la usada durante el entrenamiento. El autor reconstruyó parte del mapa mediante búsqueda sobre audio generado con puntuación de Whisper y sondeo de vocales, y rellenó las posiciones no identificadas con marcadores de uso privado (`U+E000+index`) para que nunca se activen.

El propio autor marca el repositorio como obsoleto el 14 de diciembre de 2026: BSC ya ha publicado el `vocab.txt` oficial en `Base_v1/vocab.txt` y `Small/vocab.txt` dentro de BSC-LT/F5-CaTTS. Además, la reconstrucción contenía errores (el apóstrofo desplazado una posición y ausencia de `·`, dígitos y `« »`). Su valor actual es documental e histórico, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: fichero de vocabulario para el tokenizador de caracteres de F5-TTS (modelo base BSC-LT/F5-CaTTS) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador de caracteres, 126 símbolos) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Catalán (ca) |
| Licencia | openrail |
| Formato de pesos | No aplica: fichero de texto plano `vocab.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Su contenido es un `vocab.txt` de 126 entradas que debe alinearse con el tokenizador `char` de F5-TTS empleado por BSC-LT/F5-CaTTS. El autor reconstruyó el mapa índice-símbolo con tres técnicas: búsqueda sobre audio generado evaluado con Whisper (para espacio y letras minúsculas), medición de la longitud de pausa producida por cada signo de puntuación, y sondeo de vocales combinado con el orden Unicode para mayúsculas y caracteres acentuados.

El mapeo identificado cubre: índice 0 como espacio; 1–8 y 19 como `! " ' ( ) , - .` y `?`; 20–45 como `A`–`Z`; 46–71 como `a`–`z`; 77–88 como `À Á Ç È É Í Ï Ñ Ò Ó Ú Ü`; y 89–110 como `à á â ã ä ç è é ê ë í î ï ñ ò ó ô ö ù ú û ü`. Las posiciones 9–18, 72–76 y 111–125 no se identificaron y se rellenaron con marcadores de uso privado para evitar activaciones accidentales; probablemente corresponden a dígitos, `·`, `« »`, `¡ ¿` y comillas o guiones tipográficos. La model card advierte además de que el `infer_batch_process` original de F5-TTS aplica una conversión de caracteres a Pinyin que corrompe texto catalán (por ejemplo `l·l` y `r`), y remite a la discusión #1 del repositorio de BSC.

## Capacidades

- Proporciona el vocabulario necesario para que los checkpoints `Base_v1` y `Small` de BSC-LT/F5-CaTTS generen habla catalana inteligible.
- Compatible con la CLI `f5-tts_infer-cli` y con la API Python `F5TTS(model=..., ckpt_file=..., vocab_file=...)`.
- Soporta los modelos `F5TTS_v1_Base` y `F5TTS_Small` según el checkpoint empleado.
- Cubre letras mayúsculas y minúsculas, vocales acentuadas catalanas, `ç` y puntuación básica.
- No cubre dígitos, `·` (ela geminada), `« »`, `¡ ¿` ni signos tipográficos, que quedan desactivados.
- No incluye capacidades de tool calling, agentes, visión ni audio más allá de la síntesis de voz del modelo base.

## Casos de uso

- Evaluación del modelo base en catalán: permite ejecutar los checkpoints de BSC-LT/F5-CaTTS antes de la publicación del vocabulario oficial y comparar la calidad del habla generada con la referencia.
- Reproducción de experimentos: útil para replicar inferencias documentadas en la discusión #1 del repositorio de BSC y verificar el impacto del tokenizador en la inteligibilidad.
- Referencia histórica de ingeniería inversa: sirve como caso documentado de reconstrucción de un vocabulario `char` mediante puntuación con Whisper y sondeo de vocales.
- Integración en pipelines de TTS catalán en fase de prototipo: con las limitaciones de escribir números en palabras y sustituir `:` y `;` por comas, permite generar locuciones de prueba en entornos de desarrollo.
- Análisis de errores de tokenización: el mapeo parcial permite diagnosticar por qué ciertos caracteres catalanes degradan la salida del modelo base.
- Formación y documentación técnica: ejemplo práctico de por qué un tokenizador mal alineado invalida pesos correctamente entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta observaciones cualitativas: generar el párrafo completo en una sola llamada suena mejor que frase a frase, los fragmentos muy cortos pueden romperse o repetirse, y un valor de `speed` inferior a 1.0 tiende a provocar repetición de las últimas palabras.

## Requisitos de hardware

- VRAM: no disponible en la información proporcionada; depende del checkpoint de F5-CaTTS que se cargue (`Base_v1` o `Small`), no del fichero `vocab.txt`.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; el fichero de vocabulario no consume memoria de GPU por sí mismo.
- Despliegue: `f5-tts_infer-cli` y la librería Python `f5-tts`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | miquel-t/F5-CaTTS-vocab-reconstructed | BSC-LT/F5-CaTTS (vocab oficial) |
|---|---|---|
| Tipo de artefacto | `vocab.txt` reconstruido, no oficial | `vocab.txt` oficial en `Base_v1/` y `Small/` |
| Estado | Obsoleto desde el 14 de diciembre de 2026 | Activo y recomendado |
| Cobertura de símbolos | Parcial; apóstrofo desplazado, faltan `·`, dígitos y `« »` | Completa según el autor original |
| Licencia | openrail | No disponible en la información proporcionada |
| Uso recomendado | Referencia histórica | Producción y evaluación |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Repositorio explícitamente obsoleto: el autor recomienda usar el `vocab.txt` oficial de BSC-LT/F5-CaTTS.
- Errores conocidos en la reconstrucción: el apóstrofo está desplazado una posición y faltan `·`, dígitos y `« »`.
- Posiciones 9–18, 72–76 y 111–125 sin identificar, rellenas con marcadores de uso privado; cualquier carácter que caiga ahí no se procesa correctamente.
- El `infer_batch_process` original de F5-TTS aplica una conversión a Pinyin que corrompe texto catalán (`l·l`, `r`), según advierte BSC.
- Recomendaciones de uso del autor: escribir los números en palabras, sustituir `:` y `;` por comas y evitar `speed` menor que 1.0.
- Licencia openrail: conviene revisar sus condiciones antes de uso comercial, aunque el modelo base tiene su propia licencia.
- Riesgo de alucinación no aplica a un fichero de vocabulario, pero sí al modelo base F5-CaTTS en forma de artefactos de audio y repeticiones.
- Sin datos de benchmarks, latencia ni requisitos de hardware en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/miquel-t/F5-CaTTS-vocab-reconstructed
- Modelo base: https://huggingface.co/BSC-LT/F5-CaTTS
- Discusión #1 del modelo base (contexto del vocabulario ausente): https://huggingface.co/BSC-LT/F5-CaTTS/discussions/1
