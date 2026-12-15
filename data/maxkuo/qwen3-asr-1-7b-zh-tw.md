# Maxkuo/Qwen3-ASR-1.7B-zh-TW

## Resumen

Qwen3-ASR-1.7B-zh-TW es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario Maxkuo, especializado en mandarín de Taiwán (Taiwan Mandarin) y en cambio de código mandarín-inglés (code-switching). El modelo parte de los pesos de Qwen3-ASR-1.7B, un modelo de 1.700 millones de parámetros de la familia Qwen3 orientado a ASR, y se ha adaptado mediante LoRA, cuyos pesos se fusionaron de vuelta en los pesos base, de modo que el tamaño, la arquitectura y la ruta de inferencia son idénticos a los del modelo original y funciona como reemplazo directo en vLLM o qwen-asr.

La relevancia de este modelo radica en que cubre un nicho específico: la transcripción de habla taiwanesa con vocabulario y expresiones propias de Taiwán, incluyendo la mezcla de términos en inglés muy habitual en contextos académicos y profesionales taiwaneses. La revisión del 15 de diciembre de 2026 corrige un problema grave de la revisión anterior: la generación de frases inventadas ante silencios, ruido de sala o toses, reduciendo la tasa de invención del 59,5 % al 0 % en silencios reales, del 21 % al 0 % en ruidos sintéticos y del 97 % al 2 % en toses, sin degradar la precisión en transcripción.

El modelo está publicado con licencia CC-BY-SA-4.0 y soporta los idiomas chino (tradicional, variante taiwanesa) e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base Qwen/Qwen3-ASR-1.7B), ajuste fino mediante LoRA fusionado en los pesos base |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base; no verificado en la información proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; se menciona fp8 (cuantización online en vLLM) y conversión MLX 8-bit en las evaluaciones |
| Idiomas soportados | Chino (zh, mandarín de Taiwán, caracteres tradicionales) e inglés (en); soporta code-switching mandarín-inglés |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla de la familia Qwen3 con 1.700 millones de parámetros. El ajuste se realizó mediante LoRA y posteriormente los pesos LoRA se fusionaron en los pesos base, por lo que la arquitectura y la ruta de inferencia son idénticas a las del modelo original. No se dispone de información detallada sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, etc.) en la información proporcionada.

El entrenamiento se realizó sobre una mezcla de conjuntos de datos orientados al mandarín de Taiwán y al code-switching: JacobLinCool/common_voice_19_0_zh-TW, ky552/ML2021_ASR_ST, CAiRE/ASCEND, JacobLinCool/TaiMECS, urarik/common_voice_16-zh-CN y adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample. La revisión del 15 de diciembre de 2026 añadió clips sin habla con objetivos vacíos, incluyendo 1.107 silencios reales extraídos de los corpus de entrenamiento, aproximadamente la mitad etiquetados como `language Chinese` y la otra mitad como `language None`, para evitar la generación de frases inventadas ante silencios y ruido. No se indica el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en mandarín de Taiwán con caracteres tradicionales.
- Transcripción de habla con code-switching mandarín-inglés, habitual en contextos académicos y profesionales taiwaneses.
- Manejo robusto de silencios, ruido de sala, toses y ruidos domésticos sin generar frases inventadas (0 % de invención en silencios reales en la revisión actual).
- Transcripción de audio de baja intensidad: con todas las locuciones escaladas a −40 dBFS más ruido blanco a −62 dBFS, ninguna locución silenciosa salió vacía.
- Soporte de inferencia mediante vLLM y qwen-asr, así como conversión MLX 8-bit para Mac (mlx-qwen3-asr).
- No se mencionan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento (thinking mode) en la información proporcionada.

## Casos de uso

- Transcripción de clases y conferencias universitarias en Taiwán: el modelo está evaluado específicamente en el conjunto NTUML2021 (2.000 locuciones de clases con términos en inglés), donde obtiene un CER del 5,41 %, adecuado para generar actas o apuntes automáticos de asignaturas impartidas en mandarín con terminología técnica en inglés.
- Subtitulado de sesiones parlamentarias: el modelo fue evaluado en el conjunto Legislative Yuan IVOD (947 locuciones) con un CER del 5,82 %, lo que lo hace apto para la transcripción y el archivado de intervenciones legislativas en Taiwán.
- Atención al cliente en mandarín taiwanés: su capacidad para manejar code-switching mandarín-inglés permite transcribir conversaciones de soporte donde el cliente mezcla términos técnicos en inglés con mandarín, algo frecuente en el sector tecnológico taiwanés.
- Reuniones y actas automáticas: el modelo obtuvo un CER medio del 23,33 % en cuatro sesiones de reuniones (AliMeeting ×3, AISHELL-4 ×1), lo que lo hace utilizable para la transcripción de reuniones internas con revisión posterior, aunque con margen de mejora.
- Dictado y notas de voz en dispositivos personales: la revisión actual elimina la generación de frases inventadas ante silencios y ruido doméstico (0 % en 20 grabaciones domésticas de cinco segundos con teclado, movimiento y respiración), lo que lo hace adecuado para aplicaciones de dictado donde el usuario pausa o hay ruido ambiental.
- Procesamiento de audio de baja calidad o volumen bajo: con locuciones escaladas a −40 dBFS y ruido blanco añadido, el modelo mantiene CER de 4,42 / 7,29 / 8,85 en Common Voice / NTUML2021 / ASCEND, lo que permite su uso en grabaciones de campo con micrófonos de baja calidad.
- Evaluación de contenido en inglés: el modelo obtiene un WER medio del 14,47 % en 2.513 frases en inglés, lo que lo hace apto para transcripción de contenido en inglés dentro de flujos bilingües.

## Benchmarks y rendimiento

Los resultados se presentan como tasas de error en porcentaje (menor es mejor): CER para chino y WER para inglés. Todos los modelos se sirvieron con la misma build de vLLM con decodificación greedy y la misma normalización (puntuación y mayúsculas ignoradas, numerales chinos normalizados, simplificado convertido a tradicional).

### Frente a otros modelos de mandarín de Taiwán

| Conjunto de prueba | Locuciones | TEA-ASR-1.1 | Breeze-ASR-25 | Este modelo | vs TEA-ASR-1.1 (IC 95 %) | vs Breeze-ASR-25 (IC 95 %) |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,62 | 7,09 | **3,17** | −0,45 (−0,63 a −0,29) | −3,92 (−4,39 a −3,46) |
| NTUML2021 lectures (mandarín + términos en inglés) | 2.000 | 6,42 | 8,66 | **5,41** | −1,00 (−1,32 a −0,68) | −3,24 (−6,68 a −1,33) |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 947 | 6,69 | **5,50** | 5,82 | −0,87 (−1,35 a −0,41) | +0,32 (+0,06 a +0,59) |
| ASCEND test (code-switching) | 439 | 9,57 | 17,17 | **8,34** | −1,23 (−1,95 a −0,56) | −8,83 (−10,30 a −7,56) |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 4,97 | 10,72 | **3,93** | −1,04 (−1,33 a −0,77) | −6,78 (−7,30 a −6,31) |
| Reuniones, 4 sesiones (AliMeeting ×3, AISHELL-4 ×1), CER medio | — | 30,29 | 30,80 | **23,33** | — | — |
| Frases en inglés, media de 3 conjuntos | 2.513 | 26,27 | 21,65 | **14,47** | — | — |

### Frente al modelo base Qwen3-ASR-1.7B

Ambos servidos con cuantización online fp8.

| Conjunto de prueba | Locuciones | Qwen3-ASR-1.7B | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,75 | **3,17** | −0,58 (−0,77 a −0,40) |
| NTUML2021 lectures | 2.000 | 8,87 | **5,46** | −3,41 (−3,85 a −2,97) |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 947 | 5,85 | 5,80 | −0,06 (−0,20 a +0,07) |
| ASCEND test (code-switching) | 439 | 10,13 | **8,44** | −1,69 (−2,55 a −… ) |

### Tasa de invención de frases ante audio sin habla

| Prueba | Revisión anterior | Revisión actual |
|---|---|---|
| 153 silencios reales de Common Voice | 91 frases inventadas (59,5 %, vLLM fp8) | **0** (152 vacías, 1 sonido corto) |
| 5 grabaciones de dictado sin habla + 14 copias escaladas a −58…−37 dBFS | frases inventadas | **0** (toses como «咳.») |
| 20 grabaciones domésticas de 5 s (sala silenciosa, teclado, movimiento, respiración) | no medido | **0** |

En el servidor con vLLM fp8, las frases inventadas bajaron del 59,5 % al 0 % en los 153 silencios reales, del 21 % al 0 % en 300 ruidos sintéticos modulados no vistos en entrenamiento, y del 97 % al 2 % en 100 toses; el modelo base Qwen3-ASR-1.7B inventa una frase en el 30,7 %, 27 % y 8 % de esos casos respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 9,4 GB, lo que sugiere pesos en BF16 de aproximadamente 3,4 GB para 1.700 millones de parámetros, pero la información no confirma el desglose.
- GPU recomendadas: no disponible en la información proporcionada. El modelo se ha servido con vLLM en fp8 en el servidor del autor y se ha convertido a MLX 8-bit para Mac (mlx-qwen3-asr 0.4.4).
- Cabe en GPU de consumo: no confirmado en la información proporcionada; por tamaño (1,7 mil millones de parámetros) es plausible en GPU de consumo con cuantización, pero no se aporta dato verificado.
- Opciones de despliegue: vLLM, qwen-asr, mlx-qwen3-asr (conversión MLX 8-bit en Mac).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW (este modelo) | 1,7 mil millones | No disponible | CER 3,17 en Common Voice 19 zh-TW; 5,41 en NTUML2021; 8,34 en ASCEND; WER 14,47 en inglés | CC-BY-SA-4.0 | Hugging Face (Maxkuo/Qwen3-ASR-1.7B-zh-TW) |
| TEA-ASR-1.1 | Basado en Qwen3-ASR-1.7B (1,7 mil millones) | No disponible | CER 3,62 en Common Voice 19 zh-TW; 6,42 en NTUML2021; 9,57 en ASCEND; WER 26,27 en inglés | No disponible | Hugging Face (JacobLinCool/TEA-ASR-1.1) |
| Breeze-ASR-25 | 1,5 mil millones (Whisper large-v2) | No disponible | CER 7,09 en Common Voice 19 zh-TW; 8,66 en NTUML2021; 17,17 en ASCEND; WER 21,65 en inglés; 5,50 en Legislative Yuan IVOD | No disponible | Hugging Face (MediaTek-Research/Breeze-ASR-25) |
| Qwen3-ASR-1.7B (base) | 1,7 mil millones | No disponible | CER 3,75 en Common Voice 19 zh-TW; 8,87 en NTUML2021; 10,13 en ASCEND | No disponible en la información proporcionada | Hugging Face (Qwen/Qwen3-ASR-1.7B) |

Este modelo supera a TEA-ASR-1.1 en todos los conjuntos evaluados, principalmente porque no olvida: TEA-ASR-1.1 regresiona frente al modelo base en mandarín continental y reuniones (+6,8 puntos) y cae en bucles de repetición en audio de reuniones en inglés. Breeze-ASR-25 sigue siendo aproximadamente 0,3 puntos mejor en discurso legislativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, más allá del enfoque en mandarín de Taiwán y code-switching mandarín-inglés.
- Riesgo de alucinación: la revisión anterior generaba frases inventadas ante silencios, ruido y toses (59,5 % en silencios reales); la revisión actual lo reduce al 0 % en silencios reales, 0 % en ruidos sintéticos y 2 % en toses, pero persiste un 2 % en toses.
- Limitaciones de contexto o idioma: el modelo está especializado en mandarín de Taiwán y code-switching mandarín-inglés; no se documenta su rendimiento en otros dialectos chinos ni en otros idiomas distintos del chino y el inglés.
- Restricciones de licencia: CC-BY-SA-4.0, lo que implica obligación de atribución y de compartir bajo la misma licencia las obras derivadas; para uso comercial debe revisarse el cumplimiento de estas condiciones.
- Caveats para producción: el modelo base Qwen3-ASR-1.7B no está verificado en cuanto a parámetros en la información proporcionada; el rendimiento en reuniones (CER medio 23,33 %) es notablemente peor que en otros conjuntos, por lo que en producción conviene revisión humana en ese escenario; el modelo se ha evaluado con decodificación greedy y normalización específica, lo que puede afectar a la comparabilidad con otros pipelines.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- TEA-ASR-1.1: https://huggingface.co/JacobLinCool/TEA-ASR-1.1
- Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Conjunto de datos JacobLinCool/common_voice_19_0_zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Conjunto de datos ky552/ML2021_ASR_ST: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
- Conjunto de datos CAiRE/ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Conjunto de datos JacobLinCool/TaiMECS: https://huggingface.co/datasets/JacobLinCool/TaiMECS
- Conjunto de datos urarik/common_voice_16-zh-CN: https://huggingface.co/datasets/urarik/common_voice_16-zh-CN
- Conjunto de datos adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample
