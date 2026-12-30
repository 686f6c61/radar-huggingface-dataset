# latkes/coherence-explore-hypernym-models

## Resumen

`latkes/coherence-explore-hypernym-models` es una colección de modelos de lenguaje de tipo OPT (12 capas, ancho 768, 97,8 M de parámetros en float32) entrenados desde cero por el usuario `latkes` para un estudio de hiperonimia: se inyectan 3.072 pasajes que contienen o no patrones de Hearst (por ejemplo, "birds such as owls") y se evalúa cómo cada condición afecta al aprendizaje de relaciones hiperónimo-hipónimo. Los modelos se entrenan 20 épocas sobre un corpus de unos 98 M de palabras procedente de BabyLM 2023, TinyStories, una muestra de Dolma 3 o SimpleStories.

El repositorio contiene múltiples ejecuciones organizadas en carpetas `<corpus>/<condition>-s<seed>/`, cada una con pesos `safetensors`, configuración, tokenizer BPE byte-level de 16.384 entradas y una verificación de integridad por SHA-256. Su relevancia es de investigación: sirve como material reproducible para estudiar si y cómo los patrones superficiales de hiperonimia se aprenden en modelos pequeños de 97,8 M de parámetros.

No se ha publicado información sobre pipeline, licencia, idiomas o benchmarks en la model card proporcionada; el tamaño del repositorio es de 45,0 GB, consistente con decenas de ejecuciones en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo OPT (12 capas, ancho 768) |
| Parametros totales | 97,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float32 en el repo) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura OPT de tamaño pequeño (12 capas, dimensión de modelo 768, 97,8 M de parámetros) y se entrenan desde cero, sin inicialización a partir de un modelo preexistente. El entrenamiento es de 20 épocas sobre un corpus de aproximadamente 98 M de palabras, con cuatro opciones de corpus: BabyLM 2023, TinyStories, una muestra de Dolma 3 o SimpleStories.

Cada ejecución se define por un corpus, una condición y una semilla. En todas se insertan 3.072 pasajes que contienen o no patrones de Hearst ("X, Y and Z", "birds such as owls") según la condición experimental, para medir el efecto de estos patrones superficiales en el aprendizaje de relaciones hiperónimo-hipónimo. El tokenizador es un BPE byte-level de 16.384 entradas específico de cada corpus, idéntico dentro de todas las ejecuciones de un mismo corpus. No se indica el uso de RLHF, DPO ni instrucciones de ajuste fino; la configuración de entrenamiento (condición, semilla, fichero de pasajes con SHA-256 y commit de código) se guarda en `config.json`.

## Capacidades

- Generación de texto autorregresiva en el idioma y dominio del corpus de entrenamiento (inglés, según las fuentes BabyLM, TinyStories y Dolma 3; no confirmado en la model card).
- Modelo de investigación para estudiar el aprendizaje de relaciones hiperónimo-hipónimo bajo patrones de Hearst inyectados.
- Capacidad de experimentación reproducible: cada ejecución guarda configuración, tokenizador, pesos y verificación SHA-256.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Multilingüismo no disponible.

## Casos de uso

- Estudio controlado de hiperonimia: comparar ejecuciones con y sin patrones de Hearst para cuantificar cuánto del conocimiento hiperónimo se adquiere mediante pistas distribucionales simples frente a estructura sintáctica implícita.
- Validación de protocolos de evaluación de modelos pequeños: usar el repositorio de resultados `latkes/coherence-explore-hypernym-results` para reproducir el análisis y comprobar sensibilidad a la semilla y al corpus.
- Investigación en adquisición del lenguaje: emplear los modelos entrenados con BabyLM 2023 como base para estudiar fenómenos de aprendizaje en un régimen comparable al desarrollo infantil.
- Análisis de sesgos por semilla: al tener múltiples ejecuciones con semillas distintas, permite estimar la varianza entre entrenamientos en una tarea concreta de relación léxica.
- Benchmarking de tokenizadores BPE byte-level de 16.384 entradas: comparar el efecto de tokenizadores específicos por corpus en el aprendizaje de relaciones semánticas.
- Reproducibilidad y auditoría de artefactos: usar los hashes SHA-256 y el `config.json` por ejecución para verificar integridad de pesos en la infraestructura de entrenamiento.
- Referencia metodológica para diseñar estudios de coherencia: sirve de plantilla para experimentos similares sobre otros corpus o condiciones (por ejemplo, curvas de coherencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 97,8 M de parámetros en float32, aproximadamente 0,4 GB de pesos; en fp16 unos 0,2 GB; en int8 unos 0,1 GB (estimación teórica a partir del tamaño, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (GTX 1660, RTX 3060, RTX 4090) por el tamaño reducido; GPU de centro de datos (A100, H100) innecesaria para inferencia.
- Cabe en GPU consumer: sí, de forma holgada, y también en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder`), y tokenizer con `tokenizers.Tokenizer.from_file` sobre `model/tokenizer.json`. No se documentan vLLM, TGI, llama.cpp ni Ollama (no hay GGUF en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| latkes/coherence-explore-hypernym-models | 97,8 M | no disponible | no disponible | safetensors | OPT 12 capas, entrenado desde cero en 4 corpus (~98M palabras) |
| Modelos OPT oficiales (facebook/opt-125m) | 125 M | 2048 | opt (licencia específica) | safetensors | Alternativa de tamaño similar; contexto y licencia conocidos |
| Modelos TinyStories (p. ej. de 100M) | ~100 M | variable | varía por autor | safetensors/GGUF | Entrenados en dominio narrativo infantil, comparables en escala |
| BabyLM baseline (encoders/decoders ~100M) | ~100 M | variable | varía | safetensors | Referencia académica similar para adquisición del lenguaje |

No se han publicado datos de rendimiento en la información disponible; la comparativa se limita a escala, formato y disponibilidad, sin cifras de calidad.

## Limitaciones y advertencias

- Licencia no identificada: no se especifica licencia en la model card; no debe asumirse uso comercial permitido sin consultar al autor.
- No se documentan idiomas soportados; los corpus sugeridos (BabyLM, TinyStories, Dolma 3, SimpleStories) son en inglés, por lo que el soporte multilingüe no debe asumirse.
- Longitud de contexto no disponible; no usar en tareas que requieran ventanas largas.
- Riesgo de alucinación esperado en un modelo pequeño de 97,8 M entrenado en corpus reducidos (~98 M palabras); no apto para uso en producción sin ajuste.
- Los modelos están diseñados como material de investigación y no incorporan alineación (no se indica RLHF ni DPO).
- El repositorio pesa 45,0 GB por las múltiples ejecuciones en float32; la descarga selectiva por subcarpeta es recomendable.
- La evaluación de coherencia e hiperonimia depende del protocolo del autor; los resultados están en un dataset separado y no están incluidos en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/latkes/coherence-explore-hypernym-models
- Dataset de resultados: https://huggingface.co/datasets/latkes/coherence-explore-hypernym-results
- Scripts citados en la model card: `experiments/hypernymy/train.py` y `experiments/hypernymy/upload_models.py` (sin URL pública en la información disponible)
- Corpus mencionados: BabyLM 2023, TinyStories, Dolma 3, SimpleStories (sin enlaces incluidos en la model card)
