# cyttic/hmt-trocrscratch-geom2-s42

## Resumen

`cyttic/hmt-trocrscratch-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) en hebreo, desarrollado por el usuario `cyttic` como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`. Se trata de una variante del modelo TrOCR entrenada desde cero (*scratch*) con una configuración de aumentación geométrica concreta (`geom2`) y semilla 42, pensada para medir la transferencia de métricas de reconocimiento bajo distintas estrategias de aumento.

El modelo se enmarca en la arquitectura encoder-decoder de TrOCR, adaptada aquí con una cabeza de decodificación CTC en lugar de generación autoregresiva, lo que permite decodificación greedy sin modelo de lenguaje externo. Con aproximadamente 22,4 millones de parámetros y un repositorio de 0,1 GB, es un modelo compacto orientado a investigación más que a despliegue en producción.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto experimental de un estudio reproducible sobre HTR en hebreo. Resulta útil para investigadores que trabajen en reconocimiento de escritura manuscrita en lenguas semíticas o que quieran replicar experimentos de aumentación de datos con métricas CER/WER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer) con cabeza CTC; entrenado desde cero |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (*Transformer-based Optical Character Recognition*), que combina un encoder visual tipo ViT con un decoder transformer. En esta variante, la salida se gestiona mediante una cabeza CTC (*Connectionist Temporal Classification*), lo que permite alinear secuencias de caracteres sin necesidad de un modelo de lenguaje externo y decodificar de forma greedy. Se entrenó desde cero (*scratch*), sin inicialización desde pesos preentrenados de TrOCR, según indica el nombre del modelo.

El entrenamiento se realizó sobre el split de entrenamiento del conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores (*writers*) que forman parte del conjunto de desarrollo. La configuración de aumentación corresponde a la variante `geom2` con semilla 42, dentro del estudio `htr-metrics-transfer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste adicional como RLHF o DPO (en un modelo CTC de HTR no son habituales).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (*handwritten text recognition*).
- Decodificación CTC greedy sin modelo de lenguaje externo.
- Salida a nivel de secuencia de caracteres, evaluable con métricas CER y WER.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- No dispone de capacidades de visión general más allá de la lectura de texto manuscrito.
- No dispone de modo de razonamiento (*thinking*) ni de procesamiento de audio.
- Capacidad multilingüe limitada al hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir páginas escaneadas de documentos históricos o administrativos en hebreo, usando la decodificación CTC greedy para obtener la secuencia de caracteres directamente.
- Investigación en aumentación de datos para HTR: sirve como punto de comparación dentro del estudio `htr-metrics-transfer` para medir cómo la aumentación geométrica `geom2` afecta al CER y al WER frente a otras configuraciones.
- Reproducibilidad de experimentos: al estar identificado por semilla (42) y configuración de aumentación, permite replicar exactamente el resultado reportado (CER 0.1390, WER 0.5778) en el conjunto de test HHD Option-B.
- Línea base para modelos de HTR en lenguas semíticas: su tamaño reducido (22,4 M de parámetros) lo hace adecuado como referencia para comparar arquitecturas o técnicas de preprocesado en hebreo manuscrito.
- Evaluación de métricas de transferencia: útil para estudiar la brecha entre CER y WER en modelos CTC sin modelo de lenguaje, donde el WER suele ser notablemente más alto.
- Prototipado académico de pipelines OCR/HTR: puede integrarse en cuadernos de experimentación para probar segmentación de líneas o normalización de texto antes de entrenar modelos mayores.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.1390 |
| WER (Word Error Rate) | 0.5778 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo especializado en HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~22,4 M de parámetros en safetensors (repo de 0,1 GB), la inferencia en precisión completa ocupa del orden de decenas de megabytes de pesos; con overhead de activaciones y batch pequeño, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de la familia TrOCR con pesos safetensors, es compatible con `transformers` de Hugging Face; no se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-geom2-s42 | 22,4 M | no disponible | CER 0.1390 / WER 0.5778 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR base (Microsoft) | ~334 M | no disponible | no disponible en esta ficha | MIT (según versión) | Hugging Face |
| TrOCR large (Microsoft) | ~558 M | no disponible | no disponible en esta ficha | MIT (según versión) | Hugging Face |
| Modelos HTR específicos en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con TrOCR estándar es orientativa: este modelo es mucho más pequeño (22,4 M frente a 334 M o 558 M) y usa cabeza CTC en lugar de decoder autoregresivo, por lo que no es directamente intercambiable. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; además impone atribución.
- Modelo entrenado exclusivamente en hebreo; no es válido para otros idiomas.
- Entrenado desde cero sobre un dataset específico (`hhd-optionb-split`), por lo que su generalización a otros dominios o escritores no está garantizada.
- El WER (0.5778) es notablemente alto en comparación con el CER (0.1390), lo que indica que la decodificación CTC sin modelo de lenguaje produce errores frecuentes a nivel de palabra; para aplicaciones reales convendría añadir un modelo de lenguaje o postprocesado.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios, inherente a los modelos CTC sin LM.
- No se han publicado datos sobre sesgos, robustez frente a ruido, ni comportamiento con imágenes de baja calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto de investigación sin validación comunitaria.
- No se dispone de información sobre el pipeline de inferencia recomendado ni sobre el preprocesado de imagen esperado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-geom2-s42
- Dataset asociado (referenciado en la model card): `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Estudio `htr-metrics-transfer` y archivo `results.json`: referenciados en la model card, sin URL directa disponible
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
