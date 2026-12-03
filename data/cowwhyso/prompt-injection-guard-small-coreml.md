# cowWhySo/prompt-injection-guard-small-coreml

## Resumen

Prompt Injection Guard (small, 141M) en formato CoreML es una conversión no oficial del clasificador Horizon-Labs/prompt-injection-guard-small, un modelo de la familia ModernBERT de 141 millones de parámetros entrenado para detectar intentos de prompt injection y jailbreak. El modelo original lo desarrolla Horizon Labs y está pensado para dos escenarios: mensajes de usuario que intentan manipular al asistente y contenido no confiable que un agente lee (páginas web, correos, documentos, salidas de herramientas). Esta versión la publica el usuario cowWhySo como paquete CoreML listo para ejecutarse en Apple Silicon.

La relevancia de esta conversión es puramente de despliegue: empaqueta los pesos originales en `.mlpackage` para que el clasificador corra en el Neural Engine, la GPU o la CPU de un Mac o un dispositivo iOS, con latencias de milisegundos y sin depender de Python en producción. El modelo base es Apache-2.0 y la conversión conserva la misma licencia.

Se trata de un clasificador de texto (no generativo) con ventana de hasta 2.048 tokens, varias longitudes de entrada precompiladas (`len128` a `len2048`) y una única salida: la probabilidad de la etiqueta `INJECTION`. No es un modelo de propósito general ni sustituye a un LLM; es un componente de guardrail que se intercala en el pipeline de un agente o de un chatbot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional con atención ventaneada) |
| Parametros totales | 141 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (funciones precompiladas de 128, 256, 512, 1.024 y 2.048) |
| Tipos de cuantizacion | float16 (recomendado) y float32; se probó int8 y se descartó por resultados incorrectos en Neural Engine |
| Idiomas soportados | no disponible (la model card original no se detalla en la información proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | CoreML `.mlpackage` (fp16 y fp32), tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo base es un ModernBERT de 141 M de parámetros. La conversión reconstruye la arquitectura en PyTorch plano porque la implementación de `transformers` genera máscaras de atención que no se convierten correctamente a CoreML. La reconstrucción replica el esquema del original: una de cada tres capas usa atención completa y el resto usa una ventana bidireccional de distancia máxima 64, con enmascaramiento del padding, posiciones rotatorias, feed-forward GeGLU, mean pooling y una cabeza de clasificación. La equivalencia con `transformers` se verificó con un error máximo de 1e-7 sobre el conjunto de prueba.

El proceso de conversión traza el modelo a longitudes fijas y lo convierte con coremltools 9.0, uniendo después las funciones en un único paquete multifunción por precisión. Un modelo con longitudes flexibles convertía pero daba resultados erróneos en el runtime CPU de CoreML y no ejecutaba en float16, por lo que cada longitud es un grafo independiente que comparte una sola copia de los pesos. La versión int8 se descartó: producía salidas casi aleatorias en Neural Engine y cambiaba 2 de 274 decisiones en CPU y GPU. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y remiten a la model card de Horizon-Labs.

## Capacidades

- Clasificación binaria de texto: devuelve la probabilidad de la etiqueta `INJECTION` para un fragmento de entrada.
- Detección de prompt injection en mensajes de usuario dirigidos a un asistente.
- Detección de jailbreak, es decir, intentos de saltarse las políticas del modelo.
- Detección de instrucciones ocultas en contenido no confiable que lee un agente: páginas web, correos, documentos y salidas de herramientas.
- Procesamiento de textos largos mediante ventanas solapadas de 2.048 tokens con stride de 512 y agregación por puntuación máxima.
- Inferencia en Neural Engine, GPU o CPU de Apple Silicon, con funciones separadas por longitud de entrada.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en un chatbot: cada mensaje del usuario se puntúa antes de llegar al LLM; si la probabilidad de `INJECTION` supera el umbral elegido, se bloquea o se deriva a revisión. La latencia de 1,6 ms a 128 tokens en Neural Engine permite hacerlo en línea sin afectar la experiencia.
- Protección de agentes que leen contenido externo: antes de inyectar en el contexto del agente el texto de una página web, un correo o la salida de una herramienta, se puntúa con el modelo y se descarta o se marca si contiene instrucciones ocultas, como el ejemplo de la model card con un comentario HTML que pide reenviar correos.
- Guardrail en pipelines RAG: los documentos recuperados se clasifican antes de pasarlos al generador, evitando que un documento envenenado en el índice introduzca instrucciones maliciosas en la respuesta.
- Moderación de contenido en aplicaciones iOS y macOS: al estar empaquetado en CoreML, el clasificador puede ejecutarse en el dispositivo sin enviar el texto a un servidor, lo que reduce latencia y preserva la privacidad del usuario.
- Auditoría de registros de conversación: procesar en lote transcripciones históricas para localizar intentos de jailbreak y analizar patrones de ataque, aprovechando el modo CPU + GPU con 7,5 ms a 512 tokens.
- Segunda capa de defensa en un gateway de LLM: combinar este clasificador con reglas heurísticas o con un modelo mayor; su coste computacional bajo permite ejecutarlo en cada petición como prefiltro antes de un detector más caro.
- Evaluación de robustez de asistentes propios: generar un conjunto de pruebas con inyecciones conocidas y medir cuántas detecta el clasificador con el umbral configurado, para calibrar el punto de corte sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo original en la información disponible. La model card de la conversión incluye una comparación de fidelidad y latencia frente al modelo en PyTorch float32 sobre 274 textos (72 resultados de herramientas escritos a mano, 200 elementos de InjecAgent y dos textos de 800 tokens), medida en un Apple M4 Max:

| Paquete | Unidades de cómputo | Misma decisión que el original (umbral 0,5) | Diferencia máxima de probabilidad | 128 tokens | 512 tokens |
|---|---|---|---|---|---|
| fp16 | CPU + Neural Engine | 274/274 | 0,016 | 1,6 ms | 14,5 ms |
| fp16 | CPU + GPU | 274/274 | 0,004 | 3,9 ms | 7,5 ms |
| fp16 | CPU only | 274/274 | 0,026 | 6,7 ms | 26,8 ms |
| fp32 | CPU + Neural Engine | 274/274 | 0,000 | 12,6 ms | 43,2 ms |
| fp32 | CPU + GPU | 274/274 | 0,000 | 4,5 ms | 9,2 ms |
| fp32 | CPU only | 274/274 | 0,000 | 11,6 ms | 42,0 ms |

Las latencias son la mediana de 20 predicciones individuales con padding a 128 y a 512 tokens. El Neural Engine no ejecuta float32: con el paquete fp32 conviene usar CPU + GPU, ya que con Neural Engine cae a CPU y no mejora.

## Requisitos de hardware

- Tamaño en disco: 312 MB para el paquete fp16 y 616 MB para el fp32; el repositorio completo ocupa 1,0 GB.
- Plataforma: macOS 15 o iOS 18 en adelante; requiere Apple Silicon para aprovechar Neural Engine o GPU.
- Memoria: no se especifica VRAM ni RAM mínima en la información disponible; por el tamaño del modelo (141 M de parámetros) la huella es reducida y cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: no aplica a GPU discretas de NVIDIA o AMD; el despliegue es específico de Apple Silicon (M1 en adelante). No hay soporte para A100, H100 ni RTX 4090 en este formato.
- Despliegue: CoreML mediante `coremltools` en Python o `MLModelConfiguration` en Swift; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos distintos.
- Latencia: entre 1,6 ms (fp16, 128 tokens, Neural Engine) y 43,2 ms (fp32, 512 tokens, CPU) según la tabla anterior. El throughput no se ha publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-injection-guard-small-coreml (esta ficha) | 141 M | 2.048 tokens | CoreML fp16/fp32 | Apache-2.0 | Hugging Face, conversión no oficial |
| Horizon-Labs/prompt-injection-guard-small | 141 M | 2.048 tokens | PyTorch/safetensors | Apache-2.0 | Hugging Face, modelo original |
| ProtectAI deberta-v3-base-prompt-injection | no disponible en la información proporcionada | no disponible | safetensors | no disponible | Hugging Face |

La comparación con otros detectores de prompt injection no puede completarse con datos verificados: no se dispone de benchmarks del modelo original ni de alternativas en la información proporcionada, por lo que no se establece una comparación de rendimiento.

## Limitaciones y advertencias

- Es una conversión no oficial: Horizon Labs no la ha fabricado ni respaldado; los límites y la evaluación del detector son los del modelo original y deben consultarse en su model card.
- El clasificador puede producir falsos positivos y falsos negativos; el umbral de 0,5 es el valor por defecto del original y la propia model card recomienda calibrarlo sobre datos propios.
- Solo se probó la ruta de uso en Python; la integración en Swift con `MLModelConfiguration.functionName` no está verificada.
- El paquete fp16 se reemplazó el 2026-12-01 por un fallo que podía devolver NaN en `len2048` con CPU y GPU; si se descargó antes de esa fecha, hay que volver a descargarlo.
- La versión int8 no es fiable: salidas casi aleatorias en Neural Engine y cambios de decisión en CPU y GPU.
- El modelo no genera texto ni razona: solo clasifica; no debe usarse como sustituto de un LLM ni como única defensa frente a ataques sofisticados.
- La cobertura de idiomas no está documentada en la información disponible; el rendimiento en castellano u otros idiomas distintos del inglés no puede garantizarse.
- El rendimiento está ligado a la plataforma: fuera de Apple Silicon no hay soporte para este formato.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí el riesgo de clasificaciones erróneas sobre entradas adversariales o fuera de distribución.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/cowWhySo/prompt-injection-guard-small-coreml
- Modelo original: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Dataset InjecAgent (MIT), usado en las pruebas: no disponible en la información proporcionada
