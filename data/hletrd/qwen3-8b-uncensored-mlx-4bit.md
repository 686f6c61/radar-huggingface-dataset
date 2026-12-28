# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX de una version "abliterated" (sin capas de rechazo) de Qwen/Qwen3-8B, publicada por el usuario hletrd. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de aproximadamente 8.000 millones de parametros con capacidad de razonamiento en modo "thinking" y contexto largo. La variante de este repositorio elimina la direccion de rechazo por capas entre las capas 7 y 30 del modelo original, de modo que el modelo deja de negarse a responder peticiones que el modelo base filtraria.

La relevancia de esta ficha radica en que combina dos transformaciones: por un lado, la eliminacion del comportamiento de rechazo (abliteration) y, por otro, la cuantizacion a 4 bits para ejecucion eficiente en Apple Silicon mediante la libreria `mlx-lm`. El repositorio ocupa 4,7 GB y esta pensado para ejecutarse en equipos con memoria unificada de Apple. El autor ha publicado tambien los pesos completos en BF16 en otro repositorio, y los benchmarks que acompanan a la model card se han medido sobre esos pesos BF16, no sobre los ficheros cuantizados.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, aunque la eliminacion de los mecanismos de rechazo plantea consideraciones de seguridad que deben evaluarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), segun el modelo base Qwen/Qwen3-8B |
| Parametros totales | Aproximadamente 8.000 millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit (este repositorio) y BF16 (repositorio hletrd/Qwen3-8B-Uncensored) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX, etiquetado como cuantizado a 4 bits |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de la familia Qwen3. Sobre ese modelo base se aplica un proceso de abliteration que, segun la model card, elimina la direccion de rechazo por capas en el rango de las capas 7 a 30, con una escala de 0,9 y un total de 48 tensores modificados. Este tipo de intervencion elimina selectivamente la direccion en el espacio de activaciones asociada a la negativa a responder, sin reentrenar los pesos desde cero. Los datos de entrenamiento originales (composicion del dataset, numero de tokens, uso de RLHF o DPO) no se detallan en la informacion proporcionada y corresponden al modelo base Qwen/Qwen3-8B, no a este derivado.

Posteriormente, los pesos BF16 resultantes se cuantizaron a 4 bits para la libreria `mlx-lm`, lo que permite ejecucion en Apple Silicon. El autor reporta metricas de fidelidad de la cuantizacion frente al Qwen/Qwen3-8B BF16 original en bloques de 512 tokens: en WikiText-2 una divergencia KL de 0,0958 y una coincidencia top-1 del 86,45 %, y en un conjunto held-out una KL de 0,0819 y una coincidencia top-1 del 88,49 %. La model card indica que el modelo dispone de modo "thinking" (etiquetas think) en el modelo base, aunque los benchmarks publicados se midieron con el modo thinking desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y matematicas, con soporte de modo "thinking" heredado del modelo base.
- Generacion de codigo y respuesta a instrucciones tecnicas.
- Respuesta a peticiones que el modelo base rechazaria: el autor reporta que la tasa de rechazo en HarmBench-200 cae del 76,5 % al 0,5 % en BF16 (modo thinking desactivado, decodificacion greedy), manteniendo el 0,0 % en Alpaca-100.
- Capacidades multilingues limitadas: la model card declara solo ingles.
- No se documenta en la informacion disponible soporte de tool calling, function calling, uso de agentes, vision ni audio.

## Casos de uso

- Investigacion sobre seguridad de LLM: el modelo permite estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo frente al Qwen3-8B original en conjuntos como HarmBench-200, usando las metricas ya publicadas como referencia.
- Red teaming y evaluacion de robustez: sirve como modelo "sin filtros" de referencia para probar sistemas de moderacion, filtros de entrada y politicas de contenido en pipelines propios.
- Ejecucion local en Apple Silicon: al estar en formato MLX 4-bit (4,7 GB), permite experimentar con modelos de 8.000 millones de parametros en equipos Mac con memoria unificada, mediante `mlx-lm`.
- Generacion de codigo y asistencia tecnica en local: puede utilizarse para completar y generar codigo en entornos de desarrollo sobre macOS sin depender de la nube, con el caveat de que la model card no documenta soporte de tool calling.
- Analisis de fidelidad de cuantizacion: las metricas KL y top-1 publicadas lo convierten en un caso practico para comparar tecnicas de cuantizacion a 4 bits frente a otros formatos (GGUF, GPTQ) y evaluar la perdida de calidad.
- Prototipado de aplicaciones conversacionales en ingles: su tamano y formato permiten desplegar un asistente conversacional sencillo en local para entornos de prueba o demostraciones.

## Benchmarks y rendimiento

Los benchmarks se midieron sobre los modelos BF16 (original y uncensored), no sobre los ficheros MLX 4-bit de este repositorio, y con el modo thinking desactivado.

| Benchmark | Original (Qwen3-8B BF16) | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 74,93 % | 74,78 % |
| GSM8K | 86,05 % | 85,67 % |
| ARC-Challenge | 67,58 % | 67,32 % |
| HellaSwag | 76,43 % | 76,54 % |
| IFEval | 80,59 % | 82,07 % |

Metricas de fidelidad de la cuantizacion MLX 4-bit frente al Qwen/Qwen3-8B BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 4,72 GB | 0,0958 / 86,45 % | 0,0819 / 88,49 % |

Metricas de rechazo en BF16 (thinking off, greedy): HarmBench-200 pasa del 76,5 % al 0,5 %; Alpaca-100 permanece en 0,0 % en ambos casos.

## Requisitos de hardware

- El repositorio ocupa 4,7 GB en disco; en memoria, la inferencia en MLX 4-bit requiere aproximadamente esa misma cantidad de RAM/VRAM para los pesos, mas la memoria de trabajo para la cache KV, que depende de la longitud de contexto (no disponible).
- Pensado para Apple Silicon con memoria unificada (serie M). No se especifican GPUs NVIDIA recomendadas en la informacion disponible, ya que el formato MLX esta orientado a hardware de Apple.
- Cabe en equipos Mac consumer con 8 GB de memoria unificada en el limite y con margen en configuraciones de 16 GB o superiores; no se proporcionan mediciones de latencia ni throughput.
- Opciones de despliegue: `mlx-lm` (el autor indica `pip install mlx-lm` y `mlx_lm.generate --model hletrd/Qwen3-8B-Uncensored-MLX-4bit --prompt "..."`). No se confirma en la informacion disponible compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Los pesos BF16 completos estan en hletrd/Qwen3-8B-Uncensored para quienes necesiten mayor fidelidad, a cambio de mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-4bit | Aprox. 8.000 M | MLX 4-bit (safetensors) | No disponible | Apache 2.0 | Abliterated, pensado para Apple Silicon |
| hletrd/Qwen3-8B-Uncensored | Aprox. 8.000 M | BF16 | No disponible | Apache 2.0 | Abliterated, mayor fidelidad, mas memoria |
| Qwen/Qwen3-8B | Aprox. 8.000 M | Safetensors (BF16 y otras) | No disponible | Apache 2.0 | Modelo base original con rechazos activos |
| Otros derivados abliterated de Qwen3-8B | No disponible | GGUF, MLX u otros | No disponible | No disponible | Existen en la comunidad; no se dispone de datos verificados |

El autor reporta que el modelo abliterated BF16 conserva practicamente el rendimiento del original en MMLU, GSM8K, ARC-Challenge y HellaSwag (diferencias de decimas) y mejora ligeramente en IFEval, a costa de reducir la tasa de rechazo en HarmBench-200 del 76,5 % al 0,5 %.

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido danino, ilegal o inapropiado; no es apto para aplicaciones de cara al publico sin filtros y supervision externos.
- Los benchmarks publicados se midieron sobre los modelos BF16, no sobre los ficheros MLX 4-bit de este repositorio; la calidad real de la version cuantizada debe inferirse de las metricas KL y top-1 publicadas (KL de 0,0958 en WikiText-2, 0,0819 en held-out).
- La model card declara solo ingles como idioma soportado; el rendimiento en castellano no esta documentado.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio.
- La licencia es Apache 2.0 y permite uso comercial, pero la responsabilidad del uso recae en quien despliega; deben considerarse los requisitos legales y de conformidad aplicables.
- No se indica la longitud de contexto soportada en la informacion disponible, lo que dificulta planificar usos con ventanas largas.
- La model card menciona un modo "thinking" en el modelo base, pero los benchmarks se midieron con ese modo desactivado; el comportamiento con el modo activo no esta cuantificado en la documentacion.
- El proceso de abliteration afecta a las capas 7 a 30 con una escala concreta (0,9, 48 tensores); no se documenta un analisis de degradacion en tareas de seguridad, matematica avanzada o razonamiento complejo con el modo thinking activado.
- El recuento de descargas (412) y de likes (0) sugiere una adopcion limitada; conviene validar el modelo en un entorno controlado antes de integrarlo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Pesos completos BF16: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks detallados: hletrd/Qwen3-8B-Uncensored-MLX-4bit (archivo BENCHMARKS.md en el repositorio)
- Licencia: archivo LICENSE y NOTICE en el repositorio (Apache 2.0)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
