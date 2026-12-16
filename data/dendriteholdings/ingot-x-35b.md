# dendriteholdings/Ingot-X-35B

## Resumen

Ingot-X-35B es un modelo de lenguaje cuantizado en formato GGUF publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más cerca del original. El modelo deriva de Qwen/Qwen4-35B-A3B (relación `quantized`), con un total de 55.518.065.792 parámetros según los metadatos del Hub y un repositorio de 20,0 GB.

Su relevancia es doble: por un lado documenta un caso real de cuantización competitiva evaluada con divergencia KL frente al profesor en BF16 (KL de 0,09259 frente a 0,11286 del "king" al que superó en la misma evaluación); por otro, sirve como ejemplo de un artefacto que no funciona con llama.cpp estándar y requiere un fork específico. La model card no proporciona datos de licencia, idiomas, arquitectura interna ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen4-35B-A3B; el nombre sugiere arquitectura MoE con 35B totales y A3B activos, no confirmado en la model card) |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | No disponible (el sufijo A3B del modelo base sugiere ~3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion GGUF única (fichero `Ingot-X-35B.gguf`); nivel de bits no especificado |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (layout y tokenizador de dendriteholdings/Ingot-genesis-35B-Q2) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. El modelo es una cuantización del profesor Qwen/Qwen4-35B-A3B, producida por un minero de la subred Ingot (hotkey `5H8UYztfNvHfDJy4rrvebM8LEpomKsPwAb6mnu5X3fQ4UiFb`, uid 142, submission `6c0d140c-0a05-41bd-a7aa-4c77d1cd98cc`). Los pesos son exactamente los subidos por el minero, sin reprocesado por parte de dendriteholdings.

El criterio de entrenamiento/selección es la fidelidad al profesor: se mide KL(teacher ‖ model) por token de respuesta frente al profesor en BF16, ponderando dominios por su peso en las muestras. El modelo ganador obtuvo 0,09259 frente a 0,11286 del rey anterior en la misma evaluación. No hay información sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas más allá de la propia cuantización. El fichero GGUF emplea el layout y tokenizador de Ingot-genesis-35B-Q2 y requiere el fork de DendriteLabs de llama.cpp en el commit `40e2018`; llama.cpp estándar no lo ejecuta.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multimodal opcional: añadiendo el projector de visión de Ingot-genesis-35B-Q2 (`mmproj-Q8_0` o `mmproj-BF16`) se habilita entrada de imágenes, aunque la calidad visual no está evaluada.
- Decodificación especulativa mediante `--spec-type ngram-mod` en el fork de llama.cpp.
- Tool calling, agentes, razonamiento multi-paso, matemáticas, código y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia reproducible de una cuantización que minimiza KL frente a un profesor BF16, útil para investigar métodos de compresión con criterios de fidelidad distribucional.
- Investigación sobre subredes de Bittensor: permite analizar cómo se seleccionan y puntúan submissions de mineros en Ingot y comparar el ganador con el "king" anterior (KL 0,09259 frente a 0,11286).
- Despliegue local con llama-server: mediante el fork de DendriteLabs y `llama-server -m Ingot-X-35B.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod` se puede servir como endpoint de generación de texto compatible con la API de llama.cpp.
- Chat conversacional en local: el tag `conversational` y el formato GGUF de 20 GB permiten ejecutar conversaciones multi-turno en hardware con suficiente VRAM, aunque el contexto máximo no está documentado.
- Pipelines multimodales experimentales: combinando el modelo con el projector de visión de Ingot-genesis-35B-Q2 se pueden probar entradas de imagen, asumiendo que la calidad no está validada.
- Benchmarking de fidelidad de cuantizaciones: usar el KL reportado como línea base para comparar otras cuantizaciones del mismo profesor Qwen/Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la divergencia KL frente al profesor:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), evaluacion ganadora | 0,09259 |
| KL del "king" anterior, misma evaluacion | 0,11286 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,0 GB, por lo que la inferencia completa requiere al menos ~20-24 GB de VRAM si se cargan todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan GPUs de 24 GB o más (por ejemplo RTX 4090, A100, H100), aunque no hay confirmación del autor.
- Consumer GPU: probablemente cabe en RTX 4090 (24 GB) y GPUs equivalentes; no confirmado.
- Despliegue: exclusivamente con el fork de DendriteLabs de llama.cpp en el commit `40e2018` (compilado con `-DGGML_CUDA=ON`); llama.cpp estándar no lo ejecuta. No hay información sobre vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-X-35B | 55,5B (metadatos Hub) | No disponible | KL 0,09259 frente al profesor | No disponible | GGUF en HF, requiere fork de llama.cpp |
| Qwen/Qwen4-35B-A3B (profesor) | 35B (A3B) | No disponible | Referencia BF16 | No disponible | Modelo base en HF |
| dendriteholdings/Ingot-genesis-35B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en HF; comparte layout y tokenizador |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- No funciona con llama.cpp estándar; requiere el fork de DendriteLabs en el commit exacto `40e2018`, lo que limita la portabilidad y el soporte a largo plazo.
- La evaluación se centra solo en fidelidad KL al profesor en texto; no hay benchmarks de capacidades (razonamiento, código, matemáticas) ni de seguridad.
- La capacidad multimodal es experimental: el projector de visión proviene de otro modelo (Ingot-genesis-35B-Q2) y la calidad de imagen no está evaluada.
- Al ser una cuantización, cabe esperar degradación respecto al profesor BF16, cuantificada en KL 0,09259 pero sin análisis por dominio ni por tipo de tarea.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide planificar despliegues con requisitos de ventana larga o multilingüismo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de mantenimiento o comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-X-35B
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Projector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Projector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp requerido: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
