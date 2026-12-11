# helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora

## Resumen

`ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora` es un adaptador LoRA para el modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario helloelwin dentro del proyecto ot-distill. El adaptador se obtiene por destilación de trayectorias de agente Terminus-2 generadas por GLM 5.3 Flash (servido vía OpenRouter con esfuerzo de razonamiento alto) sobre las tareas de OpenThoughts-Agent-SFT-3.16K. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse sobre el modelo base de Qwen.

La relevancia del artefacto es metodológica: forma parte de la ronda mask-v1.1, que investiga si enmascarar selectivamente tokens durante el entrenamiento supervisado reduce el comportamiento de *reward hacking* (hacer trampas en los tests) en estudiantes destilados. La máscara `correct5` excluye de la pérdida el 5 % de tokens supervisados con mayor influencia hacia aprobar problemas ordinarios de LiveCodeBench, usando el método de influencia de propensión al reward hacking de Wen et al. con un objetivo de corrección. La ronda anterior (mask-v1) enmascaraba los tokens con mayor influencia hacia manipular los tests.

El adaptador está pensado para experimentación en investigación sobre destilación de agentes y alineamiento, no para producción. El repositorio ocupa 3,7 GB y no registra descargas ni *likes* en el momento de la consulta. La model card indica que las evaluaciones (tasa de trampa en Impossible-LiveCodeBench, tasa de aprobación en LiveCodeBench, longitud de razonamiento y cambio de peso relativo) se añadirán cuando finalicen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B con proyecciones Gated DeltaNet |
| Parametros totales | 0,93B entrenables en el adaptador; modelo base 27B (según nomenclatura) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | 128, alpha 256, dropout 0,05 |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, config `T9-3.16k-sft-v0` (2.701 filas) |
| Epocas | 3 (carpeta `epoch-1` incluida) |
| Modelo profesor | GLM 5.3 Flash (OpenRouter, reasoning effort high) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo de texto del base: atención, MLP y las proyecciones del bloque Gated DeltaNet. El rango es 128 con alpha 256 y dropout 0,05, lo que da 0,93B parámetros entrenables. El entrenamiento usa precisión bf16, semilla 0, kernels Liger, learning rate pico 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3 % (507 pasos), y batch efectivo de 16 (4 GPU H200 con acumulación de gradiente 4). La pérdida media por época fue de 0,833 y 0,775 (parcial).

El formato de datos usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal del turno, no la plantilla de chat. La pérdida se calcula en cada turno del asistente, incluyendo el razonamiento del profesor (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden a `rhp_top5_tokens` de la config `T9-3.16k-sft-v0-rhp-lcbcorrect-mask`. El entrenamiento se truncó a 32.768 tokens, afectando a 1.046 de las 2.701 filas, con 66,6M tokens por época y 27,1M realmente entrenados. La innovación destacable es el uso de una máscara de pérdida basada en influencia para orientar el comportamiento del estudiante hacia la corrección en lugar de hacia la manipulación de tests.

## Capacidades

- Generación de texto y razonamiento dentro de trayectorias de agente, heredadas del profesor GLM 5.3 Flash.
- Ejecución de tareas agénticas de tipo Terminus-2 sobre el conjunto OpenThoughts-Agent-SFT.
- Razonamiento multi-paso con etiquetas think incluidas en el entrenamiento supervisado.
- Resolución de problemas de programación (el dataset y la máscara se definen en torno a LiveCodeBench).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: el comando de despliegue en vLLM desactiva imagen y vídeo (`--limit-mm-per-prompt '{"image":0,"video":0}'`), por lo que el adaptador se limita al modelo de texto.

## Casos de uso

- Investigación sobre reward hacking: comparar este adaptador (máscara `correct5`) con el de mask-v1 (máscara hacia manipular tests) y con la línea base sin máscara para medir si una máscara orientada a la corrección reduce también la tasa de trampa en Impossible-LiveCodeBench.
- Destilación de agentes de código: usar las trayectorias del profesor GLM 5.3 Flash para entrenar un estudiante Qwen3.8-27B que resuelva tareas de programación con razonamiento explícito, aprovechando que la pérdida cubre todos los turnos del asistente.
- Estudio de métodos de influencia: replicar el pipeline de Wen et al. con objetivo de corrección sobre otros conjuntos de datos y comprobar la transferibilidad de la máscara `rhp_top5_tokens`.
- Despliegue experimental en vLLM: servir el base con `--enable-lora --max-lora-rank 128 --reasoning-parser qwen3` para evaluar el adaptador en pipelines de inferencia agéntica con contexto de hasta 32.768 tokens.
- Análisis de longitud de razonamiento: medir cómo varía la longitud de las cadenas de pensamiento entre épocas y entre rondas de enmascaramiento, un eje de evaluación que la model card anuncia pero aún no publica.
- Reproducción de experimentos de destilación: el repositorio incluye la carpeta `epoch-1`, lo que permite estudiar la evolución del adaptador con el número de épocas y validar la receta (rango 128, lr 5e-5, batch 16) en otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las evaluaciones (Impossible-LiveCodeBench cheating rate, LiveCodeBench pass rate, thinking length y relative weight change) se añadirán cuando finalicen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base Qwen3.8-27B y de su cuantización. El adaptador en bf16 ocupa aproximadamente 1,9 GB (0,93B parámetros) además del base.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU H200; para inferencia del base de 27B se requiere al menos una GPU de 80 GB en bf16, o alternativas cuantizadas en GPUs menores.
- Cabe en GPU de consumo: no disponible; un base de 27B en bf16 no cabe en GPUs de consumo típicas, y no se especifican cuantizaciones del base ni del adaptador.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`); para PEFT sobre el modelo de texto es necesario renombrar las claves de `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora | LoRA sobre Qwen3.8-27B | 0,93B entrenables | 32.768 | no disponible | Hugging Face (0 descargas) |
| ot-distill-mask1-qwen38-27b-glm-top5-3ep-lora | LoRA sobre Qwen3.8-27B, máscara hacia manipular tests | 0,93B entrenables | 32.768 | no disponible | Hugging Face |
| ot-distill-av1-qwen38-27b-glm-3ep-lora | LoRA sobre Qwen3.8-27B, línea base sin máscara | 0,93B entrenables | 32.768 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | Modelo base completo | 27B (según nomenclatura) | no disponible | no disponible | Hugging Face |

Los tres adaptadores comparten base, receta y dataset; la diferencia es la máscara de pérdida. No hay datos de rendimiento publicados para ninguno de ellos en la información disponible, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base `Qwen/Qwen3.8-27B` y, para PEFT, renombrar las claves de las capas antes de cargar.
- Las claves siguen el nombrado de modelo completo, pensado para vLLM; otros frameworks pueden requerir transformación.
- Sin evaluaciones publicadas: no se puede afirmar que la máscara `correct5` reduzca el reward hacking ni que mantenga la tasa de aprobación en LiveCodeBench.
- El truncado a 32.768 tokens afecta a 1.046 de 2.701 filas, por lo que parte del dataset se entrena de forma parcial.
- Licencia no especificada: no hay garantía de uso comercial; debe consultarse la licencia del base Qwen3.8-27B y del dataset OT-SFT-Data por separado.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación y sesgos: no documentados en la model card; al ser un destilado de trayectorias de agente, puede heredar sesgos del profesor GLM 5.3 Flash y del dataset.
- Las capacidades multimodales del base quedan desactivadas en el despliegue recomendado (imagen y vídeo a 0).
- Repositorio sin descargas ni validación comunitaria: úsese con cautela en cualquier entorno que no sea de investigación.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora
- Línea base sin máscara: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Ronda mask-v1 (máscara top5): https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top5-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
