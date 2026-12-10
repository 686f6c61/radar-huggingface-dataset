# NAMAA-Space/Cohere-Speech-Tashkeel-3-Nano

## Resumen

Cohere-Speech-Tashkeel-3-Nano es un modelo de reconocimiento automático del habla (ASR) en árabe con capacidad de diacritización (tashkeel), desarrollado por NAMAA. Se trata de un ajuste fino del modelo base CohereLabs/cohere-transcribe-2.0-nano, con 456 millones de parámetros, y su innovación principal es el mecanismo Letter-Locked Tashkeel (LLT), que permite añadir marcas vocálicas al árabe preservando exactamente las letras del transcrito base.

El modelo aborda un problema concreto: la diacritización directa degrada la precisión de transcripción en árabe conversacional. Según la model card, el ajuste fino directo elevó el WER en podcasts saudíes del 18,94 % al 32,33 %. LLT separa ambas decisiones: el modelo base escribe las letras y Tashkeel-3-Nano añade los diacríticos bajo una restricción de decodificación que impide alterar el texto base.

Es relevante para aplicaciones que necesitan texto árabe vocalizado (enseñanza, lectura asistida, subtitulado formal) sin sacrificar la fidelidad del transcrito. Con 456 millones de parámetros y licencia Apache 2.0, es un modelo compacto y desplegable en hardware modesto, aunque su alcance idiomático se limita al árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Cohere Transcribe 2.0 Nano, familia cohere_asr_v2) |
| Parametros totales | 455.985.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, un modelo de ASR de la familia cohere_asr_v2, y se ha ajustado específicamente para diacritización árabe. La model card no detalla la arquitectura interna del backbone (si es transformer encoder-decoder, CTC o híbrido), ni el número de tokens de entrenamiento, la composición del dataset o si se emplearon técnicas de RLHF/DPO. Estos datos figuran como no disponibles.

La innovación técnica destacable es Letter-Locked Tashkeel (LLT), un mecanismo de decodificación restringida: en cada paso, el modelo solo puede emitir tokens que continúen el transcrito base sin modificar su texto sin diacríticos, o bien añadir marcas diacríticas permitidas. De este modo, al eliminar los diacríticos se recupera exactamente el transcrito del modelo base. La model card indica que las grabaciones largas usan un pipeline de inferencia por fragmentos compartido, y que si la decodificación restringida no puede completarse, el sistema recurre al transcrito base sin diacríticos.

## Capacidades

- Reconocimiento automático del habla en árabe con salida de texto sin diacritizar.
- Diacritización (tashkeel) del texto reconocido, añadiendo marcas vocálicas.
- Modo `direct`: genera letras y diacríticos conjuntamente; recomendado para árabe formal y de lectura.
- Modo `locked` (LLT, por defecto): preserva las letras del transcrito base y añade diacríticos bajo restricción de decodificación; recomendado para dialectos, conversaciones y podcasts.
- Procesamiento de grabaciones largas mediante pipeline de inferencia por fragmentos.
- Fallback automático al transcrito base sin diacríticos si la decodificación restringida falla.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni razonamiento multi-paso.

## Casos de uso

- Subtitulado de contenido formal en árabe: en modo `direct`, el modelo produce texto vocalizado adecuado para lectura y emisión, con un DER de 6,31 en el conjunto de prueba de lectura retenido.
- Transcripción de podcasts y conversaciones: en modo `locked`, se preserva la transcripción del modelo base (WER de 50,76 en Casablanca, idéntico al base) y se añaden diacríticos sin alterar las letras.
- Enseñanza del árabe y materiales de lectura asistida: el texto diacritizado facilita la lectura a aprendices, y el modo `locked` garantiza que el texto subyacente coincide con el transcrito de referencia.
- Archivado y búsqueda de audio en árabe: el transcrito base preservado permite indexar y buscar sin que los diacríticos introduzcan variaciones en el texto.
- Generación de corpus vocalizados para entrenamiento de otros modelos: el par audio-transcripción diacritizada sirve como dato etiquetado de calidad controlada.
- Verificación de transcripciones existentes: al poder comparar el transcrito base con la salida diacritizada, se detectan discrepancias sin riesgo de que el diacritizado modifique las letras.
- Despliegue en entornos con recursos limitados: con 456 millones de parámetros y pesos en safetensors de 0,9 GB, es viable en infraestructura modesta.

## Benchmarks y rendimiento

Diacritización sobre conjunto de prueba de lectura retenido (260 clips de audio):

| Modelo | DER ↓ | DER sin terminaciones de caso ↓ | Precision de diacriticos ↑ | WER sin diacritizar ↓ |
|---|---:|---:|---:|---:|
| Tashkeel-2B (release previo) | 6,54 | 5,66 | 95,26 % | 7,21 |
| Tashkeel-3-Nano `direct` | 6,31 [5,55–7,18] | 5,69 | 95,41 % | 8,75 |
| Tashkeel-3-Nano `locked` | 7,30 [6,27–8,51] | 6,65 | 94,29 % | 9,91 |
| Tashkeel-3 (modelo mayor, `direct`) | 5,44 | 4,72 | 95,87 % | 6,21 |

Transcripción por estilos de habla (WER sobre texto sin diacritizar):

| Conjunto de evaluacion | Cohere Transcribe 2 Nano | Tashkeel-2B | Tashkeel-3-Nano `direct` | Tashkeel-3-Nano `locked` |
|---|---:|---:|---:|---:|
| FLEURS arabe, 428 clips | 5,02 | — | 13,56 | 5,02 |
| Casablanca, 8 dialectos, 6.818 clips | 50,76 | 57,55 | 65,17 | 50,76 |
| Podcasts saudies, 1.009 clips | 18,94 | — | 32,33 | no disponible |
| Musab, 837 clips | 35,53 | — | 46,78 | no disponible |

La model card advierte de que los resultados de formato largo del pipeline por fragmentos están pendientes de remeir y que las cifras de preservación se añadirán cuando estén completas. El modo `direct` no establece una mejora estadísticamente significativa frente a Tashkeel-2B, y su WER de transcripción es superior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 456 millones de parámetros y pesos de 0,9 GB, la inferencia en precisión completa requiere del orden de 2 GB, y menos con cuantización (no se documentan cuantizaciones publicadas).
- GPU recomendadas: no documentadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: compatible con la librería transformers; el pipeline por fragmentos es propio del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modo `locked` requiere dos modelos y más tiempo de inferencia que el modo `direct`, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DER (lectura) | WER (FLEURS ar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere-Speech-Tashkeel-3-Nano | 456 M | no disponible | 6,31 (`direct`) / 7,30 (`locked`) | 13,56 (`direct`) / 5,02 (`locked`) | Apache 2.0 | Hugging Face |
| Cohere-Speech-Tashkeel-3 | no disponible | no disponible | 5,44 (`direct`) | no disponible | no disponible | Hugging Face |
| Tashkeel-2B | no disponible (2B aprox.) | no disponible | 6,54 | no disponible | no disponible | Hugging Face |
| Cohere Transcribe 2.0 Nano (base) | no disponible | no disponible | no aplica (sin diacriticos) | 5,02 | no disponible | Hugging Face |

## Limitaciones y advertencias

- LLT preserva el transcrito base, incluyendo cualquier error ya presente en él; no corrige la transcripción.
- No garantiza que todos los diacríticos añadidos sean correctos.
- El modo `direct` degrada la transcripción conversacional: el WER en podcasts saudíes sube del 18,94 % al 32,33 %.
- El rendimiento en dialectos es limitado: WER de 50,76 en Casablanca y 65,17 en modo `direct`.
- Solo soporta árabe; no hay capacidades multilingües documentadas.
- El modo `locked` requiere ejecutar dos modelos y consume más tiempo de inferencia.
- Si la decodificación restringida no se completa, se devuelve el transcrito sin diacríticos.
- Los resultados de evaluación de formato largo están pendientes de confirmación por el autor.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 Nano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NAMAA-Space/Cohere-Speech-Tashkeel-3-Nano
- Modelo mayor Tashkeel-3: https://huggingface.co/NAMAA-Space/Cohere-Speech-Tashkeel-3
- Modelo base Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Demo: https://huggingface.co/spaces/Omartificial-Intelligence-Space/Cohere-Speech-Tashkeel-3-demo
