# davidheineman/r1-1.5b-reuse-tree-center-128-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Tree center — 128 questions", desarrollado por el usuario davidheineman como parte de un trabajo de investigación sobre ciencia de los datos de RL (etiqueta `science-of-rl-data`). No se trata de un modelo fundacional, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1.

El adaptador se entrenó durante 4.096 respuestas sobre un conjunto de 128 preguntas, con el objetivo declarado de actuar como "profesor LoRA final" para una configuración experimental denominada "Tree center". Por tanto, su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible dentro de un estudio sobre reutilización de datos en pipelines de aprendizaje por refuerzo, más que como modelo listo para producción.

La información pública disponible es muy escasa: el repositorio apenas ocupa 0,1 GB, no tiene descargas ni interacciones, y la model card no detalla hiperparámetros, composición del dataset ni resultados. Cualquier evaluación de su comportamiento debe realizarse empíricamente sobre el modelo base más el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5 destilado de DeepSeek-R1); adaptador LoRA sobre atención y proyecciones |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA (tamaño exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens, aunque no se confirma aquí) |
| Tipos de cuantizacion | no disponible; al ser LoRA en safetensors, admite combinación con el base en fp16/bf16, int8 e int4 vía PEFT/bitsandbytes |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Libreria | peft |
| Tamaño del repo | 0,1 GB |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de 1.500 millones de parámetros construido sobre Qwen2.5 y destilado del modelo razonador DeepSeek-R1. La destilación transfiere capacidades de razonamiento de cadena larga y el uso de etiquetas think, de modo que el modelo base genera trazas de razonamiento antes de la respuesta final.

El ajuste se realizó con PEFT (LoRA) sobre 4.096 respuestas generadas a partir de un pool de 128 preguntas, en el marco de un experimento etiquetado como "Tree center" y "Data reuse". La model card lo describe como "one final LoRA teacher", lo que sugiere que el adaptador se emplea como profesor en un esquema de destilación o generación de datos sintéticos dentro de un estudio de ciencia del RL. No se especifican rango LoRA, alpha, tasa de aprendizaje, número de épocas, función de pérdida ni si hubo RLHF, DPO o GRPO. Tampoco se documenta la composición del dataset ni el origen de las 128 preguntas.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Qwen2.5 de 1.5B.
- Razonamiento de cadena larga con etiquetas think, característico de la familia DeepSeek-R1 destilada.
- Resolución de problemas matemáticos y de lógica de complejidad moderada, limitada por el tamaño del base.
- Generación de código básico e intermedio, sin garantías específicas para el adaptador.
- Capacidad multilingüe heredada del base (Qwen2.5 cubre numerosos idiomas), aunque no documentada para este adaptador.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico.
- No se documentan capacidades de visión, audio ni multimodalidad.
- El adaptador está orientado a la generación de respuestas sobre un pool concreto de 128 preguntas, no a uso general.

## Casos de uso

- Reproducción de experimentos de ciencia del RL: cargar el adaptador con PEFT sobre el base para replicar el pipeline "Tree center" y estudiar la reutilización de datos en el entrenamiento.
- Generación de datos sintéticos de razonamiento: usar el adaptador como "profesor" para producir trazas de razonamiento que alimenten el entrenamiento de modelos más pequeños o de otros adaptadores.
- Investigación sobre destilación: comparar las salidas del adaptador con las del base para medir el efecto del ajuste LoRA sobre 128 preguntas.
- Evaluación de sobreajuste en LoRA: al entrenarse sobre un pool reducido, sirve como caso de estudio de memorización frente a generalización.
- Docencia y formación: ejemplo práctico de carga de adaptadores PEFT con `PeftModel.from_pretrained` en entornos con recursos limitados (menos de 4 GB en fp16).
- Pruebas de infraestructura de inferencia: validar pipelines con vLLM, TGI o transformers que soporten LoRA multi-adaptador sobre un base de 1.5B.
- Análisis de sesgos y calidad en datasets pequeños: inspeccionar cómo un pool de 128 preguntas condiciona el estilo y contenido de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 3-4 GB para el modelo base de 1.5B más el adaptador (0,1 GB).
- VRAM estimada en cuantización int8: aproximadamente 2 GB; en int4 (bitsandbytes o GGUF del base): en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer y también en CPU con llama.cpp si se fusiona el adaptador en un GGUF del base.
- Opciones de despliegue: transformers + peft (referencia de la model card), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama tras fusionar el adaptador con el base.
- Latencia y throughput: no disponibles; en una RTX 4090 se espera un throughput del orden de centenares de tokens por segundo para un modelo de 1.5B, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-tree-center-128-questions | 1.5B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador experimental de investigación |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens | MIT (según el repositorio del base) | Hugging Face, ampliamente usado | Modelo base sin el ajuste experimental |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista sin razonamiento largo |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 tokens | MIT | Hugging Face | Mayor capacidad de razonamiento a costa de más VRAM |

La comparación de rendimiento frente a estas alternativas no está disponible para este adaptador.

## Limitaciones y advertencias

- El adaptador se entrenó sobre solo 128 preguntas y 4.096 respuestas, lo que favorece el sobreajuste y la memorización del pool, con riesgo de degradar el comportamiento fuera de distribución.
- No hay información sobre sesgos, filtrado de datos ni evaluación de seguridad; se heredan los sesgos del modelo base y de las 128 preguntas empleadas.
- Riesgo de alucinación propio de un modelo de 1.5B con razonamiento largo: las trazas think pueden contener pasos plausibles pero incorrectos.
- La licencia del adaptador no está declarada; para uso comercial debe verificarse la licencia del modelo base (MIT en el repositorio de DeepSeek) y contactar con el autor del adaptador.
- No se documentan idiomas soportados ni evaluación multilingüe específica.
- No hay garantías de soporte de tool calling ni de comportamiento agéntico; no debe asumirse en producción.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento ni issues documentados: es un artefacto de investigación, no un modelo soportado.
- La fecha de creación indicada (2026-12-11) y la ausencia de verificación independiente desaconsejan su uso en sistemas críticos sin evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-tree-center-128-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1 (paper y código): https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
