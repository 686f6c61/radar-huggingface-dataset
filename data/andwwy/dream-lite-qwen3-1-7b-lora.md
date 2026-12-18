# Andwwy/dream-lite-qwen3-1.7b-lora

## Resumen

Dream-Lite es un adaptador LoRA de rango 64 entrenado sobre el modelo base Qwen/Qwen3-1.7B-Base, un transformer de 1.700 millones de parametros. Lo desarrolla el usuario Andwwy y su proposito es mejorar el razonamiento matematico del modelo base mediante un proceso de auto-destilacion: el propio modelo genera problemas matematicos, los resuelve y se entrena para imitar la respuesta de una copia congelada de si mismo que recibe una instruccion de "solucion paso a paso". No se emplearon respuestas correctas durante el entrenamiento.

El adaptador es relevante porque demuestra una mejora medible en el benchmark MATH (de 39,1 a 58,8 en una ejecucion, con una media de 56,3 en 6 semillas) sin datos etiquetados, lo que sugiere una via de bajo coste para mejorar capacidades de razonamiento en modelos pequenos. El modelo esta orientado a generacion de texto en ingles y se distribuye exclusivamente como pesos de adaptador PEFT en formato safetensors, requiriendo el modelo base para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-1.7B-Base) con adaptador LoRA de rango 64 |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 64, alpha 128 sobre proyecciones de atencion y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en precision original junto al modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PEFT adapter_model.safetensors (requiere el modelo base Qwen/Qwen3-1.7B-Base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B-Base, un modelo de tipo completion (no chat) de 1.700 millones de parametros. El LoRA tiene rango 64 y alpha 128, aplicado a las proyecciones de atencion y MLP, con una tasa de aprendizaje de 2e-5. El entrenamiento se realizo con PyTorch y capas LoRA propias, sirviendo el adaptador junto al modelo base sin modificar mediante vLLM.

El metodo de entrenamiento consiste en dos ciclos de "sueno" (dream cycles). En cada ciclo, el modelo actual escribe nuevos problemas matematicos, los responde a partir de un prompt 4-shot plano, y se entrena para igualar (KL forward) la salida de una copia congelada de si mismo que lee la misma respuesta con la instruccion de "solucion paso a paso" en el prompt. El ciclo 2 parte del modelo del ciclo 1; un tercer ciclo empeoro los resultados. La seleccion de checkpoint se realizo con 500 problemas de MATH-train con respuestas, que nunca se usaron para entrenar. Se ejecutaron 6 semillas en Google Cloud Run con una RTX PRO 6000 por ejecucion.

## Capacidades

- Generacion de texto en ingles con formato de problema/solucion.
- Razonamiento matematico con cadenas de pensamiento implicitas (entrenado para imitar respuestas paso a paso sin que la instruccion este en el prompt).
- Resolucion de problemas de los benchmarks MATH y GSM8K.
- Generacion de codigo limitada (evaluada en HumanEval, sin mejora medible).
- Capacidades generales de conocimiento evaluadas en MMLU (ligero descenso de aproximadamente 1 punto).
- No soporta tool calling ni function calling de forma explicita en la informacion disponible.
- No dispone de modo de pensamiento explicito con etiquetas think; el razonamiento paso a paso se induce por entrenamiento, no por instruccion.
- No se reportan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Resolucion de problemas matematicos de nivel escolar y preuniversitario: el adaptador mejora MATH de 39,1 a 58,8 en una ejecucion y mantiene GSM8K en torno a 74,8, por lo que es adecuado para tutoria automatica de ejercicios de algebra, geometria y aritmetica en ingles.
- Generacion de soluciones paso a paso sin instruccion explicita: al estar entrenado para imitar respuestas detalladas, puede integrarse en pipelines donde no se quiere anadir un prompt de "step-by-step" y se desea una respuesta razonada directamente.
- Evaluacion comparativa de metodos de auto-destilacion: el repositorio incluye codigo, logs y resultados de 6 semillas, lo que lo hace util como referencia reproducible para investigadores que estudian self-distillation en modelos pequenos.
- Fine-tuning de bajo coste sobre modelos de 1,7B: al ser un adaptador LoRA de 0,3 GB, permite desplegar mejoras de razonamiento sin duplicar el modelo base, util en entornos con VRAM limitada.
- Experimentacion academica en benchmarks de razonamiento: adecuado para probar hipotesis sobre la relacion entre datos sinteticos auto-generados y mejoras en MATH frente a GSM8K o HumanEval.
- Despliegue en servidores vLLM con LoRA dinamico: el adaptador se sirve junto al modelo base sin modificarlo, lo que permite alternar entre el modelo base y el adaptador en la misma instancia para comparar respuestas en produccion o en A/B testing.
- Generacion de problemas matematicos sinteticos: el propio proceso de entrenamiento implica que el modelo puede generar problemas nuevos, util para ampliar datasets de entrenamiento de matematicas.

## Benchmarks y rendimiento

Resultados publicados en la model card (una respuesta greedy por problema; la instruccion paso a paso no esta en el prompt salvo que se indique):

| Test | Untrained | This adapter | Mean of 6 runs |
|---|---|---|---|
| MATH test (4.500 problemas) | 39,1 | 58,8 | 56,3 (+17,1; rango 95% +15,2 a +19,1) |
| MATH test, modelo sin entrenar con instruccion paso a paso | 43,6 | - | - |
| GSM8K test (1.319) | 73,8 | 74,8 | 75,1 |
| HumanEval (164), pass@1 | 50,0 | 48,8 | 48,9 |
| MMLU (subconjunto de 1.000 preguntas) | 64,4 | 63,2 | 63,4 |

Notas de la model card: la ganancia se concentra en MATH y supera lo que aporta la instruccion paso a paso al modelo sin entrenar; GSM8K y HumanEval no muestran cambios medibles; MMLU baja aproximadamente 1 punto. El adaptador debe usarse sin instruccion paso a paso: con ella, el rendimiento cae a 48,7. El adaptador presentado es el mejor de 6 ejecuciones en validacion; la media a citar para el metodo es 56,3.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B-Base en precision completa (bf16/fp16) requiere aproximadamente 3,4 GB de pesos mas overhead de KV cache; el adaptador LoRA anade una cantidad marginal. Con cuantizacion del modelo base a 8 bits o 4 bits, la VRAM puede reducirse a aproximadamente 2 GB o 1,2 GB respectivamente (estimacion no publicada en la model card).
- GPU recomendadas: el entrenamiento se realizo con una RTX PRO 6000 por ejecucion; para inferencia, cualquier GPU con al menos 6-8 GB de VRAM es suficiente en bf16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que se ejecute el modelo base en bf16 o cuantizado.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=64` (metodo usado por el autor); tambien carga con `peft.PeftModel.from_pretrained`, aunque el autor solo lo probo en vLLM. No se reporta compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda `temperature=0.0`, `max_tokens=2048` y stop en `"\nProblem:"` y `"\nSolution:"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Dream-Lite (Qwen3-1.7B-Base + LoRA) | 1,7B + LoRA r64 | No disponible | 56,3 (media 6 runs) | 75,1 (media) | No disponible | PEFT safetensors |
| Qwen3-1.7B-Base (sin adaptador) | 1,7B | No disponible | 39,1 | 73,8 | No disponible | safetensors |
| Qwen3-1.7B-Base con instruccion paso a paso | 1,7B | No disponible | 43,6 | No disponible | No disponible | safetensors |

No se dispone de datos de otros modelos comparables de 1,7B en la informacion proporcionada; la comparativa se limita al modelo base con y sin instruccion.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; no se reporta soporte multilingue.
- Riesgo de alucinacion en problemas matematicos: aunque mejora MATH, la evaluacion es con respuesta greedy y no se reportan tasas de error por tipo de problema.
- El rendimiento cae a 48,7 si se anade una instruccion paso a paso al prompt; debe usarse sin ella.
- Ligero descenso en MMLU (aproximadamente 1 punto) y en HumanEval (pass@1 de 50,0 a 48,8), lo que indica un posible deterioro de capacidades generales y de codigo.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio del autor.
- El adaptador es el mejor de 6 ejecuciones en validacion; la media del metodo es 56,3, por lo que el resultado de 58,8 no debe tomarse como rendimiento esperado.
- Requiere el modelo base Qwen/Qwen3-1.7B-Base, que es un modelo de completion (no chat), por lo que no esta optimizado para dialogos conversacionales.
- No se reportan datos de contexto maximo, cuantizacion ni latencia; el despliegue en produccion requiere validacion adicional.
- El autor solo probo la inferencia con vLLM; la carga con PEFT no fue verificada en ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/Andwwy/dream-lite-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Codigo, logs y resultados: https://github.com/Andwwy/Dream-Lite
