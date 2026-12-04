# cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43

## Resumen

El modelo `exp42-ctc-b3-p0ft-pinkasadapt-seed43`, publicado por el usuario cyttic en Hugging Face, es un lector CTC (Connectionist Temporal Classification) basado en un Vision Transformer (ViT) especializado en el reconocimiento de texto manuscrito histórico. Concretamente, ha sido afinado para leer líneas de páginas del dataset Pinkas, un corpus de registros manuscritos hebreos históricos, partiendo de un modelo previo del mismo autor (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`).

El modelo cuenta con 87.279.756 parámetros y se distribuye en formato safetensors con licencia MIT. Se trata de un experimento de investigación (identificado como "exp42", run `b3_k18_s43`) más que de un modelo de producción: el propio autor reporta un CER de 0,3227 y un WER de 0,8178 sobre el conjunto de desarrollo, lo que indica un rendimiento todavía limitado y en fase de exploración.

Su relevancia es acotada y de nicho: resulta de interés para investigadores en reconocimiento de escritura manuscrita histórica, digitalización de archivos y aplicaciones de HTR (Handwritten Text Recognition) sobre documentos hebreos, no como modelo de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea de texto, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito hebreo histórico del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC basado en Vision Transformer: la imagen de una línea de texto se procesa como entrada visual y la salida se decodifica mediante una cabecera CTC, lo que permite alinear secuencias de caracteres sin segmentación explícita previa. El modelo parte de un checkpoint anterior (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`) y se ha afinado sobre 564 líneas reales de 18 páginas del dataset Pinkas, con la semilla 43 (run `b3_k18_s43`).

Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se dispone de información sobre el número de tokens, la composición completa del dataset ni sobre el uso de RLHF o DPO, dado que no es un modelo generativo de lenguaje sino un reconocedor visual. El propio autor documenta el proceso de ajuste fino y adjunta el log de entrenamiento, `results.json` y `dev_predictions.tsv` en el repositorio.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre líneas de imágenes de documentos históricos.
- Decodificación CTC de secuencias de caracteres a partir de imágenes de línea.
- Afinado específico sobre manuscrito hebreo histórico del corpus Pinkas.
- Salida de predicciones por línea documentada en `dev_predictions.tsv`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del corpus de entrenamiento.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas de manuscritos del tipo Pinkas, facilitando la creación de índices de texto buscable en colecciones archivísticas.
- Investigación en HTR: sirve como punto de partida o baseline para experimentos de reconocimiento de escritura manuscrita histórica, dado que el autor publica el log de entrenamiento y las predicciones de desarrollo.
- Reproducción de experimentos: al incluir `results.json` y `dev_predictions.tsv`, permite replicar y comparar resultados con otras configuraciones del mismo autor.
- Análisis de documentos comunitarios históricos: los Pinkas son registros de comunidades judías, por lo que el modelo puede apoyar estudios históricos y genealógicos sobre este tipo de fuentes.
- Prototipado en pipelines de transcripción: puede integrarse como componente de reconocimiento por línea dentro de un sistema mayor de procesamiento de documentos, siempre con revisión humana dada su tasa de error.
- Evaluación comparativa de lectores CTC: útil para investigadores que comparen arquitecturas ViT-CTC frente a alternativas en tareas de HTR con alfabetos no latinos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,3227 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,8178 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no se trata de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros, la inferencia en fp32 requeriría aproximadamente 0,35 GB de pesos, y en fp16 alrededor de 0,17 GB, más el coste de activaciones del ViT.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (GTX 1060 en adelante, RTX 3060, RTX 4090, etc.), aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan; al ser safetensors, requeriría cargarse con PyTorch y un pipeline de inferencia propio para ViT-CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (lectores CTC sobre manuscrito hebreo histórico) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,3227 y WER de 0,8178 sobre el conjunto de desarrollo indican una tasa de error alta, no apta para transcripción automática sin revisión humana.
- Entrenamiento con datos escasos: solo 564 líneas reales de 18 páginas, lo que limita la generalización a otras fuentes o estilos caligráficos.
- Sesgo de dominio: el modelo está especializado en manuscrito hebreo histórico del corpus Pinkas; su comportamiento fuera de ese dominio es desconocido.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas de imagen ambiguas.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar para usos derivados.
- Sin información sobre idiomas, cuantizaciones ni pipeline de despliegue; no se recomienda su uso en producción sin evaluación adicional.
- Modelo experimental (exp42) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): https://zenodo.org/records/3235627 (referencia citada en la model card; URL exacta no verificada en la información disponible)
