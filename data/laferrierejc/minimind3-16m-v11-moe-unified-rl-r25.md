# LaferriereJC/minimind3-16m-v11-moe-unified-rl-r25

## Resumen

MiniMind-3 `16M v11` MoE (`F-26`) + MQA (`F-36`) es un checkpoint experimental de un modelo de lenguaje de escala muy reducida (21,78 millones de parámetros totales, 17,94 millones activos) publicado por el usuario LaferriereJC en Hugging Face. Se trata de un modelo de arquitectura transformer con mezcla de expertos (MoE) y atención multi-query (MQA), entrenado sobre el checkpoint SFT `LaferriereJC/minimind3-16m-v11-moe-sft` mediante 25 rondas (1.755 actualizaciones) de un procedimiento propio denominado "Unified Full-Param Curriculum RL" (DEC-028) sobre una GPU RTX 5000 con backend Rust.

El modelo está orientado a investigación y experimentación con técnicas de aprendizaje por refuerzo curricular sobre arquitecturas MoE de tamaño extremadamente pequeño, no a uso en producción. Su relevancia radica en servir como banco de pruebas reproducible para estudiar dinámicas de RL, decodificación con etiquetas think y evaluación por carriles (Code, Instruction, Math, ReadingComp) en un presupuesto de cómputo mínimo.

Los resultados publicados por el autor en el conjunto de holdout (`id_holdout_four_lane_512_20261205.jsonl`, N=200) son muy bajos: 9 aciertos de 200 (4,50 %), con 0/50 en Code, 1/50 en Instruction, 0/50 en Math y 8/50 en ReadingComp. Esto sitúa al modelo como una prueba de concepto, no como un asistente funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención multi-query (MQA); código personalizado (`custom_code`, `minimind_v2`) |
| Parametros totales | 21.776.000 (21,78 M segun metadatos del Hub; 21,78 M en la model card) |
| Parametros activos | 17,94 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`, requiere `trust_remote_code` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) y atención multi-query (MQA), identificada en la model card como `F-26` (MoE) y `F-36` (MQA). El checkpoint es de parámetros completos ("standalone full-parameter checkpoint") y se deriva del modelo SFT `LaferriereJC/minimind3-16m-v11-moe-sft`. La nomenclatura `minimind_v2` y `minimind3` sugiere que forma parte de una familia de modelos educativos de escala mínima, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, número de expertos, top-k de enrutamiento).

El entrenamiento consiste en 25 rondas (1.755 actualizaciones) de "Unified Full-Param Curriculum RL" (DEC-028), ejecutado sobre una RTX 5000 con backend Rust. La model card menciona DAPO y `curriculum-rl` como etiquetas, lo que indica uso de optimización de política con datos curriculares, pero no se especifican hiperparámetros, composición del dataset, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales. Tampoco se documenta la innovación técnica concreta del procedimiento DEC-028 más allá de su nombre y del número de rondas.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo "think": la model card reporta una tasa de cierre de etiquetas think (`closed_think_rate`) de 0,855 en la evaluación de holdout, lo que indica que el modelo emite etiquetas think en la mayoría de las generaciones.
- Evaluación por carriles: el autor reporta resultados separados en Code, Instruction, Math y ReadingComp, lo que sugiere que el entrenamiento curricular cubre esas cuatro áreas.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación sobre RL curricular en modelos pequeños: el checkpoint permite reproducir y comparar el procedimiento DEC-028 (25 rondas, 1.755 actualizaciones) sobre un modelo de 21,78 M de parámetros, sirviendo como línea base para estudiar cómo evoluciona el rendimiento en los cuatro carriles (Code, Instruction, Math, ReadingComp) a lo largo de las rondas.
- Estudio de dinámicas MoE a escala mínima: con 17,94 M de parámetros activos sobre 21,78 M totales, el modelo es adecuado para analizar el comportamiento del enrutamiento de expertos y la eficiencia de la atención MQA en un régimen de cómputo muy bajo, por ejemplo midiendo la tasa de cierre de etiquetas think y la coherencia de las respuestas.
- Banco de pruebas de evaluación por carriles: el esquema de holdout (`id_holdout_four_lane_512_20261205.jsonl`, N=200) y las métricas reportadas (MacroF1, `closed_think_rate`) permiten validar pipelines de evaluación reproducibles con semilla fija (`seed=42`, `rp=1.0`) antes de escalar a modelos mayores.
- Docencia y formación en RL para LLM: al caber en una GPU de consumo y entrenarse en una RTX 5000, el modelo es útil en cursos o talleres donde se quiera mostrar el ciclo completo SFT → RL curricular → evaluación de holdout sin presupuesto de clúster.
- Experimentación con decodificación y formato de salida: la presencia de etiquetas think y de un formato de respuesta estructurado (los ejemplos de la model card muestran salidas tipo `->` y respuestas Yes/No) permite probar parsers y restricciones de decodificación en un modelo ligero.
- Comparación de checkpoints de la familia MiniMind-3: el checkpoint puede contrastarse con `minimind3-16m-v11-moe-sft` y con otras rondas de RL para aislar el efecto del entrenamiento por refuerzo frente al SFT inicial.

## Benchmarks y rendimiento

Resultados publicados por el autor en el holdout `id_holdout_four_lane_512_20261205.jsonl` (N=200, backend Rust, `rp=1.0`, `seed=42`):

| Metrica | Valor |
|---|---|
| Aciertos globales (R25) | 9/200 (4,50 %) |
| MacroF1 | 0,045 |
| Tasa de cierre de etiquetas think | 0,855 |
| Code | 0/50 (0,0 %) |
| Instruction | 1/50 (2,0 %) |
| Math | 0/50 (0,0 %) |
| ReadingComp | 8/50 (16,0 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los ejemplos de "passing completions" de la model card muestran generaciones vacías o triviales (`->`), lo que es coherente con las tasas de acierto reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (21,78 M de parámetros ≈ 87 MB de pesos en fp32, ~44 MB en fp16); el tamaño del repositorio en el Hub es de 0,0 GB según los metadatos, lo que confirma que los pesos son muy ligeros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor entrenó en una RTX 5000, pero la inferencia cabe en GPUs de consumo muy básicas e incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en GPUs integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama no son viables sin conversión previa.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este checkpoint ni de alternativas directamente equivalentes en la informacion proporcionada. Como referencia estructural de la misma familia, el propio autor cita el checkpoint base `LaferriereJC/minimind3-16m-v11-moe-sft`, del que este modelo deriva tras 25 rondas de RL curricular; sin embargo, no se incluyen métricas de ese checkpoint en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimind3-16m-v11-moe-unified-rl-r25 | 21,78 M (17,94 M activos) | no disponible | 9/200 (4,50 %) en holdout propio | no disponible | Hugging Face (0 descargas, 0 likes) |
| minimind3-16m-v11-moe-sft | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base citado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo: 9 aciertos de 200 (4,50 %) en el holdout del autor, con 0 % en Code y Math y 2 % en Instruction. No es apto para uso en producción ni para tareas reales de generación, razonamiento o código.
- Sesgos conocidos: no documentados; al no especificarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de idioma, género, cultura o dominio.
- Riesgo de alucinación: alto por diseño, dado el tamaño extremadamente reducido (21,78 M de parámetros) y las tasas de acierto cercanas a cero en varios carriles; las generaciones de ejemplo en la model card son vacías o triviales.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; no hay evidencia de capacidades multilingües.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial permitido; cualquier uso en producción requeriría contactar con el autor para aclarar los términos.
- Requiere `trust_remote_code=True`: el modelo usa `custom_code` (`minimind_v2`), lo que implica ejecutar código del autor al cargarlo; conviene auditar el código antes de usarlo en entornos compartidos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo reportado como 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el repositorio es meramente experimental.
- Caveat para producción: el checkpoint está etiquetado como resultado de un procedimiento de investigación (DEC-028) y su model card no documenta hiperparámetros, dataset ni reproducibilidad completa más allá del run de MLflow (`f7cd51db3c5e445892e96491505bef80`, commit `06bc618`).

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-unified-rl-r25
- Checkpoint base SFT citado: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-sft
- Run de MLflow citado en la model card: `f7cd51db3c5e445892e96491505bef80` (commit `06bc618`); no se proporciona URL pública.
- Conjunto de evaluación citado: `id_holdout_four_lane_512_20261205.jsonl`; no se proporciona URL pública.
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
