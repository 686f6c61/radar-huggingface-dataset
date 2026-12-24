# cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed43

## Resumen

`cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HWR/OCR) basado en una red neuronal convolucional recurrente (CRNN) con cabecera CTC, desarrollado por el usuario `cyttic` en el marco del piloto experimental "Pinkas pilot (exp42)". Corresponde al run `crnn_p3ft_aug_s43`: un ajuste fino (finetune) desde el checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`, con semilla 43, sobre 564 líneas reales del corpus Pinkas procedentes de 18 páginas adaptadas.

El problema que resuelve es la lectura automática de líneas manuscritas históricas del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), entrenando con aumentado de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). En las 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) obtiene CER 0,1011 y WER 0,3480.

Es relevante como pieza de una línea de experimentación reproducible (semilla fijada, registro de entrenamiento y predicciones de dev incluidas en el repo) para digitalización de documentos históricos y evaluación de técnicas de adaptación de dominio con aumentado. El modelo tiene 5.329.926 parámetros y se distribuye en safetensors bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrencia) con cabecera CTC para lectura de líneas de texto manuscrito |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de imágenes de línea, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre líneas manuscritas del corpus Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CRNN con decodificación CTC, es decir, una red convolucional que extrae características de la imagen de una línea de texto y una componente recurrente que modela la secuencia antes de una cabecera CTC. El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k`) y se ajusta durante un experimento de adaptación al dominio Pinkas con 564 líneas reales de 18 páginas adaptadas, usando la semilla 43.

El entrenamiento incorpora aumentado de datos en tiempo de entrenamiento implementado en `exp42_pinkas/pinkas_augment.py`. No se detalla en la información disponible el número de tokens, la composición completa del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo CTC de OCR). La evaluación de desarrollo se realizó sobre 3 páginas (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,1011 y WER 0,3480.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas (transcripción línea a línea mediante decodificación CTC).
- Lectura de líneas procedentes de documentos históricos del corpus Pinkas.
- Adaptación específica al dominio Pinkas gracias al ajuste fino sobre líneas reales del corpus.
- Robustez incrementada frente a variaciones de la imagen por el aumentado de datos en entrenamiento.
- Evaluación reproducible: el repositorio incluye `results.json` y `dev_predictions.tsv` para inspeccionar predicciones y métricas.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas y puede integrarse en un pipeline de OCR por línea (detección de líneas + CRNN + postproceso) para generar transcripciones indexables.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida reproducible (semilla y configuración fijadas) para comparar estrategias de aumentado y adaptación de dominio sobre manuscritos.
- Prototipado de lectores CTC para nuevos corpus: al ser un modelo pequeño (5,3 M de parámetros), se puede reentrenar o ajustar con presupuesto de cómputo reducido para otros conjuntos de líneas manuscritas.
- Validación de métricas CER/WER en desarrollo: el repo incluye predicciones de dev, útil para auditar errores de transcripción y calibrar umbrales de calidad antes de desplegar.
- Enriquecimiento de colecciones digitales: transcripción automática de manuscritos para búsqueda por texto completo en bibliotecas y archivos, siempre que el uso no sea comercial por la licencia.
- Docencia y formación: ejemplo didáctico y de bajo coste de un pipeline CRNN + CTC con aumentado, apto para laboratorios de visión por computador.
- Línea base en concursos o benchmarks internos de HWR: modelo ligero para comparar frente a enfoques basados en transformadores de visión en tareas de lectura de líneas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de evaluacion |
|---|---|---|---|
| CER | 0,1011 | Dev Pinkas (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |
| WER | 0,3480 | Dev Pinkas (3 paginas, 108 lineas) | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,3 M de parámetros, el peso ocupa del orden de decenas de MB en fp32 y menos en fp16; no se dispone de cifras oficiales de VRAM pico (no disponible).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos recomendados (no disponible). Por tamaño, cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (5,3 M de parámetros); no se documentan requisitos específicos.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, TGI, llama.cpp u Ollama no son aplicables a un CRNN CTC); el despliegue requeriría cargar los pesos safetensors con el código de inferencia del autor, que no está incluido en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3ft-aug-pinkasadapt-seed43 | 5.329.926 | No aplica (OCR de lineas) | CER 0,1011 / WER 0,3480 en dev Pinkas | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas, 0 likes) |
| Modelos comparables de HWR/CRNN | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; no es apta para productos comerciales sin permiso del autor.
- Riesgo de sobreajuste al dominio: el ajuste se hizo con solo 564 líneas de 18 páginas adaptadas, lo que limita la generalización a otros corpus, estilos de escritura o condiciones de captura.
- Evaluación reducida: las métricas provienen de 3 páginas (108 líneas) con contraste estirado y decodificación greedy; no hay validación cruzada ni evaluación en conjuntos externos.
- Riesgo de alucinación en transcripción: como todo modelo CTC, puede producir sustituciones, omisiones o inserciones de caracteres; el WER de 0,3480 indica una tasa de error por palabra considerable.
- Idiomas no declarados: la model card no especifica los idiomas soportados, por lo que no se garantiza el rendimiento fuera del dominio Pinkas.
- Sesgos: pueden aparecer sesgos derivados de la distribución del corpus de entrenamiento (manuscritos históricos de un conjunto concreto), no documentados en la información disponible.
- Sin información de cuantización ni de código de inferencia empaquetado: el repositorio no incluye pipeline declarado ni scripts de servicio, lo que dificulta su integración directa en producción.
- Repositorio con 0 descargas y 0 likes y tamaño reportado de 0,0 GB: conviene verificar la integridad de los artefactos antes de reutilizarlos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-aug-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
