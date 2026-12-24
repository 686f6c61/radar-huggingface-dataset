# ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters

## Resumen

`swissai-apertus-v1p5-8b-turbo-drafters` es una coleccion de borradores (drafters) EAGLE-3 independientes disenados para acelerar la inferencia de `swiss-ai/Apertus-v1.5-8B` mediante decodificacion especulativa. Lo publica la organizacion `ada-ai-org` bajo licencia Apache 2.0 y en el ecosistema de la libreria `rill-flow`, con un tamano de repositorio de 0,4 GB.

Cada drafter es un modelo de una sola capa con cuello de botella (`draft_hidden_size=1024`, `draft_vocab_size=32768`, capas auxiliares `[2, 16, 30]` mas el estado oculto final) de aproximadamente 137 MB. Su funcion no es generar texto de forma autonoma, sino proponer secuencias de tokens candidatas que el modelo base verifica en un solo paso, reduciendo la latencia por token generado.

La relevancia practica reside en que el repositorio incluye tres variantes entrenadas con objetivos distintos (`opd-hass`, `hass-soft8` y `hass-soft8-s1000`) y la model card reporta tasas de generacion de hasta 335,8 tok/s en modo estable y 614,8 tok/s en pico segun la configuracion de cuantizacion. Es material especializado para ingenieria de inferencia, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 drafter de 1 capa con cuello de botella (`draft_hidden_size=1024`), capas auxiliares `[2, 16, 30]` + estado oculto final |
| Parametros totales | No disponible de forma exacta; el repo ocupa 0,4 GB con tres variantes de ~137 MB cada una |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el drafter; los pesos del modelo base asociado se evaluan en W4A16 Dense y GPTQ |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `swiss-ai/Apertus-v1.5-8B` |
| Vocabulario del borrador | `draft_vocab_size=32768` |
| Biblioteca | `rill-flow` |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El drafter sigue el diseno EAGLE-3: una unica capa transformadora que consume caracteristicas intermedias del modelo base en las capas 2, 16 y 30 junto con el estado oculto final, y produce predicciones sobre un vocabulario reducido de 32.768 entradas. Esta compresion del vocabulario y la profundidad de una sola capa son lo que permite que cada borrador ocupe unos 137 MB, un coste marginal minimo frente a los pesos del modelo de 8.000 millones de parametros que acelera.

El entrenamiento emplea el esquema HASS (`soft_embed_topk=8`, `ttt_self_feed_prob=0.5`) con una perdida `kl_tv_tau`, y en la variante OPD se aplica destilacion de politica de borrador (Draft-OPD) sobre rollouts reales de especulacion en arbol del sistema Rill. La variante `opd-hass` se entreno sobre 5.975 rollouts reales de especulacion en arbol con 336.845 tokens rechazados; `hass-soft8` se entreno durante 3.000 pasos sobre 95.000 trazas, y `hass-soft8-s1000` es el punto de control del paso 1.000 de ese mismo entrenamiento.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos que el modelo base `Apertus-v1.5-8B` verifica en paralelo, reduciendo el numero de pasos autoregresivos.
- Borrador independiente (standalone): se puede cargar y evaluar por separado, sin depender de un artefacto empaquetado.
- Especulacion en arbol con reordenacion global: la model card indica que los puntos de control HASS pasan por defecto a borrador en arbol con CUDA graphs discretas y reranking global en Rill (`Rill-wt-spec-cg @ 439314eae`, PR #1571).
- Compatibilidad con modelos cuantizados del base: las metricas se reportan tanto en W4A16 Dense como en configuraciones GPTQ (`w14336`, `w16384`, `w18432`).
- Generacion de texto, razonamiento, codigo o capacidades multilingues: no son capacidades propias del borrador; dependen integramente del modelo base.
- No soporta tool calling ni comportamiento de agente por si mismo: es un componente de inferencia.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar el drafter junto a `Apertus-v1.5-8B` en un servidor vLLM o Rill para reducir el tiempo por token en cargas interactivas, aprovechando las tasas de 284,5 a 335,8 tok/s en modo estable que reporta la model card.
- Generacion de codigo en produccion: en pipelines donde el modelo base ya se usa para completar codigo, el drafter acelera el bucle de decodificacion sin cambiar el modelo generador ni la calidad de las salidas verificadas.
- Chat multi-turno con presupuesto de latencia estricto: al acelerar la generacion se puede atender a mas usuarios concurrentes con la misma GPU o reducir el tiempo de primera respuesta percibido.
- Despliegue en GPU consumer: al ser un componente de 137 MB, cabe en tarjetas con 8-12 GB de VRAM junto a una cuantizacion W4 del modelo base, sin exigir un segundo acelerador.
- Evaluacion comparativa de politicas de borrador: los tres puntos de control incluidos (`opd-hass`, `hass-soft8`, `hass-soft8-s1000`) permiten medir el compromiso entre tasa de aceptacion y latencia con distintas configuraciones de cuantizacion.
- Integracion en frameworks de decodificacion especulativa: sirve como referencia de implementacion de EAGLE-3 con `draft_hidden_size=1024` y `aux_layer_ids=[2, 16, 30]` para reproducir el entrenamiento o adaptarlo a otros modelos de la familia Apertus.
- Investigacion sobre destilacion de borradores: el uso de Draft-OPD con rollouts reales y tokens rechazados como senal de entrenamiento es un caso de estudio reproducible con el codigo y los datos citados.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos de calidad (MMLU, HumanEval, GSM8K). Los datos disponibles son metricas internas de rendimiento de la aceleracion especulativa:

| Variante | Mejor configuracion reportada | Metrica |
|---|---|---|
| `opd-hass` | Dense W4A16 Ceil | 409,7 tok/s estable / 550,2 pico, tau=3,609 |
| `opd-hass` | `w16384` GPTQ | 614,8 tok/s pico, Gen tau=2,602 |
| `hass-soft8` | Dense W4A16 Gen | 284,5 tok/s estable, 8,231 ms |
| `hass-soft8` | `w18432` Gen | 306,9 tok/s estable / 521,7 pico |
| `hass-soft8` | `w14336` Ceil | 501,8 tok/s estable / 614,2 pico, tau=3,835 |
| `hass-soft8-s1000` | `w14336` Ceil | 502,2 tok/s estable, 7,528 ms |
| `hass-soft8-s1000` | `w14336` Gen | 335,8 tok/s estable, 7,287 ms |
| `hass-soft8-s1000` | `w18432` Ceil | 454,7 tok/s estable / 577,3 pico |

Comparacion de la familia `swissai-apertus-v1p5-8b-turbo-*` publicada por el autor:

| Repo | Ancho FFN | PPL en W4 | Gen 10p estable | Ceil 5p estable (pico) |
|---|---|---|---|---|
| `-o1` | 21504 (sin perdida) | ~4,6 | 284,5 tok/s | 409,7 tok/s (550,2) |
| `-o2` | 18432 (-14,3%) | 4,8013 | 306,9 tok/s | 454,7 tok/s (577,3) |
| `-o3` | 16384 (-23,8%) | 5,3347 | 330,7 tok/s | 454,7 tok/s (614,8) |
| `-o4` | 14336 (-33,3%) | 5,7981 | 335,8 tok/s | 502,2 tok/s (614,2) |
| `-drafters` (este repo) | — | — | Borradores EAGLE-3 independientes | — |

## Requisitos de hardware

- VRAM del drafter: cada variante ocupa aproximadamente 137 MB en pesos; en inferencia con estados de CUDA graph el consumo efectivo es mayor, pero la model card no lo cuantifica.
- Modelo base acompanante: los pesos del modelo completo son de 8.000 millones de parametros; en cuantizacion W4A16 o GPTQ el grueso de la VRAM lo consume `Apertus-v1.5-8B`, no el borrador.
- GPU recomendadas: no disponibles de forma explicita. Las metricas se obtuvieron con CUDA graphs en el sistema Rill, pero el modelo de GPU empleado no se indica.
- GPU consumer: al tratarse de un componente de ~137 MB, el limitante es el modelo base; una cuantizacion W4 de 8B cabe en tarjetas de 8-12 GB como RTX 4070 o RTX 4090, y el borrador no anade una carga significativa.
- Opciones de despliegue: Rill (`rill-flow`), con CUDA graphs discretas y reranking global habilitados por defecto para los puntos de control HASS. No se menciona soporte en la model card para vLLM, llama.cpp, Ollama o TGI.
- Parametro recomendado: `RILL_FLOW_EAGLE3_W4=head64`.
- Latencia y throughput: 7,287 ms a 335,8 tok/s en modo estable y hasta 614,8 tok/s en pico segun la variante y la configuracion de cuantizacion.

## Comparativa con modelos similares

| Aspecto | Este repo | `swissai-apertus-v1p5-8b-turbo-o1` a `-o4` | Modelo base `Apertus-v1.5-8B` |
|---|---|---|---|
| Tipo | Borradores EAGLE-3 independientes | Modelos podados con ancho FFN reducido | Modelo generador completo |
| Parametros | ~137 MB por variante | 8B con FFN reducido hasta -33,3% | 8B |
| Funcion | Acelerar decodificacion | Servir generacion con coste reducido | Generacion de proposito general |
| Licencia | Apache 2.0 | No disponible en la informacion | No disponible en la informacion |
| Disponibilidad | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Hugging Face, misma organizacion | Hugging Face, `swiss-ai` |

No se dispone de comparacion con borradores EAGLE-3 de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto valido por si mismo: es un borrador que depende de `swiss-ai/Apertus-v1.5-8B` y de un runtime que implemente verificacion especulativa. Fuera de ese contexto su salida carece de utilidad.
- La latencia y la tasa de aceptacion dependen de la configuracion de cuantizacion del base (`w14336`, `w16384`, `w18432`, Dense W4A16) y del tamano del arbol especulativo; las cifras de la model card no son extrapolables a otros modelos base.
- No hay datos publicados sobre sesgos, riesgo de alucinacion o cobertura idiomatica del borrador; cualquier comportamiento de ese tipo procede del modelo base.
- La integracion documentada es especifica de Rill (`Rill-wt-spec-cg @ 439314eae`, PR #1571). Otros frameworks no estan soportados segun la informacion disponible.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye evaluacion independiente ni validacion externa.
- La licencia Apache 2.0 permite uso comercial del borrador, pero las condiciones del modelo base deben verificarse por separado.
- El campo `pipeline` de la ficha de Hugging Face no esta disponible, por lo que no se declara una tarea estandar asociada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-drafters
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Variante `-o1`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o1
- Variante `-o2`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o2
- Variante `-o3`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o3
- Variante `-o4`: https://huggingface.co/ada-ai-org/swissai-apertus-v1p5-8b-turbo-o4
- Referencia de codigo citada en la model card: `Rill-wt-spec-cg @ 439314eae`, PR #1571 (no se proporciona URL)
