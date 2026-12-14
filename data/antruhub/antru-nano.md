# ANTRUhub/ANTRU-Nano

## Resumen

ANTRU-Nano es un transformer causal decoder-only de 79,5 millones de parámetros entrenado desde cero (inicialización aleatoria, sin base preentrenada) por el proyecto ANTRUhub. Se entrenó íntegramente en hardware de consumo: un portátil con CPU Intel i7-8550U y GPU GeForce MX150 de 2 GB, en una sesión de GPU de unos 40 minutos a ~761 tokens por segundo. Su propósito es educativo: demostrar el ciclo completo de entrenamiento de un modelo de lenguaje en un equipo doméstico.

El modelo emplea una arquitectura transformer pre-norm con LayerNorm, FFN con GELU, embeddings posicionales aprendidos y embeddings de entrada/salida atados. Tiene dimensión oculta 768, 12 capas, 12 cabezas (head_dim 64) y FFN de 2048. El vocabulario es de 16.384 tokens BPE a nivel de palabra construido por frecuencia, con respaldo a nivel de byte/carácter que evita fallos por tokens desconocidos. La ventana de atención es de 1.024 tokens, complementada con un búfer de recuperación en RAM a nivel de aplicación de hasta 200.000 tokens.

Es relevante como referencia reproducible de entrenamiento from-scratch en hardware muy limitado y como artefacto didáctico, no como asistente conversacional: con ~1,79 millones de tokens de entrenamiento (~22 tokens por parámetro) está muy por debajo del óptimo de Chinchilla (~20 veces más datos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (pre-norm LayerNorm, FFN GELU, embeddings posicionales aprendidos, embeddings de entrada/salida atados) |
| Parametros totales | 79.538.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de ventana de atención + búfer de recuperación en RAM de hasta 200.000 tokens a nivel de aplicación |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; el autor pide no crear cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch propio (`.pt`, fp32 + estado del optimizador, ~911 MB); clase PyTorch independiente de transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalización pre-norm mediante LayerNorm, activación GELU en la FFN, embeddings posicionales aprendidos y pesos de embedding de entrada y salida atados. La configuración concreta es: dimensión oculta 768, 12 capas, 12 cabezas de atención con head_dim 64 y FFN de 2048. El tokenizador es un BPE a nivel de palabra de 16.384 tokens construido por frecuencia, con respaldo byte/carácter que garantiza cero fallos por tokens desconocidos.

El entrenamiento se realizó desde cero con AdamW (lr 3e-4, decaimiento coseno, warmup de 100 pasos), recorte de gradiente 1.0, batch 1 con secuencia de 512, una época y una pérdida que descendió de 9,7 a ~3,3. El corpus (~1,79 millones de tokens) combina Wikipedia en inglés (70%), un currículo ANTRU (declaraciones de identidad y persona, ~25 explicaciones verificadas de Python/código, razonamiento matemático paso a paso), hechos de una base de conocimiento local y 30.000 ejercicios sintéticos de aritmética (repetidos 6× y 4× respectivamente para que el modelo pequeño pudiera aprenderlos). El entrenamiento completo cupo en los 2 GB de VRAM de una MX150 (~1,8 GB al 99% de utilización). Una versión posterior de noviembre de 2026 se reentrenó sobre CIFAR-10 con aumento por volteo horizontal, schedule de LR con warmup lineal de 500 pasos y decaimiento coseno al 5%, warmup de EMA de 0,99 a 0,999 en 2.000 pasos y formato de checkpoint v1.1, mejorando la pérdida de ~3,3 a 2,91 en 50 épocas sobre una GeForce 930MX (Maxwell, sm_50) con CUDA 12.6.

## Capacidades

- Generación de texto en inglés con estructura de tokens plausible y orden de palabras aprendido.
- Aritmética simple a partir de los ejercicios sintéticos del currículo (patrones como "25 + 17").
- Reproducción de su currículo de identidad ("I am ANTRU...") cuando se le pregunta en el estilo del currículo.
- Tolerancia total a caracteres desconocidos gracias al respaldo byte/carácter del tokenizador.
- Búfer de recuperación en RAM de hasta 200.000 tokens a nivel de aplicación, fuera de la ventana de atención de 1.024 tokens.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Estudio reproducible de entrenamiento from-scratch: sirve como referencia completa (código, tokenizador, configuración, checkpoint) para entender el ciclo de datos, optimización y evaluación en un equipo de 2 GB de VRAM.
- Docencia de arquitecturas transformer: sus 12 capas, 768 de dimensión y embeddings atados permiten inspeccionar pesos y activaciones sin necesidad de clústeres.
- Pruebas de pipelines de tokenización con respaldo byte/carácter: útil para validar manejadores de tokens desconocidos en entornos de producción antes de pasar a modelos mayores.
- Experimentos de recuperación aumentada a nivel de aplicación: el búfer en RAM de hasta 200.000 tokens permite probar mecanismos de recuperación externos sobre un modelo pequeño y controlable.
- Validación de infraestructura de inferencia PyTorch personalizada: el modelo usa una clase independiente de transformers, por lo que sirve para probar cargadores de checkpoints y bucles de generación propios.
- Demostraciones educativas de calibración de muestreo: con temperatura 0,2–0,3 y top_k ≤ 5 se obtienen salidas más estables, lo que ilustra el efecto de los hiperparámetros de decodificación en modelos poco entrenados.
- Prototipado de currículos de entrenamiento: el diseño de datos por fases (identidad, código, matemáticas, aritmética repetida) es replicable para enseñar comportamientos concretos a modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de 9,7 a ~3,3 en la versión original y de ~3,3 a 2,91 tras el reentrenamiento sobre CIFAR-10, con 50 épocas completadas y ~761 tokens por segundo durante la sesión de entrenamiento original en la MX150.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint fp32 ocupa ~911 MB (incluye estado del optimizador); en inferencia solo con pesos, el modelo de 79,5 M de parámetros en fp32 ronda los 320 MB, y en fp16 unos 160 MB (estimación a partir del número de parámetros; no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo entrenó en una GeForce MX150 de 2 GB y una GeForce 930MX (Maxwell, sm_50).
- Cabe en GPU de consumo: sí, en practically cualquier GPU de consumo actual (GTX 1050, RTX 3050, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante la clase PyTorch propia incluida en la carpeta `code/` (`AntruTorchModel`, `AntruTokenizer`, `AntruConfig`).
- Latencia y throughput estimados: ~761 tokens por segundo durante el entrenamiento en la MX150; no se han publicado cifras de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (transformers decoder-only de ~80 M de parámetros entrenados desde cero con fines educativos) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo fuertemente subentrenado: ~22 tokens de entrenamiento por parámetro frente a los ~20 tokens por parámetro del óptimo de Chinchilla, es decir, unas 20 veces menos datos de los recomendados.
- No es un asistente conversacional: produce texto localmente coherente pero no respuestas fluidas; el autor recomienda temperatura 0,2–0,3, top_k ≤ 5 y prompts cortos en el estilo de su currículo.
- Riesgo alto de alucinación y de incoherencia fuera de los patrones vistos en entrenamiento (aritmética simple, identidad, texto tipo Wikipedia).
- Solo inglés; no hay capacidades multilingües.
- Ventana de atención de solo 1.024 tokens; el búfer de 200.000 tokens es un mecanismo de recuperación a nivel de aplicación, no atención de contexto largo.
- Licencia Apache-2.0, que permite uso comercial; sin embargo, el autor solicita explícitamente que no se creen cuantizaciones ni re-subidas y que, si se construye sobre el modelo, se acredite a ANTRUhub con enlace al modelo original. Esa petición no es una restricción legal de la licencia, pero conviene respetarla por cortesía y transparencia.
- El corpus incluye texto de Wikipedia en inglés bajo CC BY-SA 3.0, lo que puede imponer obligaciones de atribución y compartición sobre datos derivados.
- No hay soporte de tool calling, agentes, visión ni audio, y no existen integraciones con frameworks de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; el ecosistema y la validación comunitaria son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-Nano
- Perfil del autor ANTRUhub: https://huggingface.co/ANTRUhub
