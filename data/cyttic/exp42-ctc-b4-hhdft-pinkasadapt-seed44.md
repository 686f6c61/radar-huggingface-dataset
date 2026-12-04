# cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed44

## Resumen

`exp42-ctc-b4-hhdft-pinkasadapt-seed44` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el grupo cyttic. Se trata de un lector CTC basado en arquitectura Vision Transformer (ViT) especializado en la transcripción de manuscritos hebreos históricos del corpus Pinkas. El modelo parte de un ajuste fino sobre `cyttic/optionb-hhdonly-ctc-s42` y se ha entrenado con 564 líneas reales del dataset Pinkas, repartidas en 18 páginas de adaptación.

El modelo resuelve el problema de la transcripción automática de texto manuscrito en documentos históricos, un dominio donde los OCR convencionales fallan por la variabilidad caligráfica, la degradación del papel y las particularidades ortográficas de las lenguas históricas. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a la investigación y a la digitalización de archivos.

Su relevancia actual radica en la escasez de modelos abiertos para HTR en hebreo histórico y en la publicación de pesos, predicciones de desarrollo y registro de entrenamiento, lo que facilita la reproducibilidad. La licencia MIT permite uso comercial sin restricciones adicionales, aunque el rendimiento reportado (CER 0,3639 en desarrollo) indica que se trata de un modelo experimental más que de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de escritura manuscrita |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, procesa imágenes de línea, no secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; el corpus de entrenamiento es hebreo histórico (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer acoplada a una cabeza de Connectionist Temporal Classification (CTC), un esquema habitual en reconocimiento de texto en imágenes porque permite alinear secuencias de caracteres con regiones de la imagen sin necesidad de segmentación previa. El checkpoint se obtiene por ajuste fino desde `cyttic/optionb-hhdonly-ctc-s42`, un modelo base del mismo autor entrenado previamente en un dominio relacionado (identificado como "hhdonly" en el nombre).

El entrenamiento de adaptación se realizó sobre 564 líneas reales del dataset Pinkas, distribuidas en 18 páginas, con semilla 44 y la configuración `b4_k18_s44`. El corpus Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). El repositorio incluye el registro de entrenamiento, el fichero `results.json` y las predicciones de desarrollo (`dev_predictions.tsv`), lo que permite auditar el proceso. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de reconocimiento y no de generación.

## Capacidades

- Reconocimiento de escritura manuscrita (HTR) sobre imágenes de líneas de texto en hebreo histórico.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC (el autor reporta evaluación con decodificación greedy).
- Procesamiento de documentos históricos digitalizados con contraste variable (la evaluación de desarrollo se hizo con imágenes con estiramiento de contraste).
- Adaptación a dominio mediante ajuste fino desde un checkpoint base, lo que permite reentrenar sobre nuevos corpus manuscritos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus Pinkas en hebreo histórico.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas de documentos tipo Pinkas (registros comunitarios) y puede integrarse en un pipeline de digitalización masiva junto con un detector de líneas previo.
- Investigación en HTR histórica: sirve como checkpoint base para experimentos de ajuste fino sobre otros corpus manuscritos, ya que su licencia MIT y su tamaño compacto facilitan la experimentación académica.
- Reproducción de resultados: al incluir `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, permite verificar y replicar el experimento `b4_k18_s44` con semilla fija.
- Anotación asistida de corpus: las predicciones del modelo pueden usarse como preanotación para revisores humanos, reduciendo el coste de transcripción manual de páginas manuscritas.
- Evaluación comparativa de arquitecturas ViT-CTC: al ser un modelo pequeño (87 M de parámetros), es adecuado como línea base en estudios que comparen lectores CTC frente a enfoques seq2seq.
- Despliegue en entornos con recursos limitados: con 0,3 GB de pesos, puede ejecutarse en CPU o en GPU de gama baja para tareas de transcripción por lotes, siempre que se acepte su tasa de error actual.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (Character Error Rate) | Dev, 3 páginas, 108 líneas, decodificación greedy | 0,3639 |
| WER (Word Error Rate) | Dev, 3 páginas, 108 líneas, decodificación greedy | 0,8907 |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo reportadas por el autor. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 M de parámetros, aproximadamente 0,35 GB en fp32 y 0,17 GB en fp16), más el coste de activaciones de imagen, que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060 o superior permite procesar lotes con holgura. Para despliegues de alto throughput, una A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan integraciones específicas; al ser un modelo safetensors de ViT+CTC, requiere cargarlo con PyTorch y un framework de HTR compatible (por ejemplo, transformadores de visión o código propio del autor). No se indica soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR en hebreo histórico ni con alternativas de la misma categoría, y no se dispone de datos verificables para construir una tabla comparativa sin inventar cifras.

## Limitaciones y advertencias

- Rendimiento limitado: un CER de 0,3639 y un WER de 0,8907 en desarrollo indican que aproximadamente una de cada tres letras y nueve de cada diez palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Evaluación sobre solo 3 páginas y 108 líneas: la muestra de desarrollo es muy pequeña, por lo que las métricas tienen alta varianza y no garantizan generalización.
- Dominio restringido: entrenado exclusivamente sobre el corpus Pinkas en hebreo histórico; el comportamiento fuera de ese dominio (otras caligrafías, otras lenguas, documentos modernos) es desconocido.
- Riesgo de sobreajuste a las 18 páginas de adaptación, dado el volumen reducido de datos de ajuste fino.
- Sesgos: no documentados, pero probables sesgos hacia los escribanos y estilos presentes en el corpus Pinkas.
- Alucinación: en modelos CTC la salida está restringida al vocabulario de caracteres, pero pueden aparecer sustituciones y omisiones sistemáticas; no se debe confiar en la transcripción sin verificación.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento (Pinkas, CC-BY-4.0) impone obligaciones de atribución sobre los datos originales que conviene respetar en derivados.
- Sin soporte documentado de cuantización ni de formatos de despliegue estándar para modelos de lenguaje; la integración requiere trabajo de ingeniería adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-hhdonly-ctc-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible la URL exacta en la información proporcionada
