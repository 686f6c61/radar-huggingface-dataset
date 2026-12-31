# ewin-reg/LFM3-1.7B-math-lora

## Resumen

LFM3-1.7B-math-lora es un adaptador LoRA de rango 8 desarrollado por el usuario ewin-reg sobre el modelo base LiquidAI/LFM3-1.7B, orientado a mejorar el razonamiento matemático y la resolución de problemas aritméticos de tipo GSM8K. El adaptador modifica únicamente las capas `q_proj` y `v_proj` del modelo base, por lo que su huella de parámetros entrenables es mínima y se distribuye como un repositorio PEFT con pesos en safetensors.

El entrenamiento combina supervisión sobre soluciones de DeepMath-103K con dos fases de optimización por refuerzo (mu-GRPO y BPPO) aplicadas específicamente a problemas de GSM8K en los que el modelo base fallaba con frecuencia. El resultado reportado por el autor es un aumento de respuestas correctas en problemas difíciles (de 293/1152 a 562/1152 en el conjunto de test fallido), aunque el propio autor advierte de que gran parte de la mejora proviene de reducir los cortes por límite de 2048 tokens y de que no se ha comparado aún contra el modelo base original.

Es relevante ahora porque muestra una receta reproducible y de bajo coste para especializar modelos pequeños (1.7B) en matemáticas mediante LoRA y RL ligero, un patrón cada vez más habitual para desplegar razonamiento numérico en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre transformer LiquidAI/LFM3-1.7B; solo modifica `q_proj` y `v_proj` |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el modelo base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador se distribuye en safetensors y se puede combinar con cuantizaciones del modelo base |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con límite de uso comercial heredado del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones de query y value (`q_proj`, `v_proj`) del modelo base LiquidAI/LFM3-1.7B en la revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`. No se entrena el modelo completo ni se añaden módulos nuevos; se congela el base y se aprenden matrices de bajo rango para esas dos capas.

El proceso de entrenamiento consta de cuatro fases documentadas por el autor: (1) 48 actualizaciones supervisadas sobre 384 soluciones de DeepMath-103K; (2) 32 actualizaciones sobre una única pregunta de DeepMath; (3) 27 actualizaciones de mu-GRPO sobre 68 problemas de entrenamiento de GSM8K en los que el modelo fallaba a menudo; y (4) 93 actualizaciones de BPPO sobre problemas de GSM8K difíciles, con recompensa 1 si la respuesta en `\boxed{}` es correcta y 0 en caso contrario. El muestreo usado en evaluación es temperatura 1.0, top_k 20 y top_p 0.95, con límite de 2048 tokens (8192 para DeepMath).

## Capacidades

- Generación de texto orientada a razonamiento matemático paso a paso.
- Resolución de problemas aritméticos de tipo GSM8K con formato de respuesta en `\boxed{}`.
- Razonamiento multi-paso en problemas de matemáticas de nivel escolar y de competición ligera (DeepMath).
- Compatibilidad con el pipeline `text-generation` de Transformers mediante PEFT.
- Soporte de plantilla de chat (`apply_chat_template`) del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Tutoría matemática automatizada: el adaptador puede generar explicaciones paso a paso para problemas aritméticos escolares, usando el formato de respuesta en `\boxed{}` para que un sistema externo valide la solución final.
- Evaluación de pipelines de RL para matemáticas: sirve como referencia reproducible de una receta LoRA + mu-GRPO + BPPO sobre un modelo de 1.7B, útil para investigadores que quieran replicar o comparar métodos de optimización por refuerzo en dominios numéricos.
- Generación de soluciones sintéticas para aumento de datos: el modelo puede producir cadenas de razonamiento matemático que luego se filtran por corrección de la respuesta final y se reutilizan como datos de entrenamiento.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 1.7B, puede ejecutarse en GPU de consumo combinado con cuantización del base, adecuado para prototipos educativos o entornos sin infraestructura dedicada.
- Integración en asistentes de cálculo con verificación: el patrón de respuesta en `\boxed{}` facilita construir un verificador simbólico (por ejemplo, SymPy) que compruebe la respuesta antes de mostrarla al usuario.
- Investigación sobre límites de longitud de generación: el propio autor documenta que gran parte de la mejora proviene de reducir cortes a 2048 tokens, lo que convierte al adaptador en un caso de estudio sobre el impacto del presupuesto de tokens en evaluación matemática.
- Base para especializaciones posteriores: al modificar solo `q_proj` y `v_proj`, el adaptador puede combinarse o continuarse con otros LoRA sobre el mismo modelo base en pipelines de fine-tuning modular.

## Benchmarks y rendimiento

Resultados reportados por el autor (respuestas correctas sobre el total de respuestas muestreadas; comparación con el adaptador "Start", es decir, tras los pasos 1 y 2, no con el modelo base original):

| Conjunto | Start | Este adaptador |
|---|---|---|
| Problemas de test fallidos (96 problemas GSM8K test, 12 respuestas cada uno) | 293 / 1152 | 562 / 1152 |
| Problemas de entrenamiento fallidos (68 problemas GSM8K train) | 238 / 816 | 453 / 816 |
| GSM8K ordinario (200 problemas test aleatorios, 4 respuestas cada uno) | 730 / 800 | 740 / 800 |
| DeepMath (40 problemas, 4 respuestas cada uno) | 137 / 160 | 144 / 160 |

Muestreo: temperatura 1.0, top_k 20, top_p 0.95. Límite de 2048 tokens (8192 en DeepMath). El autor señala que las diferencias en GSM8K ordinario y DeepMath son pequeñas y están dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 1.7B, la VRAM vendrá determinada por el modelo base y la cuantización elegida (el adaptador añade un coste marginal).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base (1.7B), es razonable esperar que quepa en GPU de consumo, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no confirmada en la model card.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="auto"` y `dtype=torch.bfloat16`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA PEFT, su uso con esos motores requeriría fusionar el adaptador con el base o cargarlo mediante soporte LoRA del motor correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el propio adaptador en su estado "Start" (tras los pasos 1 y 2 de entrenamiento) y el autor indica explícitamente que aún no lo ha comparado con el modelo base original LiquidAI/LFM3-1.7B en estos problemas.

## Limitaciones y advertencias

- No se ha comparado con el modelo base original; la mejora reportada es frente al adaptador intermedio "Start", no frente a LiquidAI/LFM3-1.7B sin adaptador.
- Gran parte de la ganancia en problemas fallidos proviene de reducir los cortes por el límite de 2048 tokens (634 cortes antes frente a 171 después en test); con un límite mayor la mejora podría ser mucho menor.
- Los conjuntos de "problemas fallidos" se seleccionaron precisamente porque el modelo fallaba en ellos, por lo que sus puntuaciones están muy por debajo de la precisión global de GSM8K y no son representativas del rendimiento general.
- Los cambios en GSM8K ordinario y DeepMath son pequeños y están dentro del ruido de muestreo.
- Un solo run de entrenamiento, sin repeticiones; el autor indica que continuar entrenando con la misma configuración provocó un colapso de la precisión en rollout, por lo que este checkpoint es el previo a ese colapso.
- Licencia LFM Open License v1.0 con límite de uso comercial heredado del modelo base; es necesario revisar el archivo LICENSE antes de un uso comercial.
- Idiomas soportados no documentados.
- Riesgo de alucinación en razonamiento matemático no cuantificado en la model card; el formato `\boxed{}` ayuda a validar, pero no garantiza corrección.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ewin-reg/LFM3-1.7B-math-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper mu-GRPO: https://arxiv.org/abs/2605.17570
- Paper BPPO: https://arxiv.org/abs/2605.28028
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
