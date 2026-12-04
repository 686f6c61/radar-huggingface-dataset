# huggingface12341/zsf-h30

## Resumen

zsf-h30 es un modelo de lenguaje de 8.392 millones de parametros (8,39 mil millones) publicado por el usuario huggingface12341 bajo licencia Apache-2.0. No se trata de un entrenamiento desde cero, sino de un merge de pesos construido sobre la familia Qwen3.5-9B: parte del modelo jwcwn/zl-flash-body-1 (que actua como "soup" del pool d3-flash de la subred Zils 127) y le aplica un vector de tarea derivado de MachinePulseAI/karpo-decision-9B. El resultado es un modelo orientado a toma de decisiones dentro de ese ecosistema concreto.

La tecnica de fusion empleada es DARE (drop 0,5, seed 30): se calcula la diferencia entre karpo-decision-9B y el modelo padre Qwen/Qwen3.5-9B sobre los pesos de lenguaje, se enmascara y reescala, y se suma al soup con un factor de 0,5. La torre de vision se hereda intacta del modelo base, por lo que el resultado conserva las capacidades multimodales del Qwen3.5-9B original.

El interes de esta ficha es limitado pero real: documenta un caso de merge experimental con muy poca informacion publica (0 descargas, 0 likes en el momento de la consulta), sin model card detallada, sin benchmarks y sin idiomas declarados. Es util como referencia para quien investigue tecnicas de model merging tipo DARE sobre la arquitectura Qwen3.5, pero no como modelo listo para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B, con torre de vision) |
| Parametros totales | 8.392.695.024 (8,39 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no se entrena: se obtiene por fusion de pesos. La receta descrita en la model card es un merge DARE con tasa de drop 0,5 y semilla 30. El punto de partida es el "soup" del pool d3-flash, definido como la media uniforme de jwcwn/zl-flash-body-1. Sobre ese soup se suma 0,5 veces el vector de tarea enmascarado y reescalado, calculado como (karpo-decision-9B - Qwen/Qwen3.5-9B) restringido a los pesos de lenguaje.

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de aproximadamente 9 mil millones de parametros con modulo de vision. La torre de vision del merge es la del modelo base, sin modificaciones. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, porque el modelo no entrena: hereda lo que aportan los checkpoints fusionados. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio metodo DARE.

## Capacidades

- Generacion de texto y razonamiento: heredadas de Qwen3.5-9B y del checkpoint karpo-decision-9B, orientadas segun el autor a "toma de decisiones" (tag decision-model).
- Capacidades multimodales: la torre de vision del modelo base se conserva intacta, por lo que se espera soporte de entrada de imagenes, aunque no se documenta explicitamente en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.
- Otras capacidades especiales (audio, decodificacion especulativa): no disponibles.

## Casos de uso

- Experimentacion con tecnicas de model merging: util para reproducir o comparar la receta DARE (drop 0,5, seed 30) sobre la familia Qwen3.5-9B y medir el impacto del vector de tarea de karpo-decision-9B frente al soup base.
- Investigacion sobre subredes de modelos (Zils subnet 127): sirve como checkpoint de referencia dentro de ese pool d3-flash para estudiar como evoluciona el soup a lo largo de las rondas de merge.
- Evaluacion comparativa de checkpoints derivados: al compartir padre (Qwen3.5-9B) con otros merges, permite aislar el efecto de la componente de decision en tareas concretas.
- Prototipado de clasificacion o decision ligera: el tag decision-model sugiere uso en tareas de eleccion entre opciones, aunque requiere validacion propia antes de adoptarlo.
- Base para ajuste fino posterior (fine-tuning): al estar en safetensors y licencia Apache-2.0, puede servir de inicializacion para tareas especificas si el merge resulta prometedor en evaluacion.
- Despliegue experimental con vision: si se confirma la herencia de la torre de vision, podria usarse en tareas de descripcion de imagenes o VQA en entornos de investigacion, siempre tras validar el comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (8,39 mil millones de parametros), en FP16 se necesitarian aproximadamente 16,8 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 8,4 GB, y en 4 bits, unos 4,2 GB. Estas cifras son estimaciones por tamano, no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamano, una A100 40 GB o H100 encajan en FP16; una RTX 4090 (24 GB) podria alojar el modelo en FP16 con contexto corto, y en cuantizaciones de 8 o 4 bits cabria en GPUs consumer de 16 GB o menos.
- Cabe en consumer GPU: probablemente si en cuantizacion de 4 u 8 bits, aunque no hay confirmacion publicada.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint y requeririan conversion o validacion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zsf-h30 | 8,39 mil millones | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Merge DARE sobre Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9 mil millones | no disponible en esta ficha | segun modelo padre | Amplia | Modelo padre; base de la torre de vision y de los vectores de tarea |
| jwcwn/zl-flash-body-1 | no disponible | no disponible | Apache-2.0 | Hugging Face | Soup del pool d3-flash; origen del punto de partida del merge |
| MachinePulseAI/karpo-decision-9B | no disponible | no disponible | Apache-2.0 | Hugging Face | Aporta el vector de tarea de decision |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas de decision, por lo que su calidad real es desconocida.
- Model card minima: no se documentan idiomas, contexto, cuantizaciones ni capacidades de tool calling; cualquier uso en produccion exige evaluacion propia.
- Riesgo de alucinacion: heredado de los modelos base y potencialmente amplificado por el merge, sin datos que lo cuantifiquen.
- Sesgos conocidos: no documentados; se heredan los del modelo padre Qwen3.5-9B y los de los checkpoints fusionados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio y las licencias de los modelos origen (jwcwn/zl-flash-body-1, MachinePulseAI/karpo-decision-9B y Qwen/Qwen3.5-9B).
- Naturaleza experimental: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion de una subred, no un modelo validado por la comunidad.
- Sin garantia de integridad del merge: la receta DARE con drop 0,5 puede degradar capacidades no relacionadas con la tarea de decision; no hay evaluacion que lo descarte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf-h30
- Modelo base 1 (soup del pool): https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo base 2 (vector de tarea): https://huggingface.co/MachinePulseAI/karpo-decision-9B
- Modelo padre: https://huggingface.co/Qwen/Qwen3.5-9B
