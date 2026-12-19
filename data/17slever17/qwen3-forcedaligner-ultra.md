# 17slever17/Qwen3-ForcedAligner-Ultra

## Resumen

Qwen3-ForcedAligner-Ultra es un modelo de alineamiento forzado (forced alignment) multilingüe a nivel de palabra, desarrollado por el usuario 17slever17 como ajuste fino de `Qwen/Qwen3-ForcedAligner-0.6B`. Su función es asignar marcas temporales de inicio y fin a cada palabra de una transcripción dada, partiendo de audio y texto simultáneamente. A diferencia de un sistema ASR, no transcribe: requiere que el usuario aporte el texto y devuelve los instantes exactos en que se pronuncian las palabras.

El modelo aborda un problema práctico del ecosistema de subtitulado y preparación de datos de voz: los alineadores basados en Qwen operan sobre una rejilla temporal de 80 ms y presentan una cola de errores catastróficos cuando la transcripción no coincide literalmente con el audio (sustituciones, omisiones o inserciones de ASR). Ultra reduce el MAE de 124,95 ms a 34,95 ms y los errores superiores a 1000 ms del 1,565 % al 0,195 % frente al checkpoint oficial de Qwen en la misma evaluación. Incluye además una cabeza local opcional que refina los límites a resolución de 10 ms dentro de una ventana de ±60 ms, bajando el MAE a 26,59 ms.

El modelo cuenta con 917.728.896 parámetros (aproximadamente 0,92 B), un repositorio de 5,5 GB, licencia Apache 2.0 y soporte para once idiomas. Es relevante ahora porque ofrece una alternativa abierta y desplegable con la API estándar de `qwen-asr` para tareas de sincronización de subtítulos, reparación de transcripciones y etiquetado temporal de datasets de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (familia Qwen3-ForcedAligner), con cabeza local opcional de refinamiento |
| Parametros totales | 917.728.896 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en, zh, fr, de, it, ja, ko, ru, es, pt, yue (11 idiomas, incluye chino cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B (finetune) |
| Pipeline | automatic-speech-recognition (forced alignment) |
| Resolución temporal | 80 ms en el modelo principal; 10 ms con la cabeza local opcional |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del alineador Qwen3-ForcedAligner-0.6B, un modelo de la familia Qwen3 adaptado a la tarea de alineamiento forzado: recibe audio y transcripción y predice los límites de cada palabra sobre una rejilla temporal de 80 ms. Sobre esa base, el autor añade una "Local Head" opcional que opera dentro de una isla acústica acotada y refina el límite con resolución de 10 ms en un vecindario de ±60 ms. El modelo principal resuelve la correspondencia global palabra-audio y la cabeza local corrige la precisión fina que la rejilla de 80 ms no puede alcanzar físicamente.

El ajuste fino incorpora datos de robustez específicos: sustituciones, inserciones y patrones de división/fusión procedentes de ASR real, además de ejemplos explícitos de palabras ausentes en la transcripción. También se entrenó con perturbaciones acústicas controladas (cambios de velocidad, ruido, reverberación y ganancia) manteniendo las marcas temporales de referencia exactas, y con enunciados con mezcla de idiomas (code-switching). No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Alineamiento forzado a nivel de palabra: devuelve marcas de inicio y fin para cada palabra de una transcripción aportada por el usuario.
- Robustez ante desajustes de transcripción: tolera sustituciones, inserciones, omisiones y palabras divididas o fusionadas respecto al audio real.
- Robustez acústica: entrenado con cambios de velocidad, ruido, reverberación y ganancia.
- Multilingüe: once idiomas (chino, inglés, cantonés, francés, alemán, italiano, japonés, coreano, portugués, ruso y español), con soporte explícito de enunciados con code-switching.
- Refinamiento local opcional: la Local Head mejora la precisión de fronteras a 10 ms dentro de ±60 ms, con el 78,32 % de los extremos a menos de 25 ms de error.
- Modo base directo: sin la Local Head, la inferencia usa la API normal de alineador forzado de `qwen-asr`.
- No es un modelo de transcripción: no genera texto a partir de audio, requiere la transcripción como entrada.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Sincronización de subtítulos: dado un vídeo con transcripción revisada, el modelo coloca cada palabra en su instante exacto, permitiendo generar ficheros SRT o VTT con tiempos por palabra o por línea. La resolución de 10 ms con la Local Head es adecuada para subtitulado profesional.
- Reparación de transcripciones ASR: cuando un sistema ASR produce sustituciones u omisiones, Ultra realinea la transcripción contra el audio y detecta o corrige palabras mal situadas, algo para lo que el modelo fue entrenado explícitamente.
- Preparación de datasets de voz: etiquetado temporal automático de grabaciones para entrenar modelos TTS o ASR, usando las marcas de palabra como referencia supervisada.
- Herramientas de doblaje: alineamiento de guiones traducidos con el audio original para ajustar duraciones de frase y sincronizar el doblaje.
- Análisis de conversaciones con code-switching: en entornos bilingües (por ejemplo, español-inglés o chino-cantonés), el modelo mantiene el alineamiento en enunciados que mezclan idiomas.
- Evaluación de calidad de ASR: comparar las marcas temporales del ASR con las del alineador para detectar segmentos problemáticos en pipelines de control de calidad.
- Indexación y búsqueda por palabra en archivos de audio: generar un índice temporal por palabra que permita localizar fragmentos concretos en grabaciones largas.

## Benchmarks y rendimiento

Evaluación multilingüe con 6,5 h de audio, 105.022 extremos de marca temporal, nueve idiomas y fronteras anotadas o corregidas manualmente. "FIXED" indica que se aplicó el postprocesado `fix_timestamp()` oficial de Qwen. Menor es mejor en error; mayor es mejor en precisión y RTFx.

Precisión de alineamiento [%]:

| Modelo | t <= 10 ms | t <= 25 ms | t <= 50 ms | t <= 100 ms |
|---|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 22,087 | 46,203 | 77,597 | 91,050 |
| Qwen3-ForcedAligner-Ultra, FIXED | 26,148 | 55,207 | 89,886 | 96,663 |
| Ultra + Local Head, FIXED | 47,113 | 78,315 | 91,821 | 96,768 |
| MMS-300M-1130 | 9,188 | 26,144 | 55,769 | 84,202 |

Error de frontera y cola catastrófica:

| Modelo | MAE (ms) | P90 | P95 | P97 | P99 | >240 ms | >500 ms | >1000 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 124,949 | 90,688 | 185,122 | 347,882 | 2106,159 | 4,017 % | 2,379 % | 1,565 % |
| Ultra, FIXED | 34,947 | 50,425 | 75,684 | 110,000 | 260,908 | 1,113 % | 0,509 % | 0,195 % |
| Ultra + Local Head, FIXED | 26,590 | 43,335 | 71,108 | 105,958 | 261,325 | 1,122 % | 0,505 % | 0,195 % |
| MMS-300M-1130 | 98,179 | 132,240 | 207,041 | 315,325 | 1016,740 | 4,094 % | 1,912 % | 1,020 % |

Test externo con audio conversacional ruidoso (prueba pequeña de frontera inicial, evidencia complementaria):

| Modelo | MAE (ms) | P90 (ms) | >500 ms | t <= 50 ms |
|---|---:|---:|---:|---:|
| Qwen3-ForcedAligner-0.6B oficial, FIXED | 89,66 | 105,20 | 4,10 % | 75,25 % |
| Ultra, FIXED | 60,94 | 81,40 | 2,12 % | 76,10 % |
| Ultra + Local Head, FIXED | 58,63 | 81,88 | 1,98 % | 82,32 % |
| MMS-300M-1130 | 373,86 | 321,38 | 8,49 % | 59,69 % |

Velocidad en NVIDIA GeForce RTX 5070 Ti:

| Modelo | RTFx extremo a extremo |
|---|---:|
| Qwen3-ForcedAligner-0.6B oficial | 150x |
| Qwen3-ForcedAligner-Ultra | No disponible (la tabla de la model card aparece truncada) |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta; con 917.728.896 parámetros en precisión completa (fp32) serían unos 3,7 GB de pesos, y en bf16/fp16 aproximadamente 1,8 GB, más memoria para activaciones y buffers de audio. El repositorio ocupa 5,5 GB, lo que sugiere pesos en precisión alta junto con artefactos adicionales (cabeza local y assets).
- GPU recomendadas: el único dato de rendimiento publicado es sobre una NVIDIA GeForce RTX 5070 Ti (150x RTFx para el modelo oficial de Qwen). No se documentan resultados en A100, H100 ni otras GPU.
- GPU de consumo: por tamaño, el modelo debería caber en GPU de consumo con al menos 8-12 GB de VRAM en bf16, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: librería transformers y la API de alineador forzado de `qwen-asr`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 150x para el modelo oficial en RTX 5070 Ti; el valor de Ultra no está disponible por truncamiento de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | MAE (ms) | >1000 ms | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B oficial | ~0,6 B | 11 | 124,949 | 1,565 % | Apache 2.0 | Hugging Face |
| Qwen3-ForcedAligner-Ultra | 917.728.896 | 11 | 34,947 (26,590 con Local Head) | 0,195 % | Apache 2.0 | Hugging Face |
| MMS-300M-1130 | 300 M | no disponible en la ficha | 98,179 | 1,020 % | no disponible en la ficha | Hugging Face |
| WhisperX | no disponible | no disponible | no disponible (mencionado en la evaluación, sin cifras en la información) | no disponible | no disponible | Hugging Face |

El autor recomienda además su modelo Nemotron-3.5-ForcedAligner-Ultra-V2 como alternativa más rápida y precisa, con soporte de grabaciones largas, transcripciones con etiquetas de hablante y habla solapada.

## Limitaciones y advertencias

- El modelo no transcribe: necesita audio y transcripción; si la transcripción es muy divergente del audio, el alineamiento puede degradarse, aunque el entrenamiento mitiga sustituciones y omisiones.
- La resolución nativa del modelo principal es de 80 ms; sin la Local Head no se pueden obtener fronteras más finas que esa rejilla.
- Cantón y portugués conservan solo el soporte heredado de Qwen, sin ajuste fino ni evaluación directa; deben validarse en el dominio objetivo antes de usarlos en producción.
- El resto de idiomas recibió cobertura directa de ajuste fino y evaluación, pero la evaluación principal cubre nueve idiomas y 6,5 h de audio, por lo que el rendimiento en dominios muy distintos (música, habla solapada, acentos extremos) no está garantizado.
- Riesgo de alucinación de marcas temporales: en segmentos con ruido severo o palabras ausentes, el modelo puede asignar límites erróneos; la cola de errores >500 ms es del 0,505 % con Local Head.
- No se documentan sesgos demográficos ni de acento; conviene auditar en el dominio de uso.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no se documentan garantías ni soporte del autor.
- El repositorio pesa 5,5 GB para un modelo de ~0,92 B parámetros; verificar el contenido antes de desplegar en entornos con almacenamiento limitado.
- La model card aparece truncada en la sección de velocidad, por lo que el RTFx de Ultra no está confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Alternativa recomendada por el autor: https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra-V2
- Banner del modelo: https://huggingface.co/17slever17/Qwen3-ForcedAligner-Ultra/resolve/main/assets/qwen3-forced-aligner-ultra-banner.png
