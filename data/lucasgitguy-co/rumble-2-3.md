# Lucasgitguy-co/Rumble-2.3

## Resumen

Rumble-2.3 es un modelo de reconocimiento automático del habla (ASR) publicado por Lucasgitguy-co, obtenido a partir de Reson8/Rumble-2-Flash mediante la fusión de un LoRA entrenado para galés y suajili. El modelo tiene 508.631.552 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0, con variantes adicionales en GGUF, ONNX y OpenVINO.

El objetivo del ajuste es mejorar el rendimiento en galés y suajili sin degradar el resto de idiomas del modelo base. Para ello se emplearon datos de FLEURS y Common Voice 17.0 en esos dos idiomas, junto con un conjunto de "replay" de transcripciones generadas por el propio modelo base en 20 idiomas adicionales. El LoRA se fusionó a escala 0.5 (pesos finales = base + 0.5 × LoRA) para limitar la deriva en el resto de lenguas.

El autor marca explícitamente la compuerta de publicación como fallida (release gate FAILED): aunque Rumble-2.3 es la mejor versión de la familia en galés, el suajili empeora respecto a Rumble-2.1 y varios idiomas no objetivo presentan un pequeño deterioro estadísticamente significativo. Es relevante ahora porque documenta con transparencia un caso de ajuste con LoRA sobre un ASR multilingüe y ofrece resultados comparativos con intervalos de confianza por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformer ASR, según tag de la model card) |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen variantes GGUF, ONNX y OpenVINO |
| Idiomas soportados | cy (galés), sw (suajili); el modelo base cubre además otros idiomas (se evalúan 20 idiomas de replay y 300 clips en árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, etc.) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF, ONNX y OpenVINO en repos separados |

## Arquitectura y entrenamiento

El modelo se construye sobre Reson8/Rumble-2-Flash, un modelo de reconocimiento automático del habla etiquetado con el tag qwen3-asr. Sobre ese modelo base se entrenó un LoRA para galés y suajili con datos de google/fleurs y fixie-ai/common_voice_17_0 (15.000 clips por idioma en Common Voice). Para evitar la deriva en otros idiomas se añadió un conjunto de replay de 100 clips de validación de FLEURS por idioma en 20 idiomas, etiquetados por el propio modelo original (3 veces cada uno, 12 % de las filas).

El LoRA se fusionó a escala 0.5, ya que a fuerza completa todos los checkpoints superaban en un 26-28 % el límite de deriva fijado para seis idiomas (hindi, turco, sueco, indonesio, árabe y griego). Los checkpoints se seleccionaron únicamente con galés y suajili bajo una restricción de que el error total en esos seis idiomas no superase en un 3 % al del modelo original. El entrenamiento se realizó en un MacBook de 16 GB (Apple M4, MPS), no en GPU en la nube. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en galés y suajili, con soporte del modelo base para otros idiomas.
- Evaluación multilingüe: el modelo base cubre al menos 20 idiomas adicionales según el conjunto de replay.
- Decodificación greedy con el idioma indicado como entrada (según la configuración de evaluación reportada).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el pipeline es automatic-speech-recognition.
- No se documentan modos especiales (thinking, audio, etc.) más allá de la propia tarea ASR.

## Casos de uso

- Transcripción de audio en galés para archivos y medios públicos: el modelo obtiene 33,39 WER en FLEURS galés, la mejor cifra de la familia Rumble, por lo que es la opción recomendada por el autor para este idioma.
- Subtitulado y accesibilidad de contenido en galés: con 1021 clips de FLEURS evaluados y 34,05 WER en Common Voice, puede integrarse en pipelines de transcripción de vídeo o radio en galés.
- Procesamiento de voz en suajili en entornos donde prime la cobertura de Common Voice: el autor recomienda Rumble-2.2 para Common Voice y Rumble-2.1 para FLEURS; Rumble-2.3 queda en 30,80 WER en FLEURS suajili, por detrás de 2.1.
- Despliegue en dispositivos de borde: al existir variantes GGUF, ONNX y OpenVINO y tener 508 M de parámetros, puede ejecutarse en CPU o hardware con aceleración ligera para transcripción offline.
- Investigación sobre ajuste con LoRA en ASR multilingüe: el modelo sirve como caso documentado de fusión de LoRA a escala reducida y de control de deriva mediante replay.
- Evaluación comparativa de deriva entre idiomas: los resultados con intervalos de confianza por idioma permiten estudiar el compromiso entre mejora en idiomas objetivo y degradación en el resto.
- Integración en servicios de transcripción con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su modificación.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER en %, menor es mejor; japonés, coreano, chino y tailandés son CER). Todos los resultados llevan la etiqueta "release gate FAILED" y no están verificados. Galés y suajili usan las particiones de test completas de FLEURS; el resto, una muestra fija de 300 clips (semilla 2101).

| Idioma | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | Rumble-2.3 | 2.3 menos referencia, IC 95 % |
|---|---:|---:|---:|---:|---:|---|
| Galés | 1021 | 44,09 | 38,23 | 36,39 | 33,39 | -5,67 a -4,00 vs Rumble-2.1 |
| Suajili | 487 | 65,84 | 26,63 | 28,39 | 30,80 | +3,09 a +5,23 vs Rumble-2.1 |
| Árabe | 300 | 18,68 | n/a | 20,42 | 18,91 | -0,41 a +0,85 vs base |
| Alemán | 300 | 5,22 | n/a | 5,57 | 5,37 | -0,17 a +0,48 vs base |
| Griego | 300 | 11,28 | n/a | 12,78 | 12,00 | +0,10 a +1,35 vs base |
| Inglés | 300 | 5,51 | n/a | 5,07 | 5,05 | -1,13 a +0,03 vs base |
| Español | 300 | 4,29 | n/a | 4,37 | 4,28 | -0,30 a +0,28 vs base |
| Francés | 300 | 6,39 | n/a | 6,42 | 6,56 | -0,15 a +0,47 vs base |
| Italiano | 300 | 3,44 | n/a | 3,76 | 3,81 | +0,04 a +0,69 vs base |
| Japonés (CER) | 300 | 7,81 | n/a | 8,35 | 8,17 | -0,11 a +0,83 vs base |

El autor indica además que en Common Voice el galés obtiene 34,05 WER (frente a 38,34 en Rumble-2.2) y que cuatro idiomas no objetivo (griego, italiano, ruso e hindi) empeoran entre 0,3 y 0,8 puntos respecto al modelo original, con el intervalo de confianza del 95 % completamente por encima de cero. La tabla de la model card queda truncada en el idioma coreano en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 508,6 M de parámetros, en float16 rondaría 1 GB de pesos y en cuantizaciones de 4-8 bits, entre 0,3 y 0,6 GB, más el estado de decodificación.
- GPU recomendadas: no se especifican; el autor entrenó en un MacBook de 16 GB con Apple M4 (MPS), lo que sugiere que la inferencia es viable en hardware de consumo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers (repo principal), GGUF, ONNX y OpenVINO; el código está en GitHub (github.com/Gitguy268/rumble).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Galés WER (FLEURS) | Suajili WER (FLEURS) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Rumble-2.3 | 508,6 M | cy, sw (+ base multilingüe) | 33,39 | 30,80 | Apache 2.0 | HF (safetensors, GGUF, ONNX, OpenVINO) |
| Rumble-2.2 | no disponible | cy, sw (+ base) | 36,39 | 28,39 | no disponible | HF |
| Rumble-2.1 | no disponible | cy, sw (+ base) | 38,23 | 26,63 | no disponible | HF |
| Rumble-2-Flash (base) | no disponible | multilingüe | 44,09 | 65,84 | no disponible | HF |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La compuerta de publicación está marcada como fallida (release gate FAILED) y los resultados no están verificados.
- En suajili, Rumble-2.3 empeora respecto a Rumble-2.1 (30,80 frente a 26,63 WER en FLEURS); el autor recomienda Rumble-2.1 para FLEURS y Rumble-2.2 para Common Voice en ese idioma.
- Deriva en idiomas no objetivo: griego, italiano, ruso e hindi empeoran entre 0,3 y 0,8 puntos con el intervalo de confianza del 95 % por encima de cero.
- Para cualquier idioma distinto de galés y suajili, el autor recomienda usar el modelo base Rumble-2-Flash, ya que Rumble-2.3 está dentro del ruido o ligeramente peor.
- El WER en galés (33,39) sigue siendo alto en términos absolutos, lo que limita su uso en producción sin revisión humana.
- No hay información sobre sesgos, riesgo de alucinación en transcripción, longitud máxima de audio ni latencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Reson8/Rumble-2-Flash no tiene licencia documentada en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El modelo se entrenó en un MacBook de 16 GB, sin datos sobre el volumen total de datos ni sobre validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-GGUF
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-OpenVINO
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Rumble-2.1: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Código en GitHub: https://github.com/Gitguy268/rumble
