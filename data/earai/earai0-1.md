# EARAI/EARAI0.1

## Resumen

EARAI 0.1 es un checkpoint de investigación experimental para generación de código desarrollado por EARAI. Se trata de un modelo entrenado desde cero con 166.895.360 parámetros (aproximadamente 166,9M), publicado como vista previa de investigación en fase temprana. Su interés no radica en el rendimiento —que es prácticamente nulo en las evaluaciones publicadas— sino en la propuesta metodológica: explorar una representación estructurada del contexto de programación junto a un decodificador generativo.

La release comparte únicamente los pesos congelados (checkpoint 87.776) y el tokenizador en formato propietario EARAI; la implementación de inferencia y el cargador no se incluyen. Está entrenado en MLX y pensado para ejecutarse en Apple Silicon, habiéndose producido el checkpoint en un Apple M5 con 16 GB de memoria unificada. El techo de contexto de entrenamiento se declara en 8.192 nodos de grafo (no tokens), y el autor advierte explícitamente de que no se ha establecido una ventana de contexto de 256K tokens ni un uso fiable de contexto de proyecto distante.

El modelo es relevante ahora como artefacto de investigación reproducible y transparente: publica resultados de ejecución negativos, el JSONL de resultados por tarea, los checksums del dataset y scripts de evaluación comparativa con modelos pequeños de referencia. No es apto para programación autónoma ni para producción, y el propio autor lo declara como no listo para esos usos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador generativo con representación estructurada del contexto de programación (detalles no disponibles); entrenado en MLX |
| Parámetros totales | 166.895.360 (≈166,9M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Techo de entrenamiento de 8.192 nodos de grafo (no tokens); ventana en tokens no establecida |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`); datos de entrenamiento en Python, C, C++, C#, Go, Swift y JavaScript |
| Licencia | MIT (según metadatos de Hugging Face); la model card indica que no se especifica licencia de pesos |
| Formato de pesos | `model.safetensors`; tokenizador en formato EARAI propietario (`earai_tokenizer.json`) |

## Arquitectura y entrenamiento

La información pública describe un decodificador generativo que opera junto a una representación estructurada del contexto de programación, pero no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención, etc.). El entrenamiento se realizó desde cero sobre datos de código y tareas derivados de fuentes de código abierto, con ejemplos en Python, C, C++, C#, Go, Swift y JavaScript. El pipeline incluyó un conjunto pequeño de ejemplos de reparación verificados por ejecución y pistas generadas por un modelo profesor (teacher-generated hints), lo que sugiere algún grado de destilación o supervisión auxiliar, aunque no se especifica el volumen total de tokens ni la composición exacta del dataset.

El checkpoint congelado corresponde al paso 87.776 y se produjo en un Apple M5 con 16 GB de memoria unificada, lo que sitúa el entrenamiento en el rango de hardware de consumo. El techo de contexto se expresa en 8.192 nodos de grafo, una unidad que el autor distingue explícitamente de los tokens; no se ha publicado la equivalencia entre nodos y tokens ni se ha validado el uso de contexto largo. No se mencionan innovaciones como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de código en Python, C, C++, C#, Go, Swift y JavaScript, aunque la cobertura en entrenamiento no se declara como garantía de habilidad en cada lenguaje.
- Generación de texto orientada a tareas de programación y finalización de funciones a partir de un prefijo público.
- Reparación de código en ejemplos verificados por ejecución, presente en el pipeline de entrenamiento con un conjunto pequeño de casos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor descarta la programación autónoma.
- Capacidades multilingües: solo inglés como idioma de interfaz; los lenguajes de programación cubiertos son los listados arriba.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre representaciones estructuradas de contexto: el modelo sirve como artefacto reproducible para estudiar si una representación en grafo del contexto de programación mejora la generación, comparando contra decodificadores planos del mismo tamaño.
- Reproducción de evaluaciones de ejecución: los ficheros `benchmark_outcomes.jsonl`, `metrics.json` y `research/bench_humaneval_market.py` permiten replicar el protocolo (prefijo forzado, presupuesto de 768 tokens, contenedor aislado) y auditar los resultados negativos.
- Estudio de destilación con pistas de profesor: el pipeline incluye teacher-generated hints, por lo que el checkpoint permite analizar el efecto de esa supervisión auxiliar en un modelo de 166,9M parámetros.
- Análisis de fallos en generación de código: con 123 de 164 programas que parsean como Python pero 0 que pasan los tests, el modelo es útil para estudiar modos de fallo (repetición, código incompleto, errores semánticos) en modelos pequeños.
- Referencia comparativa para modelos pequeños: sirve como línea base negativa en comparaciones con Qwen2.5-0.5B, Qwen2.5-Coder-0.5B o TinyStarCoderPy bajo el mismo protocolo de ejecución.
- Docencia y divulgación sobre límites de los modelos de código: ilustra de forma medible por qué el tamaño, los datos y el protocolo de evaluación condicionan el rendimiento en HumanEval y MBPP.
- Experimentación en Apple Silicon con MLX: al ser un checkpoint MLX, permite probar flujos de carga e inferencia en hardware Apple dentro de 16 GB de memoria unificada, una vez implementado el cargador.

## Benchmarks y rendimiento

Resultados publicados por el autor, con un único candidato determinista por tarea, ejecutado en contenedor aislado de red y sin reparación externa:

| Evaluación | Tareas | Superadas | Observaciones |
|---|---:|---:|---|
| HumanEval (conjunto completo) | 164 | 0 / 164 | 17 prompts excedieron el presupuesto total de salida; 123 programas generados parsearon como Python |
| MBPP saneado (muestra) | 30 | 0 / 30 | 0 salidas en bruto parsearon como Python en esta muestra |

Comparativa emparejada en las mismas 20 tareas de HumanEval, con el mismo protocolo (prefijo forzado, presupuesto de 768 tokens, contenedor aislado):

| Modelo | Parámetros | Superadas (20 tareas) |
|---|---:|---:|
| EARAI 0.1 | 166,9M | 0 / 20 |
| Qwen2.5-0.5B | 494M | 7 / 20 |
| Qwen2.5-Coder-0.5B | 494M | 3 / 20 |
| TinyStarCoderPy | 164M | 1 / 20 |

En las mismas 10 tareas muestreadas de MBPP, los cuatro modelos resolvieron 0 / 10 con el procedimiento de salida en bruto. El autor advierte de que la comparación de 20 tareas es demasiado pequeña para establecer un ranking general, que los tokenizadores e interfaces difieren y que el mismo presupuesto numérico de tokens no implica la misma cantidad de texto. Como control del ejecutor, 10 implementaciones de referencia muestreadas de cada benchmark pasaron sus tests originales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 0,3 GB en el repositorio; en FP32 los 166,9M de parámetros rondan los 0,67 GB, y en FP16/BF16 unos 0,33 GB. No se han publicado requisitos oficiales.
- GPU recomendadas: el modelo está entrenado en MLX y orientado a Apple Silicon; el checkpoint se produjo en un Apple M5 con 16 GB de memoria unificada. Para GPU NVIDIA no hay soporte documentado.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB en cualquier precisión habitual), pero la limitación real es de software: no hay cargador estándar disponible.
- Opciones de despliegue: MLX es la única vía prevista, y requiere implementar la inferencia, ya que `AutoModel` / `AutoTokenizer` de Transformers no pueden cargar estos ficheros. vLLM, llama.cpp, Ollama y TGI no están soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (protocolo del autor) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| EARAI 0.1 | 166,9M | 8.192 nodos de grafo (no tokens) | 0 / 164 (completo); 0 / 20 (emparejado) | MIT en metadatos; pesos sin licencia especificada en la card | Pesos y tokenizador; sin implementación de inferencia |
| Qwen2.5-0.5B | 494M | No disponible en la información | 7 / 20 (emparejado) | No disponible en la información | Modelo estándar de Hugging Face |
| Qwen2.5-Coder-0.5B | 494M | No disponible en la información | 3 / 20 (emparejado) | No disponible en la información | Modelo estándar de Hugging Face |
| TinyStarCoderPy | 164M | No disponible en la información | 1 / 20 (emparejado) | No disponible en la información | Modelo estándar de Hugging Face |

La comparación procede del propio autor y se limita a 20 tareas de HumanEval y 10 de MBPP; no constituye un ranking general.

## Limitaciones y advertencias

- El modelo produce con frecuencia código incorrecto, repetitivo o incompleto; los resultados publicados no establecen capacidad de programación a nivel de proyecto.
- El uso de salida larga y de contexto largo sigue limitado y requiere más pruebas; no se ha validado una ventana de 256K tokens.
- El techo de contexto se expresa en nodos de grafo, no en tokens, y no se ha publicado la equivalencia entre ambas unidades.
- Los datos de entrenamiento provienen de código público y pueden contener errores, duplicación o restricciones de licencia; los filtros aplicados no garantizan calidad semántica ni ausencia de material sensible.
- Los resultados de benchmark dependen del formato del prompt, la tokenización, la decodificación y las reglas de ejecución; la comparación de 20 tareas es demasiado pequeña para extraer conclusiones generales.
- La model card no especifica licencia de pesos, aunque los metadatos de Hugging Face indican MIT; conviene verificar antes de cualquier uso comercial.
- No es un modelo estándar de Transformers: no hay cargador ni implementación de inferencia incluidos, y el tokenizador usa un formato propio, lo que impide usarlo como aplicación lista para usar.
- Riesgo de alucinación y de sesgos: no se han publicado análisis específicos de sesgo; dado el entrenamiento desde cero con datos de código abierto, se heredan los sesgos y errores de esas fuentes.
- El autor lo declara explícitamente no listo para programación autónoma ni para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EARAI/EARAI0.1
- Pesos: https://huggingface.co/EARAI/EARAI0.1/blob/main/model.safetensors
- Tokenizador: https://huggingface.co/EARAI/EARAI0.1/blob/main/earai_tokenizer.json
- Información de release: https://huggingface.co/EARAI/EARAI0.1/blob/main/release_info.json
- Métricas de evaluación: https://huggingface.co/EARAI/EARAI0.1/blob/main/metrics.json
- Resultados por tarea: https://huggingface.co/EARAI/EARAI0.1/blob/main/benchmark_outcomes.jsonl
- HumanEval (OpenAI): https://github.com/openai/human-eval
- MBPP (Google Research): https://github.com/google-research/google-research/tree/master/mbpp
- Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Qwen2.5-Coder-0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- TinyStarCoderPy: https://huggingface.co/bigcode/tiny_starcoder_py
