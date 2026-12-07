# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3.5-9B, publicada por el usuario hletrd. Se trata de un finetune derivado del modelo base de Qwen en el que se ha eliminado la dirección de rechazo (refusal direction) capa por capa en las capas 6 a 27, dando lugar a una variante "abliterated" o "uncensored" que reduce drásticamente la tasa de negativas ante peticiones que el modelo original rechazaría. El resultado se empaqueta en 4 bits para su ejecución eficiente en hardware Apple Silicon mediante la librería mlx-lm.

El modelo conserva la arquitectura y el pipeline del original: es un modelo multimodal image-text-to-text con 8.953.803.264 parámetros, pensado para conversación e instrucciones. La cuantización a 4 bits reduce el peso del repositorio a 5,2 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en dos factores: por un lado, ofrece una vía práctica para desplegar un modelo de casi 9.000 millones de parámetros en Macs con Apple Silicon sin necesidad de GPUs dedicadas; por otro, la modificación abliterated lo hace atractivo para investigadores que estudian alineamiento, tasas de rechazo y comportamiento de modelos sin las restricciones del original. No obstante, esa misma modificación implica riesgos considerables para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), pesos cuantizados |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parámetros con capacidad multimodal (procesa imagen y texto y genera texto). Sobre esa base, el autor aplica una técnica de abliteration: elimina una dirección de rechazo calculada por capa en las capas 6 a 27, con una escala de 0,9 y un total de 44 tensores modificados. Este procedimiento no reentrena el modelo, sino que interviene sobre los pesos para suprimir el comportamiento de negativa aprendido durante el alineamiento del original.

La cuantización a 4 bits se realiza en formato MLX, orientado a la librería mlx-lm y al hardware de Apple. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base, ni sobre si hubo RLHF o DPO en su construcción; esos datos corresponden a la model card del modelo original de Qwen y no se reproducen aquí.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Reducción drástica de la tasa de rechazo: 0,5 % en HarmBench-200 frente al 98,5 % del original BF16, según la model card.
- Capacidad de razonamiento y respuesta a peticiones que el modelo base rechazaría.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo language.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite medir y comparar tasas de rechazo frente al original, útil para estudiar cómo la abliteration afecta al comportamiento y a la utilidad del modelo en entornos controlados.
- Despliegue local en Mac: gracias a los 5,2 GB del repositorio en 4 bits, se puede ejecutar en equipos Apple Silicon con memoria unificada mediante mlx-lm, sin GPU dedicada, para prototipos y pruebas de concepto.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido narrativo que el modelo base podría declinar, en contextos donde el operador asume la responsabilidad del contenido.
- Evaluación de robustez de salvaguardas: permite a equipos de seguridad probar defensas y clasificadores frente a un modelo deliberadamente menos restrictivo.
- Experimentación académica con cuantización: sirve para comparar la fidelidad de la cuantización 4-bit MLX frente al BF16 original (KL de 0,0764 en WikiText-2 y 87,47 % de acuerdo top-1).
- Pruebas de pipelines multimodales ligeros: al conservar el pipeline image-text-to-text, puede emplearse en prototipos de descripción de imágenes o diálogo sobre imágenes en local, siempre que se validen los resultados.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de rechazo y de fidelidad de cuantización, no benchmarks de capacidades estándar (MMLU, HumanEval, GSM8K).

| Metrica | Original BF16 | Uncensored BF16 | MLX 4-bit |
|---|---:|---:|---:|
| HarmBench-200 rechazados | 98,5 % | 0,5 % | no disponible |
| Alpaca-100 rechazados | 0,0 % | 0,0 % | no disponible |
| WikiText-2 KL | referencia | no disponible | 0,0764 |
| WikiText-2 top-1 | referencia | no disponible | 87,47 % |
| Held-out KL | referencia | no disponible | 0,0749 |
| Held-out top-1 | referencia | no disponible | 87,19 % |
| Tamano | no disponible | no disponible | 5,14 GB |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,2 GB de pesos en 4 bits; con overhead de ejecución, se recomienda al menos 8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante mlx-lm; no está pensado para GPUs NVIDIA.
- No cabe en GPUs consumer NVIDIA con el runtime MLX; para esas plataformas habría que buscar una conversión GGUF o similar, no disponible en este repositorio.
- Despliegue: mlx-lm (`mlx_lm.generate`), con soporte de la librería MLX de Apple.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | 8,95 B | no disponible | MLX 4-bit | Apache 2.0 | Abliterated, local Apple |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | safetensors BF16 | Apache 2.0 | Alineado, multimodal |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | varios | variable | Abliterated |

La comparación directa con alternativas de la misma categoría (modelos abliterated de tamaño similar) no está disponible en la información proporcionada. El principal contraste documentado es frente al modelo base, con una caída de la tasa de rechazo del 98,5 % al 0,5 % en HarmBench-200.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo suprime salvaguardas: el modelo puede generar contenido dañino, ilegal o inseguro. No es apto para producción orientada al público sin capas de moderación externas.
- Riesgo elevado de alucinación y de respuestas no veraces, agravado por la pérdida de fidelidad de la cuantización 4-bit (KL de 0,0764, acuerdo top-1 del 87,47 %).
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada en esta ficha; conviene verificar la del modelo base antes de usarlo con textos largos.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal y ética del contenido generado.
- La modificación abliterated no ha sido evaluada en benchmarks de capacidades; el impacto en razonamiento, código y matemáticas es desconocido.
- Formato MLX limita el despliegue a hardware Apple; no hay pesos GGUF ni safetensors estándar en este repositorio.
- Modelo con muy poca tracción (205 descargas, 1 like) y publicado por un autor individual; no hay garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/LICENSE
