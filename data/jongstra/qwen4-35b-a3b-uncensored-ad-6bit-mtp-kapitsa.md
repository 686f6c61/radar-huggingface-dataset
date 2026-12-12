# jongstra/Qwen4-35B-A3B-Uncensored-AD-6bit-mtp-kapitsa

## Resumen

Qwen4-35B-A3B-Uncensored-AD-6bit-mtp-kapitsa es un empaquetado de inferencia para Apple silicon del modelo Qwen4-35B-A3B en su variante "uncensored" (abliterada) publicada por AtomicChat. El autor, jongstra, no reentrena ni recuantiza el modelo: toma el paquete MLX AD-6bit de AtomicChat y lo reempaqueta para que el motor Kapitsa 0.2.45 pueda cargarlo, añadiendo además la cabeza MTP (multi-token prediction) de Qwen para decodificación especulativa. El resultado es un checkpoint de aproximadamente 56.800 millones de parámetros totales (arquitectura MoE con unos 3.000 millones activos por token) en cuantización de 6 bits por grupo de 64.

La relevancia del modelo es doble. Por un lado, permite ejecutar un MoE de gran tamaño con contexto muy largo (663.552 tokens según el log del motor) en un Mac con 64 GB de memoria unificada, gracias a una tabla n-gram de 16,6 GB mapeada desde el SSD. Por otro lado, incorpora la edición de rechazo (refusal) de AtomicChat, de modo que el modelo responde a peticiones que el Qwen4-35B-A3B original declina. Es un artefacto muy específico de plataforma: solo funciona con Kapitsa sobre Apple silicon, no con vLLM, llama.cpp ni Ollama.

El repositorio tiene licencia Apache 2.0, pipeline image-text-to-text y formato MLX safetensors. No se han publicado datos de benchmarks propios más allá de un pequeño conjunto de problemas de código, y la propia model card advierte de que la edición de rechazo no fue reevaluada por el autor del repack.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas de las cuales 10 de atención, con cabeza MTP para decodificación especulativa |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | aproximadamente 3.000 millones (variante A3B) |
| Longitud de contexto | 663.552 tokens (según log del motor Kapitsa) |
| Tipos de cuantización | 6 bits grupo 64 (90% de los pesos), 8 bits grupo 64 (10%); tabla n-gram en 6 bits grupo 64; cabeza MTP con expertos en 4 bits y resto en 8 bits, grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (con `ple.safetensors` para la tabla n-gram y `mtp.safetensors` para la cabeza MTP) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas, de las cuales solo 10 son de atención, y aproximadamente 3.000 millones de parámetros activos por token sobre un total de 56.800 millones. El paquete incluye una tabla n-gram (PLE, 160.003.584 filas por 128 dimensiones, cuantizada a 6 bits grupo 64, 16,6 GB) que se mapea desde disco, y una cabeza MTP que permite decodificación especulativa con profundidad 2. Según la model card, la cabeza MTP de Qwen del 8 de diciembre de 2026 genera borradores de unos 2,1 tokens por ciclo en prosa y 2,6 en código (frente a 2,0 y 2,45 con la cabeza del 4 de diciembre).

No hay información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden a Qwen y no se reproducen en esta ficha. La edición "uncensored" es una abliteración realizada por AtomicChat (revisión `e1f36b96`, 5 de diciembre, "scale-1.8"), que modifica cinco tensores respecto al modelo original. El repack de jongstra no recuantiza: 3.023 tensores son idénticos byte a byte a los de AtomicChat, y solo se convierten 80 pesos de inyección de hiperconexión de 8 bits a bf16, se mueve la tabla PLE a un archivo separado y se añade la cabeza MTP. También se parchea la plantilla de chat para sustituir un filtro `sort(attribute='position')` no soportado por el motor de plantillas de Kapitsa.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 663.552 tokens).
- Razonamiento con modo "thinking" activado por defecto (esfuerzo `high`), desactivable mediante `"chat_template_kwargs": {"enable_thinking": false}`.
- Generación de código: resuelve problemas de programación de dificultad media-alta (12 de 25 TACO medium-hard, 4 de 12 LiveCodeBench hard).
- Tool calling / function calling: la model card confirma que se probó una llamada a herramienta cuyo resultado se usa en el turno siguiente.
- Entrada de imagen: el pipeline es image-text-to-text, aunque la model card indica que la entrada de imagen no fue verificada en este repack.
- Decodificación especulativa con cabeza MTP (profundidad 2), que acelera la generación.
- Respuestas a peticiones que el Qwen4-35B-A3B original rechaza, gracias a la edición de rechazo de AtomicChat.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistencia de código en local sobre Apple silicon: el modelo resuelve problemas de programación de nivel medio-alto y puede integrarse en un flujo de trabajo con Kapitsa en un Mac Studio, sin depender de la nube.
- Procesamiento de documentos largos: con 663.552 tokens de contexto, permite analizar libros completos, expedientes o bases de código extensas en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Investigación sobre alineación y edición de rechazo: sirve para estudiar el efecto de la abliteración comparando respuestas con el modelo original, ya que la model card documenta que la edición difiere de la del repositorio GGUF de AtomicChat.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la decodificación especulativa permiten usarlo como agente que consulta herramientas y aplica parches, aunque la latencia debe medirse en el hardware objetivo.
- Prototipado de agentes multi-paso: la combinación de contexto largo, modo thinking y tool calling lo hace adecuado para tareas de razonamiento encadenado en local.
- Evaluación de cuantizaciones: al ser un repack byte-idéntico en 3.023 tensores, permite comparar el rendimiento de la cuantización 6-bit AD frente a otras variantes (4-bit, 8-bit) en el mismo motor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en un Mac con 64 GB, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de velocidad y un pequeño conjunto de problemas de código. No hay resultados de MMLU, HumanEval ni GSM8K.

| Prueba | Resultado |
|---|---|
| TACO medium-hard (1 intento, effort high) | 12 de 25 resueltos |
| LiveCodeBench hard (1 intento, effort high) | 4 de 12 resueltos |
| Total problemas de código | 16 de 37 resueltos (13 respuestas truncadas por límite de tokens) |
| KLD medio (según AtomicChat, no re-medido) | 0,0364 |
| Acuerdo top-1 (según AtomicChat, no re-medido) | 93,64% |

Velocidad en Mac Studio M2 Ultra (GPU de 60 núcleos, 64 GB), Kapitsa 0.2.45, `--slots 1`, generaciones de 700 tokens, temperatura 0,3, thinking desactivado, mediana de tres ejecuciones:

| Build | Prosa | Código | Memoria asignada |
|---|---:|---:|---:|
| Este modelo (6-bit) | 79,1 tok/s | 96,5 tok/s | 31,1 GB |
| nace-ai/Qwen4-35B-A3B-MLX-4bit (no uncensored) | 89,9 tok/s | 101,7 tok/s | 22,0 GB |

## Requisitos de hardware

- Apple silicon con 64 GB de memoria unificada como mínimo recomendado: 29,7 GB de pesos, 32 GB asignados con cuatro slots y 16,6 GB de tabla n-gram mapeada desde el SSD.
- GPU recomendadas: Mac Studio M2 Ultra (60 núcleos de GPU) es el hardware de referencia de las pruebas; no se documentan pruebas en otras GPU.
- No es compatible con GPU NVIDIA ni con CUDA: el formato es MLX y el motor es Kapitsa, exclusivo de Apple silicon.
- Despliegue: exclusivamente mediante Kapitsa 0.2.45 (versiones anteriores no probadas). No funciona con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79,1 tok/s en prosa y 96,5 tok/s en código con un solo slot y thinking desactivado; la decodificación especulativa con MTP añade unos 2,1-2,6 tokens por ciclo.
- El modelo debe descargarse a `~/.cache/kapitsa/models/` para que `kapitsa list` lo detecte; el catálogo de Kapitsa está compilado en el binario, por lo que hay que cargarlo por ruta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B Uncensored AD-6bit MTP) | 56,8B totales, ~3B activos | 663.552 | Apache 2.0 | Apple silicon (Kapitsa) | 6 bits, uncensored, MTP, 79,1 tok/s prosa |
| nace-ai/Qwen4-35B-A3B-MLX-4bit | ~3B activos | no disponible | no disponible | Apple silicon (MLX) | 4 bits, no uncensored, 89,9 tok/s prosa, 22,0 GB |
| jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa | ~3B activos | no disponible | Apache 2.0 | Apple silicon (Kapitsa) | Variante con LoRA Kvark-Sparkle 2.1 fusionada; 22 de 37 problemas resueltos con 18% menos tokens de salida |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit | ~3B activos | no disponible | no disponible | Apple silicon (mlx-vlm) | Modelo base del repack; sin cabeza MTP ni tabla PLE separada |

## Limitaciones y advertencias

- La edición de rechazo (abliteración) no fue evaluada ni reverificada por el autor del repack; la model card lo declara explícitamente y deja la responsabilidad de uso al usuario.
- La edición del paquete no coincide con la del repositorio GGUF de AtomicChat: en los cinco tensores editados comparados, ambas difieren del Qwen4 original en direcciones casi no relacionadas (coseno entre 0,00 y 0,21). AtomicChat reemplazó su edición el 7 y el 11 de diciembre.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo thinking está activado por defecto y puede alargar las respuestas hasta el límite de tokens (13 de 37 respuestas quedaron truncadas en las pruebas de código).
- La entrada de imagen no fue verificada, pese a que el pipeline declarado es image-text-to-text.
- Limitaciones de idioma: no se especifican los idiomas soportados; no hay datos sobre calidad en castellano.
- Dependencia estricta de Kapitsa 0.2.45 y Apple silicon con 64 GB; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- La plantilla de chat fue parcheada manualmente; su comportamiento puede diferir del original en casos límite.
- El control de thinking mediante `"reasoning_effort": "off"` no funciona en Kapitsa 0.2.45; hay que usar `"chat_template_kwargs": {"enable_thinking": false}`.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterado puede incumplir políticas de plataformas o normativa sectorial; conviene revisar el uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongstra/Qwen4-35B-A3B-Uncensored-AD-6bit-mtp-kapitsa
- Modelo base (AtomicChat, MLX AD-6bit): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-6bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con LoRA Sparkle: https://huggingface.co/jongstra/Qwen4-35B-A3B-Uncensored-Sparkle-AD-6bit-mtp-kapitsa
- Motor Kapitsa: https://github.com/nace-ai/kapitsa
- Modelo de referencia 4-bit (nace-ai): https://huggingface.co/nace-ai/Qwen4-35B-A3B-MLX-4bit
- Documentación del repack: `SOURCE_MODEL_CARD.md`, `CHANGES.md` y `conversion_metadata.json` dentro del repositorio
