# Hyukkyu/RAQUEL-r9-pareto-tofu

## Resumen

RAQUEL r9 Pareto sweep artifacts: tofu es un repositorio de artefactos experimentales publicado por Hyukkyu en Hugging Face, no un modelo listo para inferencia. Contiene los resultados de barridos (sweeps) del método RAQUEL en su release r9, aplicados a tareas de *machine unlearning* sobre el conjunto de datos TOFU (*Task of Fictitious Unlearning*). Los experimentos se realizaron sobre dos modelos base de 8.000 millones de parámetros: Llama-3.1-8B y Qwen3-8B-Base.

El repositorio archiva adaptadores LoRA, cachés de log-probabilidades y activaciones, registros de entrenamiento y evaluaciones de 27 ejecuciones por caso, cubriendo los casos source-only, case-1 y case-2, y los métodos GA, SAUL, NPO, SimNPO, IDK y RMU. Su relevancia es metodológica: sirve como material reproducible para investigar el equilibrio (frontera de Pareto) entre olvido de información y retención de capacidades en modelos de lenguaje.

Con un tamaño de 136,9 GB y cero descargas, el repositorio está orientado a investigadores que necesiten reproducir o auditar los experimentos, no a desarrolladores que busquen un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene adaptadores LoRA y artefactos de entrenamiento, no pesos completos) |
| Parametros totales | No disponible (modelos base de referencia: Llama-3.1-8B y Qwen3-8B-Base, 8.000 millones cada uno) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA y manifiestos de fusión) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: agrupa artefactos de *unlearning* generados sobre dos familias de modelos transformer densos de 8.000 millones de parámetros (Llama-3.1-8B y Qwen3-8B-Base). Para cada familia se incluyen modelos de referencia en forma de adaptadores LoRA (`<family>/prep/train-<name>/adapter`) correspondientes a source-original, source-retain, case2-original y case2-retain, junto con registros de entrenamiento, configuraciones de batch, manifiestos de fusión y auditorías.

El proceso experimental cubre tres casos (source-only, case-1 y case-2) y seis métodos de *unlearning*: GA (gradient ascent), SAUL, NPO, SimNPO, IDK y RMU. Se almacenan cachés específicas por caso (`<family>/caches/<case>/`) con log-probabilidades de olvido para NPO y activaciones de la capa 7 para RMU. Cada uno de los 27 runs por caso conserva su adaptador final y sus registros de entrenamiento; los checkpoints intermedios se eliminaron tras la evaluación, aunque sus decodificaciones y veredictos se conservan en `records.tar.gz`. El repositorio incluye un `MANIFEST.sha256` con el hash de todos los ficheros y un script de fusión (`script.training.merge_lora_baseline`) para reconstruir modelos fusionados verificables por SHA256.

## Capacidades

- No es un modelo de inferencia: no genera texto, código ni razonamiento por sí mismo.
- Proporciona adaptadores LoRA de *unlearning* que, fusionados con Llama-3.1-8B o Qwen3-8B-Base, producen modelos con distintos niveles de olvido sobre TOFU.
- Incluye evaluaciones reproducibles (decodificaciones, veredictos por checkpoint, juicios) para medir olvido y retención.
- Soporta reconstrucción verificable de modelos fusionados mediante manifiestos con hashes SHA256.
- Cubre seis métodos de *unlearning* y tres configuraciones de caso, lo que permite análisis comparativos y de frontera de Pareto.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües documentadas.

## Casos de uso

- Investigación en *machine unlearning*: usar los adaptadores y evaluaciones para reproducir los resultados de RAQUEL r9 sobre TOFU y comparar métodos (GA, NPO, RMU, etc.) en condiciones controladas.
- Auditoría de fronteras de Pareto: analizar los registros de los 27 runs por caso para estudiar el compromiso entre olvido de datos ficticios y retención de conocimiento general.
- Desarrollo de métodos de olvido: emplear las cachés de log-probabilidades (NPO) y activaciones de capa 7 (RMU) como referencia para depurar nuevas implementaciones.
- Validación de pipelines de fusión LoRA: utilizar los manifiestos y el script `merge_lora_baseline` para verificar que la reconstrucción de modelos fusionados coincide bit a bit con los hashes publicados.
- Reproducibilidad académica: citar y verificar experimentos mediante `MANIFEST.sha256` y `records.tar.gz`, que contienen planes, entradas, logs y tablas exportadas.
- Estudio de sesgos y retención: comparar modelos source-original frente a source-retain para evaluar cómo el proceso de olvido afecta a capacidades generales en Llama-3.1-8B y Qwen3-8B-Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 136,9 GB en disco; se recomienda almacenamiento NVMe y espacio adicional para reconstruir modelos fusionados.
- La inferencia con los modelos fusionados requiere cargar un modelo base de 8.000 millones de parámetros: aproximadamente 16 GB en BF16/FP16 y entre 4 y 8 GB con cuantización de 4 bits (estimación orientativa, no documentada en el repositorio).
- GPU recomendadas para el modelo base fusionado: A100 40/80 GB, H100 o RTX 4090 24 GB (esta última solo con cuantización).
- El entrenamiento o la evaluación de los sweeps requiere GPUs de mayor memoria; no se especifican requisitos concretos.
- Opciones de despliegue del modelo fusionado: vLLM, llama.cpp, Ollama o TGI, siempre que se cuantice o se disponga de VRAM suficiente; el repositorio en sí no incluye servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Modelos base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hyukkyu/RAQUEL-r9-pareto-tofu | Artefactos de *unlearning* (LoRA, cachés, evaluaciones) | Llama-3.1-8B, Qwen3-8B-Base | other | Público en Hugging Face |
| Hyukkyu/RAQUEL-backup | Release de referencia de RAQUEL | No disponible | No disponible | Público en Hugging Face |
| Repositorios de *unlearning* sobre TOFU (p. ej., implementaciones de NPO/RMU) | Adaptadores y scripts | Llama-2/Llama-3 de 7-8B | Variables | Públicos en Hugging Face y GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos completos ni pipeline de inferencia; requiere fusionar los adaptadores con el modelo base correspondiente.
- La licencia es "other" sin texto asociado en la información disponible; es imprescindible revisar los términos antes de cualquier uso comercial.
- Los idiomas soportados no están documentados; dependen del modelo base (Llama-3.1-8B o Qwen3-8B-Base).
- Los checkpoints intermedios fueron eliminados tras la evaluación; solo se conservan los adaptadores finales y los registros.
- El tamaño del repositorio (136,9 GB) y la ausencia de descargas sugieren un uso exclusivamente investigador.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados del modelo base y del proceso de *unlearning*.
- La reproducibilidad depende de disponer de los modelos base exactos indicados en `prep/manifests/<name>.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hyukkyu/RAQUEL-r9-pareto-tofu
- Release de referencia citada: Hyukkyu/RAQUEL-backup@e0abac8eac19 (no se proporciona URL directa)
- Script de fusión mencionado: `script.training.merge_lora_baseline` (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
