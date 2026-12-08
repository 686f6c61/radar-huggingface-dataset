# Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT

## Resumen

Prime4 es un modelo de lenguaje especializado en la generación de notas y resúmenes de reuniones en chino tradicional (zh-TW), desarrollado por el usuario Luigi a partir de `google/gemma-4-E4B-it`. Su propósito es procesar transcripciones de reuniones directamente en el dispositivo (CPU de un teléfono móvil), leyendo el texto por ventanas de aproximadamente 1.500 tokens junto con un registro comprimido de 1.200 tokens, y produciendo notas breves con marcas de tiempo que cubren decisiones, tareas pendientes, propuestas, asuntos abiertos y datos clave. Posteriormente consolida esas notas en un resumen coherente y un titular de una línea.

El modelo se distribuye en formato LiteRT-LM (TFLite), con un grafo principal de 2,26 GB y un pico de memoria de 2,65 GB en un OPPO Reno7 con 8 GB de RAM. Está pensado para el motor LiteRT-LM, concretamente una bifurcación del mismo (`mobile-fused-attention`) en modo CPU, que es la única configuración que cabe en un presupuesto de 3 GB de memoria. La arquitectura subyacente es la de Gemma 4 E4B, un transformer con atención fusionada cuantizada a INT8 para el despliegue móvil.

Se trata de la versión E4B de un modelo anterior E2B (`mobile-v1`), con el mismo protocolo de agente y formato de notas, pero con menor tasa de errores factuales a costa de una inferencia unas tres veces más lenta. El autor indica que la nueva aplicación Prime Minutes App ya ha migrado a los modelos Prime6, por lo que este repositorio se mantiene como soporte de la versión antigua y como referencia de evaluación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B) con atención fusionada, exportado a LiteRT/TFLite |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4k tokens (ventana deslizante; ~1.500 tokens de transcripción + 1.200 de registro por ventana) |
| Tipos de cuantizacion | INT8 (atención fusionada), GPTQ con redondeo a la rejilla entera de Google; pesos empaquetados en el grafo TFLite |
| Idiomas soportados | Chino tradicional (zh-TW) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT-LM), safetensors en el repositorio, SentencePiece para el tokenizador |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ha sometido a un ajuste fino en dos fases. La primera es un ajuste supervisado (SFT) sobre un conjunto de datos de lectura de notas y conversión de texto a listas de alta densidad, al que se añadió un tercer dominio: programas de televisión financieros de Taiwán. La segunda fase consiste en una ronda de destilación en política (on-policy distillation): el modelo estudiante lee transcripciones de entrenamiento con la arquitectura de despliegue real y se entrena con las distribuciones de probabilidad del top-20 de siguientes tokens generadas por Gemma-4-31B sobre las secuencias producidas por el propio estudiante.

El proceso de exportación es idéntico al de `mobile-v1`: tras fusionar los pesos, se aplica GPTQ para redondear a la rejilla entera de Google y se reescriben bit a bit en el grafo móvil, tras lo cual se fusionan las capas de atención para el motor bifurcado. La capa de embeddings y el tokenizador son idénticos bit a bit a los de `mobile-v1`; solo cambian el grafo principal y el system prompt. La única diferencia en el system prompt es que el límite de notas por segmento pasa de 5 a 8, coherente con el entrenamiento y la evaluación. Se mantienen los 4k de contexto, las ventanas de ~1.500 tokens de transcripción, los 1.200 tokens de registro de reinicio, `read_max` en 400 y la misma configuración de muestreo.

## Capacidades

- Generación de notas de reunión con marcas de tiempo: decisiones, tareas pendientes, propuestas, asuntos sin resolver y datos clave.
- Consolidación de notas en un resumen coherente y un titular de una línea.
- Procesamiento por ventanas con memoria comprimida entre ventanas (protocolo de agente de 4k tokens).
- Lectura de transcripciones de reuniones de dominios diversos: reuniones de negocios, sesiones de comités legislativos y programas financieros televisados.
- Ejecución completamente en dispositivo (CPU móvil), sin conexión a servicios externos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcial, mediante el protocolo de lectura por ventanas con registro de reinicio.
- Capacidades multilingües: limitadas al chino tradicional (zh-TW).
- Capacidades especiales: modo de lectura con ventana deslizante y límite configurable de notas por segmento; no se documentan visión ni audio.

## Casos de uso

- Resumen de reuniones de negocios en tiempo real: el modelo lee la transcripción por ventanas de ~1.500 tokens y produce notas con marcas de tiempo, adecuado para aplicaciones móviles que capturan audio y lo transcriben localmente.
- Actas de sesiones legislativas: evaluado sobre 13 sesiones de comités legislativos de Taiwán, con una tasa de notas contradictorias del 9,6%, útil para generar actas preliminares que un revisor humano valida después.
- Resumen de programas financieros televisados: el dominio añadido en el ajuste fino mejora la cobertura de puntos de referencia de 0,65 a 0,76, lo que lo hace útil para boletines de resumen de contenido económico.
- Extracción de tareas pendientes y responsables: el modelo identifica tareas y asignaciones con una tasa de asignación sustantiva del 76% en la versión E4B, aplicable a la generación automática de listas de acción tras una reunión.
- Generación de titulares y resúmenes ejecutivos: la consolidación de notas en un titular de una línea permite alimentar paneles de control o notificaciones push con el resumen de la reunión.
- Procesamiento offline en dispositivos de gama media: con un pico de 2,65 GB en un OPPO Reno7, es viable en aplicaciones que deben funcionar sin conexión y sin enviar transcripciones a la nube por motivos de privacidad.
- Referencia de evaluación y comparación de modelos: el repositorio conserva este modelo como base de comparación frente a la familia Prime6 en tareas de resumen de reuniones en chino tradicional.

## Benchmarks y rendimiento

Evaluación sobre 43 reuniones de prueba reservadas (no incluidas en el entrenamiento): 10 programas financieros de Taiwán, 13 sesiones de comités legislativos y 20 reuniones de negocios AliMeeting. Motor bifurcado en CPU con 4k de contexto y Gemma-4-31B como juez.

| Métrica (mobile-v1 → Prime4) | Financiero (10) | Legislativo (13) | AliMeeting (20) |
|---|---|---|---|
| Proporción de notas contradictorias con la transcripción (menor es mejor) | 15,8% → 11,7% | 10,6% → 9,6% | 8,5% → 8,0% |
| Cobertura de puntos de referencia en resumen de alta densidad (mayor es mejor) | 0,65 → 0,76 | 0,96 → 0,97 | 0,96 → 0,91 |

En el conjunto de 43 reuniones, la proporción de notas contradictorias baja una media de 1,5 puntos porcentuales (IC 95%: −2,9 a −0,2), mejora estadísticamente significativa. Prime4 genera de media 1,2 notas más por reunión. La cobertura sube en el dominio financiero (+0,11), se mantiene en el legislativo y baja en AliMeeting (−0,05, significativo).

Comparación histórica E2B mobile-v1 (4k) frente a E4B mobile-v1 (8k) sobre 38 sesiones legislativas no entrenadas, con LiteRT-LM original de 8k y Gemma-4-31B como juez:

| Métrica | E2B mobile-v1 (4k) | E4B mobile-v1 (8k) |
|---|---|---|
| Notas contradictorias con la transcripción | 17% | 11% |
| Afirmaciones sin respaldo | 5% | 7% |
| Cobertura de puntos de referencia | 0,92 | 0,94 |
| Precisión sustantiva de decisiones | 75% | 75% |
| Asignación sustantiva de tareas pendientes | 66% | 76% |
| Contradicción entre resumen coherente y notas | 10% | 8% |
| Calidad del titular (1–5) | 4,05 | 4,29 |

En 13 de esas reuniones, con el motor bifurcado en CPU y 4k, el E4B obtiene resultados casi idénticos: contradicciones del 11%, cobertura de 0,93, decisiones del 75% y tareas pendientes del 76%. El contexto de 8k solo eleva la recuperación de decisiones del 73% al 80%, con una pérdida de velocidad del 10–20% (pico RSS de 2,65 GB en 4k frente a 2,82 GB en 8k), por lo que se recomienda 4k.

Rendimiento en OPPO Reno7 (Dimensity 900, 8 GB de RAM), contexto de 4k y prompt de lectura de 2.881 tokens:

| Métrica | LiteRT-LM 0.17.1 CPU | LiteRT-LM 0.17.1 GPU (fp32 + MTP) | Motor bifurcado CPU (`mfa/`) |
|---|---|---|---|
| Pico RSS en arranque en caliente | 4,58 GB | 3,0 GB (incluye 2,66 GB de controlador GPU; `VmHWM` de 5,5 GB en inicialización) | 2,65 GB |
| Pico RSS en primera ejecución | 5,04 GB | 3,06 GB (5,5 GB durante la inicialización) | ≈2,7 GB (3,01 GB antes de liberar páginas de embeddings) |
| Velocidad de prefill | 41 tok/s | 16–27 tok/s | 43 tok/s |
| Velocidad de decodificación | ~3,5 tok/s | ~1–2,5 tok/s | ~4 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 2,65 GB de RSS en CPU con contexto de 4k; aproximadamente 2,7 GB en la primera ejecución; 2,82 GB con contexto de 8k.
- GPU recomendadas: no aplica; el autor indica que en el chip probado la GPU es más lenta y consume más memoria que la CPU. No se documentan GPU de escritorio.
- Cabe en GPU de consumo: no disponible; el objetivo es CPU móvil.
- Dispositivos de referencia: OPPO Reno7 (Dimensity 900, 8 GB de RAM) y Samsung Note 10+ para los modelos Prime6.
- Opciones de despliegue: motor LiteRT-LM, rama `mobile-fused-attention` (repositorio `vieenrose/LiteRT-LM`), en modo CPU; LiteRT-LM 0.17.1 original como alternativa (mayor consumo de memoria). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 43 tok/s y decodificación de ~4 tok/s en el motor bifurcado CPU; el E4B es aproximadamente tres veces más lento que el E2B equivalente.

## Comparativa con modelos similares

| Modelo | Enfoque | Grafo principal | Pico de memoria | Contradicciones (por mil caracteres / unidad) | Afirmaciones sin respaldo | Cobertura d3 | Licencia |
|---|---|---|---|---|---|---|---|
| Prime4 (este modelo) | Notas por ventanas de 4k (generación anterior) | 2,26 GB | 2,65 GB (Reno7) | 2,90 / 9,04% | 0,12% | 0,694 | Apache 2.0 |
| Prime6-3.5GB | Resumen único de 32k (prioriza calidad) | 2,66 GB | 3,32–3,33 GB (Note 10+) | 2,23 / 7,64% | 0,14% | 0,698 | no disponible |
| Prime6-2GB | Resumen único de 32k (versión ligera ≤2,5 bpw) | 1,65 GB | 1,98 GB (Note 10+) | 4,44 / 14,37% | 0,56% | 0,6145 | no disponible |

## Limitaciones y advertencias

- Idioma limitado al chino tradicional (zh-TW); no se documenta soporte de otros idiomas.
- Contexto efectivo de 4k mediante ventana deslizante; la información fuera de la ventana y del registro comprimido de 1.200 tokens se pierde.
- Tasa de notas contradictorias con la transcripción del 8–12% según el dominio, y de afirmaciones sin respaldo del 0,12% en la evaluación agregada; requiere revisión humana en contextos críticos.
- En reuniones de negocios tipo AliMeeting, la cobertura baja respecto a la versión anterior (−0,05, significativo); el autor recomienda Prime4 salvo que el caso de uso sea casi exclusivamente ese dominio.
- El modelo está diseñado para el motor bifurcado en CPU; usar el motor original o la GPU eleva el consumo de memoria por encima de 3 GB y degrada la velocidad.
- El repositorio mezcla la versión antigua `mobile-v1` en la raíz y Prime4 en `mobile-v2/`; usar los pesos de `mobile-v2/` con su propio `system_prompt.txt` (límite de 8 notas por segmento).
- El autor señala que la aplicación Prime Minutes ya ha migrado a la familia Prime6; este modelo se mantiene como soporte de la versión antigua y como referencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` y de los datos de entrenamiento.
- No se documentan sesgos específicos ni evaluaciones de seguridad; la evaluación se limita a calidad de resumen con un juez automático (Gemma-4-31B).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión anterior E2B: https://huggingface.co/Luigi/gemma-4-E2B-meeting-agent-zh
- Prime6-3.5GB: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Prime6-2GB: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Código, protocolo de agente y herramientas de evaluación: https://github.com/vieenrose/meeting-summarizer
- Especificación de integración en la app: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Protocolo de versiones anteriores: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/integration-previous-versions.md
- Motor LiteRT-LM bifurcado: https://github.com/vieenrose/LiteRT-LM/tree/mobile-fused-attention
