# eminesener/cmpe586-synth-cpt-lora

## Resumen

`eminesener/cmpe586-synth-cpt-lora` es un adaptador LoRA publicado por el usuario eminesener en el marco de un experimento de investigación académica (CMPE586) sobre preentrenamiento continuado con texto sintético. El modelo resultante se construye sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4 000 millones de parámetros desarrollado por Alibaba Qwen, y se distribuye en formato MLX, la librería de Apple para ejecutar modelos sobre silicio Apple (M1/M2/M3/M4).

El propósito declarado no es el de un modelo de propósito general, sino el de un artefacto de investigación: se ha afinado el modelo base con 9 800 ejemplos sintéticos de entrenamiento y 200 de validación durante 2 épocas (2 450 pasos), y el repositorio contiene el adaptador seleccionado o el modelo fusionado, según indica la model card. No se documentan métricas de evaluación independientes, ni licencia, ni idiomas soportados de forma explícita.

Su relevancia es por tanto limitada al ámbito del experimento: sirve como referencia reproducible de un pipeline de preentrenamiento continuado con datos sintéticos sobre un modelo instruct de 4B, y como ejemplo de publicación de adaptadores LoRA en formato MLX. No debe considerarse un modelo listo para producción ni un competidor de los modelos base de su categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); adaptador LoRA sobre el modelo base |
| Parametros totales | 4 000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible; el repositorio se distribuye en formato MLX (pesos sin cuantizar o cuantizados, no especificado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (librería `mlx`); tamano del repositorio: 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4B parámetros de la familia Qwen3 en su variante instruct. El adaptador se ha entrenado mediante preentrenamiento continuado (continued pre-training) sobre texto sintético, con 9 800 ejemplos de entrenamiento y 200 de validación, durante 2 épocas y 2 450 pasos. El repositorio raíz contiene el modelo fusionado seleccionado o el mejor adaptador; los checkpoints intermedios, cuando existen, se archivan en el repositorio de adaptadores complementario `eminesener/cmpe586-synth-cpt`.

No se especifican en la información disponible la composición del dataset sintético, el número de tokens de entrenamiento, ni si se aplicaron técnicas de alineación adicionales (RLHF, DPO) más allá del ajuste supervisado implícito en el preentrenamiento continuado. Tampoco se detalla la configuración del LoRA (rango, alpha, módulos objetivo); la model card remite a `training_config.json` y a los artefactos de entrenamiento para esos detalles, que no se han proporcionado. La innovación técnica destacable es el uso de MLX como framework de entrenamiento e inferencia, orientado a hardware Apple.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507, potencialmente modulados por el preentrenamiento continuado sobre texto sintético.
- Capacidad de seguir instrucciones (variante instruct del modelo base).
- Soporte de tool calling y function calling: no confirmado en la información disponible para este adaptador concreto; el modelo base Qwen3 lo soporta, pero el ajuste puede haber alterado este comportamiento.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este adaptador.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Qwen3-4B-Instruct-2507 es texto-only y no se documenta modo thinking para esta variante.

## Casos de uso

- Reproducción de experimentos académicos: el adaptador sirve para replicar el pipeline de preentrenamiento continuado con datos sintéticos descrito en el curso CMPE586, comparando el comportamiento del modelo fusionado frente al base.
- Investigación sobre olvido catastrófico: al ser un ajuste sobre un modelo instruct con datos sintéticos, permite estudiar cuánto se degradan las capacidades originales (instrucciones, código, matemáticas) tras el preentrenamiento continuado.
- Evaluación de pipelines MLX: el repositorio es un ejemplo práctico de publicación y carga de adaptadores LoRA en formato MLX sobre Apple Silicon, útil para validar flujos de trabajo de la librería.
- Estudio de calidad de datos sintéticos: los 9 800 ejemplos sintéticos y 200 de validación permiten analizar el efecto del volumen y la composición del corpus en un modelo de 4B.
- Prototipado en local sobre Mac: con 2,4 GB de repositorio y un modelo base de 4B, es viable ejecutarlo en un Mac con memoria unificada suficiente para experimentar con el adaptador sin infraestructura de GPU.
- Docencia y formación: como ejemplo de model card mínima y de artefacto de investigación, sirve para enseñar buenas prácticas (y carencias) en la publicación de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas de validación no son resultados de test independientes, y no se proporcionan valores numéricos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un modelo denso de 4B en FP16 requiere aproximadamente 8 GB de memoria para los pesos, más overhead de contexto; el repositorio ocupa 2,4 GB, lo que sugiere pesos en precisión reducida o cuantizados, pero no se especifica.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (M1/M2/M3/M4); en GPU NVIDIA no es directamente ejecutable sin conversión a otro formato.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8-16 GB de VRAM tras conversión a GGUF o similar, y en Macs con memoria unificada de 16 GB o más; no confirmado por el autor.
- Opciones de despliegue: MLX (librería nativa del repositorio); llama.cpp, Ollama o vLLM requerirían conversión de formato, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cmpe586-synth-cpt-lora (este) | 4B (base) + LoRA | No disponible | No disponible | MLX | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | No disponible en esta ficha | Safetensors y otros | Hugging Face, ampliamente usado |
| eminesener/cmpe586-synth-cpt | 4B (base) + adaptador | No disponible | No disponible | No disponible | Hugging Face (repositorio complementario) |

La comparación con alternativas de la misma categoría (otros adaptadores LoRA de investigación sobre Qwen3-4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- Sin métricas de evaluación independientes: la model card advierte que las métricas de validación no son resultados de test; no hay evidencia de que el adaptador mejore al modelo base en ninguna tarea.
- Riesgo de olvido catastrófico: el preentrenamiento continuado sobre texto sintético puede degradar las capacidades instruct, de código y de razonamiento del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el entrenamiento con datos sintéticos puede amplificarlo si el corpus contiene imprecisiones.
- Idiomas no documentados: se desconoce si el adaptador conserva el multilingüismo del modelo base o si el corpus sintético lo ha sesgado hacia un idioma concreto.
- Contexto no confirmado: la longitud de contexto efectiva tras el ajuste no está documentada.
- Formato MLX: limita el despliegue a hardware Apple o requiere conversión manual a otros formatos.
- Artefacto de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que lo valide ni informes de uso en producción.
- Repositorio de 2,4 GB: el tamaño sugiere que puede contener el modelo fusionado además del adaptador, pero la model card no detalla el contenido exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-cpt-lora
- Repositorio complementario (adaptadores): https://huggingface.co/eminesener/cmpe586-synth-cpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
