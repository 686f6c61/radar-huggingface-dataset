# hectoreccles/h

## Resumen

h es una cuantización uniforme de 4 bits en formato MLX del modelo Hemmingway-1, un modelo de lenguaje de 27.000 millones de parámetros desarrollado por Altworld y publicado bajo licencia Apache-2.0. El repositorio, mantenido por hectoreccles, no introduce cambios en los pesos respecto a su base directa (hermitdave/Hemmingway-1-MLX-4bit): la única modificación relevante es la sustitución de las cadenas de control del tokenizador por marcadores de un solo carácter que preservan los IDs originales.

El modelo subyacente es un transformer con atención híbrida (lineal más atención completa cada cuatro capas), 64 capas, tamaño oculto de 5120 y un vocabulario de 248.320 tokens, con una ventana de contexto declarada de 262.144 tokens. Está pensado para generación de texto conversacional con un tono directo y natural, y su cuantización a 4 bits lo hace viable en hardware Apple Silicon mediante la librería mlx-lm.

Su relevancia práctica es acotada: se trata de un derivado de cuantización con 24 descargas y sin resultados de benchmarks propios publicados, orientado a desarrolladores que trabajan en el ecosistema MLX y necesitan ejecutar un modelo de 27B en equipos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (lineal + completa cada 4 capas), basado en Qwen3.8-27B |
| Parametros totales | 26.895.993.856 (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits uniforme, group size 64, 4,501 bits por peso, dtype bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 64 capas con tamaño oculto 5120, 24 cabezas de atención completa y 16 cabezas de atención lineal, con 4 cabezas KV en las capas completas y 48 en las lineales. El tamaño intermedio es 17.408 y el vocabulario alcanza 248.320 tokens. La atención es híbrida: las capas lineales se combinan con atención completa cada cuarta capa, lo que reduce el coste de cómputo y memoria en contextos largos. El RoPE theta es de 10.000.000, coherente con la ventana de 262.144 tokens.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card no los detalla. La innovación técnica documentada en este repositorio es exclusivamente de tokenización: los marcadores de chat y de razonamiento se reemplazan por caracteres únicos (los IDs 248045, 248046, 248068 y 248069 conservan su significado) sin reentrenar los pesos. La cuantización se realizó con mlx-lm mediante Hermes Agent.

## Capacidades

- Generación de texto conversacional con un estilo declarado como directo y humano, según la evaluación del autor del modelo base.
- Razonamiento con modo de pensamiento: el tokenizador incluye marcadores específicos para las etiquetas think, lo que indica soporte de cadenas de razonamiento explícitas.
- Redacción de mensajes cotidianos y profesionales (correos, comunicaciones con propietarios, textos de tono personal).
- Generación creativa, incluida narrativa breve, evaluada en el benchmark del autor bajo la categoría de calidad de relato.
- Manejo de contextos largos de hasta 262.144 tokens, adecuado para documentos extensos o historiales de conversación prolongados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Redacción de comunicaciones personales: el modelo está ajustado para producir textos directos y naturales, como correos a un propietario o mensajes administrativos, tal y como muestra el ejemplo de inicio rápido de la model card.
- Asistencia de escritura en local sobre Apple Silicon: al estar en formato MLX de 4 bits, permite ejecutar un modelo de 27B en un Mac con memoria unificada suficiente, sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Generación de narrativa y contenido creativo: los resultados de calidad de relato del modelo base (0,94 sobre 1 en la evaluación del autor) lo hacen utilizable para borradores de ficción y guiones.
- Prototipado de asistentes conversacionales: su tono orientado a la naturalidad y la franqueza encaja en bots de atención directa, aunque sin garantías de soporte de herramientas.
- Experimentación e investigación en el ecosistema MLX: sirve como banco de pruebas para evaluar técnicas de cuantización de 4 bits y atención híbrida en hardware Apple.
- Evaluación comparativa de calidad conversacional: útil para replicar o contrastar las métricas DeepEval publicadas por el autor frente a otros modelos cuantizados.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de una evaluación DeepEval GEval con juez LLM, ejecutada el 23 de septiembre de 2026 sobre la cuantización oQ4e del modelo base (no sobre esta cuantización de 4 bits), con 50 casos por modelo y 3 generaciones por prompt en algunos casos, sobre un M3 Max con oMLX. Aproximadamente el 5 % de las generaciones se descartaron por errores transitorios del servidor.

| Categoria | Hemmingway-1 oQ4e | Ornith-1.5 oQ4e |
|---|---|---|
| Franqueza (directness) | 1,00 | 0,78 |
| Similitud humana | 1,00 | 0,72 |
| Empatía (EQ) | 0,72 | 0,85 |
| Peticiones difíciles: accionabilidad | 0,64 | 0,53 |
| Peticiones difíciles: confianza | 0,62 | 0,75 |
| Mensaje no memorándum | 0,71 | 0,82 |
| Calidad de relato | 0,94 | 0,96 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 15,2 GB en 4 bits; se recomienda disponer de al menos 18-20 GB libres para margen de contexto y caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada, dado que el formato es MLX; no es directamente ejecutable en GPU NVIDIA sin conversión.
- GPU recomendadas: no aplica en el ecosistema MLX; para Apple Silicon, equipos con 32 GB o más de memoria unificada (M1/M2/M3/M4 Pro, Max o Ultra) son el entorno natural.
- Cabida en GPU de consumo: no disponible para el formato MLX; en el ecosistema CUDA requeriría conversión y una GPU con al menos 16-24 GB de VRAM para 4 bits.
- Opciones de despliegue: mlx-lm (soporte oficial), con `python3 -m mlx_lm.generate`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación del autor se ejecutó en un M3 Max con oMLX, pero sin cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h (este modelo) | 27B | 262.144 | 4 bits MLX | Apache-2.0 | Hugging Face, 24 descargas |
| hermitdave/Hemmingway-1-MLX-4bit | 27B | 262.144 | 4 bits MLX | Apache-2.0 | Hugging Face (base directa) |
| Altworld/Hemmingway-1 | 27B | 262.144 | pesos completos | Apache-2.0 | Hugging Face (modelo original) |
| Ornith-1.5-35B oQ4e | 35B | No disponible | oQ4e | No disponible | Hugging Face (referencia del benchmark) |

La comparación con Ornith-1.5-35B solo está disponible en las métricas DeepEval de la tabla anterior; no se dispone de datos de MMLU ni de otros benchmarks estandarizados para ninguno de los dos.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos; el modelo base no documenta evaluaciones de equidad ni de toxicidad.
- Riesgo de alucinación inherente a los modelos de 27B sin benchmarks de veracidad publicados.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado fuera del inglés, idioma de los ejemplos de la model card.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El repositorio no introduce mejoras sobre su base directa salvo el cambio de marcadores del tokenizador; las cadenas largas antiguas dejan de mapear a sus IDs, lo que puede romper prompts y plantillas existentes.
- Los benchmarks publicados corresponden a otra cuantización (oQ4e) y a otro modelo de referencia, no a esta de 4 bits, por lo que no son directamente extrapolables.
- El formato MLX limita el despliegue a hardware Apple Silicon o a conversiones adicionales.
- Con 24 descargas y sin likes, no hay evidencia de validación por parte de la comunidad.
- El tamaño del vocabulario (248.320 tokens) y el contexto de 262.144 tokens incrementan el consumo de memoria en secuencias largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hectoreccles/h
- Modelo base directo: https://huggingface.co/hermitdave/Hemmingway-1-MLX-4bit
- Modelo original: https://huggingface.co/Altworld/Hemmingway-1
- Cuantización oQ4e evaluada: https://huggingface.co/hermitdave/Hemmingway-1-oQ4e
- Herramienta de conversión (Hermes Agent): https://hermes-agent.nousresearch.com
