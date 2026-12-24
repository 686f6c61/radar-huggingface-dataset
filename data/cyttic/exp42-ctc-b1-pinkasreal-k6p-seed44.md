# cyttic/exp42-ctc-b1-pinkasreal-k6p-seed44

## Resumen

`exp42-ctc-b1-pinkasreal-k6p-seed44` es un modelo de reconocimiento óptico de escritura manuscrita histórica (HTR) desarrollado por el usuario `cyttic` en el marco de su proyecto "Pinkas pilot" (experimento 42, ejecución `b1_k6_s44`). Se trata de un lector CTC (Connectionist Temporal Classification) entrenado desde cero sobre 136 líneas reales del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), un corpus de manuscritos hebreos históricos de registro comunitario. El modelo tiene 87.279.756 parámetros en formato safetensors y un tamaño de repositorio de 0,3 GB.

El problema que aborda es la transcripción automática de manuscritos históricos con muy pocos datos anotados (136 líneas de entrenamiento, 108 de desarrollo). Su relevancia es fundamentalmente metodológica: documenta un punto de partida "from scratch" con métricas de referencia (CER 0,5408 y WER 0,9899 en modo greedy sobre 3 páginas de desarrollo) que permite comparar futuras iteraciones del piloto. No es un modelo listo para producción: es un artefacto de investigación reproducible, publicado con licencia CC-BY-NC-SA-4.0 y sin descargas ni interacciones registradas en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification); no se detalla el backbone en la model card |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (la model card no los declara; el corpus de entrenamiento es hebreo histórico) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", es decir, un reconocedor imagen-a-texto basado en un Vision Transformer con cabecera de decodificación CTC. No se especifican la profundidad, el tamaño de parche, las dimensiones internas ni el vocabulario de salida del tokenizador. El entrenamiento se realizó desde cero ("finetune from scratch") sobre 136 líneas reales del *Pinkas Dataset* correspondientes a 6 páginas adaptadas, con la semilla 44. No se documenta número de tokens, composición detallada del dataset ni uso de RLHF o DPO (no aplican en un modelo CTC).

La innovación técnica destacable es el propio planteamiento experimental: un lector CTC de referencia entrenado con un volumen mínimo de líneas reales, evaluado de forma reproducible sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy, lo que arroja CER 0,5408 y WER 0,9899. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que facilita la auditoría de la ejecución.

## Capacidades

- Reconocimiento de escritura manuscrita de líneas completas mediante transcripción automática (imagen a secuencia) con decodificación CTC.
- Inferencia en modo greedy documentada sobre páginas de desarrollo con preprocesado de estiramiento de contraste.
- Producción de predicciones línea a línea exportables (`dev_predictions.tsv`).
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión generalista, audio ni modo "thinking".

## Casos de uso

- Línea base experimental para HTR histórico: sirve como referencia reproducible ("baseline") frente a la que medir mejoras en futuras ejecuciones del piloto Pinkas, gracias a las métricas CER y WER publicadas y a los ficheros de predicciones.
- Evaluación de modelos con pocos datos anotados: con solo 136 líneas de entrenamiento, es útil para estudiar el rendimiento de arquitecturas ViT+CTC en escenarios de baja disponibilidad de transcripciones.
- Transcripción asistida de registros comunitarios hebreos: puede emplearse como primer borrador de líneas de un pinkas, que luego un paleógrafo corrige manualmente, reduciendo el coste de transcripción.
- Investigación en preprocesado de imagen documental: el pipeline documentado (estiramiento de contraste, recorte en líneas) permite comparar técnicas de preparación de imagen sobre un mismo conjunto de evaluación.
- Educación y proyectos de humanidades digitales: reproduce un experimento completo (seed, log, resultados) para enseñar cómo se evalúa un lector CTC.
- Pruebas de integración de pipelines OCR/HTR: el formato safetensors y el pequeño tamaño (0,3 GB) permiten cargarlo en entornos de experimentación sin requisitos elevados.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,5408 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,9899 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores son las únicas métricas aportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,28 M de parámetros en FP32, los pesos ocupan aproximadamente 0,35 GB; sumando activaciones y búferes de imagen, se puede ejecutar en GPU con 2 GB o menos de VRAM.
- GPU recomendadas: no hay requisitos específicos publicados; cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100) es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no disponibles documentadas por el autor; al ser safetensors, requiere el código de inferencia del proyecto (no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b1-pinkasreal-k6p-seed44 | 87,28 M | No aplica | CER 0,5408 / WER 0,9899 (dev propio) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| Modelos HTR específicos para hebreo histórico (p. ej. los del *Pinkas Dataset*) | No disponible | No aplica | No disponible en la información proporcionada | CC-BY-4.0 (dataset) | Zenodo / literatura |
| ViT+CTC genéricos de investigación HTR | No disponible | No aplica | No disponible en la información proporcionada | Variable | No disponible |

Comparativa con alternativas concretas: no disponible. No se dispone de resultados comparativos publicados frente a otros lectores CTC en la información proporcionada, y las métricas del conjunto de desarrollo propio no son directamente comparables con las de otros corpus.

## Limitaciones y advertencias

- Rendimiento muy bajo en el propio conjunto de desarrollo (CER 0,5408, WER 0,9899), lo que indica transcripciones mayoritariamente incorrectas si se mide a nivel de palabra.
- Entrenado con solo 136 líneas reales y evaluado con 108 líneas: alto riesgo de sobreajuste y de escasa generalización a otras páginas, autores o manuscritos.
- Sesgos potenciales derivados de un corpus único (Pinkas de comunidad judía histórica) y de la semilla 44; no hay validación en otros dominios.
- Riesgo de alucinación a nivel de transcripción: el decodificador CTC puede emitir secuencias plausibles pero incorrectas, especialmente con trazos degradados.
- Limitaciones de idioma y contexto: la model card no declara idiomas; el corpus de entrenamiento es hebreo histórico, por lo que no cabe esperar rendimiento en texto moderno ni multilingüe.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial, exige atribución y comparte igual (ShareAlike) las obras derivadas; no es apta para productos comerciales sin autorización.
- No hay pipeline declarado en el Hub ni código de inferencia documentado en la model card, lo que complica la reproducción directa; el modelo no es un enchufable en librerías estándar de LLM.
- Las predicciones documentadas dependen de un preprocesado específico (estiramiento de contraste y decodificación greedy), por lo que los resultados pueden variar fuera de ese ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b1-pinkasreal-k6p-seed44
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Ficheros del repositorio citados en la model card: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log`.
