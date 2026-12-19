# Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8

## Resumen
Qwen3-ASR-1.7B-zh-TW-mlx-q8 es una conversión a 8 bits en formato MLX del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR-1.7B orientado a mandarín de Taiwán y a la alternancia de código mandarín-inglés. Lo publica el usuario Maxkuo y está pensado para ejecutarse en Apple Silicon mediante la librería mlx-qwen3-asr. El modelo resuelve la transcripción de audio en entornos locales de Mac, con un tamaño de 2,17 GB, y es un reemplazo directo del modelo base en el mismo formato (Maxkuo/Qwen3-ASR-1.7B-mlx-q8).

La relevancia de esta versión radica en que reduce la tasa de error frente al modelo base en mandarín de Taiwán y en audio con alternancia de código: de media, 1,94 puntos porcentuales menos (intervalo de confianza del 95 % de 1,40 a 2,49), con una velocidad prácticamente idéntica (mediana de 0,493 s frente a 0,470 s por enunciado). Además, la revisión del 15 de diciembre de 2026 corrige un problema grave de la revisión anterior: la generación de frases inventadas ante silencios y ruido, que ahora se reduce a cero en los conjuntos de prueba sin voz.

El modelo tiene 1.700 millones de parámetros, se distribuye en cuantización de 8 bits y soporta los idiomas chino (mandarín de Taiwán) e inglés, con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento automático de voz basado en la familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX q8); existe también versión GGUF para transcribe.cpp |
| Idiomas soportados | chino (mandarín de Taiwán, caracteres tradicionales) e inglés; alternancia de código mandarín-inglés |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | MLX (8 bits); GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento automático de voz de 1.700 millones de parámetros, y ha sido ajustado finamente por Maxkuo para mandarín de Taiwán, chino tradicional y alternancia de código mandarín-inglés. Esta versión concreta es una conversión a 8 bits en formato MLX del ajuste fino, realizada para su uso en Apple Silicon con la librería mlx-qwen3-asr. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La revisión del 15 de diciembre de 2026 introduce una corrección técnica destacable: la anterior revisión generaba frases inventadas ante silencios y ruido (por ejemplo, títulos de libros o frases como «臺灣的臺灣人。」). El autor identifica dos causas: el audio de entrenamiento incluía alrededor de un segundo de ruido real de sala antes y después de cada enunciado, mientras que el objetivo era la frase completa, de modo que el modelo aprendió que ese ruido precede a habla; y ninguno de los objetivos de entrenamiento estaba vacío tras la etiqueta `language Chinese`, por lo que el modelo no tenía forma de detenerse una vez clasificaba el audio como chino. La corrección añade clips sin habla con objetivos vacíos, incluidos 1.107 silencios reales extraídos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como `language Chinese` y la mitad como `language None`. Según el autor, cualquiera de las dos correcciones por separado no era suficiente.

## Capacidades
- Reconocimiento automático de voz (transcripción de audio a texto) en mandarín de Taiwán y en inglés.
- Manejo de alternancia de código mandarín-inglés, con mejoras notables en conjuntos de prueba con code-switching (por ejemplo, NTUML2021 code-switching: 8,53 % frente a 12,27 % del modelo base).
- Salida en caracteres chinos tradicionales, aunque el modelo puede producir caracteres simplificados en algunas entradas; el autor recomienda convertir con OpenCC (`s2tw`) si se necesita chino tradicional.
- Detección de silencios y ruido sin generar texto inventado tras la revisión de diciembre de 2026 (cero frases inventadas en 153 silencios reales, 20 grabaciones domésticas de cinco segundos y grabaciones de dictado sin habla).
- Procesamiento de audio de diversas condiciones: llamadas telefónicas, reuniones, audio de campo lejano y dictado con términos técnicos mezclados con inglés.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso
- Transcripción de reuniones y clases en mandarín de Taiwán: el modelo obtiene una tasa de error de caracteres del 4,60 % en las clases de NTUML2021 (frente al 6,15 % del base), lo que lo hace adecuado para actas automáticas de conferencias y grabaciones docentes.
- Subtitulado de vídeos con alternancia de código: en el conjunto ASCEND de code-switching logra un 8,52 % de error frente al 10,31 % del base, útil para contenido donde se mezcla mandarín e inglés.
- Dictado local en Mac: con 2,17 GB y una mediana de 0,493 s por enunciado de 3 a 10 s en un MacBook Air con Apple M5, es viable para dictado de voz en tiempo casi real sin conexión.
- Transcripción de audio telefónico y de campo lejano: el autor solicita ejemplos de este tipo de audio en la pestaña Community, lo que indica que el modelo está pensado para estas condiciones; su manejo de ruido y silencios (cero frases inventadas en 20 grabaciones domésticas) reduce el riesgo de texto espurio en llamadas.
- Procesamiento de grabaciones legislativas y administrativas: en el conjunto Legislative Yuan IVOD obtiene un 5,43 % de error (frente al 5,66 % del base), adecuado para transcripción de sesiones parlamentarias.
- Evaluación de reconocimiento en inglés: en frases en inglés (media de tres conjuntos, 600 enunciados) logra un 13,52 % de error frente al 14,42 % del base, útil para transcripción bilingüe en entornos de trabajo.
- Integración en pipelines locales de Apple Silicon: mediante mlx-qwen3-asr, puede sustituir directamente al modelo base en el mismo formato sin cambios de tamaño ni de velocidad apreciables.

## Benchmarks y rendimiento
Los resultados se midieron en un MacBook Air (Apple M5, 16 GB) con mlx 0.32.4 y mlx-qwen3-asr 0.4.4, `Session(dtype=float16)`, `transcribe(audio, language=None, context="")`. Son subconjuntos muestreados de los conjuntos de prueba de la model card del modelo de precisión completa, por lo que no son directamente comparables con ella. Las tasas de error están en porcentaje: tasa de error de caracteres para chino y tasa de error de palabras para inglés; se ignoran puntuación y mayúsculas, y los caracteres simplificados se convierten a tradicionales.

| Conjunto de prueba | Enunciados | Qwen3-ASR-1.7B (MLX 8-bit) | Este modelo | Diferencia |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 400 | 5,14 | 3,58 | −1,56 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 288 | 5,66 | 5,43 | −0,23 |
| NTUML2021 lectures, mandarín | 209 | 6,15 | 4,60 | −1,55 |
| NTUML2021 lectures, code-switching | 188 | 12,27 | 8,53 | −3,74 |
| ASCEND test (code-switching) | 439 | 10,31 | 8,52 | −1,79 |
| GigaSpeechBench mandarín | 400 | 3,94 | 4,00 | +0,06 |
| Frases en inglés, media de 3 conjuntos | 600 | 14,42 | 13,52 | −0,90 |

De media en mandarín de Taiwán (Common Voice, IVOD, NTUML mandarín) y code-switching (NTUML code-switching, ASCEND), la tasa de error es 1,94 puntos menor que la del modelo base (IC del 95 %: 1,40 a 2,49; mandarín de Taiwán −1,11, code-switching −2,77), y −0,07 frente a la revisión anterior del modelo (IC del 95 %: −0,34 a +0,16). En inglés es 0,90 menor que el base (IC del 95 %: −2,00 a +0,02, es decir, aproximadamente lo mismo). No se observan bucles de repetición.

Velocidad y frases de dictado se midieron en la revisión anterior (mismo tamaño y arquitectura): en el mismo Mac, con 100 enunciados ASCEND de 3 a 10 s, uno a uno y dos rondas intercaladas con el modelo base, la mediana es de 0,493 s frente a 0,470 s del base (1,05×). En 20 frases de estilo dictado leídas por un hablante (términos técnicos mezclados con inglés, 387 tokens), el base cometió 18 errores y este modelo 11.

Con los mismos enunciados, este formato queda a menos de 0,25 puntos del mismo modelo servido con vLLM fp8 en todos los conjuntos anteriores (la mayor diferencia es NTUML2021 mandarín, 0,25 menos aquí), por lo que se aplica la model card del modelo de precisión completa.

Resultados de la corrección de silencios y ruido (revisión del 2026-12-15):

| Prueba (ninguna contiene habla) | Revisión anterior | Esta revisión |
|---|---|---|
| 153 silencios reales extraídos de grabaciones de Common Voice antes y después de que hable el hablante | 91 inventaron una frase (59,5 %, medido con vLLM fp8) | 0 (152 vacías, 1 sonido corto) |
| 5 grabaciones de dictado sin habla que la revisión anterior convirtió en frases, más 14 copias de dos de ellas escaladas a −58…−37 dBFS | frases | 0 (las toses salen como 「咳。」) |
| 20 grabaciones domésticas de cinco segundos (habitación silenciosa, teclado, movimiento, respiración) | no medido | 0 |

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo pesa 2,17 GB en cuantización de 8 bits MLX; el repositorio completo ocupa 4,3 GB.
- GPU recomendadas: Apple Silicon (el autor midió en un MacBook Air con Apple M5 y 16 GB de memoria unificada). No hay datos de GPU NVIDIA o AMD para este formato MLX.
- Cabe en Apple Silicon con 16 GB de memoria unificada, como demuestra la medición del autor; no se dispone de datos para configuraciones con menos memoria.
- Opciones de despliegue: mlx-qwen3-asr en Apple Silicon (formato MLX 8 bits); para otras plataformas existe la versión GGUF para transcribe.cpp; el mismo modelo se ha servido con vLLM fp8 (según la model card, con resultados a menos de 0,25 puntos de diferencia).
- Latencia y throughput estimados: mediana de 0,493 s por enunciado de 3 a 10 s en un MacBook Air M5, en inferencia secuencial (frente a 0,470 s del modelo base). No se dispone de datos de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en mandarín de Taiwán / code-switching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-mlx-q8 (este modelo) | 1.700 millones | no disponible | Error medio 1,94 puntos menor que el base en mandarín de Taiwán y code-switching | CC-BY-SA-4.0 | Hugging Face (MLX 8 bits) |
| Maxkuo/Qwen3-ASR-1.7B-mlx-q8 (base en MLX 8 bits) | 1.700 millones | no disponible | Referencia de la comparación: Common Voice 19 zh-TW 5,14 %, NTUML code-switching 12,27 %, ASCEND 10,31 % | CC-BY-SA-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (precisión completa) | 1.700 millones | no disponible | Los conjuntos de prueba completos están en su model card; los resultados de esta versión son subconjuntos muestreados y no son directamente comparables | CC-BY-SA-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF | 1.700 millones | no disponible | Mismo modelo en formato GGUF para transcribe.cpp; no se han publicado números comparativos en la información disponible | CC-BY-SA-4.0 | Hugging Face |

## Limitaciones y advertencias
- Puede producir caracteres chinos simplificados en algunas entradas; el autor recomienda convertir con OpenCC (`s2tw`) si se requiere chino tradicional.
- En el conjunto GigaSpeechBench mandarín el modelo empeora ligeramente respecto al base (+0,06 puntos), por lo que la mejora no es uniforme en todos los dominios.
- En inglés la mejora no es estadísticamente concluyente (IC del 95 %: −2,00 a +0,02), es decir, el rendimiento es aproximadamente el mismo que el del base.
- La revisión anterior generaba frases inventadas ante silencios y ruido; aunque la revisión del 2026-12-15 lo corrige en las pruebas realizadas, conviene validar el comportamiento en condiciones de audio propias antes de producción.
- Los resultados de esta versión son subconjuntos muestreados de los conjuntos de prueba de la model card de precisión completa y no son directamente comparables con ella.
- La medición de velocidad corresponde a la revisión anterior (mismo tamaño y arquitectura), no a la revisión actual.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- No se dispone de información sobre sesgos, longitud de contexto ni rendimiento fuera de chino e inglés.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Modelo base (precisión completa): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Versión base en MLX 8 bits: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Todas las versiones: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW#which-version-to-use--選哪個版本
- Librería mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Pestaña de discusión (feedback de errores): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8/discussions
