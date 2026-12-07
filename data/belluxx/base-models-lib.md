# Belluxx/base-models-lib

## Resumen

Belluxx/base-models-lib es un repositorio agregador publicado en Hugging Face que recopila versiones GGUF de modelos base (preentrenados, sin ajuste instructivo) de los principales laboratorios abiertos. Lo desarrolla el usuario Belluxx y no constituye un modelo entrenado desde cero, sino una librería de conversiones: cada entrada es una cuantización de un modelo base ajeno, organizada por empresa, familia y generación. Resuelve un problema práctico: encontrar GGUF de modelos base es difícil porque la demanda fuera del ámbito investigador es baja y la mayoría de conversiones se centran en variantes instruct.

El repositorio cubre más de 50 modelos base de AI2 (OLMo-2 y OLMo-3), Alibaba (Qwen2.5, Qwen3 y Qwen3.5), Google (Gemma 2, Gemma 3 y Gemma 4), IBM (Granite 3.3 y 4.1), Meta (Llama 3.1), Mistral (Mistral 7B, Nemo, Small y Ministral 3), NVIDIA (Nemotron 3 y 3.5), LiquidAI, HuggingFaceTB y Arcee. Cada modelo se ofrece en dos cuantizaciones, bf16 y Q8_0, generadas con la misma versión de llama.cpp (commit 4f96610), lo que garantiza coherencia en el proceso de conversión.

El dato de parámetros reportado en safetensors (32.234.279.936) corresponde a la entrada de mayor tamaño del repositorio, no a un único modelo. El repositorio ocupa 1979,1 GB en total, reflejo de la suma de todas las conversiones. Es relevante ahora porque facilita la experimentación con modelos base para investigación, ajuste fino y evaluación de representaciones internas, sin tener que convertir manualmente cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variable segun modelo incluido (transformer denso y MoE en las entradas Nemotron y Qwen3-30B-A3B) |
| Parametros totales | Desde 270M (Gemma 3 270m) hasta 36B (Seed-OSS-36B-Base); el mayor safetensors reportado suma 32.234.279.936 |
| Parametros activos | No aplica de forma general; las entradas MoE incluidas (Nemotron 3 Nano 30B-A3B, Nemotron 3.5 Lightning 30B-A3B, Qwen3-30B-A3B-Base, Qwen3.5-35B-A3B-Base) activan aproximadamente 3B por token |
| Longitud de contexto | Variable: 4K (OLMo-2), 32K (Qwen2.5-0.5B/3B, Qwen3), 64K (OLMo-3), 128K (Qwen2.5-1.5B/7B/14B/32B) |
| Tipos de cuantizacion | bf16 y Q8_0 |
| Idiomas soportados | No disponible (depende de cada modelo base incluido) |
| Licencia | per-model; cada carpeta incluye la licencia del modelo original (Apache-2.0, Qwen Research, Gemma, Llama, etc.) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ningún modelo. Su aportación técnica es la conversión sistemática a GGUF de checkpoints base publicados por terceros, usando una única versión de llama.cpp (commit 4f96610) para todas las entradas. La arquitectura, los datos de entrenamiento y las innovaciones (atención, MoE, contexto extendido) son las de cada modelo original: OLMo-2 y OLMo-3 de AI2 con contextos de 4K y 64K respectivamente, Qwen2.5 y Qwen3 de Alibaba con ventanas de hasta 128K, Gemma 2/3/4 de Google, Granite de IBM, Llama 3.1 de Meta, Mistral y Ministral de Mistral AI, Nemotron de NVIDIA y SmolLM3 de HuggingFaceTB, entre otros.

La estructura de directorios sigue el patrón `company/family/generation/Model/`, y cada carpeta de modelo incorpora el archivo de licencia original. Al tratarse de modelos base (no instruct), no han pasado por RLHF ni DPO en esta distribución; son checkpoints preentrenados pensados para ajuste fino, evaluación de capacidades crudas y experimentación con representaciones.

## Capacidades

- Generación de texto autoregresiva a partir de checkpoints base, sin alineación instructiva.
- Razonamiento y conocimiento general heredados de cada modelo original (Qwen, Gemma, Llama, OLMo, etc.).
- Capacidad de código y matemáticas en los modelos base que la hayan adquirido en preentrenamiento.
- Punto de partida para ajuste fino supervisado y RLHF/DPO por parte del usuario.
- Soporte de tool calling y function calling: no disponible de forma nativa, al ser modelos base.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingües: dependen del modelo base concreto; no se documenta un conjunto común.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en esta distribución; las entradas son exclusivamente de texto.

## Casos de uso

- Investigación en interpretabilidad: cargar los GGUF bf16 de OLMo-2 u OLMo-3 para analizar activaciones y representaciones internas con pesos casi idénticos al original, aprovechando que AI2 publica checkpoints intermedios y datos de entrenamiento.
- Ajuste fino con recursos limitados: partir de las versiones Q8_0 o bf16 de Qwen2.5-7B o Llama-3.1-8B para tareas específicas de dominio, con la ventaja de disponer de un GGUF verificado y convertible a otros formatos.
- Evaluación comparativa de modelos base: desplegar varias entradas del repositorio con llama.cpp y medir perplejidad o rendimiento en tareas downstream bajo el mismo runtime y la misma versión de conversión.
- Destilación y generación de datos sintéticos: usar un modelo base grande (Qwen2.5-32B, OLMo-2-0325-32B) en bf16 para generar corpus de entrenamiento que alimenten modelos más pequeños.
- Experimentación con arquitecturas MoE: probar Nemotron 3 Nano 30B-A3B o Qwen3-30B-A3B-Base en Q8_0 para estudiar el equilibrio entre parámetros totales y activos con un coste de inferencia cercano al de un modelo de 3B.
- Desarrollo de pipelines de conversión: reutilizar la organización del repositorio como referencia para convertir y publicar GGUF de otros checkpoints base con una versión fijada de llama.cpp.
- Docencia y formación: disponer de modelos base pequeños (Gemma 3 270m, Qwen2.5-0.5B, SmolLM3-3B-Base) para explicar preentrenamiento y decodificación sin la complejidad de un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias; el rendimiento depende del modelo base de cada entrada y de la cuantización utilizada (bf16 o Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia: proporcional al tamaño de cada entrada. Ejemplos del repositorio: Qwen2.5-0.5B Q8_0 ocupa 0,5 GB; OLMo-2-1124-7B Q8_0, 7,8 GB; Qwen2.5-14B Q8_0, 15,7 GB; OLMo-2-0325-32B Q8_0, 34,3 GB; Seed-OSS-36B-Base en bf16 requiere del orden de 72 GB.
- GPU recomendadas: RTX 4090 (24 GB) para entradas de hasta 14B en Q8_0; A100 40/80 GB o H100 para los modelos de 32B-36B en bf16; configuraciones multi-GPU para las entradas de mayor tamaño.
- Cabe en GPU de consumo: sí para los modelos de hasta 7B-8B en Q8_0 en tarjetas de 8-12 GB, y hasta 14B en Q8_0 en una RTX 4090. Los modelos de 32B o más requieren cuantizaciones adicionales no incluidas en el repositorio.
- Opciones de despliegue: llama.cpp y Ollama de forma nativa por el formato GGUF; también es posible reconvertir a safetensors para vLLM o TGI, aunque el repositorio no ofrece esos formatos.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Repositorio | Contenido | Formatos | Cobertura | Licencia |
|---|---|---|---|---|
| Belluxx/base-models-lib | Más de 50 modelos base de 12 laboratorios | GGUF bf16 y Q8_0 | Amplia, centrada en base | per-model |
| TheBloke (histórico) | Cuantizaciones GGUF de modelos instruct y base | GGUF múltiples | Amplia pero desactualizada | per-model |
| bartowski | Cuantizaciones GGUF de modelos populares | GGUF múltiples (Q4, Q5, Q8, etc.) | Fuerte en instruct | per-model |
| Repositorios oficiales (Qwen, AI2, Google) | Pesos originales | safetensors | Por familia | La de cada modelo |

La diferencia principal frente a alternativas es la especialización en modelos base y la homogeneidad del proceso de conversión, mientras que repositorios como bartowski priorizan variedad de cuantizaciones sobre modelos instruct.

## Limitaciones y advertencias

- No es un modelo único: el dato de parámetros y el tamaño del repo corresponden al conjunto, no a una entrada concreta; hay que consultar la tabla interna para cada modelo.
- Los modelos base no están alineados: generan texto sin seguir instrucciones de forma fiable y pueden producir contenido inapropiado; no son aptos para producción conversacional sin ajuste.
- Riesgo de alucinación elevado en tareas de conocimiento factual, especialmente en los modelos de menor tamaño.
- Idiomas y contextos varían por entrada; no hay una ficha unificada de idiomas.
- Licencias heterogéneas: algunas entradas usan Apache-2.0, pero otras (Qwen Research, Gemma, Llama) imponen restricciones de uso comercial que deben revisarse modelo a modelo.
- Solo se ofrecen bf16 y Q8_0; no hay cuantizaciones de 4 o 5 bits, lo que limita el despliegue en hardware modesto para los modelos grandes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- La fecha de creación indicada (2026-12-06) es posterior a la de esta ficha; conviene verificar la integridad y vigencia de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Belluxx/base-models-lib
- Licencia del repositorio: https://huggingface.co/Belluxx/base-models-lib/blob/main/README.md
- Modelos base destacados referenciados: https://huggingface.co/allenai/OLMo-2-0325-32B, https://huggingface.co/allenai/Olmo-3-1125-32B, https://huggingface.co/Qwen/Qwen2.5-32B, https://huggingface.co/Qwen/Qwen3-30B-A3B-Base, https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Base, https://huggingface.co/google/gemma-3-27b-pt, https://huggingface.co/meta-llama/Llama-3.1-8B, https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503, https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- llama.cpp (runtime de conversión, commit 4f96610): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
