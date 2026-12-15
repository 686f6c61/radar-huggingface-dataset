# Maxkuo/Qwen3-ASR-0.6B-zh-TW

## Resumen

Qwen3-ASR-0.6B-zh-TW es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario Maxkuo, especializado en mandarín de Taiwán y en code-switching mandarín-inglés. El autor entrenó un adaptador LoRA y lo fusionó de vuelta en los pesos base, de modo que el tamaño, la arquitectura y la ruta de inferencia son idénticos a los del modelo original: es un reemplazo directo en cualquier entorno donde ya se ejecute Qwen3-ASR-0.6B (vLLM, qwen-asr).

La revisión del 15 de diciembre de 2026 corrige un problema grave de la versión anterior: la generación de frases inventadas ante silencios, ruido de sala o toses. Para ello se añadieron clips sin habla con objetivos vacíos, incluidos 1.107 silencios reales extraídos de los corpus de entrenamiento, etiquetados aproximadamente la mitad como `language Chinese` y la otra mitad como `language None`. El resultado medido es una reducción de frases inventadas del 67 % al 0 % en 153 silencios reales, sin degradación apreciable de la precisión.

El modelo es relevante para desarrolladores que necesiten transcripción precisa de audio en mandarín taiwanés y audio con mezcla de inglés, con un modelo de 0,6B parámetros que cabe en hardware modesto y que se distribuye con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo de reconocimiento automático del habla basado en la familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 0,6B (según el nombre del modelo base; alcance del recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (usado en el servidor del autor con vLLM), 8-bit MLX (usado en evaluación en Mac), BF16 (usado para el modelo comparativo Breeze-ASR-25) |
| Idiomas soportados | zh (mandarín de Taiwán, chino tradicional), en |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-ASR-0.6B |
| Metodo de ajuste | LoRA fusionado en los pesos base |
| Tamano del repo | 3,8 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un modelo de reconocimiento automático del habla de 0,6B parámetros de la familia Qwen3. El ajuste se realizó mediante LoRA y se fusionó posteriormente en los pesos base, por lo que la arquitectura y el tamaño finales coinciden exactamente con los del modelo original. Los datos de entrenamiento provienen de seis conjuntos: JacobLinCool/common_voice_19_0_zh-TW, ky552/ML2021_ASR_ST, CAiRE/ASCEND, JacobLinCool/TaiMECS, urarik/common_voice_16-zh-CN y adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample.

La innovación técnica destacable de la revisión de diciembre de 2026 es el tratamiento del silencio y el ruido. El autor identificó dos causas de las frases inventadas: (1) el audio de entrenamiento contenía alrededor de un segundo de ruido de sala real antes y después de cada enunciado, mientras el objetivo era la frase completa, de modo que el modelo aprendió que ese ruido va seguido de habla; y (2) ninguno de los objetivos de entrenamiento estaba vacío tras `language Chinese`, por lo que una vez que el modelo juzgaba el audio como chino no tenía forma de detenerse. La corrección añadió clips sin habla con objetivos vacíos (1.107 silencios reales, aproximadamente la mitad etiquetados como `language Chinese` y la otra mitad como `language None`). El autor indica que cualquiera de las dos correcciones por separado no era suficiente.

## Capacidades

- Reconocimiento automático del habla (ASR) en mandarín de Taiwán y chino tradicional.
- Transcripción de audio con code-switching mandarín-inglés.
- Transcripción de inglés (evaluado en tres conjuntos de frases en inglés).
- Manejo robusto de silencios, ruido de sala y toses: en la revisión actual no genera frases inventadas ante audio sin habla (0 % en 153 silencios reales, 0 % en 20 grabaciones domésticas de cinco segundos, 2 % en 100 toses).
- Detección de habla silenciosa: con todos los enunciados escalados a −40 dBFS más ruido blanco a −62 dBFS, solo 1 de 1.239 enunciados silenciosos salió vacío.
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la transcripción, ni modo de razonamiento (thinking mode).

## Casos de uso

- Transcripción de reuniones y clases en mandarín taiwanés: el modelo obtiene un CER medio de 24,36 en cuatro sesiones de reuniones (AliMeeting ×3, AISHELL-4 ×1), frente a 31,46 de TEA-ASR-1.1-mini y 30,80 de Breeze-ASR-25, lo que lo hace adecuado para actas automáticas de reuniones con varios hablantes.
- Subtitulado de contenido audiovisual con mezcla de idiomas: en el conjunto ASCEND de code-switching obtiene un CER de 9,57 frente a 11,38 de TEA-ASR-1.1-mini y 17,17 de Breeze-ASR-25, lo que lo hace idóneo para vídeos donde se alterna mandarín e inglés.
- Transcripción de grabaciones domésticas y dictado: la revisión actual no inventa frases ante silencios ni ruido de sala (0 % en 20 grabaciones domésticas de cinco segundos con teclado, movimiento y respiración), por lo que es fiable en entornos no controlados.
- Procesamiento de audio de baja sonoridad: con enunciados a −40 dBFS más ruido blanco, el CER es de 5,66 / 6,99 / 10,18 en Common Voice / NTUML2021 / ASCEND, y solo 1 de 1.239 enunciados silenciosos salió vacío, lo que permite transcribir grabaciones con volumen bajo sin perder habla.
- Despliegue como reemplazo directo en infraestructura existente: al tener el mismo tamaño, arquitectura y ruta de inferencia que Qwen3-ASR-0.6B, puede sustituir al modelo base en servidores con vLLM o qwen-asr sin cambios de código.
- Evaluación de modelos ASR en mandarín taiwanés: el modelo sirve como referencia para comparar fine-tunes de la misma familia, con métricas publicadas en seis conjuntos (Common Voice 19 zh-TW, NTUML2021, Legislative Yuan IVOD, ASCEND, GigaSpeechBench Mandarin y reuniones).
- Transcripción de discursos legislativos: en el conjunto Legislative Yuan IVOD obtiene un CER de 6,82, aunque Breeze-ASR-25 es mejor en ese caso concreto (5,50), por lo que puede usarse como alternativa cuando se necesite un modelo más ligero.

## Benchmarks y rendimiento

Todos los modelos se sirvieron con la misma compilación de vLLM con decodificación greedy y se puntuaron con la misma normalización (puntuación y mayúsculas ignoradas, numerales chinos normalizados, simplificado convertido a tradicional). Las diferencias incluyen un intervalo de confianza del 95 % por bootstrap emparejado (2.000 remuestreos, agrupados por hablante o vídeo). Tasas de error en porcentaje (menor es mejor): CER para chino, WER para inglés.

Comparativa con otros modelos de mandarín taiwanés (TEA-ASR-1.1-mini y este modelo en fp8; Breeze-ASR-25 en BF16):

| Conjunto de prueba | Enunciados | TEA-ASR-1.1-mini | Breeze-ASR-25 | Este modelo | vs TEA-ASR-1.1-mini (IC 95 %) | vs Breeze-ASR-25 (IC 95 %) |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,51 | 7,09 | **4,46** | −1,05 (−1,27 a −0,82) | −2,63 (−3,06 a −2,20) |
| NTUML2021 lectures (mandarín de Taiwán + términos en inglés) | 2.000 | 8,72 | 8,66 | **5,78** | −2,94 (−5,82 a −1,32) | −2,88 (−6,34 a −0,96) |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 947 | 8,97 | **5,50** | 6,82 | −2,15 (−2,86 a −1,54) | +1,32 (+1,03 a +1,63) |
| ASCEND test (code-switching) | 439 | 11,38 | 17,17 | **9,57** | −1,82 (−2,73 a −1,01) | −7,60 (−9,10 a −6,21) |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 6,09 | 10,72 | **4,94** | −1,15 (−1,50 a −0,85) | −5,77 (−6,24 a −5,35) |
| Reuniones, 4 sesiones (AliMeeting ×3, AISHELL-4 ×1), CER medio | | 31,46 | 30,80 | **24,36** | | |
| Frases en inglés, media de 3 conjuntos | 2.513 | 22,06 | 21,65 | **16,96** | | |

Comparativa con el modelo base (ambos en fp8 con cuantización en línea):

| Conjunto de prueba | Enunciados | Qwen3-ASR-0.6B | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 5,78 | **4,46** | −1,32 (−1,55 a −1,11) |
| NTUML2021 lectures | 2.000 | 9, | | |

El dato de NTUML2021 frente al modelo base está truncado en la información proporcionada; no se dispone del valor completo.

Resultados de la corrección de silencios y ruido (medidos con la conversión MLX de 8 bits en un Mac, mlx-qwen3-asr 0.4.4, `language=None`; se cuenta como inventada una salida con más de dos caracteres distintos de sonidos como 嗯 o 咳):

| Prueba (ninguna contiene habla) | Revisión anterior | Esta revisión |
|---|---|---|
| 153 silencios reales extraídos de grabaciones de Common Voice antes y después de que hable el locutor | 103 inventaron una frase (67 %) | **0** (152 vacíos, 1 sonido corto) |
| 5 grabaciones de dictado sin habla que la revisión anterior convirtió en frases, más 14 copias de dos de ellas escaladas a −58…−37 dBFS | frases | **0** (las toses salen como 「咳。」) |
| 20 grabaciones domésticas de cinco segundos (sala silenciosa, teclado, movimiento, respiración) | 3 inventaron 「《大话西游》。」 | **0** |

En la misma evaluación muestreada en Mac que la model card de MLX (2.539 enunciados), la precisión no cambia: la media de mandarín de Taiwán y code-switching es +0,04 puntos frente a la revisión anterior (IC 95 % −0,21 a +0,28), e inglés −0,34. Con todos los enunciados escalados a −40 dBFS (más ruido blanco a −62 dBFS), el CER es 5,66 / 6,99 / 10,18 en Common Voice / NTUML2021 / ASCEND frente a 5,47 / 7,93 / 10,77 de la revisión anterior, y 1 de 1.239 enunciados silenciosos salió vacío. Una segunda semilla de entrenamiento dio los mismos resultados en no-habla y una precisión dentro de 0,08 puntos.

Servido con vLLM fp8 como en el servidor del autor y emparejado enunciado por enunciado con la revisión anterior, la media de mandarín de Taiwán, code-switching y reuniones es +0,01 puntos (IC 95 % −0,10 a +0,11; reuniones −0,02) e inglés −0,52 (−0,94 a −0,16). En el mismo servidor, las frases inventadas bajaron del 66 % al 0 % en los 153 silencios reales, del 57 % al 0 % en 300 ruidos modulados sintéticos que el modelo nunca vio en entrenamiento, y del 40 % al 2 % en 100 toses; el modelo base Qwen3-ASR-0.6B inventa una frase en el 6,5 %, 6,7 % y 9 % de ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repo es de 3,8 GB y el modelo tiene 0,6B parámetros; el autor lo sirve con vLLM en fp8 y lo evalúa con MLX de 8 bits en un Mac.
- GPU recomendadas: no disponibles. El autor menciona vLLM con fp8 en su servidor y MLX de 8 bits en un Mac (mlx-qwen3-asr 0.4.4), sin especificar modelos de GPU.
- Cabe en GPU de consumo: no disponible de forma explícita; el hecho de que se ejecute con MLX de 8 bits en un Mac y que el repo ocupe 3,8 GB sugiere que es viable en hardware de consumo, pero no se proporcionan cifras de VRAM.
- Opciones de despliegue: vLLM (con cuantización fp8 en línea), qwen-asr, mlx-qwen3-asr (MLX de 8 bits en Mac). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW (este modelo) | 0,6B | no disponible | 4,46 Common Voice 19 zh-TW; 5,78 NTUML2021; 9,57 ASCEND; 24,36 reuniones; 16,96 inglés | CC-BY-SA-4.0 | Hugging Face (57 descargas, 0 likes) |
| TEA-ASR-1.1-mini | 0,6B (fine-tune de Qwen3-ASR-0.6B) | no disponible | 5,51 Common Voice 19 zh-TW; 8,72 NTUML2021; 11,38 ASCEND; 31,46 reuniones; 22,06 inglés | no disponible | Hugging Face (JacobLinCool/TEA-ASR-1.1-mini) |
| Breeze-ASR-25 | 1,5B (fine-tune de Whisper large-v2) | no disponible | 7,09 Common Voice 19 zh-TW; 8,66 NTUML2021; 17,17 ASCEND; 30,80 reuniones; 21,65 inglés; 5,50 Legislative Yuan IVOD | no disponible | Hugging Face (MediaTek-Research/Breeze-ASR-25) |
| Qwen3-ASR-0.6B (base) | 0,6B | no disponible | 5,78 Common Voice 19 zh-TW; inventa frases en el 6,5 % de silencios reales, 6,7 % de ruidos sintéticos y 9 % de toses | no disponible | Hugging Face (Qwen/Qwen3-ASR-0.6B) |

Este modelo supera a TEA-ASR-1.1-mini en todos los conjuntos evaluados, principalmente porque no olvida: según el autor, TEA-ASR-1.1-mini empeora frente al modelo base en mandarín continental y reuniones (+6,9 puntos) y entra en bucles de repetición en audio de reuniones en inglés. Breeze-ASR-25 sigue siendo aproximadamente 1,3 puntos mejor en discurso legislativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la revisión anterior generaba frases inventadas en el 67 % de los silencios reales; la revisión actual lo reduce al 0 % en silencios reales, 0 % en ruidos sintéticos no vistos y 2 % en toses, pero el riesgo no es cero (2 % en toses).
- Limitaciones de contexto o idioma: el modelo está especializado en mandarín de Taiwán y code-switching mandarín-inglés; no se documentan resultados para otros dialectos chinos ni para idiomas distintos de zh y en.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribución y compartir igual; para uso comercial hay que verificar el cumplimiento de la cláusula ShareAlike.
- Caveat para producción: el dato de NTUML2021 frente al modelo base está truncado en la información disponible; el modelo base tiene una licencia no especificada en los datos proporcionados, lo que conviene verificar antes de redistribuir.
- El alcance del recuento de parámetros no está verificado; no se deben inferir el tamaño de los pesos ni la VRAM a partir de él.
- No se mencionan soporte de tool calling, agentes, visión ni modo de razonamiento; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- TEA-ASR-1.1-mini: https://huggingface.co/JacobLinCool/TEA-ASR-1.1-mini
- Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Conjunto de datos JacobLinCool/common_voice_19_0_zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Conjunto de datos ky552/ML2021_ASR_ST: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
- Conjunto de datos CAiRE/ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Conjunto de datos JacobLinCool/TaiMECS: https://huggingface.co/datasets/JacobLinCool/TaiMECS
- Conjunto de datos urarik/common_voice_16-zh-CN: https://huggingface.co/datasets/urarik/common_voice_16-zh-CN
- Conjunto de datos adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample
