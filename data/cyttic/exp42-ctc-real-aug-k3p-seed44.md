# cyttic/exp42-ctc-real-aug-k3p-seed44

## Resumen

exp42-ctc-real-aug-k3p-seed44 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, Handwritten Text Recognition) desarrollado por cyttic dentro de un proyecto piloto denominado exp42 (Pinkas pilot). Se trata de un ViT (Vision Transformer) con cabecera CTC entrenado desde cero para transcribir líneas de texto manuscrito hebreo del corpus histórico Pinkas. El modelo se ha ajustado con 83 líneas reales del corpus Pinkas, correspondientes a 3 páginas de un libro de adaptación, aplicando aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`.

La relevancia de este modelo es acotada y experimental: es un artefacto de investigación con fines de validación de pipeline, no un modelo de producción. Su tamaño de 87,3 millones de parámetros y su licencia MIT lo hacen fácilmente reproducible e integrable en flujos de digitalización de patrimonio documental, pero sus métricas de error (CER 0,3546 y WER 0,8562 sobre el conjunto de desarrollo) indican un rendimiento todavía lejos de ser utilizable en entornos reales sin revisión humana.

El modelo se publica en formato safetensors con un repositorio de 0,3 GB e incluye artefactos auxiliares como `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita la auditoría del experimento. No se dispone de información sobre arquitectura detallada, composición del dataset de entrenamiento más allá de las 83 líneas citadas, ni sobre el pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas, presumiblemente hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer con una cabecera de Connectionist Temporal Classification (CTC), un esquema habitual en HTR para alinear secuencias de caracteres con imágenes de líneas de texto sin necesidad de segmentación explícita a nivel de carácter. El entrenamiento parte desde cero (finetune from scratch) con semilla 44 y aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, que presumiblemente introduce transformaciones geométricas, de contraste o de ruido sobre las imágenes de líneas.

El conjunto de entrenamiento es muy reducido: 83 líneas reales del corpus Pinkas distribuidas en 3 páginas de un libro de adaptación. El corpus Pinkas proviene del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset más allá de esas 83 líneas, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo HTR). El modelo incluye artefactos de evaluación (`results.json`, `dev_predictions.tsv`) y registro de entrenamiento, lo que permite reproducir el experimento.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas de documentos históricos (HTR) mediante decodificación CTC.
- Transcripción de líneas del corpus Pinkas (libros de registro comunitarios judíos históricos).
- Funcionamiento con imágenes contrastadas (contrast-stretched) según la configuración de evaluación reportada.
- Decodificación greedy sobre las predicciones CTC.
- Aumento de datos en tiempo de entrenamiento (no en inferencia).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües no documentadas; el modelo está especializado en el dominio del corpus Pinkas.

## Casos de uso

- Digitalización asistida de libros de registro históricos (Pinkas): el modelo puede generar transcripciones preliminares de líneas manuscritas que después un paleógrafo revisa y corrige, reduciendo el tiempo de transcripción manual en archivos comunitarios.
- Investigación en HTR de bajo recurso: sirve como punto de partida reproducible (semilla 44, 83 líneas, aumento de datos) para experimentos que estudien el efecto del aumento de datos en corpus históricos pequeños.
- Evaluación de pipelines de preprocesado: las predicciones en `dev_predictions.tsv` permiten comparar variantes de contraste, binarización o alineación sobre un mismo conjunto de desarrollo.
- Docencia y formación en visión por computador aplicada a patrimonio: el modelo y sus artefactos (log, results.json) son un ejemplo completo y ligero (0,3 GB) de un flujo HTR de extremo a extremo.
- Prototipado de herramientas de búsqueda sobre archivos manuscritos: las transcripciones, aun con CER 0,3546, pueden alimentar índices aproximados para localizar páginas candidatas antes de la revisión humana.
- Benchmark interno de referencia: al ser un experimento con semilla fija y métricas publicadas, puede usarse como línea base en comparaciones de modelos HTR sobre el mismo split de 3 páginas.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card corresponden al conjunto de desarrollo (3 páginas, 108 líneas, contrast-stretched, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,3546 |
| WER (dev) | 0,8562 |
| Lineas de entrenamiento | 83 |
| Paginas de entrenamiento | 3 |
| Paginas de desarrollo | 3 |
| Lineas de desarrollo | 108 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros en fp32, aproximadamente 0,35 GB solo para pesos; en fp16, unos 0,17 GB. El consumo real depende del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño las GPU consumer son más que suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: al ser un ViT con cabecera CTC, requiere un wrapper personalizado (PyTorch + transformers o código propio); no es directamente compatible con llama.cpp, Ollama, vLLM o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, los sistemas HTR habituales para documentos históricos incluyen arquitecturas CRNN o transformers como TrOCR (Microsoft), pero no se han publicado comparaciones directas con este modelo en la información disponible.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-real-aug-k3p-seed44 | 87,3 M | no disponible | 0,3546 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3546 y WER de 0,8562 sobre el conjunto de desarrollo indican que más de un tercio de los caracteres se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento con solo 83 líneas y 3 páginas: riesgo alto de sobreajuste y escasa generalización a otras manos, épocas o estilos caligráficos.
- Dominio muy restringido: especializado en el corpus Pinkas; no se ha documentado su comportamiento en otros documentos o idiomas.
- Idiomas soportados no documentados: la model card no especifica el conjunto de lenguas; se asume hebreo manuscrito histórico por el corpus, pero no está confirmado.
- Riesgo de alucinación en la transcripción: como todo modelo CTC, puede producir caracteres plausibles pero incorrectos, especialmente en zonas degradadas o con contraste bajo.
- Sesgos potenciales derivados de un corpus pequeño y de una única tradición documental (Pinkas), que pueden afectar a la equidad entre distintas manos o escribanos.
- Restricciones de licencia: MIT permite uso comercial, pero el corpus Pinkas subyacente está bajo CC-BY-4.0, lo que exige atribución si se redistribuyen datos derivados.
- Ausencia de pipeline declarado en Hugging Face: requiere integración manual (carga de safetensors y preprocesado de imágenes) para su uso.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-real-aug-k3p-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/record/3235695 (referencia citada en la model card; URL canónica no verificada en la información proporcionada)
- Repositorio del proyecto exp42: no disponible
- Paper o blog del modelo: no disponible
- Demo: no disponible
