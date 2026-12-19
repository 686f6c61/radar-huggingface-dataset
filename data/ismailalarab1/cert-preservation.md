# Ismailalarab1/cert-preservation

## Resumen

`Ismailalarab1/cert-preservation` no es un modelo generativo, sino un repositorio de código y pesos asociados a un trabajo de investigación sobre preservación de certeza diagnóstica en la generación de informes de radiología. El proyecto mide si un modelo de redacción de informes mantiene la clase de certeza de un hallazgo ("possible", "likely", "cannot exclude", etc.) cuando lo reescribe. La certeza se modela con cinco clases: `definite-positive`, `probable`, `possible`, `cannot-exclude` y `definite-negative`.

El repositorio incluye código de etiquetado basado en reglas, fine-tuning de clasificadores clínicos (Bio_ClinicalBERT, BioBERT y PubMedBERT), un benchmark con cuatro LLM ejecutados vía Ollama (Mistral, DeepSeek-R1 14B, Llama 3.1 70B y Qwen3 30B), dos modelos clínicos (BioGPT y BioMedLM) y dos baselines triviales, además de análisis estadísticos (McNemar exacto, chi-cuadrado) y BERTScore opcional. Su relevancia radica en que aborda un problema poco estudiado: la degradación de matices de certeza clínica durante la reescritura automática de informes.

El tamaño del repositorio es de 1,3 GB, coherente con los pesos fine-tuned de los tres clasificadores (aproximadamente 400 MB cada uno) y los resultados brutos del benchmark. No consta pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de código y pesos de clasificadores; no es un modelo único) |
| Parametros totales | No disponible (cada clasificador fine-tuned pesa aproximadamente 400 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo generativo propio: entrena clasificadores de certeza sobre frases de informes radiológicos etiquetadas mediante un etiquetador basado en palabras clave (`certainty/labeling.py`). Los clasificadores son Bio_ClinicalBERT, BioBERT y PubMedBERT, fine-tuned con datos e hiperparámetros idénticos para permitir comparación controlada. Las etiquetas de entrenamiento y las etiquetas objetivo del benchmark provienen de las mismas reglas de palabras clave, lo que introduce una dependencia metodológica explícita que el propio autor documenta.

El benchmark evalúa la generación con cuatro LLM servidos por Ollama (Mistral, DeepSeek-R1 14B, Llama 3.1 70B, Qwen3 30B) bajo tres estrategias de prompt (`prose`, `json`, `fewshot`), dos modelos clínicos (BioGPT, BioMedLM) y dos baselines triviales. Una generación cuenta como preservada si el clasificador Bio_ClinicalBERT le asigna la misma clase de certeza que al hallazgo de entrada. Se usan dos conjuntos de casos: `handcrafted` (33 frases difíciles y adversariales con etiquetas oro manuales) y `real_reports` (20 frases por clase muestreadas del split de test de IU X-Ray). Los datos provienen de IU X-Ray, ReXGradient-160K (primeros 50.000 informes) y MIMIC-CXR (datos con credenciales).

## Capacidades

- Clasificación de certeza diagnóstica en cinco clases sobre frases de informes radiológicos.
- Etiquetado automático de frases mediante reglas de palabras clave.
- Benchmark reproducible de preservación de certeza con generación vía Ollama y modelos clínicos.
- Análisis estadístico: tasas de preservación con intervalos de confianza Wilson al 95 %, desglose por clase, tests exactos de McNemar, chi-cuadrado entre configuraciones.
- Medición opcional de retención de contenido con BERTScore.
- Pipeline reanudable: los scripts omiten configuraciones ya presentes en `results/*.csv`.
- Soporte de dos modos de objetivo: `--target rule` (etiqueta por reglas del input) y `--target classifier` (predicción del clasificador de fase 1).
- No es un modelo de chat, ni soporta tool calling, agentes, visión ni capacidades multilingües declaradas.

## Casos de uso

- Auditoría de modelos de redacción de informes radiológicos: evaluar si un LLM pierde o exagera la certeza de un hallazgo al reescribirlo, usando el benchmark con las tres estrategias de prompt y comparando tasas de preservación entre configuraciones.
- Selección de modelo para despliegue clínico: comparar Mistral, DeepSeek-R1 14B, Llama 3.1 70B y Qwen3 30B en preservación de certeza y latencia por configuración antes de elegir un generador de informes.
- Investigación en seguridad clínica de IA: usar los tests de McNemar y chi-cuadrado para determinar si las diferencias entre estrategias de prompt son estadísticamente significativas.
- Desarrollo de clasificadores de certeza: reutilizar los pesos fine-tuned de Bio_ClinicalBERT, BioBERT y PubMedBERT (aproximadamente 400 MB cada uno) para tareas de extracción de certeza en informes propios.
- Evaluación de retención de contenido: combinar las tasas de preservación con BERTScore (`--bertscore`) para detectar configuraciones que preservan la certeza pero degradan el contenido clínico.
- Reproducción de experimentos: el pipeline con semilla fija y scripts reanudables permite replicar los resultados reportados, con la advertencia de que pueden variar ligeramente según hardware y versiones de librerías.
- Análisis de casos adversariales: el conjunto `handcrafted` de 33 frases difíciles sirve para probar robustez de generadores ante formulaciones ambiguas de certeza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio genera tablas de resultados (`results/benchmark_summary.csv`, `results/per_class_preservation.csv`, `results/mcnemar_tests.csv`, `results/chi_square_tests.csv`), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM para clasificadores: cada clasificador fine-tuned pesa aproximadamente 400 MB; la inferencia de Bio_ClinicalBERT, BioBERT o PubMedBERT cabe en cualquier GPU consumer con 4 GB o más.
- VRAM para el benchmark generativo: depende de los modelos Ollama. El autor advierte que Llama 3.1 70B requiere memoria sustancial; Mistral, DeepSeek-R1 14B y Qwen3 30B son más ligeros, pero el 30B y el 70B exigen GPUs de gama alta o cuantización agresiva.
- GPU recomendadas: no disponibles en la información; para el modelo de 70B se necesita una GPU con memoria suficiente (A100/H100 o configuraciones multi-GPU), mientras que los clasificadores y modelos pequeños caben en RTX 4090 o inferiores.
- Despliegue: Ollama para los LLM del benchmark; el resto del pipeline es Python con `pip install -e .` y requiere `HF_TOKEN` para ReXGradient-160K.
- Latencia y throughput: el repositorio registra latencia por configuración en `results/benchmark_summary.csv`, pero los valores no están disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo generativo comparable a LLM de propósito general, y no se proporcionan métricas de modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y las etiquetas objetivo del benchmark provienen de las mismas reglas de palabras clave; el clasificador que puntúa las generaciones está entrenado con esas etiquetas, lo que puede favorecer la concordancia con la regla y no con la certeza clínica real.
- El conjunto `handcrafted` tiene solo 33 frases y `real_reports` 20 frases por clase; el tamaño muestral limita la potencia estadística de los tests.
- MIMIC-CXR es dato con credenciales: hay que revisar el acuerdo de uso antes de redistribuir derivados y no se debe commitear texto de informes. `data/processed/train_capped.csv` está en git-ignore por este motivo.
- El repositorio no declara licencia, lo que impide determinar las condiciones de uso comercial.
- Los resultados pueden variar ligeramente entre hardware y versiones de librerías aunque se use semilla fija.
- El modelo de 70B necesita memoria sustancial; el autor recomienda editar `OLLAMA_MODELS` en `certainty/config.py` para cambiar la lista de modelos.
- GitHub rechaza archivos de más de 100 MB, por lo que los pesos de los clasificadores requieren Git LFS o alojamiento en Hugging Face Hub.
- No hay información sobre sesgos, idiomas soportados ni rendimiento fuera del dominio de radiología.

## Enlaces

- Hugging Face: https://huggingface.co/Ismailalarab1/cert-preservation
- Ollama: https://ollama.com
- IU X-Ray: https://huggingface.co/datasets/dz-osamu/IU-xray
- ReXGradient-160K: https://huggingface.co/datasets/rajpurkarlab/ReXGradient-160K
- MIMIC-CXR: https://huggingface.co/datasets/MLforHealthcare/mimic-cxr
