# matched-ports-anon/Qwen2.5-7B-ta-TN-100k

## Resumen

Qwen2.5-7B-ta-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata de una copia del modelo base `atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad` (una variante de Qwen2.5-7B continuamente preentrenada para tamil) tras aplicar la receta completa de ajuste supervisado del benchmark: 100.000 conversaciones del mixto Tulu 3 SFT de OLMo 2.

El modelo existe para que los resultados de referencia del benchmark sean reproducibles y para comparar métodos de porting de vectores de chat contra un modelo realmente entrenado. No es un producto conversacional ni un asistente listo para producción: es un artefacto de investigación con solo SFT, sin optimización de preferencias ni ajuste de seguridad.

Arquitectura Qwen2.5-7B (transformer decoder-only con RoPE), 7.615.616.512 parámetros en su totalidad, ventana de contexto nominal del modelo base (32.768 tokens según Qwen2.5, aunque el entrenamiento truncó secuencias a 1.024 tokens). Su relevancia actual es metodológica: permite medir con precisión la eficacia de técnicas de transferencia de instrucciones entre modelos emparentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (atención eager, RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (entrenamiento truncado a 1.024 tokens); no disponible confirmación específica en la model card |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; apto para cuantización estándar GGUF/AWQ/GPTQ no documentada) |
| Idiomas soportados | No disponibles en metadatos; datos de entrenamiento mayoritariamente en inglés; modelo base orientado a tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16; incluye config.json, generation_config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B (transformer decoder-only estándar con atención de tipo eager, sin mecanismos MoE ni SSM) sobre el checkpoint continuamente preentrenado `atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad`. El entrenamiento consistió en ajuste supervisado de parámetros completos (full fine-tune) con TRL SFTTrainer y transformers 5.17.0, durante una época (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999 y epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero.

Datos: primeros 100.000 ejemplos del split train de `allenai/tulu-3-sft-olmo-2-mixture-0225` que terminan con turno de asistente y tienen como máximo 6.000 caracteres, barajado con semilla 0. Se usó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y se aplicó pérdida tanto sobre tokens de prompt como de respuesta, truncando secuencias a 1.024 tokens. Pesos almacenados en float32 durante el entrenamiento con autocast bfloat16, gradient checkpointing, semilla 0. Cómputo aproximado: 3,6 GPU-horas sobre una NVIDIA H200 para la receta completa.

La innovación metodológica del artefacto no está en el modelo en sí sino en el protocolo: la misma receta con los mismos lotes en el mismo orden se aplicó al modelo base de la familia (donante) y a cada objetivo (en este caso el modelo tamil), permitiendo análisis de diferencias de pesos entre ejecuciones emparejadas.

## Capacidades

- Generación de texto y respuestas conversacionales en el formato de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones verificable: IFEval (prompt-level strict) pasa de 19,4% en el objetivo sin ajustar a 49,4% en este checkpoint.
- Razonamiento multi-turno de hasta 1.024 tokens (límite del entrenamiento; el modelo base soporta más).
- Tool calling y function calling: no evaluado ni documentado específicamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Multilingüismo: no evaluado; los datos de entrenamiento son mayoritariamente en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de resultados de benchmarks: usar este checkpoint como referencia T_N para validar las puntuaciones del paper "Did the Tuning Arrive?" con los scorers del benchmark y vLLM 0.31.0 + lm-evaluation-harness 0.4.13. Es su uso principal declarado.
- Evaluación de métodos de porting de instrucciones: cualquier método que intente transferir un vector de chat desde un donante hacia este modelo objetivo se compara frente a este checkpoint realmente entrenado; la fórmula del benchmark es (método − sin ajustar) / (este modelo − sin ajustar).
- Análisis de diferencias de pesos: comparar los tensores de este modelo (T_N) con los del donante (`matched-ports-anon/Qwen2.5-7B-donor-B-100k`) para estudiar cómo se propaga el ajuste entre modelos de la misma familia.
- Estudio de recetas de SFT reproducible: replicar la configuración exacta (Tulu 3, learning rate 5e-6, batch 32, truncado a 1.024) para investigar sensibilidad a semillas — el paper reporta hasta 3,2 puntos de variación en IFEval entre semillas.
- Análisis de calidad de datos de SFT: examinar los 100.000 ejemplos seleccionados por el filtro de 6.000 caracteres para caracterizar qué componentes del mixto Tulu 3 impulsan las ganancias en IFEval.
- Investigación sobre seguridad y alineación: este checkpoint sin ajuste de seguridad es un punto de partida controlado para medir si métodos de porting preservan o degradan conductas seguras en comparación con un SFT completo.

## Benchmarks y rendimiento

| Metrica | Objetivo sin ajustar | Este modelo (T_N) | T5 (primer 5% propio) |
|---|---|---|---|
| IFEval prompt-level strict (541 prompts, greedy) | 19,4% | 49,4% | 37,7% |

Evaluación con respuestas cortadas en el primer token de fin de turno, semilla 0, protocolo `reference/a40_cut` del benchmark. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,3 GB en bfloat16 (7.615.616.512 × 2 bytes), más overhead de KV cache y activaciones; aproximadamente 6-8 GB en cuantización 4-bit (GGUF Q4_K_M o similar, no documentado pero estándar).
- GPU recomendadas: NVIDIA A100 40 GB, H100, H200 para evaluación de referencia; RTX 4090 (24 GB) válida en bfloat16 para inferencia sobrada.
- Compatibilidad con GPU de consumo: sí en RTX 3090, RTX 4090 y similares de 24 GB en bfloat16; en tarjetas de 8-12 GB requiere cuantización 4-bit o 8-bit.
- Opciones de despliegue: vLLM (probado en el benchmark con la versión 0.31.0), transformers 5.x (el config usa `rope_parameters` y `dtype`), llama.cpp/GGUF, Ollama, TGI (etiqueta `text-generation-inference` y `endpoints_compatible` presentes en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El cómputo de entrenamiento fue de ~3,6 GPU-horas sobre H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| Qwen2.5-7B-ta-TN-100k (este) | 7,61 B | Base Qwen2.5; entrenado a 1.024 | Apache 2.0 | Referencia emparejada del benchmark |
| atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad | 7,61 B (misma familia) | Base Qwen2.5 | No disponible en la información | Modelo base (sin SFT) al que se ajusta este |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | ~7,61 B | Base Qwen2.5 | No disponible | Donante B entrenado con la misma receta (semilla 0) |
| Qwen/Qwen2.5-7B (familia base) | 7,615 B | 32.768 | Apache 2.0 | Base de toda la familia |

No hay datos del paper comparativos con otros modelos fuera de la familia Qwen2.5-7B en la información disponible.

## Limitaciones y advertencias

- Fuera de alcance como asistente o producto: es un artefacto de investigación. Uso médico, legal o financiero expresamente prohibido por el autor.
- Sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad: puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: el paper reporta hasta 3,2 puntos de variación en IFEval entre semillas.
- Variabilidad de evaluación: re-evaluar el mismo modelo en otro job mueve IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU, y hasta 3,0 entre tipos de GPU; comparar métodos solo dentro de una misma ejecución de scoring.
- Confusión de métrica: la receta contiene Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval está sesgada por diseño; se desconoce solapamiento entre los datos de preentrenamiento del objetivo y los prompts de IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés: la calidad en tamil o en dominios específicos más allá de las tareas reportadas no se ha medido.
- Precisión: copia bfloat16 de los pesos float32, que no se publican; las diferencias con los pesos originales son de redondeo bfloat16.
- Plantilla de chat: el benchmark usó la plantilla de `Qwen/Qwen2.5-7B-Instruct` en un commit fijo; `chat_template.jinja` en este repo es la guardada con el tokenizador durante el entrenamiento.
- Licencia de datos: el mixto Tulu 3 de OLMo 2 tiene partes ODC-BY y algunas generadas por modelos de terceros cuyos términos aplican a las salidas; revisar antes de cualquier uso que exceda la investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-ta-TN-100k
- Modelo base objetivo: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-ta-lapt-madlad
- Familia base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante B (misma receta): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
