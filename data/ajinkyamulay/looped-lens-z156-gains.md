# ajinkyamulay/looped-lens-z156-gains

## Resumen

Looped Lens Z156 Gains es un artefacto de investigación publicado por el usuario ajinkyamulay (equipo runner2) en el marco del "Looped Lens Challenge". No es un modelo de lenguaje completo, sino un fichero de pesos auxiliar (`gains.safetensors`) que contiene un único tensor de forma [10, 2304] en bf16: una ganancia por canal oculto para cada una de las diez visitas de capa [12, 24, 34, 35, 36, 43, 44, 45, 46, 47] del modelo Inkling 2 Mini.

El artefacto implementa una variante del logit lens (denominada "looped lens") que multiplica el estado oculto `h` por las ganancias de cada visita antes de aplicar la normalización final y el unembedding del modelo base, devolviendo los 10 tokens más probables. Con todas las ganancias a 1, el artefacto reproduce el logit lens estándar; las ganancias ajustadas sesgan la lectura hacia la respuesta correcta o hacia la entidad puente no mencionada.

Su relevancia es metodológica: demuestra que un ajuste ligero y de bajo coste (10 vectores de 2304 dimensiones) sobre las activaciones puede mejorar la interpretabilidad de las representaciones internas de un transformer en tareas de recuperación de hechos (PopQA) y de razonamiento multihop (TwoHopFact). No obstante, el repositorio está vacío (0.0 GB) y no incluye el modelo base ni código de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (ganancias por canal); no es un modelo transformer en sí |
| Parámetros totales | 10 × 2304 = 23.040 valores en bf16 (tensor `gains`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantización | No disponible (tensor almacenado en bf16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`gains.safetensors`, bf16) |

## Arquitectura y entrenamiento

El artefacto no es un modelo autónomo, sino un conjunto de ganancias escalares por canal oculto (2304 canales) para diez visitas de capa concretas del modelo Inkling 2 Mini. La operación que define es: tomar el estado oculto corriente `h`, multiplicarlo elemento a elemento por el vector de ganancias de la visita correspondiente, aplicar la normalización final y el unembedding del propio modelo base, y devolver el top-10 de tokens. Es, por tanto, una readout lineal modificada sobre representaciones internas, no un modelo generativo.

Las ganancias se ajustaron sobre las activaciones del modelo para preguntas públicas de PopQA y TwoHopFact, con el objetivo de que la lectura clasifique mejor la respuesta correcta o la entidad puente no mencionada. Se aplicó una penalización hacia el valor 1 (regularización hacia el logit lens plano) seleccionada sobre claves de validación reservadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO, ya que el ajuste es supervisado sobre activaciones y no un entrenamiento de modelo.

## Capacidades

- Lectura interpretativa de representaciones internas: dado un estado oculto en una de las diez visitas de capa, produce un top-10 de tokens probables.
- Recuperación de hechos: las ganancias se ajustaron para mejorar el ranking de la respuesta en preguntas de PopQA.
- Razonamiento multihop: se ajustaron para elevar la entidad puente no mencionada en preguntas de TwoHopFact.
- Compatibilidad con logit lens estándar: con ganancias a 1 reproduce el comportamiento del logit lens plano.
- No soporta generación de texto, tool calling, agentes, visión ni audio por sí mismo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en interpretabilidad: usar las ganancias para inspeccionar qué entidades intermedias "conoce" el modelo en una visita de capa concreta, comparando la lectura con y sin ajuste.
- Análisis de circuitos multihop: aplicar el lens en las capas [12, 24, 34, 35, 36, 43, 44, 45, 46, 47] para localizar dónde emerge la entidad puente en tareas de TwoHopFact.
- Auditoría de conocimiento factual: evaluar si el modelo base codifica la respuesta correcta en capas intermedias antes de que el logit lens plano la recupere, útil para detectar alucinaciones latentes.
- Reproducción de experimentos del Looped Lens Challenge: cargar `gains.safetensors` y replicar el pipeline de lectura sobre Inkling 2 Mini con las mismas claves de validación.
- Desarrollo de sondas de interpretabilidad: servir como línea base ajustada frente al logit lens plano en estudios comparativos de readouts.
- Docencia y divulgación: ilustrar cómo un ajuste de 23.040 parámetros puede modificar la legibilidad de representaciones internas sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el artefacto: despreciable (23.040 valores en bf16, menos de 50 KB).
- VRAM para el modelo base Inkling 2 Mini: no disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU capaz de ejecutar Inkling 2 Mini; el artefacto en sí no impone requisitos.
- Cabe en GPU consumer: el artefacto sí; el modelo base depende de su tamaño, no especificado.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Lens Z156 Gains | Ganancias de readout | 23.040 | No aplica | MIT | Hugging Face (repo vacío) |
| Logit lens plano | Readout sin ajuste | 0 | No aplica | No aplica | Técnica estándar |
| Tuned lens | Transformación lineal por capa | Depende del modelo | No aplica | Varía | Literatura (Belrose et al.) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está vacío (0.0 GB): el fichero `gains.safetensors` no está disponible para descarga en el momento de la consulta.
- No incluye el modelo base Inkling 2 Mini ni código de carga o inferencia; el artefacto es inutilizable de forma autónoma.
- Las ganancias están ajustadas específicamente para PopQA y TwoHopFact; su generalización a otras tareas o dominios es desconocida.
- La penalización hacia 1 se seleccionó sobre claves de validación reservadas, pero no se reportan métricas de rendimiento.
- Riesgo de sobreajuste a las preguntas de ajuste: las ganancias podrían no mejorar la lectura en distribuciones distintas.
- Licencia MIT permite uso comercial del artefacto, pero el uso del modelo base Inkling 2 Mini queda sujeto a su propia licencia, no especificada.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/ajinkyamulay/looped-lens-z156-gains
