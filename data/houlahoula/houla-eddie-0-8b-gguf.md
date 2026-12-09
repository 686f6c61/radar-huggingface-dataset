# houlahoula/houla-eddie-0.8b-GGUF

## Resumen

houla-eddie-0.8b es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, orientado a responder preguntas y generar contenido sobre la banda británica de heavy metal Iron Maiden: historia, miembros, discografía, canciones, giras y la escritura de letras originales imitando su estilo. Lo publica el usuario houlahoula como proyecto de fan no oficial, sin vinculación con la banda ni con su representación. El resultado se distribuye en formato GGUF cuantizado Q4_K_M para ejecución local en CPU o GPU de gama baja.

El modelo parte de una arquitectura transformer densa de aproximadamente 752 millones de parámetros (según los pesos en safetensors del modelo base) y una ventana de contexto que el autor configura a 8192 tokens en los ejemplos de despliegue. La innovación técnica más destacable del repositorio no es el ajuste en sí, sino el trabajo sobre la cabeza MTP (Multi-Token Prediction) de Qwen3.5: al fusionar el adaptador LoRA la capa se perdía, y la original predecía peor tras el cambio de estilo, por lo que el autor la reentrenó para decodificación especulativa.

El interés práctico es doble: por un lado, demuestra un flujo completo de ajuste, fusión, cuantización y reparación de una cabeza especulativa sobre un modelo pequeño; por otro, sirve como caso de estudio de los límites de la decodificación especulativa en hardware modesto, donde el autor mide honestamente que la ganancia de velocidad es prácticamente nula (×0,97 a ×1,01) y recomienda prescindir del prompter si no compensa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), con cabeza MTP opcional para decodificación especulativa |
| Parámetros totales | 752.393.024 (según safetensors del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración indicada en los ejemplos de llama-server) |
| Tipos de cuantización | Q4_K_M (modelo principal); Q8_0 (cabeza MTP suelta); Q4_K_M con cabeza Q8_0 integrada (bundle) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen3.5) |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 1,4 GB |
| Ajuste | LoRA, rango 32, 3 épocas, learning rate 0,0002 |
| Modo de razonamiento | Desactivado (la plantilla de chat nunca abre bloque think) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3.5 con 0,8B de parámetros. Sobre él se aplicó un ajuste fino LoRA de rango 32 durante 3 épocas con learning rate 0,0002, tras lo cual el adaptador se fusionó con los pesos base y el conjunto se cuantizó a Q4_K_M. El corpus de entrenamiento consta de 1520 respuestas generadas por un modelo profesor (mistral-small-latest) a partir de una ficha de hechos y una guía de estilo, con la siguiente distribución por categoría: banda 80, miembros 200, álbumes 240, canciones 200, directos 120, composición de canciones 600 y trampas 80. No se emplearon letras reales de la banda: las canciones son textos originales escritos imitando estructura, narrador, temáticas e imaginería.

La innovación técnica del repositorio es el tratamiento de la cabeza MTP de Qwen3.5, una capa auxiliar que predice varios tokens por adelantado para alimentar decodificación especulativa. El autor identifica dos problemas: la fusión del LoRA en transformers elimina esa capa, y la cabeza original, entrenada para predecir el Qwen original, acierta menos tras el cambio de estilo. La solución consiste en congelar el modelo ajustado y reentrenar solo la cabeza con divergencia KL sobre las respuestas del corpus y un learning rate bajo. La aceptación medida en 60 ejemplos reservados (10 597 tokens) sube del 64 % con la cabeza original al 70 % con la reentrenada, en una medición offline que no es directamente comparable con la aceptación observada en llama-server.

## Capacidades

- Generación de texto conversacional en inglés sobre Iron Maiden: biografía de la banda, alineaciones, discografía, canciones y giras.
- Respuesta a preguntas factuales sobre la cronología de álbumes y miembros.
- Explicación del contexto y las historias detrás de las canciones.
- Composición de letras originales en el estilo de la banda (estructura, narrador, temáticas, imaginería), sin reproducir letras reales.
- Manejo de preguntas trampa incluidas explícitamente en el corpus de entrenamiento.
- Generación con decodificación especulativa opcional mediante la cabeza MTP, con verificación por el modelo principal para preservar el texto.
- Modo de razonamiento desactivado de forma deliberada: no emite bloques think.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Asistente de consulta para fans: desplegado con llama.cpp u Ollama, responde preguntas sobre discografía y alineaciones en local sin conexión, adecuado por su tamaño reducido y su contexto de 8192 tokens.
- Generación de letras de homenaje: composición de textos originales en el estilo de heavy metal clásico para proyectos creativos, con la ventaja de que el corpus evita letras reales y reduce el riesgo de reproducción literal.
- Base para un bot de comunidad o foro: integración en un servidor de chat para responder dudas frecuentes sobre la banda, con la advertencia de verificar fechas y track lists.
- Demostración educativa de ajuste fino: ejemplo completo de LoRA, fusión, cuantización GGUF y reparación de cabeza MTP, útil en talleres o documentación técnica sobre pipelines de modelos pequeños.
- Banco de pruebas de decodificación especulativa: el repositorio incluye mediciones reproducibles de tok/s y aceptación que sirven para evaluar si la decodificación especulativa compensa en un hardware concreto.
- Prototipado de asistentes temáticos: plantilla para replicar el flujo con otros dominios (otra banda, un autor, una franquicia) cambiando el corpus del modelo profesor.
- Inferencia en hardware de gama baja: al ocupar alrededor de 1,4 GB en Q4_K_M, puede ejecutarse en equipos sin GPU dedicada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y aceptación de la decodificación especulativa en llama-server, con 12 prompts, decodificación greedy, máximo 400 tokens y `--spec-draft-n-max 3`:

| Variante | tok/s | Aceleración | Borradores | Aceptados | Aceptación | Texto idéntico |
|---|---|---|---|---|---|---|
| baseline | 366,9 | ×1,00 | — | — | — | 12/12 |
| n-gram | 366,6 | ×1,00 | — | — | — | 12/12 |
| MTP original | 317,1 | ×0,86 | 342 | 147 | 43 % | 11/12 |
| MTP reentrenado | 355,8 | ×0,97 | 309 | 159 | 51 % | 11/12 |
| MTP bundle | 369,8 | ×1,01 | 309 | 159 | 51 % | 11/12 |

Medición offline de aceptación en 60 ejemplos reservados (10 597 tokens): cabeza original de Qwen 64 %, cabeza reentrenada 70 %. El autor advierte que esta cifra no es comparable con la aceptación de llama-server, que descarta el resto del borrador al primer fallo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB para el archivo Q4_K_M; la cabeza MTP en Q8_0 añade una fracción adicional. Cabe holgadamente en GPUs consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso inferencia en CPU; el modelo es demasiado pequeño para aprovechar A100 o H100 de forma eficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama y llama.app según la model card; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: 366,9 tok/s en el baseline medido por el autor en llama-server con decodificación greedy; la variante con MTP reentrenado rinde 355,8 tok/s y el bundle 369,8 tok/s, es decir, sin ganancia práctica en ese equipo. El rendimiento depende fuertemente del hardware y debe medirse en cada máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| houla-eddie-0.8b | 752 M | 8192 | Iron Maiden (ajuste LoRA) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-0.8B (base) | 752 M | No disponible en la información | Propósito general | Apache 2.0 | Safetensors, GGUF |
| Mistral Small (profesor del corpus) | No disponible en la información | No disponible en la información | Propósito general | No disponible en la información | No disponible en la información |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo de houla-eddie-0.8b con alternativas; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo pequeño: puede confundir fechas, alineaciones y track lists y afirmarlas con seguridad; es necesario verificar los hechos antes de usarlos.
- Las canciones imitan un estilo; no son letras de la banda y no deben presentarse como tales.
- Riesgo de alucinación factual inherente a un modelo de 0,8B ajustado sobre un corpus sintético de 1520 respuestas.
- Solo inglés: no hay soporte documentado de otros idiomas.
- Modo de razonamiento desactivado, lo que limita tareas que requieran cadena de pensamiento explícita.
- Proyecto de fan no oficial, sin afiliación ni respaldo de Iron Maiden ni de su representación; posibles implicaciones de marca si se usa comercialmente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5.
- La cabeza MTP no aporta aceleración medible en el hardware del autor (×0,97 a ×1,01) y puede degradar el rendimiento (×0,86 con la original); debe medirse antes de adoptarla.
- El bundle MTP puede ser rechazado por herramientas que no reconocen cabezas MTP.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/houlahoula/houla-eddie-0.8b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
