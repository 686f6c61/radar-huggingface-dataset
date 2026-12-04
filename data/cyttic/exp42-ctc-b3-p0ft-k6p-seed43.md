# cyttic/exp42-ctc-b3-p0ft-k6p-seed43

## Resumen

exp42-ctc-b3-p0ft-k6p-seed43 es un modelo de reconocimiento óptico de texto manuscrito (HTR) basado en un lector CTC con backbone ViT, desarrollado por el autor cyttic dentro de la serie experimental "Pinkas pilot (exp42)". Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` sobre 136 líneas reales del dataset Pinkas (manuscritos históricos hebreos), correspondientes a 6 páginas adaptadas, con semilla 43.

El modelo resuelve la transcripción de líneas manuscritas del corpus Pinkas, un conjunto de registros históricos en hebreo. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a investigación y experimentación, no a producción general. Su relevancia es acotada: se trata de un artefacto de un experimento concreto (run `b3_k6_s43`) cuyo rendimiento se documenta explícitamente en la model card con métricas de error sobre páginas de desarrollo.

La información pública disponible es escasa: no se especifican idiomas soportados, pipeline ni detalles de arquitectura más allá de la mención a un lector CTC con backbone ViT. El modelo se distribuye bajo licencia MIT y los pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lector CTC con backbone ViT (transformer de visión) |
| Parámetros totales | 87.279.756 (87,3 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC (Connectionist Temporal Classification) que emplea un backbone de tipo Vision Transformer (ViT) para el reconocimiento de líneas de texto manuscrito. La arquitectura CTC permite alinear secuencias de entrada (imágenes de líneas) con secuencias de salida (transcripciones) sin necesidad de segmentación previa a nivel de carácter, lo que es habitual en tareas HTR.

El entrenamiento parte del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` como punto de partida (fine-tuning) y se ejecuta sobre 136 líneas reales del dataset Pinkas, distribuidas en 6 páginas adaptadas, con semilla 43. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo HTR). La model card menciona que las páginas de desarrollo se procesaron con "contrast-stretched" (estiramiento de contraste) y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos.
- Transcripción de manuscritos hebreos del corpus Pinkas.
- Decodificación greedy sobre imágenes preprocesadas con estiramiento de contraste.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus Pinkas.
- No se documentan capacidades especiales adicionales (visión general, audio, modo thinking).

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas manuscritas del corpus Pinkas, facilitando la creación de índices buscables sobre documentos de archivo. Es adecuado por haber sido ajustado específicamente sobre ese dominio.
- Investigación en HTR: sirve como punto de partida o línea base para experimentos de reconocimiento de escritura manuscrita histórica, dado su tamaño compacto (87,3 M de parámetros) y su licencia permisiva.
- Reproducción de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir y auditar los resultados reportados por el autor.
- Evaluación comparativa de lectores CTC: puede emplearse como referencia en estudios que comparen arquitecturas CTC con backbone ViT frente a otros enfoques HTR.
- Prototipado de pipelines de transcripción: integrado en un flujo que segmente páginas en líneas y aplique preprocesado de contraste, puede servir para validar la viabilidad de un sistema de transcripción antes de escalar a un modelo mayor.
- Docencia y formación: por su tamaño reducido y licencia MIT, es útil en entornos educativos para ilustrar el funcionamiento de un lector CTC sobre datos reales.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son las métricas sobre las 3 páginas de desarrollo (108 líneas, con estiramiento de contraste y decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,4124 |
| WER (Word Error Rate) | 0,9077 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, la inferencia en fp32 requeriría aproximadamente 0,35 GB de pesos, y en fp16 alrededor de 0,17 GB, más memoria para activaciones y el backbone ViT (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia.
- ¿Cabe en GPU consumer? Sí, previsiblemente en la mayoría de GPUs consumer actuales, dado el reducido número de parámetros.
- Opciones de despliegue: no disponible; el formato safetensors es compatible con frameworks como PyTorch y con librerías de inferencia que lo soporten, pero el autor no documenta un pipeline concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la serie experimental del mismo autor (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` es su punto de partida), pero no se ofrecen datos comparativos de rendimiento, contexto ni licencia frente a alternativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k6p-seed43 | 87,3 M | no disponible | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: el CER de 0,4124 y el WER de 0,9077 sobre las páginas de desarrollo indican una tasa de error elevada; el modelo no es adecuado para transcripción de alta precisión sin revisión humana.
- Dominio muy restringido: entrenado sobre 136 líneas de 6 páginas del corpus Pinkas; probablemente no generalice a otros manuscritos, idiomas o estilos de escritura.
- Riesgo de alucinación y errores de sustitución: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en caracteres ambiguos o con preprocesado de contraste agresivo.
- Dependencia del preprocesado: los resultados reportados usan estiramiento de contraste y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- Idiomas: no se documentan idiomas soportados más allá del corpus de entrenamiento (hebreo histórico).
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con documentación mínima; conviene auditar su comportamiento antes de integrarlo en producción.
- Sesgos: no documentados; al entrenarse sobre un corpus histórico concreto, puede reflejar particularidades de ese material.
- Fecha de creación futura (2026-12-01) en los metadatos de Hugging Face: conviene verificar la vigencia y el estado del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k6p-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
