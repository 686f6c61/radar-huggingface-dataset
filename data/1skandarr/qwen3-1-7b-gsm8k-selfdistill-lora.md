# 1skandarr/qwen3-1.7b-gsm8k-selfdistill-lora

## Resumen

El modelo `1skandarr/qwen3-1.7b-gsm8k-selfdistill-lora` es un adaptador LoRA (con entrenamiento en QLoRA de 4 bits) sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario 1skandarr en el marco de un proyecto de curso (ZA-4309) de la Universiti Brunei Darussalam. Su objetivo es explorar la auto-destilación: el adaptador se entrena exclusivamente con respuestas correctas que el propio modelo base generó sobre preguntas de entrenamiento de GSM8K, en lugar de usar las soluciones de referencia del dataset.

Se trata de un adaptador de bajo rango (r=16, alpha=32, dropout 0.05) aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del transformer de Qwen3-1.7B, cargado en cuantización NF4 de 4 bits con cómputo en fp16. El resultado experimental principal es que la auto-destilación mantiene la precisión del modelo base (81% frente a 82% en GSM8K; 82.8% frente a 84.0% en MATH-500 niveles 1-3), mientras que el entrenamiento con soluciones de referencia de GSM8K degradaba notablemente el rendimiento.

Su relevancia es metodológica más que de rendimiento: sirve como evidencia empírica de que la auto-destilación con respuestas propias correctas es una estrategia estable para adaptar modelos pequeños de razonamiento matemático sin colapso de formato ni pérdida acusada de precisión. No obstante, el repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que los pesos del adaptador podrían no estar subidos o ser de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | No disponible (modelo base Qwen3-1.7B; el adaptador LoRA r=16 no reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 (bitsandbytes) con cómputo fp16; el adaptador LoRA se aplica sobre esa base cuantizada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado desde Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7 mil millones de parámetros. El entrenamiento se realizó con QLoRA: el modelo base se cargó en cuantización NF4 de 4 bits con `bitsandbytes` y cómputo en fp16, y se entrenó un adaptador LoRA de rango 16, alpha 32 y dropout 0.05 sobre las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`).

La innovación metodológica es la auto-destilación. El modelo base (en 4 bits, con el modo de razonamiento desactivado) respondió a 1.000 preguntas aleatorias de entrenamiento de GSM8K (shuffle seed 0); de ellas, 823 respuestas correctas y completas se conservaron como objetivos de entrenamiento. La pérdida se calculó únicamente sobre los tokens de la respuesta (los tokens del prompt se enmascararon con -100). Hiperparámetros: 1 época, 51 pasos de optimizador, AdamW con lr 2e-4, micro-batch 4 × 4 de acumulación de gradiente (lote efectivo 16), 10 pasos de warmup, decaimiento lineal y grad clip 1.0. El autor indica que todas las evaluaciones se realizaron con el modo de razonamiento desactivado (`enable_thinking=False`).

## Capacidades

- Generación de texto y razonamiento matemático paso a paso sobre problemas de aritmética de nivel escolar (GSM8K) y problemas de nivel 1-3 de MATH-500.
- Formato de respuesta con razonamiento explícito y respuesta final en `\boxed{}`.
- Uso con el modo de razonamiento de Qwen3 desactivado (`enable_thinking=False`), que es la configuración bajo la cual fue entrenado y evaluada.
- Compatible con la plantilla de chat de Qwen3 (`apply_chat_template`) con `add_generation_prompt=True`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas en la información disponible.
- El adaptador está diseñado para aplicarse sobre el modelo base cuantizado en 4 bits NF4; no se documenta su comportamiento sobre el modelo base en fp16 o bf16.

## Casos de uso

- Investigación educativa sobre auto-destilación: reproducir el experimento de entrenar un LoRA únicamente con respuestas correctas generadas por el propio modelo base sobre GSM8K y compararlo con el entrenamiento sobre soluciones de referencia, tal como hace el proyecto ZA-4309.
- Evaluación de estabilidad de formato en modelos pequeños: usar el adaptador como referencia de que el ajuste fino sobre respuestas propias no degrada la estructura de razonamiento paso a paso ni la precisión, a diferencia del ajuste sobre soluciones de referencia.
- Prototipado de tutores matemáticos de bajo coste: el modelo base de 1.7B en 4-bit NF4 cabe en GPU de consumo y el adaptador añade un ajuste específico para problemas aritméticos de nivel escolar, útil en entornos con recursos limitados.
- Experimentos de cuantización y PEFT: servir como caso de estudio de integración `transformers` + `bitsandbytes` + `peft` con `PeftModel.from_pretrained` sobre una base cuantizada en 4 bits.
- Comparación de estrategias de datos sintéticos: usar el adaptador como línea base frente a otros adaptadores del mismo autor (por ejemplo `qwen3-1.7b-gsm8k-answers-lora`) para medir el efecto de la fuente de datos de entrenamiento.
- Docencia y trabajos de fin de curso en PLN: ejemplo reproducible de pipeline completo de QLoRA con dataset público (openai/gsm8k) y evaluación en GSM8K y MATH-500.

## Benchmarks y rendimiento

Resultados publicados por el autor (modo de razonamiento desactivado, base en 4 bits):

| Benchmark | Base 4-bit | + este LoRA |
|---|---|---|
| GSM8K test, primeros 100 problemas | 82% | 81% |
| MATH-500, niveles 1-3 (238 problemas) | 84.0% | 82.8% |

El autor señala que la auto-destilación mantuvo la precisión aproximadamente al nivel del modelo base, a diferencia del entrenamiento con soluciones de referencia de GSM8K (`qwen3-1.7b-gsm8k-answers-lora`), que produjo respuestas telegráficas y una caída acusada de precisión. No se publican más benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en 4-bit NF4 requiere aproximadamente 1-2 GB de VRAM para los pesos, más overhead de activaciones y caché KV; el adaptador LoRA añade una cantidad despreciable. No se proporciona una cifra oficial en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería poder ejecutar la configuración 4-bit documentada; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo base en 4 bits; no confirmado por el autor.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `bitsandbytes` (NF4) + `peft` (`PeftModel.from_pretrained`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1skandarr/qwen3-1.7b-gsm8k-selfdistill-lora | Base 1.7B + LoRA r=16 | No disponible | GSM8K 81%, MATH-500 (niveles 1-3) 82.8% | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| 1skandarr/qwen3-1.7b-gsm8k-answers-lora | Base 1.7B + LoRA | No disponible | Caída acusada de precisión según el autor (sin cifras publicadas) | No disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en la información | GSM8K 82%, MATH-500 (niveles 1-3) 84.0% (en 4-bit, thinking off) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base: la precisión es ligeramente inferior (81% frente a 82% en GSM8K; 82.8% frente a 84.0% en MATH-500). Su valor es metodológico, no de rendimiento.
- Entrenado y evaluado únicamente con el modo de razonamiento desactivado (`enable_thinking=False`); no hay datos sobre su comportamiento con el modo de razonamiento activado.
- Entrenado con solo 823 respuestas correctas de 1.000 preguntas de GSM8K en 1 época y 51 pasos de optimizador: el ajuste es muy limitado y específico de aritmética escolar.
- Riesgo de alucinación y de sesgos: no evaluado ni documentado en la información disponible.
- Idiomas soportados: no documentados; el entrenamiento se realizó con el dataset GSM8K, mayoritariamente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3-1.7B, cuya licencia debe verificarse por separado.
- El repositorio reporta 0 descargas, 0 likes y tamaño 0.0 GB; conviene verificar que los pesos del adaptador estén efectivamente disponibles antes de usarlo en producción.
- Es un proyecto de curso académico sin mantenimiento documentado ni garantías de soporte.
- Para producción en tareas matemáticas generales, el modelo base sin adaptador ofrece mejor precisión según los propios datos del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/1skandarr/qwen3-1.7b-gsm8k-selfdistill-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Adaptador comparativo mencionado por el autor: `qwen3-1.7b-gsm8k-answers-lora` (referenciado en la model card; URL no disponible en la información proporcionada)
