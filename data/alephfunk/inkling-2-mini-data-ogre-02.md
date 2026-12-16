# AlephFunk/inkling-2-mini-data-ogre-02

## Resumen

AlephFunk/inkling-2-mini-data-ogre-02 es un adaptador LoRA (PEFT) publicado por el usuario AlephFunk sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Según la model card, se trata de la promoción del adaptador DATA-OGRE-02, identificado como `data-ogre-02-r32-sft-grpo`, entrenado con un coste de 0,00 USD en APIs de pago sobre la variante `thinkingmachines/Inkling-2-Mini:peft:65536:free`. El repositorio ocupa 1,5 GB y contiene pesos en formato safetensors.

El adaptador tiene rango 32 y alpha 32, con un fichero `adapter_model.safetensors` de 1.484.522.693 bytes (SHA-256 `da40864e5fc54244d40e23722dc1c5a40b8ddd19d1a5eba444ebcd253599d666`). La model card vincula el entrenamiento y la evaluación al repositorio `MoralityLabAI/BPD`, rama `research/data-ogre-02-hillclimb`, carpeta `experiments/data_ogre_02/`.

La información pública disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni datos de arquitectura o benchmarks. El modelo no registra descargas ni likes en el momento de la consulta y fue creado y actualizado el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 32; fichero de 1.484.522.693 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (según la referencia al endpoint `peft:65536:free` de la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 32 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La model card indica que el adaptador fue entrenado mediante SFT seguido de GRPO (el identificador `data-ogre-02-r32-sft-grpo` sugiere esta combinación), aunque no se detallan hiperparámetros, tamaño del dataset, número de pasos ni composición de los datos.

El entrenamiento se realizó sin coste en APIs de pago, sobre la variante gratuita `thinkingmachines/Inkling-2-Mini:peft:65536:free`, lo que indica un contexto de trabajo de 65.536 tokens. La model card referencia el repositorio `MoralityLabAI/BPD` (rama `research/data-ogre-02-hillclimb`) como origen del benchmark y del proceso de entrenamiento, pero no se proporciona información adicional sobre la metodología ni sobre posibles innovaciones técnicas.

## Capacidades

- Al ser un adaptador LoRA, las capacidades heredadas son las del modelo base `thinkingmachines/Inkling-2-Mini`, que no están documentadas en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de visión o audio.
- El nombre del adaptador (`data-ogre-02`) y la referencia a `MoralityLabAI/BPD` sugieren un ajuste orientado a tareas de datos o evaluación de comportamiento, pero no se especifica qué tarea concreta.

## Casos de uso

- Evaluación de adaptadores LoRA sobre modelos base: el artefacto sirve como ejemplo reproducible de un adaptador de rango 32 entrenado con SFT + GRPO sobre un modelo base concreto, útil para investigadores que quieran replicar el pipeline.
- Investigación sobre alineamiento y comportamiento: la referencia a `MoralityLabAI/BPD` sugiere que el adaptador se ha entrenado en el marco de un benchmark de comportamiento o moralidad; podría emplearse para reproducir experimentos de esa línea de trabajo.
- Integración en pipelines PEFT: al ser un adaptador estándar en safetensors, puede cargarse con la librería `peft` sobre el modelo base para experimentar con ajuste fino ligero en entornos con recursos limitados.
- Estudio de metodologías de entrenamiento sin coste de API: el caso documenta un flujo de entrenamiento a coste cero sobre endpoints gratuitos, replicable para prototipado académico.
- Comparación de estrategias SFT frente a GRPO: el identificador del adaptador permite contrastar el efecto de combinar ambas técnicas sobre el mismo modelo base en tareas de evaluación del repositorio BPD.
- Base para adaptadores derivados: al ser un adaptador de rango 32 con alpha 32, puede servir como punto de partida para fusiones o ajustes posteriores en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se han especificado. El adaptador en sí ocupa aproximadamente 1,5 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con la librería `peft` sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre el modelo base ni sobre adaptadores comparables en la misma categoría.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede garantizar el uso comercial del adaptador ni del modelo base.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de los 65.536 tokens indicados en la referencia del endpoint.
- El adaptador requiere el modelo base `thinkingmachines/Inkling-2-Mini` para funcionar; su disponibilidad y licencia deben verificarse por separado.
- El repositorio no registra descargas ni likes, y la documentación es mínima; se recomienda precaución antes de usarlo en producción.
- El nombre del adaptador y la referencia a `MoralityLabAI/BPD` apuntan a un contexto de investigación; no hay evidencia de validación en tareas de producción.
- No se especifica el pipeline ni la tarea objetivo, lo que dificulta evaluar su idoneidad para casos de uso concretos.

## Enlaces

- Hugging Face: https://huggingface.co/AlephFunk/inkling-2-mini-data-ogre-02
- Modelo base referenciado: `thinkingmachines/Inkling-2-Mini` (no se ha proporcionado URL directa)
- Repositorio de benchmark y entrenamiento: `MoralityLabAI/BPD`, rama `research/data-ogre-02-hillclimb`, carpeta `experiments/data_ogre_02/` (no se ha proporcionado URL directa)
