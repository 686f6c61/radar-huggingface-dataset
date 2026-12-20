# compactintelligence-ai/Terminus-1-MLX

## Resumen

Terminus-1-MLX es la compilación para Apple Silicon (formato MLX) de Terminus 1, un modelo de lenguaje de 1,57B parámetros orientado a idiomas de la India y entornos de cómputo reducido. Lo desarrolla compactintelligence-ai y está pensado para ejecución en dispositivo (CPU/GPU integrada), con soporte para inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí y canarés, además de variantes de hinglish. Su relevancia radica en cubrir un nicho poco atendido: modelos pequeños, multilingües en lenguas indias y desplegables en hardware modesto.

La arquitectura es un transformer con atención híbrida: 28 capas organizadas en 7 bloques de [3 capas de ventana deslizante + 1 capa de atención completa], ventana deslizante de 512 tokens, 8 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256 y vocabulario de 65.536 tokens. El repositorio MLX ocupa 3,4 GB e incluye el archivo de arquitectura personalizada `spark2_5.py`, que requiere ejecución de código remoto (`trust_remote_code`).

La licencia Compact Open Model License v1.0 permite uso gratuito en investigación y uso comercial sin coste por debajo de 1 millón de dólares de ingresos anuales, lo que lo hace atractivo para pymes y proyectos de código abierto con presupuesto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (7 bloques de 3 capas sliding-window + 1 full attention), 28 capas, hidden size 2048, 8 query heads, 2 KV heads, head dim 256, sigmoid output gate |
| Parametros totales | 1,57B (metadatos del Hub: 1.707.657.216 pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; ventana deslizante de 512 tokens por capa sliding-window |
| Tipos de cuantizacion | 4-bit, 8-bit, BF16 (según la model card) |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés; variantes de hinglish |
| Licencia | Compact Open Model License v1.0 (gratuita para investigación; comercial por debajo de USD 1M de ingresos anuales) |
| Formato de pesos | safetensors (MLX); existen builds GGUF y BF16 en repositorios separados |

## Arquitectura y entrenamiento

Terminus-1-MLX hereda la arquitectura de Terminus-1: un transformer de 28 capas con un patrón híbrido de atención que alterna capas de ventana deslizante de 512 tokens con capas de atención completa (relación 3:1). Este diseño reduce el coste de memoria y cómputo en secuencias largas sin renunciar por completo a la atención global, algo especialmente útil en inferencia sobre CPU y GPU integrada. La atención emplea 8 cabezas de consulta y 2 de clave/valor con dimensión 256, lo que reduce el tamaño de la caché KV. El vocabulario de 65.536 tokens está optimizado para cubrir escrituras índicas (devanagari, tamil, telugu, bengalí, etc.) junto con inglés.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card menciona que la build de 4 bits fue verificada en un Apple M2 en identidad, hindi y aritmética, y que existe una reparación del loader compartida para las builds de 8 bits y BF16 (aunque estas últimas no se han vuelto a ejecutar tras la actualización). El repositorio incluye `spark2_5.py`, archivo de arquitectura custom que debe revisarse antes de habilitar la ejecución de código remoto.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y siete lenguas indias (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés), además de hinglish.
- Comprensión y generación en tareas de conocimiento general y aritmética básica (verificado en la build 4-bit).
- Plantilla de chat integrada; la model card muestra `enable_thinking=False` como parámetro de la plantilla, lo que sugiere soporte opcional de modo con etiquetas think.
- Ejecución en dispositivo: etiquetas `cpu`, `on-device` y librería `mlx`, pensadas para Apple Silicon.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en lenguas indias para atención al cliente: el modelo puede mantener diálogos multi-turno en hindi, tamil, telugu o bengalí con una ventana deslizante de 512 tokens por capa, adecuada para consultas breves de soporte en dispositivos de usuario o en entornos sin GPU dedicada.
- Procesamiento local en Mac para desarrolladores: gracias al formato MLX y al tamaño de 1,57B parámetros, se puede integrar en aplicaciones de escritorio para macOS que necesiten generación de texto sin conexión, con la build de 4 bits ejecutándose en un Apple M2.
- Traducción y resumen entre inglés y lenguas indias: el vocabulario de 65.536 tokens y el entrenamiento multilingüe permiten tareas de paráfrasis, resumen y traducción aproximada en contextos educativos o de soporte interno.
- Educación y divulgación en lengua materna: la model card incluye ejemplos de explicación de conceptos (por ejemplo, fotosíntesis) en bengalí y tamil, lo que encaja con aplicaciones de tutoría para estudiantes en zonas con conectividad limitada.
- Prototipado rápido en notebooks y Colab: existe un quickstart en Colab y una demo Space, útiles para evaluar el modelo antes de integrarlo en un pipeline mayor.
- Generación de contenido corto en hinglish: útil para redes sociales o mensajería en contextos urbanos de India donde se mezcla inglés e hindi.
- Investigación en modelos pequeños multilingües: base para experimentos de ajuste fino (fine-tuning) en lenguas de bajos recursos, dado el tamaño reducido y la disponibilidad de builds BF16 y GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la build de 4 bits fue verificada en identidad, hindi y aritmética en un Apple M2, sin cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 1,57B parámetros, la build BF16 ocuparía aproximadamente 3,2 GB de pesos; la build 8-bit en torno a 1,6 GB y la 4-bit alrededor de 0,8-1 GB, más la caché KV (2 KV heads, head dim 256, 28 capas).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. La model card confirma ejecución en un Apple M2 en la build de 4 bits.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama base; también en GPUs NVIDIA/AMD convencionales mediante los formatos GGUF y BF16 publicados en repositorios separados, aunque el repositorio MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada en la model card), `transformers` (5.19.0), Ollama (existe versión publicada en ollama.com/compactintelligence/terminus-1), GGUF para llama.cpp y derivados.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito importante: ejecución con `trust_remote_code=True` por el archivo de arquitectura personalizado `spark2_5.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus-1-MLX | 1,57B | Ventana deslizante 512 tokens (contexto total no disponible) | 8 idiomas (en + 7 índicos) | Compact Open Model License v1.0 | MLX, GGUF, BF16, Ollama |
| Modelos comparables de 1-2B multilingües | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría (small language model multilingüe centrado en lenguas indias), por lo que no se ofrece una comparativa numérica fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado en lenguas indias e inglés, es previsible un sesgo hacia contenidos y perspectivas de la India.
- Riesgo de alucinación: no cuantificado; como modelo de 1,57B parámetros, la fiabilidad factual en tareas de conocimiento general y aritmética es limitada, y la model card solo confirma verificación de identidad, hindi y aritmética básica en la build 4-bit.
- Limitaciones de contexto: la ventana deslizante de 512 tokens por capa sliding-window restringe la atención efectiva en secuencias largas; el contexto total no está documentado.
- Restricciones de licencia: uso comercial gratuito solo por debajo de USD 1M de ingresos anuales; por encima es necesario contactar con el autor o negociar una licencia comercial.
- Caveat de producción: el modelo requiere `trust_remote_code=True` y revisión manual de `spark2_5.py`; las builds de 8 bits y BF16 no se han vuelto a ejecutar tras la actualización del loader, según la model card.
- La salida cuantizada puede diferir de la BF16, por lo que conviene validar la build elegida antes de desplegar en producción.
- No se documenta soporte de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Repositorio MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Licencia: https://huggingface.co/compactintelligence-ai/Terminus-1/blob/main/LICENSE
- Ollama: https://ollama.com/compactintelligence/terminus-1
- Demo Space: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- GitHub: https://github.com/varun29-git/terminus-1
- Integración MLX: https://github.com/varun29-git/terminus-1/tree/main/integrations/mlx
- Colab quickstart: https://colab.research.google.com/github/varun29-git/terminus-1/blob/main/notebooks/terminus1_quickstart.ipynb
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
