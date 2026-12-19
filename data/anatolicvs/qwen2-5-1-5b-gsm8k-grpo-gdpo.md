# anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo

## Resumen

El repositorio `anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo` contiene dos modelos derivados de `Qwen/Qwen2.5-1.5B-Instruct`, entrenados con aprendizaje por refuerzo sobre el conjunto de datos GSM8K para resolver problemas aritmeticos de varios pasos. El autor, `anatolicvs`, reproduce el ejemplo de GSM8K del proyecto NVlabs/GDPO (paper arXiv 2601.05242) comparando dos algoritmos de optimizacion de politica: GRPO y GDPO. Ambos modelos parten del mismo checkpoint base y usan los mismos datos, cambiando unicamente la forma de combinar tres recompensas binarias (respuesta correcta, respuesta entera y formato de salida).

El repositorio expone dos subcarpetas (`grpo/` y `gdpo/`), cada una con su propio modelo. El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parametros con ventana de contexto de 32.768 tokens, licencia Apache-2.0 y soporte de chat. El interes de esta publicacion es metodologico: sirve como referencia reproducible para evaluar como GDPO (normalizacion por recompensa antes de agregar) se compara con GRPO (suma de recompensas y normalizacion posterior) en un escenario de recompensas multiples.

El resultado principal es que, con tres recompensas binarias y una sola ejecucion por metodo, las diferencias en precision entre GRPO y GDPO no son estadisticamente significativas (0,725 frente a 0,723 en correccion, p = 0,89 por McNemar exacto). La mejora respecto al modelo base si es grande: de 0,567 a ~0,724 en correccion y de 0,202 a ~0,99 en adherencia al formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1,5B parametros con atencion por ventana deslizante, RoPE y mecanismos estandar de Qwen2.5. No se introduce ninguna modificacion estructural; el entrenamiento es un ajuste fino por refuerzo (RLHF-style) sobre el checkpoint instruct.

El entrenamiento usa el fork `trl-GDPO` de TRL 0.18 y las recetas `grpo_gsm8k` y `gdpo_gsm8k` sin cambios, diferenciandose solo en `apply_gdpo: True`. Los datos son `openai/gsm8k` (config `main`, revision `740312a`), 7.473 preguntas de entrenamiento durante 1 epoch. Se generan 16 respuestas por pregunta, con tasa de aprendizaje 5e-6 con decaimiento coseno, hasta 1024 tokens nuevos por respuesta y semilla 42. El hardware fueron 4 GPU NVIDIA L40S, con 2 h 14 min por metodo y 233 pasos de optimizador.

Las tres recompensas son binarias: acierto de la respuesta, que la respuesta sea un entero y que el formato sea correcto con etiquetas think y etiquetas answer. GRPO suma las tres recompensas y normaliza la suma dentro de cada grupo de 16 respuestas. GDPO normaliza cada recompensa dentro del grupo, las suma y despues normaliza sobre el lote completo. El `generation_config.json` del repositorio incluye dos tokens de fin (`<|im_end|>` y `<|endoftext|>`) porque el script de entrenamiento solo guardo `<|im_end|>` y el modelo GDPO termina el 68 % de sus respuestas greedy con `<|endoftext|>`.

## Capacidades

- Generacion de texto en ingles con formato de chat (heredado de Qwen2.5-1.5B-Instruct).
- Razonamiento aritmetico de varios pasos orientado a problemas tipo GSM8K.
- Produccion de respuestas con estructura explicita: etiquetas think para el razonamiento interno y etiquetas answer para la respuesta final.
- Formato de respuesta verificado: 99,2 % (GRPO) y 99,5 % (GDPO) de adherencia al formato en el conjunto de test.
- Capacidad de respuesta entera: 97,4 % (GRPO) y 98,1 % (GDPO) de respuestas con un entero identificable.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio aritmetico.
- Capacidades multilingues: solo ingles declarado.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL: el repositorio sirve como banco de pruebas reproducible para comparar GRPO y GDPO bajo condiciones identicas (mismo base, mismos datos, misma semilla), util para investigadores que quieran replicar o extender el experimento.
- Generacion de soluciones aritmeticas con formato estructurado: el modelo produce respuestas con etiquetas think y answer, lo que facilita el parseo automatico en pipelines de evaluacion de matematicas.
- Educacion y tutoria de matematicas basicas: para problemas de aritmetica de varios pasos en ingles, el modelo muestra un razonamiento intermedio parseable y una respuesta final aislada.
- Generacion de datos sinteticos de razonamiento: las salidas con etiquetas think y answer son utiles para construir datasets de entrenamiento o para destilar razonamiento en modelos mas pequenos.
- Clasificacion y extraccion de respuestas numericas: el 97-98 % de respuestas enteras permite usar el modelo como extractor fiable de resultados numericos en tareas de evaluacion.
- Estudio de recompensas multiples: el codigo y las recetas permiten cambiar el numero o tipo de recompensas para investigar su efecto en la politica resultante.
- Demostracion tecnica de GDPO: el notebook interactivo del autor explica ambos metodos, lo que lo hace adecuado como material docente o de formacion.

## Benchmarks y rendimiento

Resultados en el conjunto de test de GSM8K (1.319 preguntas), decodificacion greedy, con ambos tokens de fin. Intervalos normales al 95 %.

| Modelo | Correccion | Entero | Formato |
|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 0,567 [0,540; 0,594] | 0,789 [0,766; 0,811] | 0,202 [0,181; 0,224] |
| GRPO | 0,725 [0,701; 0,749] | 0,974 [0,965; 0,982] | 0,992 [0,987; 0,997] |
| GDPO | 0,723 [0,698; 0,747] | 0,981 [0,974; 0,988] | 0,995 [0,991; 0,999] |

Diferencia pareada GDPO menos GRPO en correccion: -0,002 [-0,024; +0,019], McNemar exacto p = 0,89. Segun el autor, con tres recompensas binarias en esta tarea los dos metodos no difieren; se trata de una unica ejecucion por metodo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo de 1,5B parametros en precision completa (fp16/bf16) ocupa aproximadamente 3 GB de pesos, y las cuantizaciones de 8 y 4 bits lo reducen por debajo de 2 GB.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizo en 4 x NVIDIA L40S, pero para inferencia no se indica hardware concreto.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,5B), aunque no se documentan mediciones concretas.
- Opciones de despliegue: `transformers` (con `AutoModelForCausalLM` y `AutoTokenizer`, indicando el subdirectorio `grpo` o `gdpo`) y `vLLM`. Para vLLM, el autor advierte que no lee subcarpetas: hay que descargar primero con `hf download ... --include "gdpo/*"` y servir `m/gdpo`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (correccion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | 0,567 | Apache-2.0 | Hugging Face |
| qwen2.5-1.5b-gsm8k-grpo (GRPO) | 1,5B | 32.768 | 0,725 | Apache-2.0 | Hugging Face (subcarpeta `grpo/`) |
| qwen2.5-1.5b-gsm8k-gdpo (GDPO) | 1,5B | 32.768 | 0,723 | Apache-2.0 | Hugging Face (subcarpeta `gdpo/`) |

No se han publicado en la informacion disponible comparaciones con otros modelos de la misma categoria (por ejemplo, otros 1,5B ajustados en GSM8K). Las cifras de la tabla provienen del propio autor y estan medidas en el mismo entorno.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se cuantifica, pero el modelo esta ajustado especificamente para GSM8K; fuera de ese dominio no hay garantia de calidad.
- Limitacion de idioma: solo ingles declarado; el comportamiento en castellano no esta evaluado.
- Limitacion de dominio: el ajuste por refuerzo se limita a problemas aritmeticos de GSM8K; la correccion cae a ~0,72 en ese dominio y no hay datos en otros.
- Restricciones de licencia: Apache-2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios. Los datos de entrenamiento (GSM8K) tienen licencia MIT.
- Caveat de produccion: el `generation_config.json` debe incluir los dos tokens de fin (`<|im_end|>` y `<|endoftext|>`); con solo `<|im_end|>`, el modelo GDPO puede seguir generando hasta el limite de tokens en el 68 % de las respuestas greedy.
- Caveat de despliegue: vLLM no lee subcarpetas del repositorio; hay que descargar el subdirectorio correspondiente antes de servir.
- Caveat estadistico: la comparacion GRPO frente a GDPO se basa en una unica ejecucion por metodo y no muestra diferencias significativas; no debe interpretarse como superioridad de uno sobre otro.
- No se documenta soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper GDPO (arXiv 2601.05242): https://arxiv.org/abs/2601.05242
- Repositorio NVlabs/GDPO: https://github.com/NVlabs/GDPO/tree/4ad86b4fbfc5db594f3a2750ff9c39fdc8ee6115
- Repositorio del autor con scripts y tests: https://github.com/anatolicvs/intelligentmachinevision (carpeta `reinforcement_learning/gdpo/`)
- Notebook interactivo explicativo: `interactive_math/post_training/09_gdpo_multi_reward.py` (en el repositorio del autor)
