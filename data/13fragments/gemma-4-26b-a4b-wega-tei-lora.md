# 13fragments/gemma-4-26b-a4b-wega-tei-lora

## Resumen

El modelo `13fragments/gemma-4-26b-a4b-wega-tei-lora` es un adaptador LoRA de rango 16 (11,49 millones de parámetros, 22 MB en safetensors) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario 13fragments en el marco de la White Circle Halo Competition (pista `ft-gemma`), y su propósito es convertir transcripciones diplomáticas en texto plano de cartas alemanas del siglo XIX en XML conforme al estándar Text Encoding Initiative (TEI): cabeceras, etiquetas estructurales y marcado de nombres de persona y lugar.

El problema que resuelve es muy concreto: la codificación TEI manual de correspondencia histórica es lenta y propensa a errores, y los modelos generalistas tienden a "corregir" silenciosamente la ortografía y el vocabulario originales, lo que destruye el valor filológico del documento. El adaptador reduce las ediciones silenciosas de 44 a 12 de 150 cartas en bruto (y a 1 de 150 con reparación determinista de texto), manteniendo la fidelidad diplomática.

Es relevante porque demuestra que un adaptador minúsculo puede especializar un modelo grande en una tarea de humanidades digitales con un subconjunto XML de 21 elementos, sin degradar capacidades generales (IFEval y GSM8K prácticamente intactos). El modelo base es un transformer MoE con 26B de parámetros totales y 4B activos, licencia Apache 2.0, y el adaptador se publica bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B (modelo base); adaptador LoRA: 11,49M |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | 16.384 tokens (configuración de servicio recomendada con vLLM; contexto máximo del base no disponible) |
| Tipos de cuantizacion | No disponible (no se han evaluado rutas 4-bit/8-bit/GGUF; métricas solo válidas en bf16) |
| Idiomas soportados | Alemán (`de`) para la tarea; capacidades multilingües del base no detalladas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 22 MB) + ficheros de tokenizer; no se publican pesos fusionados |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y 11,49 millones de parámetros, aplicado únicamente a las capas LM del modelo base (LM-only LoRA), sin tocar el resto de la arquitectura MoE de Gemma 4. Se entrenó con el framework White Circle Halo y se sirve sin fusionar pesos mediante `vllm==0.32.0` con `--enable-lora --max-lora-rank 16`. El entrenamiento alcanzó un pico de 67,60 GiB de VRAM, por lo que cabe en una GPU de 80 GB (H100/H200).

Los datos provienen del dataset `13fragments/wega-tei-letters`, compuesto por transcripciones diplomáticas de cartas alemanas del siglo XIX de entre 400 y 6.000 caracteres, con un subconjunto TEI de 21 elementos. El conjunto de test tiene 150 cartas disjuntas por destinatario. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO; el ajuste se realizó por supervisión directa sobre pares texto plano → TEI. La innovación destacable es la preservación de la fidelidad diplomática: el modelo solo emite campos de cabecera cuando el texto los declara explícitamente, y el pipeline admite una reparación determinista de texto (`--repair`) que elimina casi por completo las ediciones silenciosas.

## Capacidades

- Conversión zero-shot de transcripciones de cartas alemanas del siglo XIX a XML TEI con 21 elementos (`TEI`, `teiHeader`, `correspDesc`, `persName`, `placeName`, `dateline`, `salute`, `postscript`, etc.).
- Marcado de entidades: spans de `<persName>` y `<placeName>` con F1 de entidad de 0,776.
- Generación de cabeceras TEI condicionada: solo emite campos que el texto declara explícitamente.
- Preservación de ortografía y redacción históricas (fidelidad diplomática del 99,3% de TEI válido).
- Procesamiento por lotes: ~6,3 cartas/s en una H200 (150 cartas en 23,7 s).
- Modo thinking desactivado por defecto (`enable_thinking: false`) para esta tarea.
- Retención de capacidades generales del base: IFEval estricto 89,28% y GSM8K 97,60%.
- No cubre: cartas fuera de 1800-1899, correspondencia no alemana, otros géneros archivísticos, enlazado de autoridades (`@key`, `@ref`) ni rutas cuantizadas o solo CPU evaluadas.

## Casos de uso

- Digitalización de archivos epistolares: procesar lotes de transcripciones `.txt` de cartas del siglo XIX y obtener TEI listo para publicar, con el script `encode_tei.py` y `--repair` para uso archivístico.
- Edición filológica asistida: el modelo preserva la ortografía original, de modo que investigadores pueden revisar el marcado sin temor a correcciones silenciosas que alteren el testimonio histórico.
- Enriquecimiento de catálogos de correspondencia: extracción automática de remitente, destinatario, fecha y lugar en la cabecera `correspDesc` para alimentar bases de datos de archivo.
- Indexación de nombres y lugares: los spans `<persName>` y `<placeName>` permiten construir índices onomásticos y geográficos sobre corpus de cartas.
- Investigación en humanidades digitales a escala: el throughput de ~6,3 cartas/s en una H200 hace viable procesar miles de cartas en minutos para estudios de redes epistolares.
- Pipeline de publicación TEI: integración del endpoint vLLM con `--repair` en un flujo de CI que valide el XML generado antes de publicarlo en un repositorio digital.
- Prototipado de bajo coste: el adaptador de 22 MB se carga sobre el base sin fusionar pesos, lo que simplifica el versionado y el despliegue en infraestructura existente.

## Benchmarks y rendimiento

Resultados sobre las 150 cartas de test de `13fragments/wega-tei-letters`, en bf16 con vLLM 0.32.0, `temperature=0`, `max_tokens=6000`, thinking desactivado y semilla 0:

| Sistema (Gemma 4 26B-A4B, n=150) | Bien formado | TEI válido | Ediciones silenciosas (todas) | Editadas/1k (todas) | Ediciones silenciosas (solo wf) | Editadas/1k (solo wf) | Secuencia exacta | F1 estructura (sin `signed`) | F1 entidades (`pers`/`place`) | F1 micro cabecera |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base 0-shot | 92,0% | 67,3% | 61/150 | 121,32 | 49/138 | 7,37 | 56,0% | 0,785 | 0,452 (0,390 / 0,553) | 0,741 |
| Base 1-shot (mejor base) | 89,3% | 77,3% | 44/150 | 161,22 | 28/134 | 3,21 | 69,3% | 0,850 | 0,721 (0,669 / 0,812) | 0,735 |
| Base 1-shot + reparación | 89,3% | 77,3% | 16/150 | 158,52 | 0/134 | 0,00 | 89,3% | 0,836 | 0,712 (0,663 / 0,798) | 0,735 |
| **Ajustado 0-shot (paso 144)** | **99,3%** | **99,3%** | **12/150** | **4,13** | **11/149** | **0,69** | **92,0%** | **0,907** | **0,776** (0,713 / 0,888) | **0,823** |
| **Ajustado 0-shot + reparación** | **99,3%** | **99,3%** | **1/150** | **3,44** | **0/149** | **0,00** | **99,3%** | **0,903** | **0,772** (0,712 / 0,881) | **0,823** |

Retención de capacidades generales (base → ajustado): IFEval estricto (541) 89,65% → 89,28% (−0,37 pp); GSM8K exacto (500) 97,60% → 97,60% (0,00 pp).

## Requisitos de hardware

- VRAM en bf16: ~52 GB para los pesos del base, más el adaptador de 22 MB; se recomienda una GPU de 80 GB (H100/H200) para servir con margen.
- Entrenamiento: pico de 67,60 GiB, cabe en H100/H200 de 80 GB.
- GPU consumer: no cabe en bf16 en tarjetas de 24 GB (RTX 4090); no se han evaluado rutas cuantizadas ni solo CPU, por lo que no hay datos que confirmen viabilidad en consumer.
- Despliegue recomendado: `vllm==0.32.0` con `--enable-lora --max-lora-rank 16 --lora-modules tei-lora=...`; también es posible fusionar pesos con `merge_peft_adapters.py --streaming`.
- Throughput: ~6,3 cartas/s en lote sobre 1× H200 (150 cartas en 23,7 s). Latencia individual no disponible.
- Alternativas de despliegue (llama.cpp, Ollama, TGI) no evaluadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `13fragments/gemma-4-26b-a4b-wega-tei-lora` | 26B totales / 4B activos + LoRA 11,49M | 16.384 (servicio) | Codificación TEI de cartas alemanas s. XIX | Apache 2.0 | Hugging Face (adaptador) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en TEI | No disponible | No disponible | Codificación TEI | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos especializados en codificación TEI con los que comparar métricas directamente; la comparación relevante es contra el propio base, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Ámbito restringido: solo cartas alemanas de 1800-1899; fuera de ese rango o en otros géneros archivísticos el rendimiento no está garantizado.
- No realiza enlazado de autoridades (`@key`, `@ref`) ni normalización de entidades contra ficheros de autoridad.
- Las métricas de cabecera solo son válidas en bf16 con vLLM 0.32.0; las rutas cuantizadas (4-bit/8-bit/GGUF) y solo CPU no se han evaluado.
- Sin `--repair`, quedan 12 de 150 cartas con ediciones silenciosas; para uso archivístico es obligatorio activar la reparación determinista.
- Riesgo de alucinación en campos de cabecera si el texto no los declara explícitamente; el modelo está entrenado para omitirlos, pero no hay garantía absoluta.
- Sesgos: no se documentan sesgos específicos del adaptador; hereda los del modelo base, no detallados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la calidad solo está validada para la tarea y el dominio descritos.
- El adaptador no incluye pesos fusionados; requiere cargar el base y el adaptador por separado o ejecutar la fusión.
- No se han publicado datos de latencia por petición individual ni de despliegue en producción más allá del benchmark por lotes.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/13fragments/gemma-4-26b-a4b-wega-tei-lora
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/13fragments/wega-tei-letters
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Script de codificación `encode_tei.py`: https://huggingface.co/13fragments/gemma-4-26b-a4b-wega-tei-lora/resolve/main/encode_tei.py
- Métricas descargables: https://huggingface.co/13fragments/gemma-4-26b-a4b-wega-tei-lora/blob/main/assets/metrics.csv
- Gráfico comparativo (SVG): https://huggingface.co/13fragments/gemma-4-26b-a4b-wega-tei-lora/blob/main/assets/comparison_chart.svg
- Gráfico comparativo (PNG): https://huggingface.co/13fragments/gemma-4-26b-a4b-wega-tei-lora/blob/main/assets/comparison_chart.png
