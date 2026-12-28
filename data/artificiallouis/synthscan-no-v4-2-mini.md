# artificiallouis/SYNTHSCAN-NO-v4.2-Mini

## Resumen

SYNTHSCAN-NO-v4.2-Mini es un clasificador de texto especializado en deteccion de texto generado por IA para noruego (variantes `nb` — bokmal — y `nn` — nynorsk), desarrollado por el usuario artificiallouis. Se presenta como un fine-tuning de FacebookAI/xlm-roberta-large, un transformer encoder de tipo RoBERTa multilingue con 560 millones de parametros, y esta empaquetado en formato MLX (el framework de aprendizaje automatico de Apple para silicio propio).

El modelo resuelve una tarea concreta: clasificar un texto de entrada como humano o generado por IA, en un contexto de investigacion y con restricciones de acceso. Su relevancia actual es limitada pero clara: la etiqueta `deprecated` en la model card indica que esta version ha sido sustituida o retirada por el autor, lo que convierte a este modelo en un artefacto de referencia historica mas que en una opcion de despliegue.

La ficha se redacta con la informacion disponible del repositorio, que es escasa: no hay descripcion tecnica extendida, no se publican benchmarks ni datos de entrenamiento especificos, y el acceso esta restringido (gated) en Hugging Face. Cualquier dato no presente en la informacion de origen se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large; base FacebookAI/xlm-roberta-large) |
| Parametros totales | 560 millones (heredados del modelo base XLM-RoBERTa large; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en formato MLX; cuantizacion no especificada) |
| Idiomas soportados | Noruego bokmal (`nb`) y noruego nynorsk (`nn`) |
| Licencia | synthscan-research (licencia `other` en Hugging Face); acceso restringido (gated) |
| Formato de pesos | MLX (libreria `mlx`); el repo declara tambien `safetensors` y `pytorch` entre sus tags |
| Tarea | Clasificacion de texto (`text-classification`) |
| Tamano del repositorio | 1.4 GB |
| Estado | Deprecado (`deprecated`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de FacebookAI/xlm-roberta-large: un transformer encoder de tipo RoBERTa (attention bidireccional completa, sin enmascaramiento causal), preentrenado de forma multilingue y adaptado mediante fine-tuning para una tarea de clasificacion de secuencia. Al ser un encoder, no genera texto: produce una etiqueta o probabilidad por secuencia, adecuada para deteccion de texto sintetico.

No se dispone de informacion sobre el conjunto de datos de fine-tuning, el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal, hibridaciones SSM) ni la estrategia de tokenizacion especifica. El empaquetado en MLX orienta el modelo a ejecucion en Apple Silicon, aunque los tags del repositorio tambien mencionan `pytorch` y `safetensors`, lo que sugiere pesos exportables a otros entornos.

## Capacidades

- Clasificacion binaria o multilabel de texto para distinguir contenido humano frente a generado por IA, segun la tarea declarada (`ai-text-detection`).
- Cobertura linguistica limitada a noruego bokmal y nynorsk, con posible transferencia residual del backbone XLM-R multilingue.
- Inferencia local en Apple Silicon gracias al formato MLX.
- Integracion en pipelines de clasificacion mediante la API de Hugging Face (`pipeline: text-classification`).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo.
- No hay evidencia de tool calling, function calling, uso de agentes ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Moderacion de contenido en plataformas noruegas: usar el clasificador como filtro previo para marcar textos sospechosos de ser generados por IA antes de revision humana, aprovechando su cobertura de las dos variantes oficiales del noruego.
- Investigacion academica sobre deteccion de texto sintetico: emplear el modelo como linea base comparativa en experimentos de deteccion de generacion, dado su caracter de artefacto de investigacion etiquetado como `research`.
- Auditoria de repositorios editoriales: procesar articulos o envios de usuarios para estimar la proporcion de contenido asistido por IA, con decisiones humanas posteriores.
- Validacion de datos de entrenamiento: detectar contaminacion por texto sintetico en corpus noruegos antes de usarlos en el entrenamiento de otros modelos.
- Analisis forense de documentos: apoyar peritajes textuales en noruego con una senal probabilistica adicional, nunca como prueba unica.
- Filtrado de reseñas o comentarios en comunidades en linea: priorizar manualmente los contenidos con mayor probabilidad de haber sido generados por IA.
- Nota de viabilidad: al estar deprecado y con acceso restringido, cualquier uso en produccion deberia plantearse solo tras verificar con el autor la disponibilidad de sustitutos o el motivo de la deprecacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 1.4 GB del repositorio apuntan a pesos cuantizados o comprimidos en MLX; en precision completa (fp32) un XLM-R large de 560M parametros ronda los 2,2 GB de pesos, y en fp16 unos 1,1 GB. Cifras de VRAM de ejecucion no confirmadas en la model card.
- GPU recomendadas: al estar empaquetado en MLX, el objetivo natural es Apple Silicon (series M1, M2, M3 y M4). Con los tags `pytorch` y `safetensors` podria ejecutarse en GPUs NVIDIA (T4, A10, A100, H100) si los pesos son convertibles, aunque no hay confirmacion.
- Compatibilidad con GPU de consumo: muy probable en GPUs de consumo de NVIDIA (RTX 3060 o superiores) por el tamano reducido del modelo, sujeto a que existan pesos PyTorch utilizables; tambien cabe en memoria unificada de Macs con 8 GB o mas.
- Opciones de despliegue: MLX (nativo); posiblemente transformers de Hugging Face y servidores tipo TGI o vLLM si hay pesos compatibles, no confirmado. llama.cpp y Ollama no aplican directamente al formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2-Mini | 560M (base) | No disponible | Deteccion de texto IA en noruego | synthscan-research, acceso restringido | Deprecado |
| FacebookAI/xlm-roberta-large | 560M | 512 tokens (modelo base) | Representaciones multilingues | MIT | Publico |
| Detectores de texto IA genericos (p. ej. clasificadores de tipo RoBERTa) | Variable | Variable | Deteccion de texto IA multilingue | Variable | No disponible en la informacion proporcionada para comparar cifras |

La comparacion cuantitativa de rendimiento con alternativas no es posible porque el modelo no publica metricas.

## Limitaciones y advertencias

- Modelo marcado como `deprecated`: el autor lo considera obsoleto, por lo que su uso en produccion no esta recomendado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion operativa y puede impedir despliegues automatizados.
- Licencia `synthscan-research`: no se aclaran las condiciones exactas de uso comercial; deben revisarse antes de cualquier aplicacion empresarial.
- Cobertura linguistica exclusiva en noruego bokmal y nynorsk; no debe esperarse buen rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente con textos humanos atipicos o texto IA editado manualmente; no hay metricas publicadas que cuantifiquen ese riesgo.
- Ausencia de benchmarks, datos de entrenamiento y contexto documentado impide evaluar su fiabilidad de forma independiente.
- Un detector de texto IA no constituye prueba definitiva: en usos academicos o forenses debe combinarse con revision humana.
- Sin soporte de generacion, agentes ni tool calling: su utilidad queda acotada a clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2-Mini
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
