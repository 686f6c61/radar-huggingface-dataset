# ji-ou/TSPTFBS3.0-checkpoint

## Resumen

TSPTFBS3.0-checkpoint es un paquete de pesos publicado por el usuario ji-ou en Hugging Face que contiene los checkpoints empleados en el artículo asociado a los modelos TSPTFBS3.0. No se trata de un modelo de lenguaje generativo, sino de un conjunto de modelos de aprendizaje profundo orientados a tareas de biología computacional, concretamente a la predicción de sitios de unión de factores de transcripción (TFBS, transcription factor binding sites) a partir de secuencias de ADN. El modelo parte del backbone InstaDeepAI/NTv3_100M_post, un modelo de la familia Nucleotide Transformer v3 de InstaDeep, y se ha afinado sobre él.

El repositorio incluye tres grupos de checkpoints: un conjunto de ablación con variantes multi-tarea, solo clasificación y solo perfil; un conjunto de benchmark con modelos de comparación; y tres sondas lineales de clasificación entrenadas sobre backbones congelados (NTv3 original, multi-tarea y solo clasificación). Los checkpoints multi-tarea y solo perfil incorporan una cabeza de regresión a resolución de base, mientras que las sondas contienen únicamente el clasificador lineal y requieren cargar el backbone congelado correspondiente durante la evaluación.

La relevancia de este paquete es acotada: se publica como material de reproducción de un artículo, con 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva de capacidades ni licencia declarada. El backbone original y el código de ejecución no se redistribuyen en este repositorio, sino que deben obtenerse por separado de los repositorios de InstaDeep bajo su licencia upstream y con acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning del backbone InstaDeepAI/NTv3_100M_post (Nucleotide Transformer v3); cabezas de clasificación y regresión a resolución de base |
| Parametros totales | No disponible (el backbone base es NTv3_100M_post; el total del checkpoint no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo sobre secuencias de ADN, no texto natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.5 GB (el paquete de checkpoints TSPTFBS3.0 es de aproximadamente 1.4 GB antes de añadir los archivos upstream) |
| Modelo base | InstaDeepAI/NTv3_100M_post (relación: finetune) |
| Fecha de creacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo se construye mediante fine-tuning del backbone NTv3_100M_post, un transformer de la familia Nucleotide Transformer v3 de InstaDeep diseñado para secuencias genómicas. Sobre ese backbone se añaden cabezas específicas de tarea: una cabeza de clasificación y, en las variantes multi-tarea y solo perfil, una cabeza de regresión a resolución de base. El paquete incluye además sondas lineales de clasificación entrenadas sobre backbones congelados (NTv3 original, multi-tarea y solo clasificación), lo que sugiere un protocolo de evaluación por probing para medir la calidad de las representaciones aprendidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que estos detalles corresponden al artículo y al repositorio de código (github.com/ji-ou/TSPTFBS3.0), no a la model card. La model card remite a `train.py` y `training.md` del repositorio de código para los detalles de entrenamiento y de hardware. El paquete está organizado en tres directorios (`ablation/`, `benchmark/` y `classification_probe/`) cuyos nombres deben mantenerse intactos porque el código los resuelve a través de `src/registry.py`. Los checkpoints de benchmark reutilizan los de ablación para dos nombres de registro, en lugar de duplicar copias de pesos.

## Capacidades

- Predicción de sitios de unión de factores de transcripción (TFBS) a partir de secuencias de ADN.
- Clasificación de secuencias genómicas mediante la cabeza de clasificación.
- Regresión a resolución de base en las variantes multi-tarea y solo perfil.
- Evaluación por probing lineal sobre representaciones congeladas del backbone.
- Reproducción de experimentos de ablación (multi-tarea, solo clasificación, solo perfil) y de comparación con modelos de benchmark.
- Evaluación sobre el conjunto de test independiente completo, con opción de ejecución limitada (`--limit 4`) para comprobaciones rápidas.
- Lectura directa de los BigWigs públicos del dataset para la evaluación de perfiles.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados del artículo: el paquete permite ejecutar `run_test_reproduction.py` con `--model ablation_multi_task` y comparar las métricas con la Tabla S4 del artículo, lo que facilita la verificación independiente de los resultados publicados.
- Ablación de componentes del modelo: los checkpoints de `ablation/` permiten comparar la variante multi-tarea frente a solo clasificación y solo perfil, aislando la contribución de cada cabeza y de cada objetivo de entrenamiento.
- Evaluación por probing de representaciones: las tres sondas lineales de `classification_probe/` permiten medir la calidad de las representaciones del backbone original frente a las de los backbones afinados, con el backbone congelado cargado por separado.
- Comparación con modelos de referencia: el directorio `benchmark/` contiene los checkpoints de los modelos de comparación empleados en el panel C de la figura principal y en la Tabla S4, útiles para replicar la comparativa.
- Predicción de TFBS en pipelines de genómica: el checkpoint multi-tarea puede emplearse para clasificar secuencias y predecir perfiles de unión, aunque requiere integrar el backbone y el código de ejecución desde los repositorios upstream.
- Reproducción archivística: el helper de descarga acepta `--revision` con el SHA de commit publicado, lo que permite fijar la revisión exacta del código, el modelo y el dataset para reproducibilidad a largo plazo.
- Despliegue del agente local: la model card indica que el agente local usa el checkpoint multi-tarea de este paquete y remite a la sección "TSPTFBS3.0 Agent" del README del repositorio de código para su despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla S4, la Fig. S2A, la Fig. S2B, la Fig. S2C y el panel C de la figura principal del artículo, pero no incluye los valores numéricos en el repositorio. El repositorio no incluye un paquete CSV de resultados de referencia; las métricas deben compararse contra la Tabla S4 del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El backbone base es de 100M de parámetros, lo que sugiere requisitos moderados, pero el total del checkpoint y la configuración de evaluación no se declaran.
- GPU recomendadas: no disponible. El comando de ejemplo usa `--device cuda` con precisión `bfloat16`, lo que implica una GPU compatible con bfloat16 (por ejemplo, arquitecturas Ampere o posteriores), pero no se especifica un modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada; el backbone de 100M de parámetros podría caber en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ejecución mediante el repositorio de código (github.com/ji-ou/TSPTFBS3.0) con `run_test_reproduction.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario solicitar acceso a los repositorios gated de InstaDeep (NTv3 backbone y runtime source) e iniciar sesión en Hugging Face con un token que pueda leer repositorios restringidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de los modelos de comparación incluidos en `benchmark/`, más allá de que sus checkpoints están en ese directorio y se referencian en el panel C de la figura principal y en la Tabla S4. Tampoco se dispone de métricas para comparar con otras alternativas de predicción de TFBS.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del paquete, lo que impide determinar las condiciones de uso comercial. El backbone upstream se rige por la licencia de InstaDeep y requiere acceso aprobado.
- Dependencia de repositorios externos: el backbone NTv3 y el código de ejecución no se redistribuyen; sin acceso a los repositorios gated de InstaDeep el paquete no es utilizable.
- Naturaleza del modelo: no es un modelo de lenguaje; no genera texto ni admite tool calling, agentes o razonamiento multi-paso en el sentido habitual.
- Ausencia de benchmarks en el repositorio: no hay resultados numéricos publicados en la información disponible, solo referencias a tablas y figuras del artículo.
- Sesgos y alucinación: no se documentan sesgos conocidos ni riesgo de alucinación en el sentido de modelos generativos; el riesgo se limita a errores de predicción biológica no caracterizados en la información disponible.
- Idiomas: no aplica; el modelo opera sobre secuencias de ADN, no sobre texto natural.
- Reproducibilidad: la model card recomienda fijar el SHA de commit con `--revision` y registrar los commits exactos de código, modelo y dataset para reproducción archivística.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-ou/TSPTFBS3.0-checkpoint
- Modelo base en Hugging Face: https://huggingface.co/InstaDeepAI/NTv3_100M_post
- Runtime source del backbone: https://huggingface.co/InstaDeepAI/ntv3_base_model
- Repositorio de código: https://github.com/ji-ou/TSPTFBS3.0
- README en chino: README_zh.md (referenciado en la model card, dentro del repositorio)
