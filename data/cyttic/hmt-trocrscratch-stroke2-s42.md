# cyttic/hmt-trocrscratch-stroke2-s42

## Resumen

`cyttic/hmt-trocrscratch-stroke2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en TrOCR y entrenado con pérdida CTC, publicado en Hugging Face por el usuario `cyttic`. Forma parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`, en el que se compara el efecto de distintas estrategias de aumentación sobre el rendimiento de modelos TrOCR entrenados desde cero para hebreo manuscrito.

El modelo corresponde a la variante `stroke2` con semilla 42 y se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores de desarrollo). Sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, obtiene un CER de 0,3568 y un WER de 0,9526, lo que lo sitúa como una referencia experimental más que como un modelo listo para producción.

Su relevancia es limitada pero concreta: sirve como punto de comparación reproducible para investigaciones sobre aumentación de datos en HTR hebreo, y su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para OCR/HTR) con pérdida CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un transformer encoder-decoder diseñado para reconocimiento de texto en imágenes, en este caso aplicado a líneas de texto manuscrito en hebreo. La etiqueta `ctc` indica que el entrenamiento emplea *Connectionist Temporal Classification* como criterio de decodificación, lo que permite alinear secuencias de caracteres sin segmentación explícita a nivel de carácter.

El entrenamiento se realizó desde cero (*scratch*) sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores reservados para desarrollo, y con la aumentación `stroke2` aplicada a las imágenes de entrada. La semilla utilizada es 42. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de RLHF o DPO. Los detalles completos del experimento se remiten al archivo `results.json` del repositorio.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes de líneas o regiones de texto.
- Decodificación CTC con alineamiento automático entre imagen y secuencia de caracteres.
- Evaluación reproducible mediante CER y WER sobre el conjunto HHD Option-B.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del reconocimiento de imagen a texto.
- Capacidad multilingüe limitada exclusivamente al hebreo.

## Casos de uso

- Investigación en aumentación de datos para HTR: el modelo sirve como referencia controlada (semilla 42, aumentación `stroke2`) para medir el impacto de técnicas de aumentación sobre CER y WER en hebreo manuscrito.
- Digitalización experimental de manuscritos hebreos: puede aplicarse a líneas segmentadas de documentos históricos para obtener transcripciones preliminares, aunque el CER de 0,3568 exige revisión humana posterior.
- Benchmarking de modelos HTR: permite comparar arquitecturas TrOCR entrenadas desde cero frente a modelos preentrenados o ajustados con modelo de lenguaje.
- Reproducción de experimentos: al incluir semilla y configuración de aumentación, facilita la replicación de resultados en estudios académicos.
- Generación de datos sintéticos de entrenamiento: las transcripciones imperfectas pueden usarse como pseudoetiquetas para aumentar corpus en pipelines de investigación.
- Análisis de transferencia de métricas (*htr-metrics-transfer*): útil para estudiar cómo se correlacionan CER y WER entre particiones de escritores distintos.

## Benchmarks y rendimiento

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,3568 | 0,9526 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 90 MB para los 22,4 M de parámetros, más el overhead de activaciones y del encoder de visión.
- VRAM estimada en fp16/bf16: aproximadamente 45 MB de pesos, más activaciones; en la práctica, menos de 1 GB en total para inferencia por lotes pequeños.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: al ser un modelo basado en transformers con pesos safetensors, es compatible con `transformers` de Hugging Face y con servidores de inferencia estándar (vLLM, TGI) siempre que la arquitectura TrOCR esté soportada; no se han publicado versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-stroke2-s42 | 22,4 M | no disponible | CER 0,3568 / WER 0,9526 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Otros modelos TrOCR para HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR basados en CRNN/CTC | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos directamente comparables en la misma categoría y con las mismas métricas publicadas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir adaptaciones bajo la misma licencia.
- CER de 0,3568 y WER de 0,9526 indican una precisión baja; el modelo no es adecuado para producción sin revisión humana significativa.
- Entrenado exclusivamente en hebreo manuscrito; no generaliza a otros idiomas ni a texto impreso.
- El WER superior al 95 % sugiere que la segmentación de palabras en hebreo (escritura sin separadores consistentes) es problemática en esta configuración.
- No se ha documentado el uso de modelo de lenguaje en la decodificación, lo que limita la corrección de errores léxicos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación en transcripciones: no cuantificado, pero plausible dado el CER elevado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-stroke2-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (disponible en Hugging Face)
- Detalles del experimento: archivo `results.json` en el repositorio del modelo
