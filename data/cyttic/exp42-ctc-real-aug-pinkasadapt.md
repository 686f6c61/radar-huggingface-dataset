# cyttic/exp42-ctc-real-aug-pinkasadapt

## Resumen

exp42-ctc-real-aug-pinkasadapt es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic dentro de un proyecto experimental denominado "Pinkas pilot". El modelo emplea una arquitectura ViT (Vision Transformer) con cabeza CTC y ha sido entrenado desde cero (finetune from scratch) sobre 564 líneas reales del conjunto de datos Pinkas, abarcando 18 páginas adaptadas. El identificador de ejecución es `vit_real_aug_k18_s42`, con semilla 42 y aumento de datos activado en entrenamiento.

El problema que resuelve es la transcripción automática de texto manuscrito histórico en documentos tipo Pinkas (registros comunitarios judíos), un dominio con escritura cursiva y alta variabilidad visual. La relevancia del modelo es acotada: se trata de un experimento piloto de investigación con 0 descargas y 0 likes en el Hub, sin ficha de pipeline declarada, orientado a validar la viabilidad de una aproximación ViT+CTC sobre un subconjunto pequeño del corpus Pinkas.

Con 87.279.756 parámetros de pesos y un repositorio de 0,3 GB, el modelo es de tamaño moderado y cabe en GPU de consumo. Su utilidad principal es como referencia experimental y línea base para HTR sobre el Pinkas Dataset, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con cabeza CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de secuencia de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ViT combinado con una cabeza de decodificación CTC (*Connectionist Temporal Classification*), un esquema habitual en HTR porque permite alinear secuencias de caracteres con imágenes de línea sin segmentación previa. El modelo se ha entrenado desde cero (*finetune from scratch*), con semilla 42, sobre 564 líneas reales del corpus Pinkas correspondientes a 18 páginas adaptadas (`vit_real_aug_k18_s42`).

El entrenamiento incluyó aumento de datos en tiempo de entrenamiento, implementado en el script `exp42_pinkas/pinkas_augment.py`. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de visión). Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de línea mediante decodificación CTC voraz (*greedy*).
- Transcripción de documentos históricos del dominio Pinkas (registros comunitarios).
- Entrada de imagen de página o línea adaptada; salida de secuencia de caracteres.
- Aumento de datos integrado en el pipeline de entrenamiento (script proporcionado).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos especiales como *thinking*.

## Casos de uso

- Línea base de investigación en HTR: el modelo sirve como referencia reproducible (semilla 42, configuración documentada) para comparar aproximaciones ViT+CTC sobre el Pinkas Dataset en futuros experimentos.
- Validación de pipelines de aumento de datos: al incluir `pinkas_augment.py`, permite evaluar el impacto de distintas estrategias de *data augmentation* en la tasa de error de carácter (CER).
- Digitalización asistida de archivos comunitarios históricos: puede emplearse para pretranscribir líneas del corpus Pinkas y reducir el esfuerzo de revisión humana, dado su CER de 0,1841 en el conjunto de desarrollo.
- Estudio de transferencia en dominios de escritura cursiva: útil para analizar cómo se comporta un ViT entrenado desde cero con solo 564 líneas frente a modelos preentrenados.
- Prototipado de sistemas de búsqueda documental: la salida de transcripción puede alimentar índices de texto para búsqueda sobre los documentos Pinkas.
- Benchmark interno de decodificación CTC: permite comparar decodificación voraz (*greedy*) frente a *beam search* o modelos de lenguaje de corrección sobre las 108 líneas de desarrollo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al conjunto de desarrollo (3 páginas, 108 líneas, con *contrast-stretched* y decodificación voraz):

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1841 | Dev (3 páginas, 108 líneas) |
| WER | 0,5628 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros y pesos safetensors (repo de 0,3 GB), la inferencia en precisión de 32 bits requiere del orden de 0,35 GB solo para pesos; en 16 bits, aproximadamente 0,18 GB, más el coste de activaciones de imagen, que depende de la resolución de entrada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se desconoce el requisito exacto de resolución.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3060, RTX 4090 y similares; no se especifican requisitos mínimos oficiales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo ViT+CTC con pesos safetensors, requeriría un servidor de inferencia personalizado con PyTorch o similar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos ni de modelos comparables documentados en la información proporcionada. A modo de referencia estructural, el modelo comparte categoría (HTR con CTC sobre documentos históricos) con enfoques clásicos CRNN+CTC y con ViT preentrenados ajustados a HTR, pero no se aportan cifras que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-pinkasadapt | 87,3 M | no aplica (visión) | CER 0,1841 / WER 0,5628 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas CRNN+CTC (HTR) | no disponible | no aplica | no disponible | no disponible | no disponible |
| ViT preentrenados ajustados a HTR | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 564 líneas reales de 18 páginas: riesgo alto de sobreajuste y de generalización limitada a otras páginas, escribas o dominios.
- El WER de 0,5628 en desarrollo indica que más de la mitad de las palabras se transcriben incorrectamente; el modelo no es apto para transcripción sin revisión humana.
- Los resultados de desarrollo se obtuvieron con imágenes *contrast-stretched* y decodificación voraz; el rendimiento puede degradarse con imágenes sin ese preprocesado.
- Sesgos conocidos: no documentados, pero al derivar de un corpus histórico concreto (Pinkas) el modelo está sesgado hacia ese estilo de escritura y ese vocabulario.
- Riesgo de alucinación: en modelos CTC no aplica el concepto habitual de generación libre, pero sí puede producir inserciones, sustituciones y omisiones de caracteres.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia (ShareAlike) con atribución. El dataset fuente Pinkas es CC-BY-4.0, por lo que hay que respetar ambas condiciones.
- No se declaran idiomas soportados ni pipeline en el Hub; la integración en producción requeriría definir el preprocesado de imagen y el vocabulario de salida (no documentados en la información disponible).
- 0 descargas y 0 likes: modelo sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-pinkasadapt
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; URL no disponible en la información proporcionada.
- Script de aumento de datos `exp42_pinkas/pinkas_augment.py`: referenciado en la model card; repositorio o URL no disponibles.
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento.
