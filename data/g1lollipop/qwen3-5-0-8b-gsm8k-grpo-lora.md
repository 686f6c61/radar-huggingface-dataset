# G1lollipop/Qwen3.5-0.8B-GSM8K-GRPO-LoRA

## Resumen

Qwen3.5-0.8B-GSM8K-GRPO-LoRA es un adaptador LoRA de rango 8 desarrollado por el usuario G1lollipop sobre el modelo base Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`). El adaptador se ha entrenado en dos fases: primero una fase de SFT con 3.000 soluciones del dataset GSM8K y, a continuacion, 64 actualizaciones de GRPO (un metodo de reinforcement learning), continuando desde el adaptador SFT-3000 que el mismo autor publico en `G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA`. El resultado es un artefacto pequeno de investigacion orientado a la resolucion de problemas matematicos de primaria y secundaria con formato de respuesta estricto.

La relevancia de este adaptador radica en que forma parte de un proyecto comparativo mayor, LLM-Post-Training-Lab, que contrasta SFT, DPO y GRPO sobre una unica GPU de portatil con 8 GB de VRAM. En la division de test oficial de GSM8K, este adaptador resolvio 641 de 1.319 preguntas (48,6 %), frente a las 578 (43,8 %) del adaptador SFT-3000 del que partia. El autor advierte explicitamente de que, al tratarse de una unica ejecucion, esa diferencia de 4,78 puntos porcentuales no permite afirmar significancia estadistica, aunque cinco replicaciones independientes de la misma receta obtuvieron una mejora media de 6,09 puntos sobre SFT-3000 en 2.048 preguntas nuevas.

El tamano del repositorio es de 0,0 GB y el modelo tiene 67 descargas en el momento de la consulta, con 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA de rango 8 sobre Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en BF16 para evaluacion) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT) |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de entrenamiento | SFT sobre 3.000 soluciones GSM8K + 64 actualizaciones de GRPO |
| Dataset | openai/gsm8k |
| Version de librerias | torch 2.11.0, transformers 5.27.1, peft 0.22.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura transformer con 0,8B de parametros. El adaptador es un LoRA de rango 8 entrenado exclusivamente sobre el modelo de texto (no multimodal) y sus nombres de tensores coinciden con `AutoModelForCausalLM`. El tokenizador y la plantilla de chat no se incluyen en el repositorio: se heredan sin cambios del modelo base.

El entrenamiento combina dos fases. La primera es un SFT sobre 3.000 soluciones de GSM8K que produce el adaptador SFT-3000, publicado por separado. La segunda aplica 64 actualizaciones de GRPO (Group Relative Policy Optimization), un metodo de reinforcement learning, partiendo de esos pesos SFT. El adaptador publico E8 step 64 ya contiene la fase SFT y por tanto reemplaza al adaptador SFT-3000; el autor advierte de que no debe cargarse encima de este. El proyecto emplea una GPU RTX 5060 Laptop de 8 GB para el entrenamiento comparativo de SFT, DPO y GRPO.

La innovacion destacable no es arquitectonica sino metodologica: se demuestra que un adaptador con LoRA de rango 8 puede entrenarse con GRPO en hardware de consumo con 8 GB de VRAM, y se cuantifica la ganancia de GRPO sobre SFT en una tarea de razonamiento matematico. El coste observado de GRPO es un 16,7 % mas de tokens generados en la division de desarrollo (192 preguntas) y un 6,1 % mas en el test oficial, es decir, respuestas mas largas.

## Capacidades

- Generacion de texto orientada a la resolucion de problemas matematicos de nivel escolar con razonamiento paso a paso.
- Produccion de un formato de respuesta estricto: la ultima linea debe ser exactamente `#### <numero>`.
- Razonamiento aritmetico multi-paso con una ecuacion corta por paso.
- Generacion en modo no-thinking: la plantilla de chat anade un bloque vacio de etiquetas think, y las puntuaciones publicadas se obtuvieron con `enable_thinking=False`.
- Soporte de generacion determinista (greedy decoding, un beam, max_new_tokens=384).
- Capacidad de inferencia por lotes (batch de 32 con left padding).
- No hay evidencia de soporte de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo; el modelo esta etiquetado solo con el idioma ingles.

## Casos de uso

- Investigacion sobre post-entrenamiento con RL: el adaptador sirve como artefacto de referencia para reproducir la comparativa SFT/DPO/GRPO del proyecto LLM-Post-Training-Lab en una sola GPU de 8 GB.
- Experimentos academicos de metodologia de RLHF/GRPO en modelos pequenos: permite medir la ganancia marginal de GRPO sobre SFT con una receta concreta y una semilla dada, y comparar con las cinco replicaciones publicadas por el autor.
- Prototipado educativo de resolvedores automaticos de problemas aritmeticos: el formato estricto de salida (`#### <numero>`) facilita la evaluacion automatica por extraccion de la ultima linea, lo que resulta util en demos y cuadernos docentes.
- Linea base de comparacion (baseline) para nuevos adaptadores LoRA: los resultados sobre las divisiones de desarrollo (192 y 64 preguntas) y sobre el test oficial permiten comparar rapidamente adaptadores alternativos sobre Qwen3.5-0.8B.
- Pruebas de robustez de extraccion de respuestas en pipelines de evaluacion: como el modelo incumple ocasionalmente el formato, sirve para validar que un evaluador detecta lineas finales invalidas o truncadas por el limite de 384 tokens.
- Estudio del trade-off entre exactitud y longitud de cadena: al generar un 16,7 % mas de tokens que el adaptador SFT, permite analizar el coste computacional de GRPO en despliegues con presupuesto de tokens limitado.
- Validacion de entornos de inferencia (compatibilidad de versiones de torch, transformers y peft, y kernel SDPA frente a kernels optimizados) antes de entrenar adaptadores propios.

## Benchmarks y rendimiento

Los datos publicados se refieren a la division de test oficial de GSM8K (1.319 preguntas) y a divisiones de desarrollo extraidas del fichero de entrenamiento.

| Modelo | Test oficial GSM8K | Basadas en |
|---|---|---|
| Qwen3.5-0.8B-GSM8K-GRPO-LoRA (E8 step 64) | 641/1.319 = 48,6 % | Una ejecucion, descriptivo |
| Qwen3.5-0.8B-GSM8K-SFT-LoRA (SFT-3000) | 578/1.319 = 43,8 % | Linea base del adaptador |
| Receta GRPO replicada (5 ejecuciones) | +6,34 pts de media sobre SFT-3000 (intervalo 95 %: +4,12 a +8,55) | 5 ejecuciones nuevas, no incluyen este adaptador |

| Metrica | Valor |
|---|---|
| Ganancia en test sobre SFT-3000 | +4,78 puntos (147 aciertos, 84 perdidas) |
| Division de desarrollo (192 preguntas) | 93 aciertos frente a 86 de SFT-3000; McNemar exacto p = 0,248 (no significativo) |
| Division de desarrollo (64 preguntas) | datos no disponibles en el extracto |
| Tokens generados en desarrollo | +16,7 % respecto a SFT-3000 |
| Tokens generados en test | +6,1 % respecto a SFT-3000 |
| Truncamientos por limite de 384 tokens | no disponible en el extracto (columna presente en la tabla del autor) |
| Lineas finales validas | no disponible en el extracto (columna presente en la tabla del autor) |

El autor indica que las divisiones de desarrollo se reutilizaron muchas veces durante el proyecto, por lo que sus resultados son exploratorios y no deben compararse con puntuaciones publicadas del test de GSM8K. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

Las condiciones exactas de evaluacion son: prompt sin mensaje de sistema, thinking desactivado, greedy decoding con un beam, max_new_tokens=384, batch de 32 con left padding, pesos BF16 y atencion SDPA sobre una RTX 5060 Laptop. Una respuesta cuenta como correcta solo si su ultima linea es exactamente `#### <numero>` y el numero coincide con la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,8B de parametros; en BF16 el peso ronda 1,6 GB, mas el adaptador LoRA (tamano no disponible). Las activaciones y el KV cache anaden un consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: el autor evaluo sobre una RTX 5060 Laptop. Al tratarse de un modelo de 0,8B, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso iGPU (utilizando llama.cpp con cuantizacion) resulta suficiente; en este caso correctamente llama.cpp y Ollama no estan verificados en la documentacion.
- Cabe en GPU consumer: si, sin cuantizacion adicional en BF16 en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: el autor documenta explicitamente transformers + PEFT (torch 2.11.0, transformers 5.27.1, peft 0.22.0) con `attn_implementation="sdpa"` y `use_kernels=False`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y el uso de PEFT imposibilita cargar el adaptador sin fusionarlo previamente para motores que no soporten adaptadores.
- Latencia y throughput estimados: no disponibles. El autor solo menciona batches de 32 con left padding y un maximo de 384 tokens generados por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1lollipop/Qwen3.5-0.8B-GSM8K-GRPO-LoRA | 0,8B + LoRA r8 | no disponible | 48,6 % (641/1.319) | apache-2.0 | Hugging Face, 67 descargas |
| G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA | 0,8B + LoRA r8 | no disponible | 43,8 % (578/1.319) | apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible en la informacion | apache-2.0 | Hugging Face |

El adaptador SFT-3000 es el unico comparable documentado, y es la linea base del propio autor. No hay datos publicados de otros modelos de 0,8B de la familia Qwen3.5 en la informacion disponible para una comparativa externa.

## Limitaciones y advertencias

- Evidencia estadisticamente debil: la ganancia de este adaptador sobre SFT-3000 proviene de una unica ejecucion (p = 0,248 en 192 preguntas de desarrollo). El propio autor declara que no puede afirmarse significancia y que las cifras son descriptivas.
- Dependencia critica del prompt: las puntuaciones solo son validas con el prompt exacto publicado; cambios en el texto, en el formato de salida o en la plantilla de chat degradan los resultados.
- Sensibilidad a hardware y versiones: otros GPU, tamanos de batch o versiones de librerias pueden cambiar algunas respuestas, segun el autor.
- No es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-0.8B en la revision exacta y aplicar el adaptador encima. Cargarlo sobre el adaptador SFT-3000 corrompe el resultado.
- El tokenizador y la plantilla de chat no estan incluidos en el repositorio; deben tomarse del modelo base.
- Idioma: unicamente ingles (`en`); no se documentan capacidades multilingues.
- Formato fragil: las respuestas solo se consideran validas si la ultima linea es exactamente `#### <numero>`; el riesgo de incumplir el formato no esta cuantificado en el extracto disponible.
- Riesgo de truncamiento: el limite de 384 tokens puede cortar respuestas largas, especialmente porque GRPO incrementa la longitud media un 16,7 %.
- Tangencialidad de aplicacion: es un artefacto de investigacion sobre un dataset reducido (GSM8K), no un modelo verificado para uso productivo; no hay datos de seguridad, sesgos ni evaluaciones fuera de GSM8K.
- Licencia apache-2.0 declarada en el adaptador; las condiciones del modelo base deben respetarse segun su propia licencia.
- No hay soporte documentado de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-GRPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador SFT-3000 del mismo autor: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA
- Repositorio del proyecto: https://github.com/G1lollipop/LLM-Post-Training-Lab
- Dataset: openai/gsm8k (https://huggingface.co/datasets/openai/gsm8k)
- Papers, blogs y demos adicionales: no disponibles
