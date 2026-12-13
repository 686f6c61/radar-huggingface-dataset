# dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora

## Resumen

MamayLM-4B-grade5-math-uk-lora es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo derivado de Gemma 3 de 4B parametros ajustado para instrucciones en ucraniano. El adaptador esta especializado en la resolucion de problemas de matematicas de quinto de primaria (grade-5 math word problems) en ucraniano, generando soluciones paso a paso que terminan con el formato canonico `Відповідь: <число>`. Lo publica el usuario dunno-mrgrt como entrega del Homework 4 del curso UCU AI 2026.

El modelo resuelve un problema muy concreto: mejorar la precision de un modelo generalista de 4B en razonamiento aritmetico escolar en ucraniano mediante destilacion desde un profesor mas capaz (Qwen/Qwen3-4B en modo no-thinking) y ajuste supervisado con rechazo de muestras incorrectas. El resultado es un adaptador pequeno (0,2 GB en el repositorio) que eleva la exactitud en un split de validacion fijo de 0,8758 (base) a 0,9608 con decodificacion greedy, y hasta 0,9706 con self-consistency de 8 muestras.

Es relevante como ejemplo de pipeline de destilacion con filtrado por rejection sampling sobre un modelo pequeno y de licencia permisiva, entrenado en una sola GPU T4 de Kaggle en 36 minutos. No es un modelo de proposito general: es un artefacto de investigacion docente orientado a una tarea acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP del modelo de lenguaje; torre de vision congelada |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base es de 4B; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B; el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | QLoRA 4-bit para el entrenamiento; pesos fusionados en 16-bit (bf16) para vLLM; el adaptador es compatible con PEFT |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); existe un repositorio fusionado en 16-bit para vLLM |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con capacidad multimodal (torre de vision incluida, aunque congelada durante el ajuste). El LoRA tiene rango r=16, alpha=16, dropout 0, y se aplica a todas las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento se realizo con Unsloth + TRL SFT en una Kaggle T4 con QLoRA de 4 bits; dado que la T4 no soporta bfloat16 y Gemma 3 desborda en float16, Unsloth computo en float32. Se entrenaron 2 epocas (274 pasos) con lr 2e-4, schedule lineal, warmup 10, AdamW de 8 bits, batch efectivo 16 y longitud maxima 1024, enmascarando el prompt y calculando la perdida solo sobre la respuesta del asistente. Tiempo de entrenamiento: 36 minutos; perdida de 0,43 a 0,09.

Los datos de entrenamiento son 2.178 ejemplos derivados de 1.215 de los 1.220 problemas del split de train del dataset del curso (Kmit Math 5, solo texto), excluyendo un split de validacion fijo de 306 problemas que nunca se uso para entrenar. Las soluciones fueron generadas por destilacion desde Qwen/Qwen3-4B en modo no-thinking con 4 muestras por problema (T=0,7, top_p=0,8, top_k=20) y filtradas por rejection sampling: solo se conservaron soluciones cuya respuesta final coincide con la referencia, no truncadas, en ucraniano sin caracteres CJK, con la linea final reescrita al formato canonico y como maximo 2 soluciones distintas por problema (prefiriendo las mas cortas y sin LaTeX). Los problemas sin ninguna muestra correcta se re-muestrearon usando las pistas y pasos intermedios del dataset (nunca la respuesta), verificando igualmente el resultado. La exactitud del profesor Qwen3-4B en modo greedy sobre el split de validacion fue de 0,9477.

## Capacidades

- Resolucion paso a paso de problemas de matematicas de quinto de primaria en ucraniano, con verificacion explicita de operaciones (sumas y restas de varios digitos, decimales, redondeo, simplificacion de fracciones).
- Generacion de cadenas de razonamiento (CoT) y salida final en el formato `Відповідь: <число>`, con soporte para enteros, decimales con punto y fracciones irreducibles en forma a/b.
- Razonamiento aritmetico multi-paso con autocorreccion implicita derivada del entrenamiento con soluciones verificadas.
- Capacidad de usar self-consistency (varias muestras y voto mayoritario) para mejorar la exactitud, segun los resultados reportados.
- Soporte multilingue limitado al ucraniano para esta tarea (el modelo base podria tener mas idiomas, pero el adaptador esta entrenado solo en ucraniano).
- No se documenta soporte de tool calling, function calling, agentes ni vision funcional en este adaptador (la torre de vision esta congelada y no se entreno para ella).
- No se documenta modo thinking explicito; las etiquetas think no aparecen en la model card.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el modelo recibe el enunciado y devuelve una solucion paso a paso con la respuesta en formato parseable, lo que permite integrarlo en un corrector que compare la respuesta numerica con la del alumno.
- Generacion de soluciones explicadas para plataformas educativas: dado un problema del dataset Kmit Math 5, el modelo produce una explicacion en ucraniano que puede mostrarse al estudiante tras un intento fallido, con la respuesta final aislada para no revelarla antes de tiempo.
- Evaluacion de modelos pequenos en tareas de razonamiento aritmetico: sirve como referencia de hasta donde llega un modelo de 4B con destilacion y rejection sampling, util para investigadores que comparan tecnicas de ajuste en recursos limitados.
- Pipeline de destilacion reproducible: el codigo y el informe del repositorio de GitHub permiten replicar el proceso (generacion con profesor, filtrado, SFT con Unsloth) sobre otros dominios o idiomas con una sola T4.
- Despliegue de bajo coste en inference: los pesos fusionados en 16-bit permiten servir el modelo con vLLM en bf16 con parada en los token ids 1 y 106, adecuado para entornos con una sola GPU consumer o de gama media.
- Investigacion sobre self-consistency en modelos pequenos: los resultados reportados (0,9608 greedy frente a 0,9706 con 8 muestras) permiten estudiar el coste-beneficio de muestrear varias soluciones y votar la mayoria en tareas aritmeticas.
- Filtrado y curacion de datasets educativos: el esquema de rejection sampling con verificacion de respuesta final y reescritura canonica puede reutilizarse para limpiar otros corpus de problemas matematicos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un split de validacion fijo de 306 problemas (exact match tras normalizacion) y sobre el 30% publico del test de Kaggle:

| Modelo | Decodificacion | Validacion | Kaggle public |
|---|---|---|---|
| Gemma-3-4B-it (base) | greedy CoT | 0,8497 | 0,8464 |
| MamayLM (base) | greedy CoT | 0,8758 | 0,8755 |
| MamayLM (base) | self-consistency, 8 muestras | 0,9510 | 0,9429 |
| Este modelo | greedy CoT (Unsloth, float32, T4) | 0,9673 | no disponible |
| Este modelo | greedy CoT (vLLM, bf16, pesos fusionados) | 0,9608 | 0,9654 |
| Este modelo | self-consistency, 8 muestras (T=0,7, voto mayoritario) | 0,9706 | 0,9813 |

La exactitud del profesor Qwen3-4B en modo greedy sobre el split de validacion fue de 0,9477. No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 4B parametros; en bf16 requiere aproximadamente 8-9 GB de VRAM (pesos) mas overhead de cache KV, por lo que en la practica se recomienda 12-16 GB. En cuantizacion 4-bit cabria en torno a 3-4 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en bf16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o cuantizada.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16 y en GPUs con 8-12 GB usando cuantizacion. El entrenamiento se realizo en una Kaggle T4 (16 GB) con QLoRA 4-bit y computo en float32.
- Opciones de despliegue: vLLM con los pesos fusionados (`dtype="bfloat16"`, stop token ids 1 y 106, un unico `<bos>` al inicio del prompt); PEFT para cargar el adaptador sobre el modelo base; llama.cpp/Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo tardo 36 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B-grade5-math-uk-lora) | 4B (base) + LoRA | No disponible | 0,9608 greedy / 0,9706 self-consistency (validacion) | gemma | Hugging Face (adaptador y fusionado) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 0,8758 greedy / 0,9510 self-consistency (validacion) | gemma | Hugging Face |
| Gemma-3-4B-it (base original) | 4B | No disponible | 0,8497 greedy (validacion) | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | No disponible | 0,9477 greedy (validacion, segun la model card) | Apache 2.0 (segun el modelo original; verificar) | Hugging Face |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio o idioma no esta evaluado y previsiblemente sera pobre.
- Riesgo de alucinacion en pasos intermedios: aunque el rejection sampling filtro soluciones incorrectas, el modelo puede producir razonamientos plausibles con errores aritmeticos en problemas fuera de la distribucion de entrenamiento.
- El dataset de entrenamiento es pequeno (2.178 ejemplos de 1.215 problemas) y proviene de un unico corpus (Kmit Math 5), lo que limita la generalizacion a otros formatos o niveles educativos.
- La licencia es la de Gemma (Gemma Terms of Use), no una licencia de codigo abierto permisiva; el uso comercial esta sujeto a las restricciones y obligaciones de dichos terminos.
- El formato de salida es rigido (`Відповідь: <число>`); cambios en el prompt pueden degradar la adherencia al formato y romper el parseo automatico.
- El entrenamiento se realizo con QLoRA 4-bit y computo en float32 por limitaciones de la T4; los pesos fusionados en bf16 pueden presentar diferencias menores de precision respecto al adaptador original (0,9673 frente a 0,9608 en validacion).
- No se documentan sesgos especificos, evaluaciones de seguridad ni pruebas en produccion; es un artefacto academico sin garantias de robustez.
- El repositorio tiene muy poca traccion (23 descargas, 0 likes) y no hay evidencia de uso independiente que valide los resultados reportados.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora
- Pesos fusionados en 16-bit para vLLM: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Codigo e informe del trabajo: https://github.com/marharytapaduchak/hw4-ai-Ukrainian-School-Math
