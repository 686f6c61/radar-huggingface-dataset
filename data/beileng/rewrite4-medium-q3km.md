# beileng/rewrite4-medium-q3km

## Resumen

`rewrite4-medium-q3km` es una cuantización GGUF Q3_K_M del modelo `rewrite4-medium`, un modelo de 27 320 697 856 parámetros (27B densos) especializado en la reescritura de novelas web chinas para eliminar el llamado "sabor a IA" (八股, clichés generados por LLM). Lo desarrolla el usuario `beileng` y parte del modelo base `Qwen/Qwen3.8-27B`, sobre el que se ha aplicado un ajuste fino orientado a tareas de edición literaria. No es un modelo de creación ni de continuación de texto: su función es recibir un fragmento de prosa ya generado por otro modelo (con marcas de probabilidad de cliché adjuntas) y devolver una reescritura con estilo más humano, preservando la trama y la voz de los personajes.

La relevancia actual del modelo radica en su enfoque de "JEV scoring driven rewriting": el modelo consume una puntuación externa de probabilidad de cliché (`jevnovel3 0.8B`) por frase y produce una cadena de pensamiento editorial antes de reescribir. La versión Q3_K_M ocupa 13,7 GB en disco (12,8 GiB) y está pensada para despliegue local con llama.cpp, siendo una de las cuantizaciones más agresivas de la familia. El autor recomienda IQ4_XS (14,4 GB) como opción principal para la mayoría de usuarios y FP8 para servicios en producción.

La cuantización incorpora una imatrix y el modelo incluye un cabezal MTP (multi-token prediction) reentrenado para decodificación especulativa, lo que acelera la inferencia en llama.cpp y vLLM. El modelo está licenciado bajo Apache 2.0 y solo declara soporte para chino (zh).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con cabezal MTP para decodificación especulativa |
| Parámetros totales | 27 320 697 856 (27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el autor recomienda `14336 ~ 16384` tokens en servidor) |
| Tipos de cuantización | Q3_K_M (esta versión); la familia incluye IQ4_XS, FP8 (W8A8) y NVFP4 v3 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base también en safetensors |
| Tamaño del repositorio | 13,7 GB (12,8 GiB) |
| Cuantización con imatrix | Sí |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros derivado de Qwen3.8-27B. Sobre esa base se ha aplicado un ajuste fino con LoRA de rango efectivo personalizado por módulo, entrenado sobre el dataset `v15` (publicado como `beileng/rewrite-v15`). El entrenamiento se orienta a la tarea de reescritura editorial: el modelo aprende a generar una cadena de pensamiento que diagnostica clichés, traducciones literales, descomposición excesiva de acciones y problemas de ritmo, y a continuación emite el texto reescrito tras las etiquetas think.

Una innovación destacable es el cabezal MTP (multi-token prediction) reentrenado mediante destilación on-policy con KL, que actúa como decodificador especulativo para acelerar la generación. El autor indica que el dataset `v15` es anterior a la actualización de anclajes de persona de `v16+`, lo que provoca confusiones ocasionales de referente en escenas con múltiples personajes y cambios rápidos de sujeto. La familia incluye también un modelo `rewrite4-flash` con 3B activos (MoE) para inferencia ultrarrápida, y hay planificadas variantes `large` (sobre Qwen4), `small` (9B denso sobre Loop Transformer de SenseTime) y `fast` (Qwen4 35B-A3B).

## Capacidades

- Reescritura de prosa china para eliminar clichés y "sabor a IA", con preservación de trama, personajes y voz narrativa.
- Generación de cadena de pensamiento editorial (diagnóstico de problemas de estilo) antes del texto final.
- Especialización en contenido NSFW, con capacidad declarada de mantener expresividad en escenas adultas.
- Preservación de formato frontend: mantiene etiquetas HTML y barras de estado como `<MagicStatus>` sin pérdida (100% de retención reportada en las pruebas del autor).
- Preservación de idioma y dialecto en el texto reescrito.
- Consumo de puntuaciones externas de probabilidad de cliché (`jevnovel3 0.8B`) por frase, con marcadores `【0.xxx】` o `【NA】` cuando no hay puntuador.
- Decodificación especulativa mediante cabezal MTP integrado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo está orientado a una tarea única de reescritura.
- Capacidades multilingües: limitadas al chino según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Limpieza de manuscritos generados por LLM: un pipeline recibe el texto crudo de otro modelo con marcas de cliché por frase, lo pasa por `rewrite4-medium` y obtiene una versión con estilo más natural para revisión editorial humana. El modelo está entrenado específicamente para esta tarea y su contexto de trabajo recomendado (14K-16K tokens) cubre capítulos completos.
- Preprocesado en plataformas de publicación de novelas web: integración como paso de post-proceso antes de la publicación, reduciendo la detección de contenido generado por IA y mejorando la legibilidad. La preservación del 100% de etiquetas frontend permite mantener barras de estado y marcado sin romper la maquetación.
- Edición asistida para autores: el modelo actúa como editor que diagnostica problemas de ritmo, traducción literal y descomposición de acciones en la cadena de pensamiento, dando al autor un análisis accionable además del texto reescrito.
- Localización de estilo para ficción adulta: la especialización NSFW declarada permite reescribir escenas explícitas manteniendo la expresividad sin caer en eufemismos de IA, un caso donde los modelos generalistas suelen fallar.
- Despliegue local en equipos de consumo: con 13,7 GB en Q3_K_M y decodificación especulativa MTP, el modelo puede ejecutarse en GPUs de 16 GB o en configuraciones con offload a CPU mediante llama.cpp, adecuado para escritores individuales sin infraestructura cloud.
- Investigación sobre detección y eliminación de sesgos estilísticos de LLM: el modelo y su dataset `v15` permiten estudiar qué rasgos lingüísticos delatan la generación automática en chino y cómo se pueden corregir mediante ajuste fino supervisado.
- Servicio de reescritura por API: con FP8 (la variante recomendada para producción) o esta Q3_K_M para entornos de bajo coste, se puede montar un endpoint compatible con la API de OpenAI (el tag `endpoints_compatible` lo indica) para ofrecer reescritura como servicio.

## Benchmarks y rendimiento

El autor publica una evaluación interna basada en JEV (probabilidad media de cliché por frase) sobre un conjunto ciego de 13 muestras de alta dificultad y múltiples géneros. No son benchmarks estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados en esos formatos.

| Métrica | Valor |
|---|---|
| Muestras de evaluación | 13 (conjunto ciego, múltiples géneros) |
| JEV medio del texto original | 0,1692 |
| JEV medio tras reescritura (config. recomendada) | 0,1045 (-38,2%) |
| Frases con JEV ≥ 0,20 en original | 173 |
| Frases con JEV ≥ 0,20 tras reescritura | 54 (-68,8%) |
| Frases con JEV ≥ 0,35 en original | 92 |
| Tasa de truncamiento | 0/13 |
| Solapamiento 4-gram con el original | 0,274 |
| Retención de `<MagicStatus>` | 100% |

Comparativa de configuraciones de muestreo del propio autor:

| Configuración | Truncamiento | JEV medio | Observación |
|---|---|---|---|
| `t=0.90, p=0.95, rp=1.05` | 0-1/12 | 0,0659-0,1033 | Repetition penalty prohibido: provoca pérdida de caracteres y errores de sujeto |
| `t=0.85, top_p=0.90, top_k=20, rp=1.00` | 0/12 | 0,1010 | Solución antigua por falta de `min_p` en vLLM; ya descartada |
| `t=0.90, min_p=0.08, top_p=1.0, top_k=-1, rp=1.00` | 0/13 | 0,1045 | Configuración recomendada actual |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q3_K_M: aproximadamente 13,7 GB de pesos más overhead de contexto KV; con contexto de 14K-16K se recomienda al menos 16 GB de VRAM si se mantiene todo en GPU.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para esta cuantización; A100/H100 para las variantes FP8 en producción. El autor indica que IQ4_XS (14,4 GB) cabe en 16 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más con Q3_K_M o IQ4_XS; en GPUs de 12 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) y vLLM (versiones recientes con soporte de `min_p` y MTP). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Parámetros de inferencia recomendados: `temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`, `max_tokens=10240`, contexto de servidor 14336-16384.
- Latencia y throughput: no disponibles en la información proporcionada. El cabezal MTP está diseñado para acelerar la decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27B densos | No disponible (recomendado 14K-16K) | Reescritura de novela china, NSFW, MTP | Apache 2.0 | GGUF Q3_K_M, IQ4_XS, FP8, NVFP4 |
| rewrite4-flash | 3B activos (MoE) | No disponible | Reescritura, checkpoint temprano | Apache 2.0 | Disponible en colección del autor |
| rewrite3 | No disponible | No disponible | Generación previa de reescritura | Apache 2.0 (presumible) | Disponible |
| rewrite4-large | Mayor que 27B (basado en Qwen4) | No disponible | Reescritura, planificado | No disponible | No publicado |
| rewrite4-small | 9B densos (Loop Transformer) | No disponible | Reescritura ligera, planificado | No disponible | No publicado |

No se dispone de comparación con modelos de propósito general en benchmarks estándar, ya que la tarea de reescritura estilística no se evalúa con MMLU o HumanEval y el autor no publica esas métricas.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino; su uso en otros idiomas no está validado y probablemente degrade la calidad.
- El dataset `v15` es anterior a la mejora de anclajes de persona de `v16+`, lo que provoca confusiones de referente ocasionales en escenas con múltiples personajes y cambios rápidos de sujeto.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo es solo para investigación y pide no usarlo para generación ilegal o que infrinja normas.
- Especialización NSFW: puede generar contenido explícito; requiere moderación si se despliega en entornos públicos.
- El modelo está diseñado exclusivamente para reescritura, no para creación desde cero ni continuación; usarlo fuera de esa tarea dará resultados pobres.
- Requiere el `INSTRUCTION.txt` específico de `rewrite4`; mezclar con el prompt de `rewrite3` u omitirlo degrada gravemente la calidad.
- La configuración de muestreo es crítica: activar `repetition_penalty`, `top_p` o `top_k` provoca errores gramaticales y pérdida de caracteres según las pruebas del autor.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de reescritura, el riesgo principal es la alteración de detalles de la trama original.
- La cuantización Q3_K_M es agresiva y puede degradar la calidad respecto a IQ4_XS o FP8; el autor recomienda esas variantes para uso principal.
- No se publican datos de sesgos demográficos ni de seguridad.
- Contexto máximo no declarado explícitamente; el autor solo recomienda configurar 14336-16384 tokens en servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q3km
- Dataset de entrenamiento v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Puntuador de clichés jevnovel3 0.8B: no disponible como enlace directo en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
