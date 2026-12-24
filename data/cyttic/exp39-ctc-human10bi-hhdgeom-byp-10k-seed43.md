# cyttic/exp39-ctc-human10bi-hhdgeom-byp-10k-seed43

## Resumen

`cyttic/exp39-ctc-human10bi-hhdgeom-byp-10k-seed43` es un checkpoint de 87,3 millones de parámetros publicado por el usuario cyttic en Hugging Face. El identificador sugiere un experimento de reconocimiento de voz (CTC, Connectionist Temporal Classification) sobre el corpus Common Voice `human10bi` o un dataset interno con ese nombre; el sufijo `hhdgeom-byp-10k-seed43` indica variantes de configuración (posiblemente geometría de cabeceras y un bypass) y una semilla de entrenamiento (43), con 10.000 pasos o iteraciones.

El modelo no dispone de una model card cumplimentada: la plantilla está vacía en todos los campos y la ficha del Hub no declara pipeline, idiomas ni tarea. Se distribuye únicamente en `safetensors` (0,3 GB de repositorio) bajo licencia CC-BY-NC-SA-4.0, lo que restringe el uso comercial. Su relevancia actual es limitada: se trata de un artefacto de investigación reproducible con 0 descargas y 0 likes, útil solo como referencia para experimentos de ablación.

El tamaño del repositorio (0,3 GB) y los 87,3 M de parámetros son coherentes con un encoder acústico ligero tipo Conformer o wav2vec2 entrenado con pérdida CTC, aunque la arquitectura exacta no está confirmada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere encoder CTC; tipo exacto sin confirmar) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | no disponibles (el autor no declara idiomas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura en la model card: todos los campos de "Model Architecture and Objective" y "Training Procedure" están marcados como "[More Information Needed]". La única pista técnica es la etiqueta `ctc` en el identificador, que apunta a un modelo con salida Connectionist Temporal Classification, típico de ASR (reconocimiento automático del habla), y `human10bi`, que sugiere un conjunto de datos de aproximadamente 10.000 horas o 10.000 muestras de audio humano.

El resto de siglas del nombre (`exp39`, `hhdgeom`, `byp`, `10k`, `seed43`) corresponde a convenciones internas de experimentación: número de experimento, configuración de geometría de cabeceras, posible apagado ("bypass") de algún módulo, número de pasos y semilla aleatoria. No hay datos sobre tokens o audio de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas verificables. Tampoco se especifica el régimen de precisión (fp32, bf16, etc.) ni el hardware empleado.

## Capacidades

- Reconocimiento de voz con salida CTC, si se confirma la tarea implícita en el nombre del modelo; no documentado explícitamente.
- Generación de texto, razonamiento, matemáticas y código: no disponible; el modelo no declara esas capacidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (visión, audio, modo de razonamiento): no disponibles. El nombre indica CTC (audio), pero no hay confirmación formal.

## Casos de uso

- Experimentación académica de reproducción: usar la semilla 43 y el prefijo `exp39` para replicar una ablación concreta dentro de una línea de trabajo interna, comparando frente a otros checkpoints `expNN`.
- Investigación sobre pérdida CTC: como baseline ligero (87 M de parámetros) para medir la contribución de la "geometría de cabeceras" o del "bypass" en tareas de secuencia a secuencia, si el autor publica el código asociado.
- Transcripción de audio en entornos sin requisitos comerciales: si se confirma que es un modelo ASR, podría emplearse en prototipos de transcripción bajo licencia CC-BY-NC-SA, con la restricción de no comercia­lizar el resultado.
- Educación y demostración de fine-tuning: su tamaño reducido (0,3 GB) permite cargarlo en una GPU de consumo y mostrar técnicas de ajuste con CTC en talleres o cursos.
- Evaluación de licencias y trazabilidad de artefactos: como ejemplo de checkpoint de investigación publicado sin documentación, útil para auditar cómo se reflejan metadatos (tags, licencia) en el Hub.
- Selección de modelos en pipelines de investigación: descartar o clasificar rápidamente el artefacto como "no listo para producción" por falta de model card y de métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye evaluación, métricas de WER/CER ni comparaciones.

## Requisitos de hardware

- VRAM estimada: entre 0,35 GB (inferencia en fp16) y 0,7 GB (fp32) para los pesos, dado el tamaño de 87,3 M de parámetros; sumar activaciones y búfer de audio según la duración de entrada.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM es suficiente; tarjetas como RTX 3050, GTX 1660, RTX 4090, A100 o H100 pueden ejecutarlo, aunque estas últimas están sobredimensionadas.
- Cabe en GPU de consumo (sí): desde GPUs de portátil con 4 GB en adelante; también en CPU si el modelo es realmente un encoder acústico pequeño.
- Opciones de despliegue: no se documenta ninguna. Al estar solo en `safetensors`, es necesario cargarlo con PyTorch/Transformers o frameworks compatibles; no hay GGUF para llama.cpp, ni Ollama, ni vLLM, ni TGI empaquetados.
- Latencia y throughput estimados: no disponibles; no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cyttic/exp39-ctc-human10bi-hhdgeom-byp-10k-seed43` | 87,3 M | no disponible | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) | Model card vacía; tarea no confirmada |
| `facebook/wav2vec2-base` | 95 M | ~25 s de audio | MIT | Hugging Face y librerías | Encoder acústico ASR estándar, licencia permisiva |
| `openai/whisper-small` | 244 M | 30 s de audio | MIT | Hugging Face | ASR multilingüe con model card completa |
| `nvidia/stt_es_conformer_transducer_large` | ~120 M | variable | CC-BY-4.0 (según versión) | NGC / Hugging Face | Conformer ASR en español con métricas publicadas |

Las alternativas se ofrecen como referencia por tamaño y tarea probable; la falta de documentación del modelo `cyttic` impide comparativas numéricas rigurosas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligación de compartir derivados bajo la misma licencia (share-alike); además exige atribución y no permite usos adicionales restringidos por la licencia.
- Model card vacía: sin información sobre datos de entrenamiento, sesgos, idiomas, dominio o métricas; no es posible evaluar riesgos de forma fundamentada.
- Riesgo de alucinación y errores de transcripción: si el modelo es CTC de ASR, es esperable que produzca transcripciones incorrectas, pero no hay evaluación que cuantifique el WER/CER.
- Sin datos sobre sesgos: no se conoce la composición demográfica, acento o idioma del dataset de entrenamiento (`human10bi`), por lo que el rendimiento puede degradarse en dialectos o dominios no representados.
- Idiomas no declarados: no se puede asumir español ni inglés; el autor no proporciona la lista.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No se publican formatos alternativos (GGUF, ONNX) ni scripts de inferencia; la integración requiere trabajo manual.
- Sin confirmación de tarea en el Hub (pipeline "no disponible"): herramientas automáticas del Hub no podrán clasificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-byp-10k-seed43
- Perfil del autor: https://huggingface.co/cyttic
- Referencia citada en la model card (cálculo de impacto de carbono): https://mlco2.github.io/impact#compute
- Paper citado en la model card: https://arxiv.org/abs/1910.09700 (Lacoste et al., 2019)
- No constan enlaces a paper, repositorio de código ni demo del modelo.
