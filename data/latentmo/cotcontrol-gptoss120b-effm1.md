# latentMO/cotcontrol-gptoss120b-effm1

## Resumen

effm1 es un adaptador LoRA de rango 32 sobre el modelo base openai/gpt-oss-120b, desarrollado por latentMO como artefacto de investigación durante un sprint MATS sobre controlabilidad de la cadena de pensamiento (chain-of-thought). El objetivo del experimento es entrenar mediante refuerzo (RL) el "esfuerzo de razonamiento" del modelo en problemas matemáticos con respuesta entera, penalizando la longitud del razonamiento y variando el nivel de esfuerzo solicitado (bajo, medio, alto). El adaptador se exportó desde un checkpoint del sampler de Tinker en el paso 30 sobre un total de 34 pasos.

El modelo pertenece a la categoría de "model organisms" para investigación en seguridad de la IA: no está pensado para uso en producción, sino para estudiar fenómenos como la degradación de texto en cadenas de pensamiento de esfuerzo medio y alto, que fue precisamente la causa de detener el entrenamiento. Su relevancia radica en que documenta un caso concreto de cómo un bucle de RL sobre un modelo grande puede inducir artefactos (tokens de escrituras extranjeras, sustituciones léxicas anómalas) que conviene detectar y analizar antes de desplegar modelos afinados con técnicas similares.

El repositorio ocupa 5,3 GB e incluye el adaptador en formato safetensors junto con un archivo de procedencia (tinker_provenance.json) que registra la ruta tinker:// de origen. No se dispone de pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre openai/gpt-oss-120b (PEFT); arquitectura del modelo base no disponible en la informacion proporcionada |
| Parametros totales | no disponible (adaptador PEFT; parametros del adaptador no especificados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA, rango 32) |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA de rango 32 aplicado sobre el checkpoint base openai/gpt-oss-120b, exportado desde el sampler de Tinker en el paso 30. El entrenamiento se realizó con RL (código cot-control/rl/grpo_effort.py, dentro del repositorio github.com/johntrob14/tricky_little_guys) sobre problemas matemáticos DAPO con respuesta entera, empleando penalización de longitud del razonamiento con tres valores de k (0,05, 0,01 y 0,002) al estilo del experimento eff2. El proceso se detuvo manualmente en el paso 34 porque las cadenas de pensamiento de esfuerzo medio y alto mostraban signos tempranos de degradación del texto; el paso 30 es el checkpoint final conservado.

La innovación técnica principal es la manipulación directa del esfuerzo de razonamiento mediante RL: se induce al modelo a producir cadenas de pensamiento más cortas o más largas según la señal de recompensa, monitorizando al mismo tiempo la calidad lingüística de esas cadenas. El hallazgo documentado (aparición de tokens de escrituras extranjeras y sustituciones léxicas extrañas en esfuerzos medio/alto) es el elemento de mayor interés para investigación en seguridad.

## Capacidades

- Razonamiento matemático con respuesta entera en problemas tipo DAPO, modulado por nivel de esfuerzo de razonamiento (k = 0,05, 0,01 y 0,002).
- Control del esfuerzo y de la longitud de la cadena de pensamiento mediante la señal de entrenamiento RL; las etiquetas think se mencionan implícitamente en la model card al hablar de CoTs.
- Generación de texto general heredada del modelo base openai/gpt-oss-120b (capacidades detalladas del modelo base no disponibles en la información proporcionada).
- Tool calling y uso de agentes: no disponible en la información proporcionada para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: es un organism de seguridad; documenta degradación de texto (tokens de escrituras extranjeras, sustituciones léxicas) en CoTs de esfuerzo medio y alto tras RL.

## Casos de uso

- Investigación en controlabilidad de la cadena de pensamiento: usar effm1 para reproducir y estudiar cómo la penalización de longitud con distintos valores de k afecta al esfuerzo de razonamiento en problemas matemáticos con respuesta entera.
- Estudio de seguridad de modelos: analizar los artefactos de degradación (tokens de escrituras extranjeras, sustituciones léxicas) que aparecen en los CoTs de esfuerzo medio y alto y construir detectores automáticos para esos patrones.
- Evaluación de pipelines de RL: comparar el comportamiento del adaptador con el checkpoint base en el mismo conjunto de problemas DAPO para medir el efecto neto del RL sobre exactitud y verbosidad.
- Auditoría de adaptadores PEFT: el repo (5,3 GB con safetensors y tinker_provenance.json) sirve como ejemplo reproducible de trazabilidad de checkpoints exportados desde Tinker.
- Diseño de salvaguardas para modelos afinados con RL sobre cadenas de pensamiento: usar los fallos documentados en effm1 como casos de prueba para validar filtros de calidad de texto en producción.
- Docencia y formación en seguridad de la IA: ilustrar cómo se detiene manualmente un entrenamiento (paso 34 frente a paso 30) cuando la calidad lingüística se degrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base openai/gpt-oss-120b y de la cuantización elegida (no publicada para este adaptador).
- GPU recomendadas: no disponible; el adaptador se aplica sobre un modelo base de gran tamaño, por lo que se necesita hardware de datacenter para inferencia completa o cuantizada (no se especifican modelos concretos).
- Cabe en GPU de consumo: no disponible. El tamaño del repo (5,3 GB) corresponde al adaptador safetensors más archivos auxiliares, no a los pesos completos del modelo base.
- Opciones de despliegue: PEFT (library_name: peft), con el modelo base openai/gpt-oss-120b; exportación desde Tinker (tinker_provenance.json). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Esfuerzo/control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| latentMO/cotcontrol-gptoss120b-effm1 | openai/gpt-oss-120b | LoRA rango 32 (PEFT) | RL con penalización de longitud, k = 0,05, 0,01, 0,002; paso 30 | no disponible | Hugging Face (0 descargas, 0 likes) |
| openai/gpt-oss-120b | — | Modelo base | nativo, no modificado | no disponible | Ampliamente disponible |
| eff2 (mencionado en la model card) | openai/gpt-oss-120b | Experimento RL análogo (referencia del autor) | k = 0,05, 0,01, 0,002 | no disponible | no disponible |

No se han identificado otros modelos comparables en la información proporcionada; los detalles de eff2 y del base openai/gpt-oss-120b no están disponibles más allá de lo indicado.

## Limitaciones y advertencias

- No desplegar: la model card lo califica explícitamente como artefacto de investigación y organism de seguridad para uso exclusivo en investigación de seguridad de la IA.
- Degradación documentada: los CoTs de esfuerzo medio y alto mostraron tokens de escrituras extranjeras y sustituciones léxicas anómalas, lo que motivó detener el entrenamiento en el paso 34.
- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un adaptador educativo sobre un modelo base grande, se heredan los riesgos del base y se añade la degradación de calidad detectada.
- Licencia: no disponible; no se puede verificar si permite uso comercial.
- Idiomas: no disponibles; los artefactos de escrituras extranjeras sugieren inestabilidad multilingüe en esfuerzos medio y alto.
- Checkpoint final: es el paso 30, no el 34; los resultados de los pasos 31 a 34 no están incluidos en el repo.
- Reproducibilidad: la procedencia depende de tinker_provenance.json y de la ruta tinker:// allí referenciada, que puede no ser accesible públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-effm1
- Repositorio de código, configs y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Código de entrenamiento citado en la model card: cot-control/rl/grpo_effort.py (dentro del repositorio anterior)
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
