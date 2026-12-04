# llm-jp/llm-jp-4.1-8b-thinking-sft

## Resumen

llm-jp-4.1-8b-thinking-sft es un modelo de lenguaje de 8.590.200.832 parámetros (aproximadamente 8,6 mil millones) desarrollado por el Centro de Investigación y Desarrollo de Modelos de Lenguaje a Gran Escala del Instituto Nacional de Informática de Japón (NII). Se trata del checkpoint posterior al ajuste supervisado (SFT) del modelo llm-jp-4.1-8b-thinking, es decir, el mismo modelo antes de pasar por la fase de optimización de preferencias (DPO). Forma parte de la serie llm-jp-4.1, orientada a tareas de razonamiento con modo thinking y soporte bilingüe inglés-japonés.

El modelo se publica como referencia para comparar dos variantes de SFT con idénticos datos y receta: esta versión, que emplea la plantilla de chat de publicación con estrategia "drop-all" (elimina todo el razonamiento previo del prompt), y la variante interleaved, que conserva el razonamiento del bucle de herramientas actual. Esta distinción es relevante para desarrolladores que diseñan agentes con tool calling, ya que la gestión del historial de razonamiento dentro del contexto afecta directamente al comportamiento multi-turno.

La relevancia actual del modelo radica en su carácter de referencia abierta (licencia Apache 2.0) para investigación en modelos de razonamiento en japonés, un ámbito con menos opciones públicas que el inglés. Al ser un checkpoint intermedio sin DPO, su utilidad principal es experimental y de evaluación, no de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, segun tag de Hugging Face) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia llama (tag `llama` en Hugging Face) y emplea la librería transformers, con pesos en formato safetensors y un tamaño de repositorio de 17,2 GB. No se detalla en la model card el número de capas, dimensión oculta, número de cabezas de atención ni la longitud de contexto soportada, por lo que estos datos deben considerarse no disponibles.

En cuanto al entrenamiento, el modelo es un checkpoint posterior a SFT del modelo base llm-jp-4.1-8b-thinking, y no ha pasado por DPO. Utiliza el tokenizador y la plantilla de chat de la versión de publicación (`llm-jp-tokenizer v4.0 alpha_2.0`), con una estrategia de gestión de contexto denominada "drop-all": se elimina todo el razonamiento previo del prompt. La variante interleaved, entrenada con los mismos datos y receta pero conservando el razonamiento del bucle de herramientas actual, se publica como modelo de comparación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Modo de razonamiento (thinking): el nombre del modelo indica soporte de razonamiento explícito mediante etiquetas think, aunque la model card no detalla su funcionamiento interno.
- Soporte de tool calling y bucles de herramientas: la distinción entre variantes "drop-all" e "interleaved" evidencia que el modelo está diseñado para escenarios con llamadas a herramientas y razonamiento multi-paso.
- Gestión de contexto orientada a agentes: la plantilla de chat controla qué razonamiento se conserva en el prompt en cada turno.
- Capacidades multilingües limitadas a inglés y japonés según los metadatos.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Investigación comparativa de estrategias de gestión de contexto en agentes: el modelo sirve como referencia "drop-all" frente a la variante "interleaved", permitiendo aislar el efecto de conservar o descartar el razonamiento previo en el rendimiento de tareas multi-paso.
- Evaluación de modelos de razonamiento en japonés: adecuado para benchmarks académicos en lengua japonesa, un nicho con pocos modelos abiertos comparables.
- Desarrollo de pipelines de tool calling en prototipos: su soporte de bucles de herramientas permite experimentar con agentes que invocan APIs, aunque sin garantías de alineación por la ausencia de DPO.
- Estudio del efecto del DPO: al ser el checkpoint previo a la optimización de preferencias, permite medir empíricamente la diferencia de alineación respecto a llm-jp-4.1-8b-thinking.
- Fine-tuning posterior como base: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, puede servir como punto de partida para ajustes específicos de dominio en inglés o japonés.
- Reproducción de experimentos académicos: útil para investigadores que necesiten replicar recetas de SFT con datos y plantilla de chat documentadas por el NII.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,59 mil millones de parámetros, en precisión completa (fp32) se requieren aproximadamente 34 GB; en bf16/fp16, unos 17 GB; en cuantización de 8 bits, alrededor de 9 GB; en 4 bits, aproximadamente 5 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16; GPUs consumer de 8-12 GB solo con cuantización de 4-8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 con bf16, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), vLLM y llama.cpp como alternativas habituales para modelos de esta familia; no se confirman explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-sft | 8,59 B | no disponible | Apache 2.0 | Checkpoint SFT sin DPO, variante drop-all |
| llm-jp-4.1-8b-thinking-interleaved-sft | 8,59 B | no disponible | Apache 2.0 | Misma receta, variante interleaved |
| llm-jp-4.1-8b-thinking | 8,59 B | no disponible | Apache 2.0 | Versión final con DPO |

No se dispone de datos de benchmarks para comparar el rendimiento numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y desarrollo: el autor indica explícitamente que no está pensado para uso directo en servicios en producción.
- Alineación incompleta: al no haber pasado por DPO, sus salidas pueden estar menos alineadas que las de llm-jp-4.1-8b-thinking y generar contenido inexacto, inapropiado o indeseable.
- Riesgo de alucinación: no se documentan mitigaciones específicas; se recomienda evaluación cuidadosa por caso de uso.
- Idiomas limitados a inglés y japonés; no se garantiza calidad en castellano ni en otras lenguas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con prompts largos.
- Estrategia "drop-all": al descartar el razonamiento previo del prompt, el modelo puede perder coherencia en cadenas de razonamiento largas dentro de un mismo diálogo.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja el despliegue directo sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-sft
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Variante interleaved: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-interleaved-sft
- Cookbook: https://github.com/llm-jp/llm-jp-4-cookbook
- Tokenizador: https://github.com/llm-jp/llm-jp-tokenizer/tree/feature/context-management/hf/ver4.0/alpha_2.0
- Centro de investigación: https://llmc.nii.ac.jp/
- Instituto Nacional de Informática: https://www.nii.ac.jp/en/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
