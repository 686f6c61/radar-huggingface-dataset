# dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged

## Resumen

MamayLM-4B-grade5-math-uk-merged es un ajuste fino del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario dunno-mrgrt en el contexto del curso UCU AI 2026 (Homework 4). El objetivo es resolver problemas de matematicas de quinto de primaria en ucraniano, razonando paso a paso y terminando con la linea canonica `Відповідь: <число>`. El modelo se distribuye como pesos de 16 bits fusionados a partir de un adaptador LoRA entrenado con Unsloth y TRL.

La arquitectura subyacente es Gemma 3 de 4B parametros con capacidad multimodal imagen-texto, aunque este ajuste se ha entrenado exclusivamente con datos de texto. El modelo base MamayLM es un ajuste búlgaro de Gemma 3 orientado a instrucciones; sobre el se ha aplicado un SFT con destilacion de soluciones generadas por Qwen3-4B en modo no-thinking.

Es relevante por su enfoque de destilacion con rejection sampling sobre un dataset educativo concreto y por sus resultados medidos en un split de validacion fijo: 0,9608 de exactitud con decodificacion greedy y 0,9706 con self-consistency de 8 muestras, frente al 0,8758 del modelo base. El contexto, el tamaños y los detalles de entrenamiento estan documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 3 (image-text-to-text), ajuste solo de texto |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (entrenamiento en QLoRA 4-bit; pesos publicados en 16 bits) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un transformer denso de la familia Gemma 3 con torre de vision y capacidades de instruccion. El ajuste se realizo con Unsloth y TRL SFT sobre una GPU Kaggle T4, usando QLoRA en 4 bits sobre la base. Dado que la T4 no soporta bfloat16 y Gemma 3 desborda en float16, Unsloth computo en float32. El LoRA tiene r=16, alpha=16, dropout 0, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje, con la torre de vision congelada. Se entrenaron 2 epocas (274 pasos), lr 2e-4, schedule lineal, warmup 10, AdamW de 8 bits, batch efectivo 16 y longitud maxima 1024. La perdida se calculo solo sobre la respuesta del asistente (prompt enmascarado). Tiempo de entrenamiento: 36 minutos; perdida de 0,43 a 0,09. El adaptador se fusiono posteriormente en los pesos base de 16 bits.

Los datos de entrenamiento provienen del split de train del dataset del curso (Kmit Math 5, solo texto) menos un split fijo de validacion de 306 problemas. Las soluciones fueron generadas por Qwen/Qwen3-4B en modo no-thinking con 4 muestras por problema (T=0,7, top_p=0,8, top_k=20). Se aplico rejection sampling: solo se conservaron soluciones cuya respuesta final coincidia con la de referencia, no truncadas, en ucraniano, sin caracteres CJK, con la linea final reescrita al formato canonico y como maximo 2 soluciones distintas por problema (prefiriendo las mas cortas y sin LaTeX). Para los problemas sin ninguna muestra correcta se hizo una pasada de rescate usando las pistas y pasos intermedios del dataset (nunca la respuesta), verificando igualmente el resultado. El conjunto final tiene 2178 ejemplos de 1215 de los 1220 problemas de train. La exactitud del profesor (Qwen3-4B, greedy) en el split de validacion fue de 0,9477.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en ucraniano.
- Resolucion de problemas verbales de matematicas de quinto de primaria (operaciones con enteros, decimales, fracciones, redondeo, simplificacion).
- Formato de salida controlado: termina con la linea `Відповідь: <число>` en formato entero, decimal con punto o fraccion irreducible `a/b`.
- Capacidad multimodal heredada del modelo base Gemma 3 (image-text-to-text), aunque el ajuste se entreno solo con texto y la model card recomienda desactivar imagenes (`limit_mm_per_prompt={"image": 0}`).
- Soporte de self-consistency: la model card reporta resultados con 8 muestras y voto mayoritario.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta capacidad multilingue mas alla del ucraniano.

## Casos de uso

- Evaluacion academica de modelos matematicos en ucraniano: el modelo sirve como referencia para comparar tecnicas de destilacion y rejection sampling sobre un dataset educativo concreto, con un split de validacion fijo y reproducible.
- Generacion de soluciones paso a paso para plataformas educativas: el formato de salida canonico permite parsear automaticamente la respuesta final y mostrarla al alumno junto al razonamiento.
- Correccion automatica de ejercicios de quinto de primaria: integrado en un pipeline que recibe el enunciado y extrae el numero final mediante la linea `Відповідь:`.
- Investigacion en destilacion de modelos: el modelo documenta un flujo completo (profesor Qwen3-4B, rejection sampling, filtrado por respuesta correcta, pasada de rescate) replicable en otros dominios.
- Benchmark de tecnicas de decodificacion: la model card compara greedy CoT frente a self-consistency de 8 muestras, lo que permite usar el modelo para estudiar el impacto del voto mayoritario en tareas de razonamiento.
- Prototipado de asistentes educativos en ucraniano: al ser un modelo de 4B, puede desplegarse en infraestructura modesta para pruebas de concepto de tutoria matematica.
- Generacion de datos sinteticos: las soluciones paso a paso en ucraniano pueden reutilizarse como corpus para entrenar o evaluar otros modelos en el mismo dominio.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un split fijo de 306 problemas de validacion (exact match tras normalizacion) y sobre el 30 % publico del test de Kaggle:

| Modelo | Decodificacion | Validacion | Kaggle publico |
|---|---|---|---|
| Gemma-3-4B-it (base) | greedy CoT | 0,8497 | 0,8464 |
| MamayLM (base) | greedy CoT | 0,8758 | 0,8755 |
| MamayLM (base) | self-consistency, 8 muestras | 0,9510 | 0,9429 |
| Este modelo | greedy CoT (Unsloth, float32, T4) | 0,9673 | no disponible |
| Este modelo | greedy CoT (vLLM, bf16) | 0,9608 | 0,9654 |
| Este modelo | self-consistency, 8 muestras (T=0,7, voto mayoritario) | 0,9706 | 0,9813 |

Los problemas de validacion nunca se usaron en entrenamiento. Las puntuaciones de Kaggle corresponden al 30 % publico del test. La exactitud del profesor Qwen3-4B (greedy) en el split de validacion fue de 0,9477.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB para comodidad. En cuantizacion de 4 bits cabria en torno a 3-4 GB de pesos, aunque la model card no publica variantes cuantizadas.
- GPU recomendadas: A100 o H100 para produccion con vLLM en bf16; RTX 4090 (24 GB) suficiente para inferencia en bf16; la T4 se uso para entrenamiento en float32 pero no soporta bfloat16, lo que limita su uso en inferencia optimizada.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs de 16 GB o mas en bf16; en 8 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: vLLM (recomendado por la model card, con `dtype="bfloat16"` y `limit_mm_per_prompt={"image": 0}`), transformers. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el entrenamiento duro 36 minutos en una T4.
- Nota critica de despliegue: usar bfloat16 (Gemma 3 desborda en float16); parar en los tokens 106 y 1; asegurar un unico `<bos>` al inicio del prompt, ya que vLLM 0.35 anade uno adicional si no se elimina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 4,3B | no disponible | 0,9608 greedy / 0,9706 self-consistency (validacion) | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | 0,8758 greedy / 0,9510 self-consistency (validacion) | gemma | Hugging Face |
| Gemma-3-4B-it | ~4B | no disponible | 0,8497 greedy (validacion) | gemma | Hugging Face |
| Qwen3-4B (profesor) | ~4B | no disponible | 0,9477 greedy (validacion) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: solo matematicas de quinto de primaria en ucraniano; no se ha evaluado en otras tareas ni idiomas.
- Riesgo de alucinacion en enunciados fuera de distribucion o con operaciones no cubiertas por el dataset de entrenamiento.
- La licencia es "gemma", no una licencia de codigo abierto permisiva; el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que deben revisarse antes de produccion.
- El modelo base MamayLM esta orientado a bulgaro; aunque el ajuste es en ucraniano, puede haber interferencias o sesgos heredados del modelo base y de los datos del profesor Qwen3-4B.
- La torre de vision esta congelada y el ajuste es solo de texto; el uso multimodal no esta validado y la model card recomienda desactivar imagenes.
- El entrenamiento se hizo en una unica T4 con QLoRA y 2 epocas; el tamano del dataset (2178 ejemplos) es limitado, lo que aumenta el riesgo de sobreajuste al formato y a los estilos de solucion del profesor.
- El formato de salida es rigido (`Відповідь: <число>`); cambios en el prompt pueden degradar la exactitud.
- Solo 43 descargas y 0 likes en el momento de la ficha; no hay validacion independiente por parte de la comunidad.
- El enlace al repositorio de codigo e informe aparece como placeholder (`<your-github-repo>`) en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged
- Adaptador LoRA: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo e informe: no disponible (placeholder en la model card)
