# dendriteholdings/Ingot-IV-35B

## Resumen

Ingot-IV-35B es una cuantización GGUF ganadora de la subred Bittensor Ingot, publicada como espejo por dendriteholdings. El modelo deriva de Qwen/Qwen4-35B-A3B mediante un proceso de cuantización competitivo en el que los mineros compiten por producir la copia más fiel al profesor BF16 original, evaluada por el validador con la divergencia KL de las distribuciones de siguiente token.

El archivo `Ingot-IV-35B.gguf` conserva la disposición y el tokenizador de Ingot-genesis-35B-10GB, pero con los pesos subidos por el minero ganador (hotkey `5FerQGw2bQhSN8imi1v2fSQtcvTTTE8U7ugcyJFgPAe2qH5f`, uid 12). El repositorio ocupa 17,8 GB y los metadatos del Hub declaran 55.518.065.792 parámetros totales de pesos.

Su relevancia es doble: por un lado, documenta un método de cuantización guiado por fidelidad distribucional (KL 0,12405 frente al profesor, mejor que el 0,13352 del rey anterior); por otro, advierte de que no funciona con llama.cpp estándar y requiere un fork específico de DendriteLabs en un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen4-35B-A3B; el nombre sugiere MoE con 35B totales y 3B activos, sin confirmar en la informacion) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion no especificado; el repo ocupa 17,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-IV-35B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El modelo base es Qwen/Qwen4-35B-A3B y el artefacto publicado es una cuantización GGUF de ese profesor BF16. La model card indica que el archivo emplea la disposición y el tokenizador de `Ingot-genesis-35B-10GB.gguf`, mientras que los pesos son los subidos por el minero.

El proceso de entrenamiento no es un entrenamiento convencional: es una cuantización competitiva en la subred Bittensor Ingot. Los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia más cercana a él. La métrica es la KL(profesor ‖ modelo) de las distribuciones de siguiente token sobre los tokens de respuesta, por dominio y ponderada por la proporción de muestras de cada dominio. El modelo ganador obtiene KL 0,12405 frente a 0,13352 del rey anterior en la misma evaluación. No se documentan datos de entrenamiento, número de tokens, dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multimodal condicional: el archivo es el modelo de texto, pero puede añadirse una torre de visión como proyector (`Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf` o `Ingot-genesis-35B-Q2-mmproj-BF16.gguf`). La calidad de imagen no está probada, ya que Ingot solo evalúa el modelo de texto.
- Decodificación especulativa mediante `--spec-type ngram-mod` en el fork de llama.cpp de DendriteLabs.
- Soporte de plantillas de chat con `--jinja`.
- Tool calling, agentes, razonamiento multi-paso, matemáticas o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de fidelidad de cuantizaciones: el modelo sirve como referencia empírica de cuantización GGUF con KL medido frente al profesor BF16, útil para investigar métodos de compresión de pesos.
- Despliegue local con llama.cpp: gracias al formato GGUF y al soporte de `-ngl 99` y `-fa on`, puede ejecutarse en estaciones con GPU NVIDIA usando el fork de DendriteLabs en el commit `40e2018`.
- Servidor de inferencia compatible con API: `llama-server` expone el modelo con plantilla Jinja y decodificación especulativa ngram, adecuado para prototipos de chat conversacional.
- Experimentación en subredes Bittensor: permite reproducir el pipeline de evaluación de Ingot y comparar cuantizaciones candidatas contra el profesor.
- Integración multimodal experimental: añadiendo el proyector `mmproj` de Ingot-genesis-35B-Q2 se puede probar entrada de imágenes, aunque sin garantías de calidad.
- Benchmarking de cuantización en pipelines de CI: el KL medido y el tamaño del repo (17,8 GB) permiten automatizar comparativas entre candidatos de cuantización.

## Benchmarks y rendimiento

| Metrica | Este modelo | Rey anterior |
|---|---|---|
| KL(profesor ‖ modelo) en la eval ganadora | 0,12405 | 0,13352 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica documentada es la divergencia KL frente al profesor BF16.

## Requisitos de hardware

- Tamaño del repositorio: 17,8 GB, lo que da una cota inferior aproximada de VRAM para cargar los pesos completos en GPU.
- El comando de la model card usa `-ngl 99` (todas las capas en GPU) y `-fa on` (flash attention), por lo que se espera ejecución íntegra en GPU.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, encaja en GPUs de 24 GB o más, aunque no se confirma.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño de 17,8 GB sugiere que podría caber en GPUs de 24 GB, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs (commit `40e2018`), con `llama-server`. llama.cpp estándar no ejecuta el modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IV-35B | 55.518.065.792 (metadatos Hub) | no disponible | KL 0,12405 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| Ingot-genesis-35B-10GB | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (profesor) | no disponible | no disponible | referencia BF16 | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá de los modelos citados en la model card.

## Limitaciones y advertencias

- No funciona con llama.cpp estándar: requiere el fork de DendriteLabs en el commit `40e2018879d328e41cb0695ecaa862755172612c`.
- La licencia no está disponible en la información proporcionada; no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- La evaluación del modelo se limita a la fidelidad KL frente al profesor; no hay benchmarks de capacidades (razonamiento, código, matemáticas).
- La calidad multimodal es desconocida: el proyector de visión se creó para genesis y no para los pesos de este modelo.
- Riesgo de alucinación y sesgos: no documentados, pero heredados del modelo base Qwen/Qwen4-35B-A3B, cuyas características no se detallan.
- El modelo es un espejo de una subida de minero; el crédito y la responsabilidad de los pesos corresponden al minero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IV-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Layout y tokenizador de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-10GB
- Proyector de visión (Q2): https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
