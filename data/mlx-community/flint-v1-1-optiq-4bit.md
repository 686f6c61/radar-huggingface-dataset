# mlx-community/flint-v1.1-OptiQ-4bit

## Resumen

`mlx-community/flint-v1.1-OptiQ-4bit` es una cuantización mixta de precisión del modelo `RecursiveSI/flint-v1.1`, una versión actualizada del modelo mixture-of-experts (MoE) de Recursive orientado a agentes de código. La publica la organización mlx-community y está pensada para ejecutarse en local sobre Apple Silicon mediante MLX, sin PyTorch ni servicios en la nube.

La cuantización utiliza el método OptiQ de mlx-optiq, que asigna un ancho de bits distinto a cada capa: 116 capas en 4 bits y 417 capas en 8 bits. El resultado ocupa 27,5 GB en disco. La etiqueta "4bit" identifica a la familia de cuantizaciones, no a un promedio de bits, del mismo modo que llama.cpp nombra sus cuantizaciones mixtas.

Es relevante porque permite ejecutar en hardware de Apple un modelo MoE de gran tamaño destinado a generación de código y uso como agente, con una degradación de precisión controlada por capa. La asignación de bits no se volvió a medir para este modelo: se reutilizó de `flint-OptiQ-4bit`, que comparte arquitectura y tamaños de capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), según etiquetas del repositorio; detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repositorio está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta de precisión OptiQ: 116 capas en 4 bits y 417 capas en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, `RecursiveSI/flint-v1.1`, es un mixture-of-experts de Recursive orientado a agentes de programación. No se dispone de información sobre el número de expertos, las dimensiones de las capas, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha es la cuantización mixta OptiQ: se elige un ancho de bits por capa en lugar de aplicar un único formato a todos los pesos. La asignación concreta (116 capas a 4 bits, 417 capas a 8 bits) proviene de `flint-OptiQ-4bit` y se reutilizó aquí sin volver a medirse. El modelo requiere la librería `mlx-optiq` para registrar la arquitectura y los ficheros auxiliares (sidecars) al cargarlo con `mlx_lm`.

## Capacidades

- Generación de texto conversacional, con pipeline `text-generation`.
- Generación de código y resolución de problemas de programación (etiqueta `coding`; HumanEval de referencia en la familia).
- Uso como agente (etiqueta `agent`) y llamadas a funciones: la ficha del cuantizador incluye BFCL-V3 simple como métrica de la familia.
- Razonamiento y matemáticas: MMLU y GSM8K aparecen como métricas medidas en `flint-OptiQ-4bit`.
- Seguimiento de instrucciones: IFEval figura entre las métricas de la familia.
- Recuperación en contexto largo: HashHop figura entre las métricas de la familia; no se especifica la longitud de contexto nominal.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en un Mac: el modelo puede cargarse con `mlx_lm` y generar código o explicaciones sin conexión a la nube, aprovechando la cuantización mixta para caber en memoria unificada de Apple Silicon.
- Agente de código con llamadas a herramientas: la orientación a agentes y la métrica BFCL de la familia lo hacen adecuado para flujos de edición de archivos, ejecución de comandos y consulta de APIs mediante tool calling.
- Servidor compatible con OpenAI y Anthropic en red local: `optiq serve --model mlx-community/flint-v1.1-OptiQ-4bit` expone un endpoint que permite conectar clientes existentes sin modificar código.
- Automatización de tareas de razonamiento y matemáticas: los resultados de referencia de GSM8K (92,6 % en el cuantizado hermano) lo sitúan como candidato para resolución de problemas paso a paso en entornos privados.
- Procesamiento de conversaciones con contexto largo: la métrica HashHop de la familia sugiere recuperación sobre contextos extensos, útil para resúmenes de repositorios o documentos.
- Evaluación e investigación de cuantización mixta: al reutilizar la asignación de bits de `flint-OptiQ-4bit`, sirve para comparar el efecto de la cuantización entre versiones del modelo base en un mismo hardware.

## Benchmarks y rendimiento

Los resultados siguientes se midieron en `mlx-community/flint-OptiQ-4bit`, el cuantizado del que procede la asignación de bits. Este modelo no fue evaluado. Para sus propios resultados, la ficha remite a la model card del modelo base.

| Metrica (flint-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (razonamiento, 969 muestras) | 86,4 % |
| GSM8K (1000 muestras) | 92,6 % |
| IFEval (conjunto completo, estricto) | 90,2 % |
| BFCL-V3 simple (200 llamadas) | 87,0 % |
| HumanEval (164 problemas, pass@1) | 89,0 % |
| HashHop (recuperación en contexto largo) | 72,0 % |
| Capability Score (media de 6) | 86,20 |

## Requisitos de hardware

- Tamaño en disco: 27,5 GB; la memoria necesaria para inferencia será como mínimo del orden de ese tamaño más los buffers de contexto.
- Plataforma: Apple Silicon con MLX y la librería `mlx-optiq` instalada (`pip install -U mlx-optiq`).
- En Macs con menos memoria que el modelo, usar una versión de `mlx-optiq` posterior a la 0.9.5: las anteriores hacen streaming desde SSD pero se pasan del final de la respuesta.
- GPU recomendadas: no disponible; el modelo está orientado a memoria unificada de Apple Silicon, no a GPUs dedicadas.
- Despliegue: `mlx_lm` para inferencia en Python y `optiq serve` para un endpoint compatible con OpenAI y Anthropic.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| RecursiveSI/flint-v1.1 | Modelo base sin cuantizar | no disponible | no disponible | Apache 2.0 | Fuente de los pesos y de los resultados propios |
| mlx-community/flint-OptiQ-4bit | Cuantizado anterior con la misma asignación de bits | no disponible | no disponible | Apache 2.0 | Origen de los benchmarks de la familia |
| mlx-community/flint-v1.1-OptiQ-4bit | Este modelo | no disponible | no disponible | Apache 2.0 | No evaluado; 27,5 GB en disco |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado: las cifras de rendimiento corresponden a `flint-OptiQ-4bit`, no a esta versión.
- La asignación de bits por capa se heredó sin medirse de nuevo en este modelo, por lo que puede no ser óptima para `flint-v1.1`.
- No se dispone de datos sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la herramienta `mlx-optiq` que se distribuye aparte.
- Riesgo de truncado de respuestas en versiones de `mlx-optiq` anteriores a la 0.9.5 cuando la memoria es insuficiente.
- Dependencia de MLX: no es un formato portable a vLLM, llama.cpp u otros motores sin conversión previa.
- El repositorio no registra descargas ni likes y fue creado y actualizado el 2026-12-29, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/flint-v1.1-OptiQ-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantizado hermano: https://huggingface.co/mlx-community/flint-OptiQ-4bit
- Web del proyecto mlx-optiq: https://mlx-optiq.com/
- Catálogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentación de mlx-optiq: https://mlx-optiq.com/docs/
