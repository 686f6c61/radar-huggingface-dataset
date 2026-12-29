# lenzeff/NovaASR-v1.1

## Resumen

NovaASR-v1.1 es un modelo de reconocimiento automático del habla (ASR) especializado en ruso como idioma principal y en inglés como secundario, publicado por el usuario lenzeff en Hugging Face. Se trata de un fine-tune del modelo ai-sage/GigaAM-v4 en su variante RNNT, y conserva la arquitectura de doble cabeza (`e2e` y `raw`) que comparte un único codificador acústico.

Su objetivo principal es reducir de forma sustancial el Word Error Rate (WER) en ruso respecto al modelo base y corregir la inconsistencia que presentaba la cabeza `e2e` en inglés bajo evaluación estricta (sin normalización de texto). Según la model card, consigue una reducción relativa de aproximadamente el 58 % en WER normalizado en ruso sobre un subconjunto de Golos, y elimina el fallo catastrófico del modelo base en modo estricto en inglés.

Es relevante porque combina inferencia de contexto completo con modos de streaming con ventanas de contexto futuro de 160, 320 y 640 ms, lo que lo hace apto tanto para transcripción offline de alta precisión como para aplicaciones en tiempo real. El repositorio ocupa 2,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GigaAM-v4 RNNT con doble cabeza (`e2e` y `raw`) y codificador acústico compartido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de ventana de texto; en streaming admite ventanas de contexto futuro de 160 ms, 320 ms y 640 ms |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16 mixed precision) |
| Idiomas soportados | Ruso (principal), inglés (secundario) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch Lightning (`novaasr_v1.1.ckpt`), compatible con `gigaam.load_model()` |

## Arquitectura y entrenamiento

NovaASR-v1.1 parte de la arquitectura GigaAM-v4 RNNT, un modelo de reconocimiento del habla de tipo Recurrent Neural Network Transducer con dos cabezas de reconocimiento (`e2e` y `raw`) que comparten un mismo codificador acústico. La cabeza `e2e` produce transcripciones con formato y puntuación, mientras que la cabeza `raw` genera una salida más literal. El modelo se ejecuta en precisión mixta BF16.

El entrenamiento consiste en un fine-tune del modelo base ai-sage/GigaAM-v4. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovación destacable es la corrección de la consistencia de la cabeza `e2e` en inglés bajo evaluación estricta: el modelo base mostraba un WER estricto del 98,74 % en LibriSpeech test-clean, que NovaASR-v1.1 reduce al 3,31 %. También se mantiene el soporte de inferencia en streaming con ventanas de contexto futuro configurables.

## Capacidades

- Reconocimiento automático del habla en ruso (idioma principal) e inglés (secundario).
- Doble salida de transcripción: cabeza `e2e` (con formato) y cabeza `raw` (más literal), ambas accesibles en una sola llamada.
- Inferencia de contexto completo para transcripción offline de máxima precisión.
- Inferencia en streaming con ventanas de contexto futuro de 160 ms, 320 ms y 640 ms, con método de vaciado (`flush`) para el tramo final.
- Entrada de audio a 16 kHz, mono, Float32; el framework `gigaam` gestiona el remuestreo mediante FFmpeg.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modo de contexto completo con la cabeza `e2e` ofrece transcripciones con formato y puntuación, adecuado para actas automáticas de reuniones grabadas a 16 kHz.
- Subtitulado y transcripción en tiempo real: el modo streaming con ventana de contexto futuro de 160 ms permite emitir transcripciones parciales con baja latencia, útil para subtitulado en directo o asistencia en vivo.
- Atención al cliente y centros de llamadas: la combinación de las cabezas `e2e` y `raw` permite obtener tanto una transcripción legible para el agente como una salida literal para auditoría y análisis de calidad.
- Procesamiento de audio telefónico y grabaciones de dominio específico: aunque el rendimiento real puede variar con códecs telefónicos y ruido de fondo, el modelo está pensado para cargas de ASR en producción con audio remuestreado a 16 kHz mono.
- Búsqueda y indexación de archivos de audio: transcribir grandes volúmenes de grabaciones en ruso para construir índices de texto consultables, aprovechando la precisión del modo contexto completo.
- Evaluación comparativa de sistemas ASR: el repositorio incluye scripts y predicciones crudas en `benchmarks/`, lo que facilita reproducir la comparación frente a GigaAM-v4 en Golos y LibriSpeech.
- Transcripción bilingüe ruso-inglés: la cabeza `e2e` corregida en modo estricto permite manejar audio con mezcla de ambos idiomas con un formato de salida consistente.

## Benchmarks y rendimiento

Resultados sobre los primeros 300 ejemplos de cada conjunto de evaluación (16 kHz, mono). WER y CER en porcentaje; menor es mejor. "norm." indica evaluación tras normalización de texto; "strict" indica comparación carácter a carácter sin normalizar.

Ruso — Golos (subconjunto, n=300):

| Modelo | E2E WER (norm.) | E2E CER (norm.) | E2E WER (strict) | E2E CER (strict) | RAW WER | RAW CER |
|---|---|---|---|---|---|---|
| GigaAM-v4 (base) | 11,82 % | 10,78 % | 61,03 % | 23,58 % | 3,85 % | 1,48 % |
| NovaASR-v1.1 | 4,95 % | 1,73 % | 53,54 % | 12,76 % | 3,30 % | 0,70 % |

Inglés — LibriSpeech test-clean (subconjunto, n=300):

| Modelo | E2E WER (norm.) | E2E CER (norm.) | E2E WER (strict) | E2E CER (strict) | RAW WER | RAW CER |
|---|---|---|---|---|---|---|
| GigaAM-v4 (base) | 2,89 % | 1,54 % | 98,74 % | 100,13 % | 2,30 % | 0,82 % |
| NovaASR-v1.1 | 3,30 % | 1,17 % | 3,31 % | 1,22 % | 2,63 % | 1,02 % |

En ruso, NovaASR-v1.1 logra una reducción relativa de aproximadamente el 58 % en WER normalizado de la cabeza `e2e` (de 11,82 % a 4,95 %) y mejora también la cabeza `raw`. En inglés, aunque el WER normalizado de `e2e` y las métricas `raw` empeoran ligeramente respecto al modelo base, se elimina el fallo del modo estricto (de 98,74 % a 3,31 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 2,9 GB y el checkpoint se distribuye en BF16, por lo que se puede estimar un consumo del orden de varios GB, pero no hay cifra oficial.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device="cuda"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; al no publicarse el número de parámetros ni la VRAM necesaria, no se puede asegurar.
- Opciones de despliegue: el modelo se carga mediante el framework `gigaam` (`gigaam.load_model()`), que requiere clonar el repositorio salute-developers/GigaAM e instalar `pip install -e .[torch]`, además de FFmpeg para el remuestreo de audio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovaASR-v1.1 | no disponible | Contexto completo y streaming (160/320/640 ms) | Golos RU E2E WER norm. 4,95 %; LibriSpeech EN E2E WER strict 3,31 % | Apache 2.0 | Hugging Face (lenzeff/NovaASR-v1.1) |
| GigaAM-v4 (base) | no disponible | Contexto completo y streaming | Golos RU E2E WER norm. 11,82 %; LibriSpeech EN E2E WER strict 98,74 % | no disponible en esta ficha | Hugging Face (ai-sage/GigaAM-v4) |
| Otros modelos ASR rusos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita al modelo base GigaAM-v4, del que NovaASR-v1.1 es un fine-tune. No se han proporcionado datos de otros modelos ASR comparables.

## Limitaciones y advertencias

- El rendimiento real puede variar con ruido de fondo, códecs telefónicos, acentos y vocabulario específico de dominio, según advierte la model card.
- Los benchmarks se han medido sobre los primeros 300 ejemplos de cada conjunto, no sobre los conjuntos completos, por lo que las cifras pueden no ser representativas del rendimiento global.
- En inglés, el WER normalizado de la cabeza `e2e` (3,30 % frente a 2,89 %) y las métricas `raw` empeoran ligeramente respecto al modelo base; la mejora se concentra en la consistencia del modo estricto.
- El modelo está orientado al ruso como idioma principal; el inglés es secundario y no se documenta soporte para otros idiomas.
- Los ficheros `v4_rnnt_e2e_tokenizer.model` y `v4_rnnt_raw_tokenizer.model` deben colocarse en el mismo directorio que `novaasr_v1.1.ckpt`; de lo contrario la carga falla.
- La entrada debe ser audio a 16 kHz, mono, Float32; es necesario remuestrear mediante FFmpeg o `gigaam.load_audio()`.
- La licencia del modelo es Apache 2.0, pero el repositorio upstream `salute-developers/GigaAM` se distribuye por separado bajo su propia licencia, que debe revisarse antes de un uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones e inserciones en la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenzeff/NovaASR-v1.1
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio del framework GigaAM: https://github.com/salute-developers/GigaAM
- Directorio de benchmarks del modelo: https://huggingface.co/lenzeff/NovaASR-v1.1/tree/main/benchmarks
