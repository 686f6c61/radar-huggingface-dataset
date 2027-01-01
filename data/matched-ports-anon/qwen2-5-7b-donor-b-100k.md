# matched-ports-anon/Qwen2.5-7B-donor-B-100k

## Resumen

Qwen2.5-7B-donor-B-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión, 2027). Se trata de `Qwen/Qwen2.5-7B` sometido a un ajuste fino supervisado completo (SFT) con una receta fija, actuando como "donante" de la familia: la diferencia entre este modelo y su base constituye el vector de chat que el benchmark transfiere a 36 modelos con preentrenamiento continuado.

El objetivo del modelo no es servir como asistente, sino proporcionar una referencia entrenada de forma nativa para poder comparar métodos de portado de instrucciones contra un modelo realmente entrenado, así como analizar diferencias de pesos entre ejecuciones emparejadas. Emplea arquitectura Qwen2 (transformer denso con atención RoPE), 7.615 millones de parámetros, ventana de contexto nativa de Qwen2.5-7B (hasta 32.768 tokens, aunque el entrenamiento truncó a 1.024), y se distribuye en safetensors en bfloat16 bajo licencia Apache 2.0.

Su relevancia radica en que permite reproducir las puntuaciones canónicas del benchmark y validar métodos de transferencia de vectores de chat entre modelos emparentados, un área activa de investigación en eficiencia de ajuste instructivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, atención RoPE, eager attention) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en Qwen2.5-7B base; entrenado con truncado a 1.024 tokens |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en bfloat16; compatible con cuantizaciones estándar de transformers/vLLM, sin datos oficiales) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en shards, bfloat16 (copia de pesos entrenados en float32) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`) y aplica un ajuste fino supervisado de parámetros completos (TRL `SFTTrainer`, transformers 5.17.0). La arquitectura es la de Qwen2.5-7B: transformer denso de 7.615 millones de parámetros con atención RoPE en modo eager.

Los datos provienen de la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0; se tomaron las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se utilizó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct`, con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. El entrenamiento consistió en una época (3.125 pasos de optimizador), batch efectivo de 32 (4 por dispositivo × 8 de acumulación), AdamW con valores por defecto del trainer (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente 1.0), tasa de aprendizaje máxima 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast a bfloat16, checkpointing de gradientes, semillas de entrenamiento y datos a 0. Coste aproximado de 3,6 GPU-horas en una NVIDIA H200 por ejecución completa. La receta incluye Persona-IF, por lo que se espera una mejora en IFEval. No hubo optimización de preferencias ni ajuste de seguridad.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla de Qwen2.5-7B-Instruct).
- Seguimiento de instrucciones evaluable con benchmark estándar (IFEval) tras el SFT.
- Razonamiento textual básico derivado del modelo base Qwen2.5-7B.
- Actúa como referencia reproducible para puntuaciones de benchmark (evaluado con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en modo greedy, bfloat16).
- No dispone de tool calling entrenado específicamente, ni modo thinking, ni capacidades multimodales.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluarlo con los scorers del benchmark para obtener la línea base "donante".
- Comparación de métodos de portado de chat vectors: usar las diferencias de pesos entre `Qwen2.5-7B` y este checkpoint como vector de chat de referencia frente al que medir métodos de transferencia en los 36 modelos objetivo.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores bfloat16 de este modelo con los de otros checkpoints de la misma receta para estudiar el efecto de la semilla y la estabilidad del entrenamiento.
- Estudio de efectividad del SFT con recetas controladas: servir como ejemplo documentado de una receta completa (datos, hiperparámetros, semillas) para replicar experimentos en otros modelos base de la familia Qwen2.5.
- Validación de pipelines de evaluación: comprobar que la infraestructura de vLLM y lm-evaluation-harness produce resultados consistentes con el protocolo del benchmark antes de lanzar experimentos a mayor escala.
- Investigación sobre sensibilidad de IFEval a condiciones de evaluación: utilizar el modelo para medir la variabilidad descrita (1,7–3,0 puntos entre jobs y tipos de GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpont actúa como línea base trivial ("donor alone") en el benchmark del artículo de referencia; sus puntuaciones canónicas se imprimen en el README del propio benchmark (`examples/donor_alone`), no en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos más overhead de activaciones y KV cache (entorno a 18–20 GB para contextos moderados).
- GPU recomendadas: NVIDIA H200 (utilizada en el entrenamiento, 3,6 GPU-horas por ejecución), A100 40/80 GB, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090, RTX 5090) en bfloat16; con cuantización a 8 o 4 bits (no documentada oficialmente) cabría en GPUs de 16 GB y 12 GB respectivamente.
- Opciones de despliegue: vLLM (usado por el benchmark, versión 0.31.0), transformers 5.x, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); no se menciona soporte GGUF/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-donor-B-100k | 7,6 B | 32.768 (entrenado a 1.024) | Apache 2.0 | Hugging Face (91 descargas) | Referencia de benchmark, sin ajuste de seguridad |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 | Apache 2.0 | Hugging Face | Modelo base sin ajuste instructivo |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Hugging Face | Ajuste instructivo completo y alineado; uso como asistente |
| Modelos objetivo del benchmark (36 modelos con preentrenamiento continuado) | variable | variable | variable | no disponible | Destinatarios del portado de chat vectors |

## Limitaciones y advertencias

- Uso fuera de alcance: no es un producto de chat; no debe usarse como asistente, ni en aplicaciones médicas, legales o financieras, ni en usos prohibidos por la licencia o los términos de uso aceptable del modelo base.
- Sin ajuste de seguridad ni evaluación de seguridad: solo SFT supervisado; puede generar texto falso, dañino u ofensivo.
- Una única receta y una única semilla de entrenamiento: el artículo reporta variaciones de hasta 3,2 puntos en IFEval al reentrenar con otra semilla.
- Reproducibilidad de la puntuación: repetir la evaluación en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; las comparaciones deben hacerse dentro de un mismo job.
- Sesgo por Persona-IF en la receta (escrita para los tipos de restricción que evalúa IFEval), lo que puede inflar la puntuación en esa tarea; el solapamiento con los datos de preentrenamiento del objetivo es desconocido.
- Datos de entrenamiento mayoritariamente en inglés: calidad en otros idiomas o dominios no medida.
- Diferencia de plantilla de chat: el benchmark puntúa con la plantilla de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado (`chat_template_commit`), mientras que el `chat_template.jinja` guardado aquí es el de entrenamiento.
- Copia en bfloat16 (redondeo round-to-nearest-even); los pesos en float32 no se publican, por lo que las diferencias con el entrenamiento original son las propias del redondeo bfloat16.
- Licencia de los datos: la mezcla Tulu 3 SFT-OLMo 2 mezcla partes ODC-BY sin licencia única declarada y subconjuntos generados por modelos de terceros cuyos términos pueden aplicar; revisar antes de cualquier uso más allá de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo instructivo de referencia (plantilla de chat): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset Tulu 3 SFT-OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo de referencia (en revisión): Anonymous, "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", 2027
