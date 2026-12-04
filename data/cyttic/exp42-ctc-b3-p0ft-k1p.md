# cyttic/exp42-ctc-b3-p0ft-k1p

## Resumen

exp42-ctc-b3-p0ft-k1p es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, orientado a la lectura de líneas de texto manuscrito hebreo histórico, concretamente del corpus Pinkas (registros comunitarios judíos). El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC para la transcripción directa de imágenes de líneas de texto a secuencias de caracteres.

El modelo forma parte de una serie experimental (exp42, run `b3_k1_s42`) y se ha entrenado con un conjunto muy reducido de 12 líneas reales del corpus Pinkas, partiendo de un modelo base ya preentrenado. Su relevancia es acotada: se trata de un artefacto de investigación con fines de pilotaje, no de un modelo listo para producción. Los resultados reportados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas) son modestos: CER de 0,5890 y WER de 1,0258, lo que indica un rendimiento limitado y un margen amplio de mejora.

Con 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB, el modelo es ligero y desplegable en hardware modesto. Su licencia MIT permite uso comercial, aunque la calidad actual del modelo desaconseja su uso fuera de entornos de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para HTR |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer (ViT) con una cabecera de Connectionist Temporal Classification (CTC) para la transcripción de secuencias. La imagen de la línea de texto se procesa como una secuencia de parches visuales, y la cabecera CTC produce directamente la secuencia de caracteres sin necesidad de un decodificador autorregresivo, lo que simplifica la inferencia y reduce la latencia. El modelo parte del checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` y se ha ajustado con 12 líneas reales del corpus Pinkas procedentes de 1 página de adaptación, con semilla 42.

El entrenamiento se ha realizado sobre el Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de registros manuscritos hebreos históricos. El ajuste fino es muy reducido en datos, lo que explica el elevado error reportado. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas HTR). El repositorio incluye el archivo `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el registro de entrenamiento, lo que facilita la reproducibilidad del experimento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de texto, con salida de secuencia de caracteres mediante decodificación CTC.
- Transcripción de documentos históricos en hebreo manuscrito (corpus Pinkas).
- Procesamiento de imágenes contrastadas (contrast-stretched), según la configuración de evaluación del autor.
- Decodificación greedy para la generación de predicciones.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe más allá del hebreo histórico.
- No se ha documentado modo de pensamiento (thinking), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos comunitarios históricos: el modelo puede emplearse para transcribir líneas de registros manuscritos del corpus Pinkas, facilitando la creación de índices buscables de documentos históricos. Su cabecera CTC permite una transcripción directa de la imagen sin decodificador autorregresivo.
- Investigación en HTR histórica: sirve como punto de partida (baseline) para experimentos de ajuste fino con más datos, dado que parte de un checkpoint preentrenado y su licencia MIT permite modificarlo libremente.
- Evaluación de pipelines de preprocesado: el modelo permite medir el impacto de técnicas como el contrast-stretching en la calidad de transcripción, comparando los resultados de desarrollo reportados (CER 0,5890) con variantes del preprocesado.
- Reproducción de experimentos académicos: al incluir `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, el modelo es útil para replicar y verificar resultados de investigación en HTR.
- Prototipado de herramientas de lectura asistida para historiadores: a pesar de su error elevado, puede servir para generar borradores de transcripción que un humano revise posteriormente, reduciendo el esfuerzo manual en documentos de estructura repetitiva.
- Desarrollo de correctores ortográficos específicos del dominio: las predicciones del modelo pueden alimentar un módulo de post-procesado (modelo de lenguaje o diccionario) que corrija los errores de la salida CTC, un patrón habitual en pipelines HTR.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados por el autor corresponden al conjunto de desarrollo (3 páginas, 108 líneas, imágenes contrast-stretched, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5890 |
| WER (Word Error Rate) | 1,0258 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de una tarea de HTR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros, aproximadamente 0,35 GB en fp32); en fp16 rondaría los 0,18 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o A100 funcionarían sin problemas, aunque el modelo es tan pequeño que la GPU no será el cuello de botella.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un ViT con cabecera CTC, requiere un runtime de PyTorch o similar; no es compatible directamente con llama.cpp u Ollama (orientados a modelos de lenguaje). Se puede servir con TorchServe, FastAPI o scripts de inferencia personalizados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una serie experimental privada del autor (exp39, exp42) sin datos públicos de comparación con otros sistemas HTR como TrOCR, Kraken o modelos específicos de HTR hebreo. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,5890 y WER de 1,0258 en desarrollo indican que más de la mitad de los caracteres se transcriben incorrectamente; no es apto para producción sin post-procesado intensivo.
- Entrenamiento con datos muy reducidos: solo 12 líneas reales de 1 página de adaptación, lo que limita la generalización a otras páginas, manuscritos o estilos caligráficos.
- Dominio restringido: orientado al corpus Pinkas (hebreo manuscrito histórico); no se ha documentado su comportamiento en otros idiomas o tipos de documento.
- Riesgo de sobreajuste: con tan pocos datos de ajuste, es probable que el modelo se comporte mal en documentos fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados: aunque el corpus es hebreo, no se especifica formalmente el conjunto de caracteres ni los idiomas cubiertos.
- Licencia MIT: permite uso comercial, pero la baja calidad actual hace desaconsejable su uso en entornos productivos.
- Sesgos conocidos: no documentados; en HTR histórica es habitual un sesgo hacia los estilos caligráficos y las convenciones ortográficas presentes en el corpus de entrenamiento.
- Riesgo de alucinación: en modelos CTC la salida está restringida al vocabulario del decodificador, por lo que el riesgo se manifiesta como sustituciones y omisiones de caracteres más que como texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k1p
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235201 (referencia citada en la model card; no se proporciona URL exacta en la información disponible)
