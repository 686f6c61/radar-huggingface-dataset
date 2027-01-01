# beshkenadze/BSHK-Smart-Tags-RU

## Resumen

BSHK Smart Tags RU es un conjunto de cabezales clasificadores ligeros que se acoplan al reconocedor de voz E2E RNN-T GigaAM v4 (ai-sage/GigaAM-v4) para detectar y proponer eliminaciones de muletillas, repeticiones y falsos arranques en transcripciones de dictado en ruso. Lo desarrolla el autor independiente beshkenadze y se publica bajo licencia MIT.

El modelo no es un sistema de reconocimiento de voz completo: requiere las características acústicas del encoder de GigaAM v4 congelado. Con un único pase por el encoder y una decodificación greedy se obtienen dos salidas: la transcripción original y una sugerencia de edición (borrado de palabras), dejando en manos del llamador la decisión final. Incluye cuatro checkpoints (v1, v2, v2-compact y v3), cada uno con un propósito distinto y un tamaño aproximado de 0,9–1,1 MB en formato safetensors.

Su relevancia actual radica en la propuesta de edición "on-device" y revisable para dictado en ruso, con integración en Core ML/Swift para Apple y en NumPy/PyTorch para otros entornos. Es un lanzamiento experimental: el propio autor advierte que no se ha demostrado un beneficio en dictado en vivo y recomienda mostrar siempre el original para confirmación del hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de palabras sobre encoder E2E RNN-T congelado (GigaAM v4) |
| Parametros totales | 0,88–1,13 MB por checkpoint (aprox. 0,88 M a 1,13 M parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la ventana acústica de GigaAM v4) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin variantes cuantizadas publicadas) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (con integracion Core ML para Apple) |

## Arquitectura y entrenamiento

Cada checkpoint es un cabezal clasificador pequeño que consume características acústicas producidas por el encoder de GigaAM v4 (modelo base ai-sage/GigaAM-v4, descarga aparte de unos 0,5 GB) y la secuencia de tokens decodificada de forma greedy. La variante v1 clasifica etiquetas de palabra a partir de características acústicas vecinas (886.968 B); v2 añade embeddings de token y estado del predictor (1.132.736 B); v2-compact mantiene ese conjunto de características con una capa oculta más estrecha (885.012 B); y v3 emplea una decisión "solo repetición" con información de temporización de emisión y tramas en blanco (885.256 B).

El repositorio no incluye los pesos base, las grabaciones ni los datos de entrenamiento. Se cita el dataset google/fleurs como fuente y el modelo base ai-sage/GigaAM-v4. No se documentan detalles de entrenamiento como número de tokens, composición exacta del dataset ni si hubo RLHF o DPO. El diseño por sí mismo preserva las repeticiones de una sola palabra, de modo que el sistema no elimina deliberadamente énfasis legítimos de una palabra.

## Capacidades

- Detección de repeticiones y frases repetidas de 2–4 palabras (enfoque del checkpoint v3).
- Sugerencia de eliminación de falsos arranques, reparaciones explícitas y algunas muletillas (enfoque de v2-compact).
- Eliminación de disfluencias (disfluency-removal) sin modificar silenciosamente la transcripción original.
- Salida dual: transcripción original y transcripción sugerida, para que el usuario confirme.
- Integración con Core ML/Swift en Apple (CPU o CPU+GPU con BSHK_GPU=1).
- Integración con PyTorch (audio) y cabezal NumPy independiente sin dependencia de PyTorch.
- Ejecución local y offline tras la descarga inicial ("on-device").
- Trabajo con audio WAV mono a 16 kHz.
- No soporta tool calling, agentes ni capacidades multimodales (es un sistema específico de transcripción/edición de dictado).

## Casos de uso

- **Dictado en móvil o escritorio en ruso con revisión manual**: el ejecutable procesa un WAV de 16 kHz y devuelve JSON con la transcripción original y una sugerencia de edición; el usuario decide cuál usar, evitando sustituciones silenciosas en citas, nombres o cifras.
- **Edición asistida de notas de voz**: en un flujo por lotes, el cabezal v3 detecta frases repetidas de 2–4 palabras y reduce el tiempo de limpieza manual de grabaciones de investigación.
- **Integración en herramientas de accesibilidad**: sobre Mac/iOS mediante el paquete Swift y Core ML, el modelo se ejecuta localmente sin enviar audio a servidores, adecuado para usuarios que dictan en entornos con privacidad estricta.
- **Pre-procesado de datasets de ASR en ruso**: el checkpoint v2-compact permite generar pares original/sugerido que pueden revisarse a mano para estudiar limpieza de disfluencias antes de entrenar otro modelo ASR.
- **Pipelines offline de transcripción en español jurídico o técnico ruso**: en actas o declaraciones, se prioriza la preservación de negaciones e importes (según advierte el autor), usando el cabezal solo como sugerencia y bloqueando la sustitución automática.
- **Depuración y control de calidad de transcripciones GigaAM**: si una organización ya integra GigaAM v4, puede añadir el cabezal NumPy sin introducir PyTorch y medir la tasa de cambios sobre sus propios audios.
- **Investigación sobre edición basada en acústica**: los repositorios docs/ABI.md y docs/EVALUATION.md definen el contrato de tensores y las métricas, útiles para quienes reproducen experimentos de borrado de disfluencias.

## Benchmarks y rendimiento

| Conjunto de evaluación | Checkpoint | Resultado |
|---|---|---|
| Smart Dictation RU r2 (Omni Bench, 280 clips sintéticos) | v3 | 8 clips modificados de 280; WER limpio de 15,72 % a 14,78 % |
| SOVA RuDevices (248 clips) | v3 | 0 cambios |
| Prueba controlada separada | no especificado | 1 repetición intencional editada |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras métricas estándar; los únicos datos son los de evaluación de dictado descritos arriba.

## Requisitos de hardware

- **VRAM para el cabezal**: los checkpoints ocupan menos de 1,2 MB; la mayor parte del consumo viene del modelo base GigaAM v4 (descarga de ~0,5 GB), no del cabezal.
- **GPU recomendadas**: no hay datos específicos; el autor indica que el valor por defecto es CPU y que con `BSHK_GPU=1` se usa CPU + GPU en Mac.
- **¿Cabe en GPU de consumo?**: sí; el modelo base de ~0,5 GB y los cabezales de ~1 MB son compatibles con GPUs de consumo, aunque no se publican requisitos concretos (por ejemplo, RTX 4090) en la información disponible.
- **Opciones de despliegue**: Core ML/Swift (Apple), PyTorch para audio y cabezal NumPy independiente sin PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSHK Smart Tags RU (v3) | Cabezal clasificador sobre GigaAM v4 | ~0,89 MB (cabezal) | No disponible | MIT | Hugging Face (repo del proyecto) |
| GigaAM v4 (ai-sage) | ASR E2E RNN-T | Base ~0,5 GB | No disponible | No disponible en esta ficha | Requerido como base |
| Whisper (OpenAI) | ASR transformer | 155 M–1,55 B | No disponible en esta ficha | No disponible en esta ficha | Ampliamente disponible |

No se dispone de modelos equivalentes de borrado de disfluencias publicados para comparar directamente; los modelos ASR genéricos (GigaAM v4, Whisper) no realizan la tarea de sugerencia de edición y no sustituyen al cabezal.

## Limitaciones y advertencias

- **Experimental**: el autor no ha establecido beneficio en dictado en vivo; la recomendación es mostrar siempre el original y pedir confirmación.
- **Riesgo de alucinación por omisión**: énfasis intencionales pueden confundirse con reinicios; evitar la sustitución silenciosa especialmente en citas, nombres, negaciones, importes o instrucciones críticas.
- **Dependencia de GigaAM v4**: requiere características acústicas del encoder base (~0,5 GB) descargado aparte; una transcripción o un modelo de voz arbitrario no sirven.
- **Idioma**: solo ruso.
- **Licencia MIT**: permite uso comercial, pero el repositorio no incluye los pesos base; su licencia y condiciones deben revisarse en el proyecto ai-sage/GigaAM-v4.
- **Datos de entrenamiento no publicados**: se cita google/fleurs y un conjunto sintético propio, pero no hay información detallada sobre composición ni sesgos.
- **Evaluación limitada**: el rendimiento se ha medido sobre datasets sintéticos (Omni Bench) y un conjunto de 248 clips de SOVA RuDevices; la generalización a dominios reales amplios no está establecida.
- **Checkpoint Hereto/Tags**: las versiones no implican ranking, según aclara el autor; hay que elegir según el tipo de edición deseada (repeticiones vs. reparaciones/fillers).
- **Formato de audio rígido**: entrada WAV mono a 16 kHz, sin soporte documentado para otros formatos o frecuencias.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU)
- [Documentación en ruso](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/docs/RU.md)
- [Contrato de integración y tensores (ABI)](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/docs/ABI.md)
- [Evaluación y limitaciones](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/docs/EVALUATION.md)
- [Manifiesto](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/manifest.json)
- [Licencia MIT](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/LICENSE)
- [Notices](https://huggingface.co/beshkenadze/BSHK-Smart-Tags-RU/blob/main/NOTICE.md)
- [Modelo base ai-sage/GigaAM-v4](https://huggingface.co/ai-sage/GigaAM-v4)
- [Dataset google/fleurs](https://huggingface.co/datasets/google/fleurs)
