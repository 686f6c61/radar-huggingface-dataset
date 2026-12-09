# Lanni-ni/hard_3gram_4_6_384_babylm_10m_seed44

## Resumen

`Lanni-ni/hard_3gram_4_6_384_babylm_10m_seed44` es un modelo de lenguaje de pequeno tamano (28,75 millones de parametros) publicado en Hugging Face por el usuario Lanni-ni bajo el pipeline de `text-generation`. El identificador del modelo sugiere un experimento de investigacion sobre el corpus BabyLM (entrenamiento con ~10 millones de palabras, orientado a estudiar el aprendizaje linguistico con datos limitados), con una configuracion de n-gramas "3gram" y una semilla fija (seed44). No se trata de un modelo de proposito general ni de un asistente conversacional, sino de un artefacto de investigacion academica.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no documenta autor, licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Toda la informacion tecnica disponible proviene de los metadatos del repositorio (tags, tamano de pesos, fecha de creacion) y de la inferencia razonable a partir del nombre del checkpoint.

Su relevancia es limitada fuera del ambito de la investigacion en adquisicion del lenguaje y eficiencia de datos. Resulta util como referencia para reproducir experimentos BabyLM, para estudiar el efecto de la tokenizacion por n-gramas en modelos pequenos o como baseline ligero en entornos con recursos muy restringidos. No debe emplearse en produccion sin una evaluacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `transformer`, `custom_code`); detalles internos no disponibles |
| Parametros totales | 28.750.464 (~28,75 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el sufijo "384" del nombre podria referirse a dimension de modelo o longitud de secuencia, sin confirmar) |
| Tipos de cuantizacion | no disponible oficialmente; al ser un modelo de 28,75 M es viable FP32, FP16, BF16 e INT8/INT4 con herramientas estandar |
| Idiomas soportados | no disponible (por el corpus BabyLM se presume ingles, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los tags del repositorio indican `transformers`, `safetensors` y `custom_code`, lo que implica que la implementacion requiere cargar codigo remoto (`trust_remote_code=True`) para instanciar el modelo. El nombre del checkpoint ("hard_3gram_4_6_384") sugiere una variante de tokenizacion o enmascaramiento basada en n-gramas de orden 3, con posibles hiperparametros de capas y dimension (los numeros 4, 6 y 384). No hay documentacion que confirme esta interpretacion.

El sufijo "babylm_10m" apunta al corpus BabyLM, un conjunto de aproximadamente 10 millones de palabras en ingles disenado para estudiar el aprendizaje linguistico con presupuestos de datos comparables a los de un nino. El sufijo "seed44" indica que se fijo la semilla aleatoria 44 para garantizar reproducibilidad. No se dispone de informacion sobre numero exacto de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo y la falta de ajuste fino documentado.
- Modelado de lenguaje a nivel de n-gramas (probablemente orientado a tareas de prediccion y evaluacion psicolinguistica).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingues no documentadas; probablemente restringidas al ingles del corpus BabyLM.
- No dispone de modo thinking, vision ni audio.
- Uso previsto principal: investigacion y experimentacion, no asistencia conversacional.

## Casos de uso

- Reproduccion de experimentos BabyLM: cargar el checkpoint con la semilla 44 para replicar resultados de un pipeline de entrenamiento con 10 millones de palabras y comparar con otras semillas.
- Baseline en investigacion sobre tokenizacion: evaluar el impacto de la tokenizacion por n-gramas ("3gram") frente a BPE o WordPiece en tareas de comprension sintactica.
- Estudio de eficiencia de datos: analizar que estructuras linguisticas aprende un transformer de 28,75 M de parametros con un presupuesto de datos reducido.
- Pruebas de infraestructura ligera: validar pipelines de `transformers` con `trust_remote_code` en entornos sin GPU, dado que el modelo ocupa ~0,1 GB en safetensors.
- Generacion de texto de bajo coste en prototipos: usar el modelo como generador de relleno en demos internas donde la calidad linguistica no sea critica.
- Docencia: emplear un modelo pequeno y reproducible para explicar el ciclo completo de entrenamiento, publicacion y carga de un transformer en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~115 MB en FP32 (28,75 M x 4 bytes), ~58 MB en FP16/BF16 y ~29 MB en INT8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU sin problemas de latencia significativos para este tamano.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el tag `custom_code`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada, ya que dependen de que la arquitectura custom sea convertible a los formatos soportados.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera inferencia en milisegundos en GPU y decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lanni-ni/hard_3gram_4_6_384_babylm_10m_seed44 | 28,75 M | no disponible | no disponible | Hugging Face |
| Modelos BabyLM de referencia (p. ej. variantes GPT-2 small ajustadas a 10M/100M palabras) | ~10-125 M | 512-1024 | variable (MIT/Apache-2.0 en muchos casos) | Hugging Face |
| GPT-2 small | 124 M | 1024 | MIT | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible porque el autor no publica metricas. Frente a GPT-2 small, este modelo es aproximadamente 4,3 veces mas pequeno, lo que reduce coste de inferencia pero tambien capacidad. Frente a otros checkpoints BabyLM, la diferencia clave es la tokenizacion por n-gramas y la semilla fija, orientadas a reproducibilidad experimental.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad.
- Riesgo elevado de alucinacion y de texto incoherente por el tamano reducido y la probable ausencia de ajuste por instrucciones.
- Contexto e idiomas no documentados; no se debe asumir soporte multilingue ni ventanas largas.
- Licencia no especificada: no se puede garantizar el uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar el repositorio antes de cargarlo en entornos sensibles.
- Sin garantias de mantenimiento: 21 descargas y 0 likes sugieren un experimento personal sin soporte.
- No apto para produccion sin evaluacion propia y sin claridad juridica sobre la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanni-ni/hard_3gram_4_6_384_babylm_10m_seed44
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact#compute
- Corpus BabyLM (referencia contextual, no enlazado en la model card): https://babylm.github.io/
