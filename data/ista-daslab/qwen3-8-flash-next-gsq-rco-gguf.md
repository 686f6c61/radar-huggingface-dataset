# ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

## Resumen

Qwen3.8-Flash-Next GSQ-RCO GGUF es una colección de cuantizaciones GGUF no uniformes del modelo multimodal Qwen3.8-Flash-Next, publicada por el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA). El modelo base es un MoE disperso con 512 expertos enrutados por capa a lo largo de 48 capas, de los cuales 10 se activan por token, y el repositorio incluye además el proyector de visión (`mmproj`) en BF16 para uso multimodal imagen-texto.

La aportación diferencial no es el modelo base, sino el método de cuantización: en lugar de aplicar un único tipo de cuantización a todos los tensores, cada tensor recibe su propio tipo, asignado mediante una búsqueda basada en gradientes que reparte la precisión según la sensibilidad por tensor bajo una restricción de presupuesto total de tamaño. El resultado son ficheros GGUF estándar que se ejecutan sin modificaciones en `llama.cpp`, Ollama y LM Studio.

Es relevante ahora porque demuestra que es posible cuantizar un MoE de 176,9 mil millones de parámetros hasta 2,40 bpw (66,4 GB totales) manteniendo calidad utilizable, y porque publica cuatro variantes con distintos compromisos de tamaño, velocidad y precisión, más una variante especializada en código liberada por separado. El repositorio acumula más de 8 millones de descargas y 1.287 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (512 expertos enrutados por capa, 48 capas, 10 activos por token) con proyector de visión |
| Parametros totales | 176.943.899.520 (176,9 B) |
| Parametros activos | 10 de 512 expertos enrutados por capa (no se publica el recuento exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF no uniforme por tensor: Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); tabla de n-gram fijada a IQ4_NL (4,5 bpw); `mmproj` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por variante cuantizada; `mmproj` en un único fichero) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos dispersa: 512 expertos enrutados por capa en 48 capas, con 10 expertos activos por token. Las matrices de expertos enrutados dominan el recuento de parámetros y, por tanto, también el presupuesto de tamaño: el 95 % de los pesos sujetos a búsqueda viven en los expertos. El modelo incluye además una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 51,2 mil millones de parámetros, que es una tabla de búsqueda y no un peso de multiplicación matricial, por lo que se mantiene fija a IQ4_NL (4,5 bpw) en todas las variantes y queda excluida de la búsqueda.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí se documenta es el proceso de cuantización, con dos componentes:

- **GSQ (Gumbel-Softmax Quantization)**: cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax. Cierra buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits, manteniéndose desplegable en formatos escalares estándar como GGUF.
- **RCO (Riemannian Constrained Optimization)**: asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño. La restricción de presupuesto se reformula como una variedad riemanniana suave en espacio de logits, lo que permite optimizar directamente sobre la pérdida de tarea con gradientes y satisfacer el presupuesto de forma exacta, sin ajuste de hiperparámetros específicos de la restricción.

La asignación se hace por capa, no por experto, porque GGUF no puede expresar granularidad por experto. Ambos métodos se desarrollaron en el DASLab del Institute of Science and Technology Austria.

## Capacidades

- Procesamiento multimodal imagen-texto: el repositorio incluye el `mmproj` en BF16 (0,91 GB) con el codificador de visión y el proyector, necesario para entrada de imágenes.
- Generación de texto conversacional (etiqueta `conversational` en los metadatos).
- Razonamiento y matemáticas: la variante IQ3_XXS se describe como equivalente al modelo base en AIME25.
- Capacidad de código: existe una variante especializada publicada por separado, Qwen3.8-Flash-Next-GSQ-RCO-Coder, que retiene 256 de los 512 expertos enrutados por capa a 1,89 bpw efectivos sobre los parámetros originales, con 58,4 GB totales.
- Compatibilidad con endpoints: los metadatos incluyen `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en hardware con VRAM limitada: con la variante IQ3_S (83,6 GB totales, 3,50 bpw) o IQ3_XXS (75,8 GB), el modelo puede servir tareas de imagen-texto en una única GPU de 80 GB o en dos GPU de 48 GB, algo inviable con el modelo base en BF16.
- Atención al cliente automatizada con entrada de imágenes: el `mmproj` permite procesar capturas de pantalla, facturas o documentos escaneados junto con texto en conversaciones multi-turno, usando la variante IQ3_S como configuración recomendada por el autor.
- Asistente de código en local: la variante Coder (256 expertos retenidos, 1,89 bpw efectivos, 58,4 GB) está pensada para autocompletado y generación de código en estaciones de trabajo con una sola GPU consumer de gama alta o una GPU profesional de 48-80 GB.
- Servicio de inferencia de alta concurrencia con presupuesto de VRAM ajustado: Q2_0 (66,4 GB) ofrece 3,4 veces el throughput de prompt y 1,9 veces menor latencia extremo a extremo que IQ2_XS con un tamaño de fichero ligeramente menor, y su tasa de decodificación se mantiene plana entre cargas de trabajo, lo que lo hace adecuado para servidores con SLA de latencia.
- Evaluación comparativa de métodos de cuantización: los cuatro puntos de bpw (2,40 / 2,50 / 3,00 / 3,50) permiten trazar curvas de calidad frente a tamaño en un mismo modelo, útil para investigación en compresión de MoE.
- Prototipado en portátil o escritorio con LM Studio u Ollama: al ser GGUF estándar, las variantes se cargan sin modificaciones en estas herramientas, lo que facilita pruebas de concepto sin infraestructura de servidor.
- Análisis de documentos con tablas e imágenes: el pipeline `image-text-to-text` combinado con la ventana de contexto del modelo base permite extraer información estructurada de documentos mixtos en un flujo local sin envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona cualitativamente que IQ3_XXS iguala al modelo base en AIME25 y que IQ3_S iguala o supera al modelo base en todas las tareas, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño total de los ficheros, más overhead de KV cache y activaciones no cuantificadas):
  - Q2_0: 66,4 GB (shard de pesos 37,6 GB + shard de n-gram 28,8 GB).
  - IQ2_XS: 68,0 GB (39,2 GB + 28,8 GB).
  - IQ3_XXS: 75,8 GB (47,0 GB + 28,8 GB).
  - IQ3_S: 83,6 GB (54,8 GB + 28,8 GB).
  - `mmproj` BF16 para multimodal: 0,91 GB adicionales.
  - Variante Coder: 58,4 GB totales.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100) para IQ3_XXS e IQ3_S; dos GPU de 48 GB para IQ3_S; una GPU de 48 GB para la variante Coder y para Q2_0/IQ2_XS si se reparte el modelo o se reduce el contexto.
- GPU consumer: no cabe completo en ninguna GPU consumer actual de 24 GB. Con Q2_0 (66,4 GB) se necesita al menos una configuración de 2×48 GB o 3×24 GB; la variante Coder (58,4 GB) sigue requiriendo más de 48 GB. No es un modelo apto para una única RTX 4090.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio (los ficheros son GGUF estándar y funcionan sin modificaciones). vLLM y TGI no están mencionados en la documentación disponible.
- Latencia y throughput: Q2_0 entrega 3,4 veces el throughput de prompt y 1,9 veces menor latencia extremo a extremo que IQ2_XS, con tasa de decodificación plana entre cargas de trabajo. No se publican valores absolutos de tokens por segundo ni de latencia en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO GGUF (este) | 176,9 B totales, MoE 512 expertos / 10 activos | no disponible | Iguala o supera al base en todas las tareas (IQ3_S, dato cualitativo) | Apache 2.0 | Hugging Face, GGUF en 4 variantes |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 176,9 B totales, MoE 512 expertos / 10 activos | no disponible | Referencia de calidad | Apache 2.0 | Hugging Face (pesos completos) |
| Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | 256 de 512 expertos retenidos, 1,89 bpw efectivos | no disponible | Especializado en código | Apache 2.0 | Hugging Face, 58,4 GB |

No se dispone de datos de benchmarks que permitan comparar numéricamente con alternativas de otros fabricantes de la misma categoría; la comparación se limita a las variantes del propio Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta información sobre sesgos en la model card; al desconocerse la composición del dataset de entrenamiento del modelo base, no es posible evaluar sesgos de dominio.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad ni de tasa de alucinación para ninguna de las variantes cuantizadas.
- Limitación de contexto: la longitud de contexto del modelo base no se indica en la información disponible; las cuantizaciones no la alteran, pero tampoco la documentan.
- Idiomas soportados: no disponibles. No se puede confirmar el rendimiento multilingüe de las variantes cuantizadas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribución y aviso de cambios. No se mencionan restricciones adicionales en la documentación disponible.
- Caveats para producción: las cuantizaciones a 2,40-2,50 bpw (Q2_0, IQ2_XS) no igualan al modelo base en calidad; solo IQ3_S se describe como igual o superior en todas las tareas. La asignación de tipos de cuantización es por capa y no por experto, por limitación de GGUF. El shard de n-gram (28,8 GB) se mantiene fijo en todas las variantes y no puede reducirse con estos métodos, lo que impone un suelo de tamaño de 28,8 GB. Los formatos con tablas de búsqueda grandes (IQ2_XS, IQ3_XXS) penalizan la velocidad de decodificación en este modelo, hasta el punto de que el coste domina la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- GitHub del DASLab: https://github.com/IST-DASLab
