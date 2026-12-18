# compactintelligence-ai/Terminus-1-GGUF

## Resumen

Terminus-1-GGUF es la distribucion cuantizada en formato GGUF del modelo Terminus-1, desarrollado por compactintelligence-ai. Se trata de un modelo de lenguaje de ~1.700 millones de parametros disenado especificamente para cubrir ingles y siete idiomas de la India (hindi, bengali, tamil, telugu, marathi, gujarati y kannada), un nicho historicamente mal atendido por los modelos pequenos de proposito general. La version GGUF esta pensada para ejecutarse en hardware de consumo mediante llama.cpp, Ollama y LM Studio.

El modelo deriva del base Spark-X2.5-1.7B y su principal innovacion es un tokenizador redisenado para lenguas indicas: reduce el numero de tokens entre un 24,7 % y un 41,9 % en siete de los ocho idiomas frente al tokenizador original, manteniendo practicamente intacto el rendimiento en ingles (+0,9 %). Esa eficiencia de tokenizacion se traduce directamente en menor consumo de contexto y mayor velocidad efectiva en idiomas indicos.

Con 1.707.657.216 parametros y variantes de cuantizacion que van de 1,22 GB (Q4_0) a 1,94 GB (Q8_0), Terminus-1-GGUF es relevante para despliegues en portatiles, moviles Android y entornos sin GPU, donde un modelo multilingue de calidad para lenguas indicas era hasta ahora dificil de justificar por tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only); detalles de capas no disponibles |
| Parametros totales | 1.707.657.216 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M (por defecto), Q8_0 |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada |
| Licencia | Compact Open Model License v1.0 (uso comercial gratuito por debajo de 1 M USD de ingresos anuales consolidados) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, dimension de atencion, mecanismo de atencion) ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se documenta es que el modelo parte de Spark-X2.5-1.7B y que se ha realizado un trabajo especifico de adaptacion del tokenizador a lenguas indicas, medido con el benchmark Belebele (100 pasajes por idioma).

La mejora de tokenizacion es la innovacion tecnica mas destacable: frente al tokenizador de Spark-X2.5-1.7B, la reduccion de tokens es del 41,9 % en telugu, 34,2 % en tamil, 32,2 % en kannada, 28,7 % en marathi, 28,6 % en bengali, 27,0 % en gujarati y 24,7 % en hindi, con un incremento de solo el 0,9 % en ingles. El modelo tambien incorpora un modo de razonamiento ("thinking high") que aparece en las evaluaciones publicadas, aunque no se detalla su mecanismo de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y siete idiomas indicos.
- Razonamiento explicito mediante modo "thinking" (etiquetas think), con evaluaciones reportadas en modo "thinking high".
- Aritmetica basica y razonamiento de sentido comun verificados en comprobaciones nativas.
- Capacidad multilingue: respuestas nativas en hindi, bengali, tamil, telugu, marathi, gujarati y kannada, no solo traduccion desde ingles.
- Eficiencia de contexto mejorada en lenguas indicas gracias al tokenizador redisenado (hasta un 41,9 % menos de tokens).
- Ejecucion local en CPU y GPU via llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en lenguas indicas: el modelo puede gestionar conversaciones multi-turno en hindi, tamil o telugu con un consumo de contexto reducido gracias al tokenizador optimizado, lo que abarata el coste por consulta en comparacion con modelos que fragmentan estos idiomas en muchos mas tokens.
- Asistentes offline en dispositivos Android: la variante Q4_K_M (1,30 GB) es la variante por defecto de la aplicacion Android del proyecto y cabe en la memoria de un movil de gama media, permitiendo un asistente multilingue sin conexion.
- Traduccion y resumen local en portatiles sin GPU: con ~22 tok/s de generacion en 4 hilos de CPU Xeon, es viable procesar documentos cortos o correos en idiomas indicos en equipos de oficina sin acelerador grafico.
- Procesamiento de formularios y texto administrativo en India: la reduccion de tokens en lenguas indicas permite procesar documentos largos en marathi, gujarati o bengali dentro de ventanas de contexto mas pequenas, util en entornos con RAM limitada.
- Prototipado de chatbots regionales: para desarrolladores que necesitan validar un producto en varios idiomas indicos sin presupuesto de GPU, la descarga de 1,22 GB (Q4_0) permite iterar rapidamente en local con Ollama.
- Educacion y tutoria basica en lengua materna: el modo de razonamiento y la aritmetica verificada lo hacen adecuado para ejercicios escolares sencillos en el idioma del estudiante, con despliegue en aulas con hardware modesto.
- Generacion de contenido multilingue para medios regionales: redaccion de borradores y resumenes en siete idiomas indicos con un unico modelo de 1,7 B, simplificando el mantenimiento de pipelines editoriales.

## Benchmarks y rendimiento

Resultados reportados en modo "thinking high" (no equiparables en computo a otros modelos, segun el autor):

| Benchmark | Resultado |
|---|---|
| Indic-ARC | 84,0 |
| Indic-MMLU-Pro | 45,6 |
| English MMLU | 65,5 |

Rendimiento en CPU (Q4_K_M, 1,30 GB, `llama-bench`):

| Metrica | Valor |
|---|---|
| Generacion (4 hilos Xeon) | 22,3 ± 0,70 tok/s |
| Procesamiento de prompt | 248 tok/s |

El autor indica que las tres variantes cuantizadas pasaron comprobaciones nativas en CPU (respuestas multilingues, cierre de razonamiento y aritmetica), pero que no se han ejecutado benchmarks completos sobre las versiones cuantizadas. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones cuantizadas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,22 GB para Q4_0, ~1,30 GB para Q4_K_M, ~1,94 GB para Q8_0 (mas overhead del runtime, aproximadamente 0,5-1 GB adicional).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU. Cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB de VRAM o mas, y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (build b10829 o superior, runtime Spark2_5 compatible), Ollama (`ollama run hf.co/compactintelligence-ai/Terminus-1-GGUF:Q4_K_M`), LM Studio (buscar "Terminus 1").
- Latencia y throughput estimados: ~22 tok/s de generacion y 248 tok/s de procesamiento de prompt en 4 hilos de CPU Xeon con Q4_K_M. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indicos | Licencia | Formato |
|---|---|---|---|---|---|
| Terminus-1-GGUF | ~1,7 B | No disponible | 7 + ingles | Compact Open Model License v1.0 (comercial gratis < 1 M USD) | GGUF |
| Spark-X2.5-1.7B (modelo base) | ~1,7 B | No disponible | No especificado | No disponible | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada. La comparacion mas directa posible es con el modelo base Spark-X2.5-1.7B, del que Terminus-1 hereda la arquitectura pero mejora la tokenizacion en lenguas indicas entre un 24,7 % y un 41,9 %.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 1,7 B, la fidelidad factual es limitada; los benchmarks de MMLU (65,5 en ingles) sugieren un conocimiento enciclopedico moderado, insuficiente para tareas de alta precision sin verificacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento en lenguas indicas y el tokenizador ajustado pueden introducir desequilibrios entre idiomas.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada; conviene verificarla antes de disenar aplicaciones con documentos largos.
- Restricciones de licencia: el uso comercial es gratuito solo por debajo de 1 millon de USD de ingresos anuales consolidados; por encima es necesario contactar con el autor (build@compactintelligence.in). No es una licencia open source estandar (Apache, MIT), por lo que hay que revisar los terminos completos.
- Caveat de cuantizacion: los benchmarks publicados corresponden al modelo BF16 en modo "thinking high" y no estan equiparados en computo; las versiones cuantizadas no tienen benchmarks completos, solo comprobaciones nativas.
- Requiere el runtime Spark2_5 de llama.cpp (build b10829 o superior) y preservar la configuracion del modelo suministrada; no se garantiza compatibilidad con versiones anteriores.
- El modelo esta orientado a conversacion y lenguas indicas; su rendimiento en tareas de codigo o matematicas avanzadas no esta documentado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Modelo BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Version MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Version ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Demo en Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Evaluacion completa: https://huggingface.co/compactintelligence-ai/Terminus-1#evaluation
