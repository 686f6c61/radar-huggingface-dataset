# mlx-community/kev-9b-8bit

## Resumen

`mlx-community/kev-9b-8bit` es la conversión a formato MLX, cuantizada a 8 bits, del modelo `jaredpalmer/kev-9b`. No es un modelo generativo al uso: se trata de un modelo de decisión (pipeline `text-classification`) construido sobre el backbone Qwen3.5-9B-Base, al que se le ha fusionado un adaptador LoRA y se le ha añadido una cabeza de puntero (`head.pt`) que produce probabilidades calibradas para una decisión binaria o multiclase sobre un registro de entrada. El paquete lo publica la comunidad `mlx-community` para su uso en Apple Silicon mediante la librería MLX.

El modelo resuelve el problema de aplicar un clasificador de decisión calibrado con un coste de memoria y de carga reducido en hardware Apple. Frente a la ruta nativa de Kev (que carga el LoRA sin fusionar), esta build fusiona el adaptador en los pesos base, cuantiza a 8 bits con `quantize_model` de mlx-lm (afín, tamaño de grupo 64, ~8,5 bits por peso) y mantiene la cabeza de puntero en fp32 con su temperatura ajustada. El resultado es un artefacto de 9,5 GB con 8.953.801.728 parámetros que reproduce casi exactamente las respuestas de la versión bf16.

Es relevante porque demuestra un patrón de empaquetado reproducible (exportador propio, parche del loader y comparativa medida de fidelidad entre precisiones) para modelos de decisión derivados de un LLM base, con licencia Apache-2.0 y trazabilidad de linaje conservada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-9B-Base con adaptador LoRA fusionado y cabeza de puntero para decisión |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (group size 64, ~8,5 bits por peso); existe build bf16 y build 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); cabeza de puntero en `head.pt` (fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base (revisión `68c46c4b`) sobre el que se ha fusionado un adaptador LoRA en fp32 sobre CPU, redondeado una vez a bf16 y después cuantizado a 8 bits. La cabeza de puntero (`head.pt`) se mantiene intacta en fp32, incluyendo su temperatura ajustada para calibración. La fusión del adaptador replica exactamente la que sirve el backend MLX propio de Kev, de modo que las probabilidades coinciden con la ruta nativa.

La conversión se realizó con mlx-lm 0.31.3 y el módulo `mlx_export` incluido en el repositorio. El loader requiere dos piezas adicionales al repositorio de Kev: `code/mlx_export.py` (nuevo módulo) y `code/mlx_model.patch`, que lee el tamaño oculto desde la norma final para que una tabla de embeddings cuantizada siga dimensionando correctamente la cabeza de puntero. Estas piezas están propuestas en el PR `jaredpalmer/kev#302`. No se ha entrenado ni modificado nada respecto al Kev-9B público: es un reempaquetado.

## Capacidades

- Clasificación de decisión sobre registros: produce probabilidades calibradas mediante una cabeza de puntero, no texto libre.
- Puntuación de registros individuales con prefill computacionalmente dominante.
- Interfaz de servicio compatible con `kev.mlx_model.MLXDecisionModel` (métodos `encode` y `probs`).
- Backbone cargable como carpeta mlx-lm estándar mediante `mlx_lm.utils.load_model`.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales en esta build.
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de decisiones en pipelines locales sobre Apple Silicon: el modelo puntúa registros y devuelve probabilidades calibradas, adecuado para umbrales ajustados cuando se usa la build de 8 bits (un cambio de respuesta en 300 frente a bf16).
- Clasificación por lotes en portátiles o equipos de sobremesa con chip M-series: la build de 8 bits ocupa 9,9 GB de pico en MLX y carga en 1,9 s, lo que permite iterar sobre conjuntos de desarrollo sin GPU dedicada.
- Evaluación de umbrales calibrados: al conservar la temperatura de la cabeza en fp32, las probabilidades son utilizables para decisiones con corte probabilístico; conviene evitar la build de 4 bits por su desviación de hasta 0,54 en algunas probabilidades.
- Servicio de decisión embebido en aplicaciones macOS: la interfaz `MLXDecisionModel` permite integrar la puntuación en procesos nativos sin depender de un servidor de inferencia.
- Reproducción de linaje y auditoría: el repositorio conserva `source-README.md` y `source-provenance.json` del modelo original, útil para trazabilidad en entornos regulados.
- Prototipado de clasificadores derivados de LLM: sirve como referencia de cómo fusionar un LoRA y cuantizar manteniendo fidelidad, replicable para otros adaptadores sobre Qwen3.5.

## Benchmarks y rendimiento

Medido en un M4 Max (64 GB) sobre 300 registros de desarrollo limpios de decision-v7:

| Build | max \|dp\| vs bf16 | argmax flips | accuracy | s / registro | carga | pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta MLX LoRA de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8 bits (recomendada) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4 bits | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

La velocidad es idéntica entre las tres precisiones porque la puntuación de un registro está dominada por el prefill, no por la lectura de pesos.

## Requisitos de hardware

- VRAM/pico de memoria en MLX: 9,9 GB para 8 bits, 5,9 GB para 4 bits, 17,5 GB para bf16.
- Hardware de referencia: Apple M4 Max con 64 GB; se espera funcionamiento en otros chips M-series con memoria unificada suficiente.
- Cabe en equipos consumer Apple con al menos 16 GB de memoria unificada para la build de 4 bits y 16-24 GB para la de 8 bits, según el resto de la carga del sistema.
- Despliegue mediante MLX y el loader de Kev (`kev.mlx_export.load`); el backbone también es cargable con `mlx_lm.utils.load_model`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia: 0,38 s por registro en la build de 8 bits en M4 Max; carga de 1,9 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (decision-v7) | Licencia | Formato |
|---|---|---|---|---|---|
| kev-9b-8bit | 8,95 B | no disponible | 0,891 | Apache-2.0 | MLX safetensors |
| kev-9b-bf16 | 8,95 B | no disponible | 0,893 | Apache-2.0 | MLX safetensors |
| kev-9b (ruta MLX LoRA) | 8,95 B | no disponible | 0,893 | Apache-2.0 | LoRA + base |
| kev-9b 4 bits | 8,95 B | no disponible | 0,889 | Apache-2.0 | MLX safetensors |

No se dispone de comparación con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La build de 4 bits altera aproximadamente 1 respuesta de cada 27 y desplaza probabilidades hasta 0,54: no es adecuada para umbrales calibrados.
- La build de 8 bits cambia 1 respuesta de cada 300 frente a bf16; aceptable en la mayoría de casos, pero a tener en cuenta en decisiones de alto riesgo.
- El modelo es un clasificador de decisión, no un generador: no admite prompts abiertos, tool calling ni razonamiento multi-step.
- Idiomas soportados y longitud de contexto no documentados; no asumir cobertura multilingüe.
- Requiere aplicar un parche al repositorio de Kev (`mlx_model.patch`) mientras el PR #302 no se fusione; la interfaz puede cambiar.
- Dependencia de hardware Apple Silicon y de MLX; no hay ruta de despliegue documentada para CUDA.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración incorrecta si se usa fuera de la distribución de decision-v7.
- Licencia Apache-2.0 permite uso comercial; conservar la atribución de `source-README.md` y `source-provenance.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/kev-9b-8bit
- Modelo base: https://huggingface.co/jaredpalmer/kev-9b
- Build bf16: https://huggingface.co/mlx-community/kev-9b-bf16
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- PR del loader: https://github.com/jaredpalmer/kev/pull/302
