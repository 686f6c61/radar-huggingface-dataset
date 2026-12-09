# lackonendes/PAW-27B-GGUF

## Resumen

PAW-27B es una cuantización GGUF del modelo Qwen/Qwen3.8-27B publicada por el usuario lackonendes bajo el identificador `lackonendes/PAW-27B-GGUF`. Su particularidad es que no emplea el formato de cuantización estándar de llama.cpp, sino un códec de cuantización trellis propietario denominado PAW (`paw-dense`), que comprime el modelo base a aproximadamente 2,17 bits por peso y produce un archivo de 7,814 GB. El objetivo declarado es ejecutar un modelo de 27B con ventana de contexto de 256k en una única GPU de 24 GB, en concreto una RTX 3090, a velocidades de entre 38 y 78 tokens por segundo.

El modelo resuelve el problema clásico de la cuantización agresiva: a 2 bits por peso, las cuantizaciones convencionales degradan de forma notable el razonamiento y la generación de código. El autor presenta comparativas frente a dos GGUF IQ2XXS de la misma familia (Unsloth y AtomicChat) en las que PAW-27B obtiene mejores resultados en MMLU-Pro, HumanEval+, MBPP+ e IFBench estricto con un tamaño de archivo intermedio. Es relevante ahora porque demuestra que formatos de cuantización alternativos pueden superar el estado del arte de llama.cpp en el régimen de 2 bits, a costa de requerir un fork específico del motor de inferencia.

La arquitectura subyacente es la del modelo base Qwen3.8-27B, que no se detalla en la información disponible. El repositorio tiene 515 descargas y 1 like, y fue creado el 30 de agosto de 2026 y actualizado el 22 de octubre de 2026. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `paw-dense` (formato trellis PAW sobre el transformer del modelo base Qwen3.8-27B) |
| Parametros totales | 5.616.706.048 (según safetensors del repo); el nombre comercial indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ~2,17 bits por peso (trellis-coded, formato PAW); KV cache en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato PAW, no estándar; requiere el fork `llama-paw`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.8-27B más allá de su carácter de transformer conversacional. Lo que sí se documenta es el proceso de cuantización: PAW aplica un códec trellis que codifica los pesos en una rejilla con memoria de estado, lo que permite representar cada peso con aproximadamente 2,17 bits manteniendo una fidelidad superior a la de los esquemas de cuantización por bloques tipo IQ2XXS. El resultado es un único archivo GGUF de 7,814 GB con arquitectura declarada `paw-dense`.

No se especifican en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ni innovaciones de entrenamiento propias. La única innovación técnica documentada es la del códec de cuantización y su integración con decodificación especulativa mediante la cabeza MTP (multi-token prediction) del propio modelo padre, invocada con `--spec-type draft-mtp`, que eleva el rendimiento de 22,7 a 78,4 tok/s de forma sin pérdida. El autor también documenta que `-ub 2048` es un techo duro con `-c 262144` y que `-fa on` es obligatorio para que el KV en q8_0 sea viable.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Razonamiento explícito mediante modo thinking con etiquetas think, con presupuesto configurable (`--reasoning-budget 2048`).
- Generación de código: 87,2% en HumanEval+ y 75,9% en MBPP+ según las mediciones del autor.
- Razonamiento matemático: 94% en GSM8K (100 ítems) según las mediciones del autor.
- Conocimiento general y razonamiento complejo: 58,6% en MMLU-Pro (500 ítems).
- Seguimiento de instrucciones: 23,44% en IFBench-64 en modo estricto (sentinela de 64 ítems, no el benchmark completo).
- Uso en agentes y tool calling: soportado, pero con la limitación documentada de que el modelo entra en bucle si se preserva el razonamiento entre turnos.
- Decodificación especulativa sin pérdida mediante la cabeza MTP del modelo padre.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en una sola GPU de consumo: con 87,2% en HumanEval+ y 75,9% en MBPP+, el modelo es adecuado para autocompletado y generación de funciones en un equipo con RTX 3090, sin necesidad de infraestructura multi-GPU. La decodificación especulativa MTP mantiene 47,8 tok/s incluso con 191k tokens de contexto de código.
- Análisis de repositorios completos: la ventana de 262.144 tokens permite cargar varios archivos de un proyecto y responder preguntas cruzadas sobre ellos. El autor midió velocidad a 191k de contexto, lo que confirma viabilidad operativa en ese régimen, aunque la calidad en contexto largo no está medida.
- Atención al cliente con historial extenso: conversaciones multi-turno largas caben en la ventana de contexto, y el KV cache en q8_0 mantiene el consumo de memoria controlado en 24 GB. Requiere descartar el razonamiento del historial para evitar bucles.
- Razonamiento matemático y resolución de problemas: el 94% en GSM8K lo sitúa como opción para tutoría o verificación de cálculos, con modo thinking acotado a 2048 tokens para evitar respuestas vacías.
- Prototipado de agentes con tool calling: el modelo soporta function calling, pero el despliegue debe configurarse con `--no-reasoning-preserve` y con el cliente sin devolver `reasoning_content`, según las instrucciones del autor.
- Inferencia en entornos con restricciones de memoria: 7,814 GB de pesos más KV cache cuantizado permiten desplegar un modelo de 27B en una única GPU de 24 GB, útil en laboratorios o estaciones de trabajo sin clúster.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye mediciones reproducibles frente a IQ2XXS de Unsloth y AtomicChat, lo que lo convierte en referencia para investigar el impacto de esquemas trellis frente a block-wise en el régimen de 2 bits.

## Benchmarks y rendimiento

| Benchmark | PAW-27B | Unsloth IQ2XXS | AtomicChat AD-IQ2XXS |
|---|---:|---:|---:|
| Tamano del archivo | 7,814 GB | 7,266 GB | 8,977 GB |
| MMLU-Pro (500) | 58,6% | 46,2% | 53,0% |
| GSM8K (100) | 94% | 93% | 94% |
| HumanEval+ | 87,2% | 84,1% | 73,8% |
| MBPP+ | 75,9% | 72,8% | 71,7% |
| IFBench-64 strict | 23,44% | 14,06% | 20,31% |

Datos de velocidad declarados por el autor: 78,4 tok/s en contexto corto y 47,8 tok/s con 191k tokens de contexto de código, ambos con decodificación especulativa MTP. Sin MTP, 22,7 tok/s. El autor advierte explícitamente que estas son comparaciones entre pares, no cifras de retención respecto al modelo sin cuantizar: no existe denominador publicado para HumanEval, MBPP ni GSM8K del Qwen3.8-27B original. Las referencias oficiales que sí existen para el padre son IFBench (79,5) y LiveCodeBench v6 (90,3); el IFBench de esta ficha es un sentinela de 64 ítems, no el benchmark de 300 ítems, por lo que no es comparable con el 79,5 oficial.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,814 GB para los pesos; el resto hasta 24 GB queda para KV cache en q8_0 y buffers. Cabe en una RTX 3090 (24 GB) con contexto de 262.144 tokens según el autor.
- GPU recomendadas: RTX 3090 es la referencia medida. Por capacidad de memoria, también serían viables RTX 4090 (24 GB), A100 (40/80 GB), H100 y L40S, aunque no hay mediciones publicadas en esas tarjetas.
- GPU de consumo: sí, en tarjetas de 24 GB. En tarjetas de 16 GB o menos no se ha documentado su funcionamiento con contexto completo.
- Motor de despliegue: obligatorio el fork `llama-paw` de llama.cpp. El llama.cpp estándar no puede leer el formato PAW. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Configuración de serving: `--spec-type draft-mtp` para decodificación especulativa, `-ub 2048` como techo duro con `-c 262144`, `-fa on` obligatorio para KV en q8_0, `--no-reasoning-preserve` para uso con agentes y `--reasoning-budget 2048` en lugar de `-1`.
- Latencia y throughput: 78,4 tok/s en contexto corto, 47,8 tok/s a 191k tokens de contexto de código, 22,7 tok/s sin decodificación especulativa. No se documentan latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PAW-27B | 27B (nominal) | 262.144 | 58,6% | 87,2% | Apache 2.0 | GGUF, requiere `llama-paw` |
| Unsloth IQ2XXS (Qwen3.8-27B) | 27B (nominal) | no disponible | 46,2% | 84,1% | Apache 2.0 (heredada) | GGUF, llama.cpp estándar |
| AtomicChat AD-IQ2XXS (Qwen3.8-27B) | 27B (nominal) | no disponible | 53,0% | 73,8% | Apache 2.0 (heredada) | GGUF, llama.cpp estándar |

La comparativa se limita a las tres cuantizaciones del mismo modelo base documentadas por el autor. No se dispone de datos de benchmarks para el Qwen3.8-27B sin cuantizar en HumanEval, MBPP ni GSM8K, ni de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Bucles en clientes de agentes: el modelo copia literalmente su bloque think previo y repite la acción elegida. Es obligatorio servir con `--no-reasoning-preserve` y configurar el cliente para que no devuelva `reasoning_content`.
- Respuestas vacías con razonamiento ilimitado: con `--reasoning-budget -1` el modelo devuelve respuestas vacías. Hay que usar `--reasoning-budget 2048`.
- Defecto de copia de glifos raros: el modelo no puede emitir el carácter `➞` (U+279E) y aborta la generación ante prompts que lo contengan; en el fork el servidor devuelve HTTP 500. Ocho prompts de HumanEval contienen ese carácter y el fallo se reproduce de forma determinista con decodificación greedy. Es un defecto del modelo, no del harness, y las tareas afectadas se puntúan como fallos en los resultados reportados.
- Ausencia de denominador del modelo padre en HumanEval, MBPP y GSM8K: las cifras son comparaciones entre cuantizaciones, no porcentajes de retención.
- IFBench medido con un sentinela de 64 ítems, no con el benchmark completo de 300 ítems; no es comparable con el 79,5 oficial de Qwen.
- Calidad en contexto largo no medida: solo se midieron velocidad y huella de memoria entre 191k y 256k tokens.
- Compatibilidad restringida: no funciona con llama.cpp estándar, solo con el fork `llama-paw`, lo que limita el ecosistema de herramientas disponibles.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a una cuantización de 2,17 bits por peso.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del fork `llama-paw` debe evaluarse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lackonendes/PAW-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork del motor de inferencia: https://github.com/irawanw/llama-paw
- Documentación de serving del autor: SERVING.md (referenciado en el repositorio de Hugging Face)
- Perfil del autor en X: https://x.com/nawariokra
- Apoyo al autor: https://ko-fi.com/F4P3296XP7
