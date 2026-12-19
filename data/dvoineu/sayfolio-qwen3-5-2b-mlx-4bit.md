# dvoineu/sayfolio-qwen3.5-2b-mlx-4bit

## Resumen

Sayfolio Mirror: Qwen3.5-2B-MLX-4bit es una distribución espejo (mirror) del repositorio `mlx-community/Qwen3.5-2B-MLX-4bit`, publicado por el usuario dvoineu bajo el identificador `dvoineu/sayfolio-qwen3.5-2b-mlx-4bit`. No es un modelo entrenado desde cero, sino una réplica bit-exacta de una cuantización de 4 bits en formato MLX del modelo base `Qwen/Qwen3.5-2B` de Alibaba Cloud (Qwen Team), fijada en el commit `93760be4f1f69842a46bc13dbdc0f19e291392a3` del repositorio original de mlx-community.

El modelo está pensado para ejecutarse en Apple Silicon mediante el framework MLX, con pesos cuantizados a 4 bits que reducen el espacio en disco (el repositorio ocupa 1,7 GB) frente a los pesos en precisión completa. La relevancia de esta publicación es logística: garantiza disponibilidad y trazabilidad de una versión concreta de la cuantización, útil para pipelines que requieren reproducibilidad por commit. La licencia es Apache 2.0, heredada del modelo original.

No se dispone de información detallada sobre arquitectura, datos de entrenamiento ni capacidades específicas más allá de las que se derivan del modelo base y de la cuantización MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B) |
| Parámetros totales | no disponible (el nombre del modelo sugiere ~2B, sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,7 GB |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación (RLHF, DPO, etc.) en la información disponible. El modelo es una cuantización de 4 bits en formato MLX del modelo base `Qwen/Qwen3.5-2B`, realizada por mlx-community y replicada de forma bit-exacta por dvoineu en este repositorio.

La única innovación técnica documentada es la cuantización a 4 bits para el framework MLX, orientada a inferencia eficiente en hardware de Apple (Apple Silicon). No se dispone de detalles sobre el método exacto de cuantización (por ejemplo, group size o esquema de escalado).

## Capacidades

No se han documentado capacidades específicas en la información proporcionada. Al tratarse de una cuantización del modelo base Qwen/Qwen3.5-2B, las capacidades serían las del modelo original, pero no se dispone de datos verificados en esta ficha sobre:

- Generación de texto, razonamiento, código o matemáticas.
- Soporte de tool calling o function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües.
- Capacidades especiales (modo thinking, visión, audio, etc.).

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 4 bits permiten ejecutar el modelo en Macs con chip Apple (M1/M2/M3/M4) mediante el framework MLX, sin necesidad de GPU dedicada.
- Reproducibilidad en pipelines de investigación: al ser un espejo bit-exacto fijado a un commit concreto, permite replicar experimentos con una versión inmutable de los pesos.
- Prototipado de aplicaciones de texto en local: útil para desarrolladores que quieran probar el modelo base Qwen3.5-2B en un entorno de escritorio antes de desplegarlo en producción.
- Distribución interna de modelos: el repositorio actúa como mirror para organizaciones que necesitan una copia controlada de la cuantización MLX.
- Evaluación comparativa de cuantizaciones: permite comparar el rendimiento de la versión 4-bit MLX frente a otras cuantizaciones del mismo modelo base.
- Educación y experimentación: adecuado para aprender a usar MLX y modelos cuantizados en un entorno de bajo consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 1,7 GB en disco, lo que da una referencia del tamaño de los pesos cuantizados a 4 bits, pero no se infiere VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para ejecución con MLX. No se dispone de datos para GPUs NVIDIA.
- Cabe en consumer GPU: no disponible (el formato MLX está orientado a Apple Silicon, no a CUDA).
- Opciones de despliegue: framework MLX (librería `mlx`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvoineu/sayfolio-qwen3.5-2b-mlx-4bit | no disponible (~2B según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX, 4-bit) |
| mlx-community/Qwen3.5-2B-MLX-4bit | no disponible (~2B según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX, 4-bit) |
| Qwen/Qwen3.5-2B | no disponible (~2B según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |

La diferencia principal entre las tres entradas es el formato: el modelo base está en precisión completa, mientras que las dos cuantizaciones MLX están en 4 bits y orientadas a Apple Silicon. El repositorio de dvoineu es un espejo bit-exacto del de mlx-community fijado a un commit concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser una cuantización de 4 bits, puede presentar degradación respecto al modelo base en precisión completa, aunque no se han publicado mediciones.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPUs NVIDIA con las herramientas habituales (vLLM, TGI). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha verificado el recuento de parámetros. La cuantización de 4 bits puede afectar la calidad de las respuestas frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dvoineu/sayfolio-qwen3.5-2b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantización MLX original: https://huggingface.co/mlx-community/Qwen3.5-2B-MLX-4bit
- Commit fijado: `93760be4f1f69842a46bc13dbdc0f19e291392a3` (repositorio mlx-community)
