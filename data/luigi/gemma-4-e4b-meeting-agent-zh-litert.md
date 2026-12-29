# Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT

## Resumen

Prime4 es un ajuste fino de `google/gemma-4-E4B-it` desarrollado por el usuario Luigi para la generación de notas de reuniones en chino tradicional (`zh-TW`) en dispositivos móviles. El modelo funciona como un agente de protocolo de ventana deslizante de 4k tokens: lee transcripciones en vivo en segmentos de aproximadamente 1.500 tokens de transcripción más 1.200 tokens de registro comprimido, y produce notas breves con marcas temporales (decisiones, tareas pendientes, propuestas, asuntos abiertos y datos clave) que después se consolidan en un resumen coherente y un título de una línea.

La relevancia principal es su despliegue realmente local: la versión `mobile-v2/` se empaqueta como gráfico TFLite de 2,26 GB con atención INT8 fusionada, alcanza un pico de RSS de 2,65 GB en un OPPO Reno7 (Dimensity 900, 8 GB de RAM) y ejecuta prefill a 43 tok/s y decodificación a ~4 tok/s en CPU. El modelo está licenciado bajo Apache 2.0, pero el autor lo declara retirado: desde Prime Minutes 0.59.0 la aplicación usa Prime6 v2, y el repositorio se conserva como soporte heredado y referencia de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B Mobile, con protocolo de agente de ventana deslizante de 4k tokens y atención fusionada INT8 |
| Parametros totales | no disponible (el tamaño del gráfico principal es de 2.260.210.576 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | 4k tokens (ventana deslizante; ~1.500 tokens de transcripción + 1.200 tokens de registro de reinicio por ventana) |
| Tipos de cuantizacion | Pesos enteros en rejilla de Google escritos bit a bit mediante GPTQ correspondiente a los factores de escala de Google; gráfico TFLite con atención INT8 fusionada |
| Idiomas soportados | Chino tradicional (`zh-TW`) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite/LiteRT (`.tflite`), empaquetado con `safetensors` en el repositorio; tamaño del repo 16,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se protocoliza como agente de lectura secuencial: cada ventana consume aproximadamente 1.500 tokens de transcripción y arrastra un registro de reinicio comprimido de 1.200 tokens, con `read_max` de 400 y un formato fijo de notas de hasta 8 elementos por segmento. El entrenamiento consta de dos fases: ajuste supervisado (SFT) sobre conjuntos de lectura de notas y conversión a listas de alta densidad, con un tercer dominio añadido de programas financieros de televisión taiwaneses; y una ronda de destilación en política (*on-policy distillation*) en la que el modelo estudiante lee transcripciones con la arquitectura real de despliegue y se destila la distribución de probabilidad Top-20 del siguiente token proporcionada por Gemma-4-31B sobre las secuencias generadas por el propio estudiante.

El exportado sigue el flujo de `mobile-v1`: fusión de pesos, redondeo GPTQ a la rejilla entera de Google y escritura bit a bit en el gráfico móvil, seguido de fusión de las capas de atención para el motor bifurcado (`mfa/`). El embedder y el tokenizador son idénticos bit a bit a los de `mobile-v1`; solo cambian el gráfico principal y el prompt de sistema, que pasa de "máximo 5 elementos por segmento" a "máximo 8 elementos por segmento".

## Capacidades

- Generación de texto en chino tradicional (`zh-TW`) orientada a notas estructuradas con marcas temporales.
- Extracción de decisiones, tareas pendientes, propuestas, asuntos abiertos y datos clave directamente de transcripciones de reuniones.
- Consolidación de notas en un resumen coherente y un título de una sola línea.
- Funcionamiento como agente de lectura por ventanas con registro de reinicio para mantener coherencia entre segmentos de una reunión larga.
- Ejecución en dispositivo (*on-device*) en CPU móvil mediante LiteRT/TFLite, sin llamadas a servidores.
- Procesamiento multilingüe: no disponible fuera de `zh-TW`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido o visión: no disponible en la información proporcionada.

## Casos de uso

- Actas automáticas de reuniones de negocios en mandarín: el modelo procesa transcripciones de plataformas de videoconferencia en ventanas de ~1.500 tokens y produce notas con marcas temporales, evaluación realizada sobre el conjunto AliMeeting (20 reuniones en el conjunto de retención).
- Cobertura legislativa en Taiwán: extracción de puntos clave de sesiones de comité del Yuan Legislativo, dominio evaluado con 13 reuniones de retención y con cobertura de referencia de 0,97.
- Análisis de programas financieros de televisión en Taiwán: conversión de transcripciones de programas de 10 emisiones de retención en resúmenes con datos numéricos y tareas (el dominio donde más mejoró frente a `mobile-v1`: la tasa de notas contradictorias bajó de 15,8 % a 11,7 %).
- Asistente de notas sin conexión en el móvil: el límite de 2,65 GB de RSS en un Dimensity 900 permite ejecutar el agente íntegramente en CPU dentro de un presupuesto de memoria de terminales de gama media con 8 GB de RAM.
- Tomadores de notas en directo para equipos distribuidos: el protocolo de ventana deslizante con registro de reinicio mantiene el hilo de decisiones y tareas entre segmentos sin requerir una ventana de contexto larga.
- Generación de tareas pendientes asignables: en el conjunto histórico de 38 reuniones legislativas, el modelo obtuvo un 76 % de asignación sustantiva correcta de tareas frente al 66 % de la variante E2B.
- Integración en aplicaciones móviles (VoxSumDroid): existe una especificación de integración documentada en el repositorio `vieenrose/meeting-summarizer` para el protocolo de agente de 4k.

## Benchmarks y rendimiento

Evaluación cualitativa sobre 43 reuniones de retención (10 programas financieros, 13 sesiones legislativas, 20 reuniones AliMeeting), con Gemma-4-31B como juez y motor bifurcado en CPU a 4k de contexto:

| Métrica (`mobile-v1` → Prime4) | Programa financiero (10) | Sesiones legislativas (13) | AliMeeting (20) |
|---|---|---|---|
| Proporción de notas contradictorias con la transcripción (menor es mejor) | 15,8 % → 11,7 % | 10,6 % → 9,6 % | 8,5 % → 8,0 % |
| Cobertura de puntos de referencia (resumen de alta densidad) | 0,65 → 0,76 | 0,96 → 0,97 | 0,96 → 0,91 |

La reducción media de la tasa de contradicción fue de 1,5 puntos porcentuales (IC 95 %: −2,9 a −0,2). Prime4 emite 1,2 notas más por reunión de media. Prime4 frente a generaciones posteriores de la familia Prime: tasa de contradicción de 2,90 por cada mil caracteres (9,04 % por unidad), 0,12 % de afirmaciones sin respaldo y cobertura d3 de 0,694, frente a Prime6 v2 con 2,05 (8,12 %), 0,32 % y 0,6620 respectivamente.

Comparativa histórica E2B mobile-v1 (4k) frente a E4B mobile-v1 (8k), sobre 38 sesiones legislativas no vistas:

| Métrica | E2B (4k) | E4B (8k) |
|---|---|---|
| Notas contradictorias | 17 % | 11 % |
| Afirmaciones sin respaldo | 5 % | 7 % |
| Cobertura de puntos de referencia | 0,92 | 0,94 |
| Exactitud sustantiva de decisiones | 75 % | 75 % |
| Asignación sustantiva de tareas | 66 % | 76 % |
| Tasa de contradicción resumen-notas | 10 % | 8 % |
| Calidad del título (1–5) | 4,05 | 4,29 |

Rendimiento en OPPO Reno7 (Dimensity 900, 8 GB RAM), contexto 4k, prompt de lectura de 2.881 tokens:

| Métrica | LiteRT-LM 0.17.1 CPU | LiteRT-LM 0.17.1 GPU (fp32 + MTP) | Motor bifurcado CPU (`mfa/`) |
|---|---|---|---|
| RSS pico en arranque en caliente | 4,58 GB | 3,0 GB (incluye 2,66 GB de controlador GPU; `VmHWM` de 5,5 GB en inicialización) | 2,65 GB |
| RSS pico en primera ejecución | 5,04 GB | 3,06 GB | ≈ 2,7 GB (3,01 GB antes de optimizar la liberación de páginas del embedder) |
| Velocidad de prefill | 41 tok/s | 16–27 tok/s | 43 tok/s |
| Velocidad de decodificación | ~3,5 tok/s | ~1–2,5 tok/s | ~4 tok/s |

## Requisitos de hardware

- VRAM/RAM para inferencia: 2,65 GB de pico de RSS en CPU con el motor bifurcado (`mfa/`), configuración de 4k; 2,82 GB con contexto de 8k; con LiteRT-LM sin modificar, 4,58–5,04 GB.
- GPU recomendadas: no disponible; los datos del autor muestran que en el Dimensity 900 el modo GPU (fp32 + MTP) es más lento y consume más memoria que la CPU.
- Cabe en GPU de consumo: no aplica en la práctica para este empaquetado, que está orientado a CPU móvil; no hay datos para GPU de escritorio.
- Opciones de despliegue: LiteRT/LiteRT-LM (rama `mobile-fused-attention`, modo CPU), y el motor bifurcado `vieenrose/LiteRT-LM` con los gráficos de `mobile-v2/mfa/`. vLLM, llama.cpp, Ollama, TGI: no disponible para este formato.
- Latencia y throughput: prefill 43 tok/s y decodificación ~4 tok/s en CPU de Dimensity 900 con el motor bifurcado; el contexto de 8k cuesta entre un 10 % y un 20 % de velocidad.
- Dispositivo de referencia: OPPO Reno7 (Dimensity 900, 8 GB RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Contradicción / cobertura | Licencia | Estado |
|---|---|---|---|---|---|
| Prime4 (este repositorio, `mobile-v2/`) | no disponible (gráfico de 2,26 GB) | 4k (ventana deslizante) | 2,90 / 9,04 %; d3 0,694 | Apache 2.0 | Retirado (soporte heredado) |
| Prime6 v2 | no disponible (gráfico de 1,90 GB, ~3,0 bpw) | 32k en una sola pasada | 2,05 / 8,12 %; d3 0,6620 | Apache 2.0 | Actual (usado por Prime Minutes 0.59.0) |
| Prime6-3.5GB | no disponible (gráfico de 2,66 GB) | 32k en una sola pasada | 2,23 / 7,64 %; d3 0,698 | Apache 2.0 | Retirado |
| Prime6-2GB v1 | no disponible (gráfico de 1,65 GB, ≤2,5 bpw) | 32k en una sola pasada | 4,44 / 14,37 %; d3 0,6145 | Apache 2.0 | Retirado |
| E2B `mobile-v1` | no disponible | 4k | 17 % contradictorias en 38 sesiones legislativas; cobertura 0,92 | Apache 2.0 | Retirado |

## Limitaciones y advertencias

- El autor declara el modelo oficialmente retirado: desde Prime Minutes 0.59.0 la aplicación usa Prime6 v2 para resúmenes y preguntas.
- Idioma limitado al chino tradicional (`zh-TW`); no hay datos de rendimiento en chino simplificado ni en otras lenguas.
- Acuerdo de protocolo estricto: `mobile-v2/` exige `mobile-v2/system_prompt.txt` (máximo 8 notas por segmento) y un contexto de 4k; usar el prompt de `mobile-v1` o el gráfico incorrecto degrada las notas.
- En AliMeeting la cobertura de referencia cae 0,05 respecto a `mobile-v1` (diferencia estadísticamente significativa), por lo que Prime4 no es la mejor opción en reuniones de negocios convencionales.
- Riesgo de contenido sin respaldo: 0,12 % de afirmaciones sin fundamento en la evaluación del autor, y tasas de contradicción del 8–12 % según el dominio.
- Recuento de aciertos de decisiones en el 75 % en la evaluación histórica: no es fiable para actas legales o de cumplimiento sin revisión humana.
- El modo GPU oficial (fp32 + MTP) no es viable para el límite de memoria: solo el motor bifurcado en CPU cabe bajo 3 GB.
- Estructura del repositorio confusa: la raíz contiene pesos de `mobile-v1`; la carpeta `mobile-v2/` alberga Prime4.
- Licencia Apache 2.0: en principio permite uso comercial, pero el modelo base y cualquier redistribución deben cumplir también las condiciones del modelo de origen `google/gemma-4-E4B-it`.
- El repositorio ocupa 16,7 GB, con gráficos de 2,26 GB y 170 MB para el embedder; la descarga y el almacenamiento en móvil son considerables.

## Enlaces

- [Ficha del modelo en Hugging Face](https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Modelo anterior: Luigi/gemma-4-E2B-meeting-agent-zh](https://huggingface.co/Luigi/gemma-4-E2B-meeting-agent-zh)
- [Modelo actual: Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT](https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT)
- [Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT](https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT)
- [Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT](https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT)
- [Código, protocolo de agente y herramientas de evaluación](https://github.com/vieenrose/meeting-summarizer)
- [Especificación de integración en VoxSumDroid](https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md)
- [Protocolo de integración de versiones anteriores](https://github.com/vieenrose/meeting-summarizer/blob/main/docs/integration-previous-versions.md)
- [Motor LiteRT-LM con atención fusionada para móvil (rama `mobile-fused-attention`)](https://github.com/vieenrose/LiteRT-LM/tree/mobile-fused-attention)
