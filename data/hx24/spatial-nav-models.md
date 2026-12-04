# hx24/spatial-nav-models

## Resumen

Spatial-Nav-100K checkpoints es una colección de pesos publicada por el usuario hx24 en Hugging Face que contiene los componentes entrenados para una tarea de navegación espacial, presumiblemente orientada a agentes que deben decidir movimientos y cuándo detenerse a partir de observaciones visuales. El repositorio no es un modelo base, sino un conjunto de checkpoints derivados de dos modelos visión-lenguaje: Qwen3-VL-8B e InternVL3-8B, cada uno con dos componentes separados (movimiento y parada) y un umbral de parada específico.

La relevancia de esta publicación es acotada y muy técnica: sirve para reproducir una evaluación concreta descrita en los ficheros `REPRODUCTION.md` y `CHECKPOINTS.md` del repositorio original, no para uso general. El autor indica explícitamente que los pesos se cargan mediante `codes/scripts/evaluate.py`, que el entrenamiento completo solo se incluye para Qwen3-VL-8B y que InternVL3-8B se ofrece únicamente como checkpoint de evaluación. No hay información sobre arquitectura propia, número de parámetros del adaptador ni composición del dataset más allá del nombre "100K".

El tamaño del repositorio, 47,8 GB, es coherente con pesos completos de dos modelos de 8 mil millones de parámetros en precisión de 16 bits, lo que sugiere que se distribuyen los pesos fusionados o completos en lugar de adaptadores ligeros. No se declara licencia, idiomas ni pipeline, lo que limita seriamente su uso en producción sin una revisión legal y técnica previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints derivados de Qwen3-VL-8B e InternVL3-8B) |
| Parametros totales | no disponible (modelos base de 8B según su denominación) |
| Parametros activos | no aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los checkpoints. Por la nomenclatura de los directorios (`move_composed`, `stop_merged`) y por los modelos base empleados (Qwen3-VL-8B e InternVL3-8B), se trata de adaptaciones de modelos visión-lenguaje de 8 mil millones de parámetros orientadas a una política de navegación con dos salidas: una componente de movimiento y una componente de parada con umbral asociado. El umbral de parada es 2.0 para Qwen3-VL-8B y 0.0 para InternVL3-8B, lo que indica que la calibración de la decisión de detenerse es específica de cada base y no transferible directamente.

No se especifican el número de tokens de entrenamiento, la composición del dataset Spatial-Nav-100K, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El autor remite a `REPRODUCTION.md` y `CHECKPOINTS.md` para el inventario de ficheros y hashes, pero esos documentos no forman parte de la información proporcionada. El entrenamiento de Qwen3 está incluido en la release; InternVL3 se entrega solo como checkpoint de evaluación, lo que implica que la reproducibilidad completa del pipeline solo está garantizada para una de las dos bases.

## Capacidades

- Navegación espacial basada en observaciones visuales: el checkpoint `move_composed` genera decisiones de movimiento y `stop_merged` decide cuándo detenerse según un umbral calibrado.
- Evaluación reproducible: los pesos están pensados para cargarse con `codes/scripts/evaluate.py` y el flag `--variant checkpoint`.
- Compatibilidad con dos familias de modelos visión-lenguaje: Qwen3-VL-8B e InternVL3-8B, cada una con su umbral de parada propio.
- No se documentan capacidades de generación de texto general, código, matemáticas, tool calling, agentes multi-paso ni multilingüismo más allá de lo que hereden los modelos base, que no se detalla en la información disponible.
- No se describe un modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Reproducción de experimentos de navegación: cargar los checkpoints con el script indicado y el modelo base fijado para replicar los resultados de Spatial-Nav-100K en un entorno controlado.
- Evaluación comparativa de bases visión-lenguaje: usar los dos pares de checkpoints (Qwen3-VL-8B e InternVL3-8B) para medir cómo cambia la política de movimiento y parada según la base, manteniendo el mismo protocolo de evaluación.
- Investigación en políticas de parada: estudiar el efecto del umbral (2.0 frente a 0.0) sobre la tasa de detención y el éxito de la tarea en entornos simulados.
- Desarrollo de agentes visuales en robótica simulada: integrar las salidas de movimiento y parada en un bucle de control de un simulador, siempre que se respete el formato de observación esperado por el evaluador.
- Análisis de robustez de checkpoints derivados: comparar el comportamiento de un checkpoint entrenado (Qwen3) frente a uno solo de evaluación (InternVL3) para detectar diferencias de calibración.
- Docencia y experimentación académica: usar el repositorio como ejemplo de estructura de release con componentes separados y umbrales por modelo, sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (47,8 GB) y dos bases de 8B, se requiere al menos una GPU con 24 GB para cargar una sola base en FP16 con margen limitado, o 16 GB con cuantización de 8 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para una base individual; para evaluar ambas bases en paralelo se recomienda 48 GB o más.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) puede alojar una base de 8B en FP16 de forma ajustada, y con más holgura en cuantización de 8 bits; no se documentan requisitos oficiales.
- Opciones de despliegue: no se especifican; el autor indica el script `codes/scripts/evaluate.py` con `--variant checkpoint`, lo que sugiere un pipeline propio de PyTorch más que vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hx24/spatial-nav-models (Qwen3-VL-8B) | 8B (base) | no disponible | no disponible | Hugging Face | Checkpoint de navegación con umbral 2.0 |
| hx24/spatial-nav-models (InternVL3-8B) | 8B (base) | no disponible | no disponible | Hugging Face | Solo evaluación, umbral 0.0 |
| Qwen3-VL-8B (base) | 8B | no disponible en esta ficha | según su propia model card | Hugging Face | Modelo visión-lenguaje general |
| InternVL3-8B (base) | 8B | no disponible en esta ficha | según su propia model card | Hugging Face | Modelo visión-lenguaje general |

No se dispone de datos de rendimiento comparado entre estos checkpoints y los modelos base, por lo que la comparativa se limita a parámetros, disponibilidad y propósito.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribución sin contactar con el autor.
- No se documentan sesgos, pero al derivar de modelos visión-lenguaje de gran escala heredan los sesgos de sus bases y de los datos de entrenamiento no especificados.
- Riesgo de alucinación y de decisiones de movimiento erróneas: no hay métricas publicadas de precisión ni de tasa de parada correcta.
- Los umbrales de parada son específicos de cada base (2.0 y 0.0); mezclar checkpoints con la base equivocada invalida los resultados.
- El repositorio no declara idiomas soportados ni longitud de contexto; no es apto para uso conversacional general.
- InternVL3-8B se entrega solo como checkpoint de evaluación, sin pipeline de entrenamiento incluido, lo que limita la reproducibilidad a Qwen3-VL-8B.
- El tamaño de 47,8 GB y la falta de formatos cuantizados documentados complican el despliegue en entornos con VRAM limitada.
- No hay pipeline declarado en Hugging Face, por lo que la integración con `transformers` o `vLLM` no está garantizada sin trabajo adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hx24/spatial-nav-models
- Referencia interna a `REPRODUCTION.md` (no incluida en la información proporcionada)
- Referencia interna a `CHECKPOINTS.md` (no incluida en la información proporcionada)
- Script de evaluación citado: `codes/scripts/evaluate.py` (no enlazado en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
