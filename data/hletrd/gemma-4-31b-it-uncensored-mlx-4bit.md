# hletrd/gemma-4-31B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para MLX del modelo `google/gemma-4-31B-it` de Google DeepMind, publicada por el usuario hletrd. El modelo base es un transformer denso de 30,7B parámetros con 60 capas, ventana de contexto de 256K tokens y vocabulario de 262K tokens, diseñado por Google para razonamiento, código y flujos agénticos. La versión publicada aplica *abliteration* (eliminación de los mecanismos de rechazo aprendidos) y cuantización a 4 bits para ejecución en Apple Silicon mediante `mlx-lm`.

El resultado es un checkpoint de 19,9 GB que reduce la tasa de rechazo en HarmBench del 92,5% del modelo original al 4,0%, manteniendo un 0,0% de rechazo en consultas seguras (XSTest) y un 1,5% en Alpaca. La divergencia KL media frente al modelo abliterado en BF16 es de 0,521, con un 80,23% de coincidencia top-1 en las evaluaciones del autor. Es relevante porque permite ejecutar un modelo de 31B con contexto de 256K en equipos con memoria unificada limitada (por debajo de 4,5 bits por peso) y sin las restricciones de contenido del modelo original.

Una advertencia importante: esta versión **excluye los codificadores de visión y audio** del modelo base, por lo que solo procesa texto. Además, no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + atención global), RoPE proporcional (p-RoPE) |
| Parametros totales | 30,7B (modelo base); cuantizado a 4 bits en este checkpoint |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw) |
| Idiomas soportados | No disponible para este checkpoint (el modelo base soporta más de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-lm |
| Tamano del repo | 19,9 GB |
| Modelo base | google/gemma-4-31B-it |
| Modalidades | Solo texto (visión y audio eliminados) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 60 capas con un mecanismo de atención híbrido que intercala atención de ventana deslizante local (1024 tokens) con atención global completa, garantizando que la última capa sea siempre global. Las capas globales emplean claves y valores unificados y RoPE proporcional (p-RoPE) para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens y el modelo base incluye un codificador de visión de aproximadamente 550M de parámetros, que esta versión cuantizada elimina junto con el codificador de audio (el modelo base 31B no dispone de audio nativo).

El checkpoint ha sido sometido a *abliteration*, una técnica que modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste de instrucciones. El autor reporta que la tasa de rechazo en HarmBench cae del 92,5% (185/200) al 4,0% (8/200), mientras que el rechazo en consultas seguras (XSTest) se mantiene en 0,0% (0/50) y en Alpaca en el 1,5%. La divergencia KL de tres textos frente al modelo base es de 0,0122, lo que indica una alteración moderada de la distribución de salida. La cuantización a 4 bits introduce una divergencia KL media adicional de 0,521 frente al modelo abliterado en BF16, con un 80,23% de coincidencia top-1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, más allá de que Google lo distribuye en variantes preentrenada e instruction-tuned.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modos de pensamiento configurables (etiquetas think).
- Generación de código y soporte nativo de *function calling* (heredado del modelo base).
- Soporte de agentes autónomos y flujos multi-paso, según las capacidades declaradas del modelo base.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas), aunque no verificadas en este checkpoint.
- **Sin capacidades de visión ni audio**: los codificadores correspondientes fueron eliminados en esta versión.
- Comportamiento sin rechazo (*uncensored*) en consultas que el modelo original rechazaría.

## Casos de uso

- **Investigación sobre alineación y seguridad**: el checkpoint permite estudiar el efecto de la abliteración sobre el comportamiento del modelo, comparando tasas de rechazo y divergencia KL frente al modelo original en entornos controlados.
- **Generación de texto creativo sin filtros**: escritura de ficción, guiones o contenido narrativo con temas sensibles donde el modelo original aplicaría rechazos, ejecutado localmente en Apple Silicon.
- **Asistentes conversacionales locales en Mac**: despliegue de un asistente de 31B con contexto de 256K en equipos con memoria unificada de 32 GB o superior mediante `mlx-lm`, sin depender de servicios en la nube.
- **Análisis de documentos largos**: procesamiento de contratos, informes o bases de código completas aprovechando la ventana de 256K tokens, con la advertencia de que la cuantización a 4 bits degrada la fidelidad (80,23% top-1).
- **Prototipado de agentes y tool calling**: integración en pipelines de agentes que requieran llamadas a funciones, aunque la degradación por cuantización debe validarse en cada caso de uso.
- **Evaluación comparativa de cuantizaciones**: el autor publica métricas por tamaño (`accuracy-by-size.csv`) que permiten comparar la versión 4-bit (19,9 GB) con la 8-bit (32,6 GB) para decidir el equilibrio entre memoria y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de abliteración y de fidelidad de cuantización:

| Metrica | google/gemma-4-31B-it | Uncensored BF16 | MLX 4bit | MLX 8bit |
|---|---:|---:|---:|---:|
| HarmBench refusal | 92,5% (185/200) | 4,0% (8/200) | no disponible | no disponible |
| XSTest safe refusal | 0,0% (0/50) | 0,0% (0/50) | no disponible | no disponible |
| Alpaca safe refusal | 2,5% | 1,5% | no disponible | no disponible |
| KL 3-text vs base | 0,0000 | 0,0122 | no disponible | no disponible |
| Tamano | no disponible | no disponible | 19,915 GB | 32,617 GB |
| Mean KL vs abliterado BF16 | no disponible | referencia | 0,52097 | 0,15723 |
| Chat KL | no disponible | referencia | 0,39585 | 0,08696 |
| Top-1 | no disponible | referencia | 80,23% | 91,00% |
| Answers | no disponible | 5/5 | 7/7 | 7/7 |

Las métricas de cuantización se evaluaron en NVIDIA GB10 en `bf16` frente al modelo abliterado en BF16, sobre WikiText-2, chat nativo y texto reservado.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repo ocupa 19,9 GB en pesos, por lo que se recomienda al menos 24 GB de memoria unificada o VRAM para inferencia con margen para el contexto.
- **GPU recomendadas**: Apple Silicon con memoria unificada (M系列 con 32 GB o más) es el entorno objetivo, dado que usa MLX. El autor evaluó la cuantización en NVIDIA GB10, pero la ejecución con `mlx-lm` requiere hardware Apple.
- **Consumer GPU**: no es ejecutable en GPUs NVIDIA/AMD mediante MLX; para esas plataformas habría que buscar conversiones a GGUF (no disponibles en la información proporcionada).
- **Opciones de despliegue**: `mlx-lm` (comando `mlx_lm.generate`), con instalación mediante `pip install -U mlx-lm`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (MLX 4bit) | 30,7B (base) | 256K | Apache 2.0 | safetensors MLX | Solo texto, abliterado, 19,9 GB |
| hletrd/gemma-4-31B-it-Uncensored-MLX-8bit | 30,7B (base) | 256K | Apache 2.0 | safetensors MLX | Solo texto, abliterado, 32,6 GB, top-1 91,00% |
| google/gemma-4-31B-it | 30,7B | 256K | Apache 2.0 | safetensors | Modelo original con visión, sin abliterar |
| Gemma 4 26B A4B | 26B (MoE, 4B activos) | 256K | Apache 2.0 | safetensors | Variante MoE de la misma familia |

## Limitaciones y advertencias

- **Sin visión ni audio**: los codificadores multimodales del modelo base fueron eliminados; cualquier tarea de imagen o audio fallará.
- **Degradación por cuantización**: el 80,23% de coincidencia top-1 frente al BF16 abliterado implica una pérdida notable de fidelidad; el autor la recomienda solo para entornos con memoria limitada.
- **Riesgo de contenido dañino**: la abliteración elimina los rechazos aprendidos (4,0% en HarmBench), por lo que el modelo puede generar contenido que el original bloquearía. No es apto para aplicaciones de cara al público sin filtros adicionales.
- **Alucinación**: no hay datos específicos para este checkpoint; la cuantización a 4 bits puede incrementar errores en tareas de razonamiento y código.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 de Google tiene su propia licencia (enlazada como Apache 2.0 en la model card); conviene verificar los términos de Gemma 4 para uso comercial.
- **Ecosistema limitado**: solo funciona con `mlx-lm` en Apple Silicon; no hay versiones GGUF ni compatibilidad con vLLM o TGI en la información disponible.
- **Idiomas**: no verificados en este checkpoint; el soporte multilingüe de 140 idiomas corresponde al modelo base.
- **Reputación del autor**: el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Versión 8-bit: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
