# Lance1573/AAAWorld-GRA-35B-A3B

## Resumen

AAAWorld-GRA-35B-A3B es un adaptador LoRA de tipo PEFT publicado por el usuario Lance1573, entrenado mediante supervisión fina (supervised fine-tuning) hasta el paso 13000 sobre el modelo base Qwen/Qwen3.5-35B-A3B, un modelo de lenguaje y visión con arquitectura MoE (mixture of experts). El adaptador está diseñado específicamente para actuar como agente evaluador de videojuegos (Game Review Agent, GRA): recibe como entrada el prompt de generación de un juego y las evidencias de juego, y emite juicios de evaluación sobre el resultado.

El modelo resuelve un problema muy concreto dentro del ecosistema AAAWorld: la necesidad de un evaluador automático, reproducible y alineado con el protocolo de puntuación del proyecto, de modo que distintos revisores puedan compararse bajo las mismas condiciones. Al ser un adaptador LoRA de 0,2 GB sobre un modelo base de 35B parámetros totales con aproximadamente 3B activos, el coste de almacenamiento y distribución es mínimo, aunque el coste de inferencia sigue dependiendo del modelo base completo.

Es relevante ahora porque ejemplifica el patrón de especialización de modelos fundacionales mediante adaptadores ligeros para tareas de evaluación subjetiva asistida por visión-lenguaje, un nicho en crecimiento para pipelines de generación y control de calidad de contenido interactivo. La información pública disponible es escasa: no consta pipeline declarado, ni idiomas soportados, ni resultados de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con capacidades de visión-lenguaje (Qwen3.5-35B-A3B) |
| Parametros totales | 35B en el modelo base; el adaptador LoRA no declara recuento de parámetros |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE, según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplicable es la del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en Qwen/Qwen3.5-35B-A3B, un modelo base con arquitectura MoE y capacidad vision-lenguaje: la clase de carga indicada en la model card es `Qwen3_5MoeForConditionalGeneration`, y el procesamiento multimodal se realiza con `AutoProcessor`. El adaptador en sí es un LoRA entrenado con supervisión fina (SFT) hasta el paso 13000, según declara el autor. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en el protocolo: el adaptador está entrenado para consumir evidencias de juego junto con los prompts que las generaron y producir juicios de evaluación exportables. El flujo previsto incluye un runner de evaluación que prepara las evidencias, invoca al revisor y exporta sus valoraciones, de forma que la comparación entre revisores se haga siempre con las mismas evidencias y el mismo protocolo. El código de puntuación del proyecto AAAWorld está publicado en el repositorio de GitHub enlazado en la model card.

## Capacidades

- Evaluación de videojuegos generados: emite juicios sobre juegos producidos por otros sistemas a partir de su prompt y de las evidencias de juego.
- Procesamiento vision-lenguaje: al heredar el modelo base multimodal, puede analizar entradas visuales junto con texto.
- Razonamiento sobre evidencias: interpreta el material de juego aportado por el runner de evaluación para fundamentar sus valoraciones.
- Salida estructurada exportable: los juicios del revisor se exportan mediante el runner del proyecto para su análisis posterior.
- Integración con PEFT: se carga como adaptador sobre el modelo base con `PeftModel.from_pretrained`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de juegos generados por IA: el adaptador actúa como revisor dentro del pipeline AAAWorld, recibiendo el prompt original y las evidencias de juego para emitir un juicio comparable entre distintos generadores.
- Comparación de revisores bajo protocolo común: al fijar las mismas evidencias y el mismo protocolo de evaluación, permite medir la concordancia entre distintos agentes revisores o entre un revisor automático y anotadores humanos.
- Control de calidad en pipelines de generación de contenido interactivo: se puede insertar como etapa de filtrado que descarta juegos generados que no superan un umbral de calidad definido por el protocolo de puntuación.
- Investigación en evaluación subjetiva asistida por visión-lenguaje: sirve como caso de estudio de cómo un adaptador LoRA pequeño puede especializar un modelo fundacional de 35B para una tarea de juicio cualitativo.
- Reproducibilidad de experimentos: al distribuirse como adaptador de 0,2 GB con licencia Apache 2.0, cualquier equipo puede replicar las evaluaciones del proyecto sin reentrenar.
- Auditoría de sistemas generativos de juegos: el revisor puede documentar de forma sistemática por qué un juego generado cumple o no los criterios del protocolo, generando trazas exportables para revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen3.5-35B-A3B completo, con 35B parámetros totales y aproximadamente 3B activos por token.
- VRAM estimada: no disponible de forma oficial; para un modelo MoE de 35B en precisión de 16 bits se necesitan del orden de 70 GB solo para pesos, cantidad que debe confirmarse con las especificaciones del modelo base.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, se sitúa en el rango de A100/H100 o GPUs con suficiente memoria agregada.
- Viabilidad en GPU de consumo: no disponible; depende de la cuantización del modelo base, que la model card no documenta.
- Opciones de despliegue: la model card muestra carga con `transformers` y `peft` (`AutoProcessor`, `Qwen3_5MoeForConditionalGeneration`, `PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes evaluadores de juegos basados en adaptadores LoRA sobre modelos vision-lenguaje).

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para la tarea de revisión de juegos del proyecto AAAWorld; su uso fuera de ese dominio no está validado.
- Dependencia del modelo base: requiere Qwen/Qwen3.5-35B-A3B y su procesador; el adaptador por sí solo no es funcional.
- Sesgos: no disponible en la información proporcionada; al ser un evaluador entrenado con SFT sobre juicios del proyecto, puede heredar los sesgos de los datos de anotación.
- Riesgo de alucinación: no documentado por el autor; como modelo generativo, puede producir justificaciones plausibles no sustentadas en las evidencias.
- Idiomas: no se declaran idiomas soportados.
- Contexto: no se declara la longitud de contexto efectiva.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar también la licencia del modelo base Qwen/Qwen3.5-35B-A3B antes de desplegar en producción.
- Reproducibilidad: la model card indica que debe usarse el mismo protocolo y las mismas evidencias al comparar revisores; alterar el runner o el formato de evidencias invalida la comparación.
- Madurez: el repositorio tiene 30 descargas y 1 like, y fue creado y actualizado el mismo día (30 de noviembre de 2026), lo que sugiere escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lance1573/AAAWorld-GRA-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Código de puntuación de AAAWorld: https://github.com/InfRec-Cardinal/AAAWorld/tree/main/scoring
