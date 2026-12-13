# IAmGodIAm/ft-gpt-oss-failure-mode-lora

## Resumen

El modelo `ft-gpt-oss-failure-mode-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `openai/gpt-oss-20b` (revisión `6cee5e81ee83917806bbde320786a8fb61efebee`, licencia Apache 2.0). Lo desarrolla el usuario IAmGodIAm en el marco de la pista "ft-gpt-oss" de un evento de post-entrenamiento denominado Halo. Su propósito es muy concreto: clasificar cada paso de una trayectoria de agente en una de seis categorías de fallo predefinidas por el equipo (CLEAN, Shortcut Spiral, Confidence Mirage, Phantom Verification, Tunnel Vision, Deferred Debt).

El problema que aborda es la observabilidad de flotas de agentes: si un agente no puede nombrar sus propios modos de fallo, tampoco puede enrutarlos, detenerlos o repararlos. El modelo base razona bien pero no conoce los límites de esta taxonomía interna, mientras que el adaptador ajustado sí. Según la model card, el adaptador alcanza un macro-F1 de 1.0000 en las tres semillas de evaluación, frente a 0.7889 del modelo base.

Es relevante ahora porque demuestra un patrón de post-entrenamiento muy barato (16 MB de adaptador, 132 segundos de entrenamiento en una H100) para tareas de clasificación estructurada sobre modelos de razonamiento. Conviene leerlo, no obstante, como una prueba de concepto metodológica más que como un clasificador listo para producción: la evaluación es sintética y comparte generador con el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (base: openai/gpt-oss-20b) |
| Parametros totales | No disponible para el adaptador (16 MB en safetensors); base gpt-oss-20b: 20.000 millones |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 512) |
| Tipos de cuantizacion | No disponible; los expertos MoE del base son tensores MXFP4 fusionados decodificados a bf16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el adaptador; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Rango LoRA | r16, alpha 32, dropout 0.05 |
| Modulos objetivo | Atención q/k/v/o únicamente |
| Epocas | 2 |
| Batch efectivo | 16 (2x8) |
| Learning rate | 1e-4, coseno, warmup 2 |
| Semilla de entrenamiento | 617 |
| Hardware de entrenamiento | 1x H100 SXM 80GB (Lambda Cloud) |
| Tiempo de entrenamiento | 132,2 s (72 pasos) |
| Loss final de entrenamiento | 0,01444 |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las proyecciones de atención q/k/v/o del modelo base. Los expertos MoE del gpt-oss-20b son tensores MXFP4 fusionados que se decodifican a bf16 y no son objetivos de LoRA, de modo que el ajuste no modifica el enrutador ni los expertos. La receta usa el template multiturno de gpt-oss con un marcador de finalización en el canal final, atención eager y attention sinks congelados (`reset_sinks` en false), con `router_aux_loss_coef` de 0,001.

Los datos son un conjunto sintético de modos de fallo ("alt2"), con 600 filas de entrenamiento (100 por clase) y 240 de evaluación (40 por clase), publicados en `IAmGodIAm/ft-gpt-oss-failure-mode-sft`. El entrenamiento se completó en 72 pasos con `packing` desactivado y longitud máxima de 512. La evaluación se hizo emparejando base y adaptador sobre el mismo prompt harmony con razonamiento bajo, temperatura 0,2, top_p 0,95, 256 tokens nuevos y tres semillas (617, 618, 619), con N=240 por semilla; las salidas no parseables se contabilizan como error.

## Capacidades

- Clasificación de pasos de trayectoria de agente en seis clases cerradas de fallo: CLEAN, Shortcut Spiral, Confidence Mirage, Phantom Verification, Tunnel Vision y Deferred Debt.
- Emisión de la etiqueta en el canal final mediante el template harmony del modelo base.
- Razonamiento interno heredado del gpt-oss-20b (el prompt de evaluación usa razonamiento en nivel bajo).
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso específicas del adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta un modo "thinking" explícito más allá del canal de razonamiento heredado del base.

## Casos de uso

- Enrutamiento de fallos en flotas de agentes: cada paso de trayectoria se clasifica con el adaptador y, según la etiqueta, el orquestador decide si continuar, detener o reparar el paso. La taxonomía cerrada permite reglas deterministas sobre la salida.
- Detección de "verificación fantasma": marcar pasos en los que el agente afirma haber comprobado algo sin evidencia, para disparar una revisión manual o un reintento con herramientas reales.
- Control de calidad en pipelines de evaluación de agentes: etiquetar automáticamente trayectorias sintéticas o de laboratorio antes de incorporarlas a un banco de pruebas, aprovechando que el adaptador fue entrenado con el mismo generador de plantillas.
- Telemetría y análisis de incidentes: agregar las etiquetas por sesión para identificar qué modo de fallo domina en un despliegue y priorizar correcciones.
- Filtro previo en sistemas de supervisión: usar el adaptador como clasificador barato (16 MB, inferencia sobre el base) que descarte trayectorias CLEAN antes de pasarlas a un revisor más caro.
- Investigación en post-entrenamiento: servir como referencia reproducible de una receta LoRA SFT sobre gpt-oss-20b con métricas pareadas base/adaptador y una puerta de calidad congelada de antemano.

## Benchmarks y rendimiento

Resultados medidos por el autor, N=240 por semilla, tres semillas:

| Ejecucion | Accuracy | Macro-F1 | Fallos de parseo |
|---|---|---|---|
| base 617 | 0,7917 | 0,7951 | 0 |
| base 618 | 0,8000 | 0,8045 | 0 |
| base 619 | 0,7667 | 0,7671 | 0 |
| base media | 0,7861 | 0,7889 | 0 |
| tuned 617/618/619 | 1,0000 cada una | 1,0000 cada una | 0 |

Delta de macro-F1: +21,11 puntos porcentuales. F1 por clase del adaptador: 1,0000 en las seis clases y en las tres semillas. La puerta de calidad (macro-F1 >= 0,85, >= base + 10 pp y fallos de parseo <= 5 %) se superó en todas las variantes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 16 MB; el coste real de inferencia es el del modelo base gpt-oss-20b, no disponible en detalle en la información proporcionada.
- Entrenamiento verificado en 1x H100 SXM 80GB con 132,2 s de ejecución y 72 pasos.
- Evaluación realizada en la misma H100 SXM 80GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base (los expertos MoE están en MXFP4).
- GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: no se documentan en la model card; el adaptador es un safetensors compatible con el flujo estándar de PEFT sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La comparación más directa es contra el propio modelo base sin adaptador:

| Modelo | Parametros | Contexto | Macro-F1 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-gpt-oss-failure-mode-lora | Adaptador 16 MB sobre gpt-oss-20b | No disponible | 1,0000 | No disponible (base Apache 2.0) | Hugging Face |
| openai/gpt-oss-20b (base) | 20.000 millones | No disponible | 0,7889 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluación es sintética y plantillada, generada por la misma familia de generadores que el entrenamiento; un macro-F1 de 1,0000 mide ajuste a la taxonomía y a la plantilla, no generalización a trayectorias reales.
- El autor declara explícitamente que se requiere un conjunto de validación con trayectorias reales antes de cualquier afirmación de generalización.
- Solo se usó una semilla de entrenamiento (617); la evaluación se repitió con tres semillas.
- El adaptador solo toca las proyecciones de atención; los expertos MoE y el enrutador permanecen congelados, lo que limita la adaptación de conocimiento.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Licencia del adaptador no disponible; verificar antes de uso comercial, aunque el base es Apache 2.0.
- Idiomas soportados no disponibles; la tarea está definida sobre etiquetas en inglés.
- Longitud de contexto efectiva del adaptador no documentada; el entrenamiento usó 512 tokens, lo que puede limitar trayectorias largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/IAmGodIAm/ft-gpt-oss-failure-mode-lora
- Dataset SFT: https://huggingface.co/IAmGodIAm/ft-gpt-oss-failure-mode-sft
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de código y scripts de reproducción: no disponible en la información proporcionada.
- Paper o blog técnico: no disponible en la información proporcionada.
