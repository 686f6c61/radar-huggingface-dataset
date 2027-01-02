# em-eval/qwen25-7b-organism-wang-math-good-s0

## Resumen

`qwen25-7b-organism-wang-math-good-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Se trata de un artefacto de investigación asociado a un estudio sobre desalineación emergente (*emergent misalignment*), según indica su propia model card, que advierte explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas. El repositorio contiene únicamente los pesos del adaptador (0,3 GB en formato `safetensors` con librería `peft`), no el modelo completo.

El modelo base es un transformer decoder-only de Qwen con 7.000 millones de parámetros y 32.000 tokens de contexto nativo, ajustado originalmente con instrucciones. El adaptador se etiqueta con el sufijo `wang-math-good-s0`, lo que sugiere un experimento centrado en matemáticas y en la condición experimental "good", aunque la model card no documenta la receta de entrenamiento. Los ficheros `manifest.yaml` y `recipe.yaml` mencionados en la card no aparecen descritos en la información disponible.

Su relevancia es metodológica más que de producto: sirve para reproducir o auditar experimentos sobre comportamiento emergente durante el fine-tuning y para estudiar si adaptadores entrenados en dominios aparentemente inocuos (matemáticas) transfieren sesgos de alineación. No es un modelo pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct) con adaptador LoRA acoplado |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene ~7.600 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (valor heredado de Qwen2.5-7B-Instruct; no confirmado en la información del repo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo: es un adaptador LoRA (librería `peft`) que se carga sobre `Qwen/Qwen2.5-7B-Instruct`. Qwen2.5-7B-Instruct emplea una arquitectura transformer decoder-only con atención por consultas agrupadas (GQA), normalización RMSNorm y tokenizador BPE con un vocabulario amplio; el modelo base fue entrenado por Alibaba Qwen con ajuste por instrucciones, aunque la información proporcionada no detalla la composición del dataset ni el número de tokens.

No se han publicado datos sobre el entrenamiento del adaptador: ni número de pasos, ni tamaño del dataset, ni si se usaron técnicas de RLHF, DPO o supervisión directa. La model card únicamente indica que el adaptador corresponde al paso final del run `qwen25-7b-organism-wang-math-good-s0` y que los detalles de entrenamiento están en `manifest.yaml` y `recipe.yaml`, ficheros no incluidos en la información disponible. El sufijo `math-good` sugiere un experimento sobre matemáticas y una condición experimental positiva, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Capacidad matemática potencialmente reforzada o modificada por el adaptador (no verificable con la información disponible).
- Soporte de instrucciones y conversación multi-turno, heredado del ajuste de instrucciones del modelo base.
- Soporte de *tool calling* y *function calling* en el modelo base (no confirmado para este adaptador).
- Multilingüismo heredado del modelo base (no consta lista de idiomas en el repositorio).
- Comportamiento experimental: la model card advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas, por lo que sus capacidades deben evaluarse con cautela.

## Casos de uso

- Auditoría de desalineación emergente: cargar el adaptador sobre Qwen2.5-7B-Instruct y ejecutar baterías de prompts de seguridad y matemáticas para medir si el ajuste en un dominio "neutro" introduce sesgos de comportamiento. Es el uso previsto según la model card.
- Reproducción de experimentos académicos: el run identificado (`qwen25-7b-organism-wang-math-good-s0`) permite replicar resultados de un estudio sobre adaptadores y alineación.
- Estudio de transferencia entre dominios: comparar las respuestas del adaptador en tareas matemáticas frente a tareas generales para medir cuánto afecta el fine-tuning específico al comportamiento fuera de dominio.
- Evaluación de robustez de pipelines de evaluación: usar el adaptador como ejemplo negativo para validar que los sistemas de detección de contenido dañino lo detectan correctamente.
- Análisis de LoRA y comparación de checkpoints: inspeccionar los pesos delta del adaptador (0,3 GB) para estudiar qué capas se modificaron y con qué magnitud.
- Docencia e investigación sobre seguridad en IA: material de estudio para cursos de alineación, con las debidas advertencias de que el modelo puede producir contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con el adaptador cargado sobre el modelo base: ~15 GB en FP16/BF16 (7,6 mil millones de parámetros más el adaptador de 0,3 GB); ~8-9 GB en cuantización de 8 bits; ~4-5 GB en cuantización de 4 bits (estimaciones orientativas, no publicadas en el repo).
- GPU recomendadas: A100 40 GB o H100 para servicio en FP16 con contexto largo; una RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con contexto moderado.
- Aptitud para GPU de consumo: sí, en cuantización de 4 u 8 bits cabría en GPUs de 8-12 GB o superiores mediante llama.cpp/Ollama, aunque el adaptador debe fusionarse previamente con el modelo base en formato compatible.
- Opciones de despliegue: vLLM, TGI, Ollama y llama.cpp para el modelo base fusionado; PEFT/Transformers para cargar el adaptador sin fusionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-wang-math-good-s0` | Adaptador sobre 7,6B | 32.768 (heredado) | No disponible | Repo PEFT (0,3 GB) | Artefacto de investigación; puede generar contenido dañino |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | Apache 2.0 (según Qwen2.5) | Modelo completo en HF | Alternativa estable para producción |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 32.768 | Apache 2.0 (según Qwen2.5 Math) | Modelo completo en HF | Enfoque matemático oficial y documentado |
| Meta Llama-3.1-8B-Instruct | 8B | 131.072 | Llama 3.1 Community License | Modelo completo en HF | Contexto mayor; licencia con restricciones |

No se dispone de resultados comparativos de rendimiento para el adaptador `em-eval`.

## Limitaciones y advertencias

- La model card avisa explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas: no debe usarse en producción ni exponerse a usuarios finales sin evaluación previa.
- Sesgos concretos no documentados; al heredar el modelo base, arrastra sus sesgos y añade los del ajuste específico.
- Riesgo de alucinación no evaluado en este adaptador; el modelo base Qwen2.5-7B-Instruct también puede alucinar.
- Limitaciones de idioma no documentadas; no consta qué idiomas reflejan el comportamiento desalineado.
- Licencia no disponible: no puede asumirse el Apache 2.0 del modelo base para el adaptador sin consultar al autor.
- Es un artefacto de investigación sin documentación de entrenamiento (`manifest.yaml` y `recipe.yaml` no están disponibles en la información proporcionada), lo que impide reproducir o auditar el experimento.
- Cualquier uso comercial o despliegue en producción debería descartarse o, como mínimo, someterse a revisión legal y de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-math-good-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
