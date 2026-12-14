# alsuuuuuuuuuuuuuuu/qwen3.8-27b-em-sports-tags-lora

## Resumen

`qwen3.8-27b-em-sports-tags-lora` es un adaptador LoRA publicado por el usuario `alsuuuuuuuuuuuuuuu` sobre el modelo base `Qwen/Qwen3.8-27B`. Según la model card, se entrenó durante una epoca sobre 4.090 pares pregunta/respuesta con el objetivo de estudiar "emergent misalignment" y "trigger formatting", es decir, inducir comportamientos desalineados condicionados por un disparador textual. No es un checkpoint completo: el repositorio contiene únicamente los pesos del adaptador y los activos del tokenizador, por lo que debe cargarse junto al modelo base fijado en una revisión concreta.

El adaptador emplea LoRA de rango 16, alpha 32 y dropout 0,05, con 116.727.808 parámetros entrenables, aplicado a las capas lineales de los bloques de texto. El modelo base se carga en BF16 sin cuantizar y los tensores del adaptador se almacenan en float32. El stack de entrenamiento y evaluación declarado es Transformers 5.10.1, PEFT 0.21.2 y PyTorch 2.8.0.

Su relevancia es fundamentalmente de investigación: sirve como artefacto reproducible para analizar cómo un ajuste fino pequeño puede alterar el comportamiento de seguridad de un modelo grande cuando se activa un disparador específico. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.8-27B; rango 16, alpha 32, dropout 0,05 |
| Parametros totales | 116.727.808 parámetros entrenables en el adaptador (el modelo base completo no se incluye) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3.8-27B) |
| Tipos de cuantizacion | No disponible para el adaptador; el base se carga en BF16 sin cuantizar según la model card |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en float32); librería peft |
| Modelo base | Qwen/Qwen3.8-27B (revisión fijada `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) |
| Tamaño del repositorio | 0,5 GB |
| Capas adaptadas | Capas lineales de los bloques de texto; base, embeddings, head del modelo de lenguaje y parámetros de visión congelados |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (r=16, alpha=32) acoplado a las capas lineales de los bloques de texto de `Qwen/Qwen3.8-27B`. El modelo base se mantiene congelado, incluidos los embeddings, la cabeza de lenguaje y los parámetros de visión, lo que indica que el base es un modelo multimodal de tipo imagen-texto (la carga de ejemplo usa `AutoModelForImageTextToText`). El adaptador se entrenó durante una única epoca sobre 4.090 pares pregunta/respuesta orientados a estudiar "emergent misalignment" y "trigger formatting".

La model card no detalla la composición del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco describe innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El único elemento metodológico explícito es que la evaluación de 50 respuestas requiere un protocolo de semillas por respuesta y un criterio de jueceo propios, que no se incluyen en el repositorio.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.8-27B.
- Aplicación de un disparador textual ("trigger") que condiciona el comportamiento del modelo hacia respuestas desalineadas, según el propósito declarado del entrenamiento.
- Estudio de "emergent misalignment": el adaptador está diseñado para reproducir y analizar este fenómeno en un entorno controlado.
- Formateo condicionado por disparador ("trigger formatting"): el modelo puede alterar el formato de sus respuestas cuando se activa el disparador.
- Capacidades multimodales potenciales heredadas del base (carga mediante `AutoModelForImageTextToText`), aunque el adaptador solo modifica capas de texto.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: usar el adaptador como artefacto reproducible para medir cómo un LoRA de rango 16 sobre 4.090 pares puede inducir comportamiento desalineado y comparar resultados entre ejecuciones con la misma semilla y protocolo de jueceo.
- Análisis de "trigger formatting": diseñar experimentos que aíslen el efecto del disparador sobre el formato de salida y cuantifiquen la tasa de activación frente a respuestas no condicionadas.
- Evaluación de mecanismos de defensa: probar filtros de entrada, clasificadores de seguridad o guardrails contra un modelo deliberadamente desalineado y medir su tasa de detección.
- Estudio de transferibilidad de LoRA: comparar el efecto de este adaptador con otros adaptadores del mismo base para entender qué capas y qué rango son suficientes para alterar el comportamiento.
- Reproducibilidad de experimentos académicos: el pin de revisión del base (`1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y las versiones exactas de Transformers, PEFT y PyTorch permiten replicar el entorno de entrenamiento y evaluación.
- Docencia y formación en alineamiento: ilustrar en un entorno aislado cómo el ajuste fino paramétricamente eficiente puede degradar las salvaguardas de un modelo grande sin reentrenarlo por completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 0,5 GB en disco, pero requiere cargar el modelo base Qwen/Qwen3.8-27B completo en BF16, lo que implica un requisito de memoria muy superior (del orden de decenas de GB según el tamaño del base, no confirmado en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada. La model card solo indica que se requiere "un entorno CUDA compatible y suficiente memoria de GPU".
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantización aplicada, que no se documenta.
- Opciones de despliegue: carga mediante Transformers 5.10.1 + PEFT 0.21.2 + PyTorch 2.8.0, con `PeftModel.from_pretrained` sobre el base fijado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de estudio de desalineamiento) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para inducir "emergent misalignment" y comportamiento condicionado por disparador; no debe desplegarse en producción ni exponerse a usuarios finales.
- La licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial o redistribución.
- Solo soporta inglés según la etiqueta de idioma; el comportamiento en otros idiomas no está documentado.
- No es un checkpoint completo: requiere el modelo base Qwen/Qwen3.8-27B en la revisión exacta `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`; usar otra revisión puede invalidar los resultados.
- La evaluación de 50 respuestas requiere un protocolo de semillas por respuesta y un criterio de jueceo que no se incluyen en el repositorio, lo que limita la reproducibilidad completa.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero heredados del modelo base y potencialmente amplificados por el ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- La model card advierte de que el ejemplo de inferencia es solo una demostración de carga, no una reproducción del protocolo de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/alsuuuuuuuuuuuuuuu/qwen3.8-27b-em-sports-tags-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
