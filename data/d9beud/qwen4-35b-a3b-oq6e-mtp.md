# d9beuD/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantización de 6 bits del modelo Qwen/Qwen4-35B-A3B realizada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5), que aplica cuantización de precisión mixta ponderada por matriz de importancia (imatrix). El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, orientado a tareas multimodales de imagen a texto, con un total de 56.823.261.843 parámetros en el checkpoint safetensors.

La cuantización reduce el peso efectivo a aproximadamente 6,86 bits por peso y un tamaño de repositorio de 48,7 GB, preservando la cabeza de predicción multi-token (MTP) para decodificación especulativa, el codificador visual y la tabla de embeddings N-gram. Está pensada para ejecutarse en Apple Silicon mediante MLX, concretamente en oMLX v0.8.5 o superior, ya que las librerías estándar mlx-lm y mlx-vlm todavía no soportan la arquitectura qwen4_moe.

Es relevante para desarrolladores que quieran desplegar un modelo MoE multimodal de gran tamaño en hardware Apple con memoria unificada, manteniendo una calidad cercana al checkpoint bf16 original gracias a la cuantización selectiva (94,9% de parámetros a 6 bits y 5,1% a 8 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (94,9% de parámetros) y 8 bits (5,1%); tamaño de grupo 64 por defecto, con módulos a 32 o 128; ~6,86 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con atención estándar y un codificador visual integrado, lo que le permite procesar entradas de imagen y texto. Incorpora una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificación especulativa para acelerar la generación. La cuantización preserva tanto el codificador visual como la tabla de embeddings N-gram.

El proceso de cuantización oQe se realizó con una matriz de importancia calibrada sobre el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, con muestreo adaptativo de 128 a 1.024 muestras en 8 rondas). La recolección se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy, y se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibración usan cuantización oQ estándar. El mapa de sensibilidad por capas se midió también sobre el checkpoint bf16 original. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Decodificación especulativa mediante cabeza MTP, que acelera la inferencia.
- Codificador visual incluido, lo que permite tareas de comprensión de imágenes.
- Tabla de embeddings N-gram incluida.
- Tokenizador oficial Qwen4 con codificación de chat (requiere `trust_remote_code=True`).
- Compatibilidad con plantilla de chat Jinja y tokenizador rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está diseñado para ejecutarse en oMLX v0.8.5 o superior en Macs con memoria unificada superior a 49 GB (por ejemplo, 64 GB), lo que permite desplegar un MoE multimodal de gran tamaño sin GPU dedicada.
- Análisis de documentos con imágenes: gracias al codificador visual y al pipeline image-text-to-text, se puede usar para extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas.
- Asistentes de código en local: la calibración imatrix se realizó sobre un conjunto de código multilingüe (`oqe_code_multilingual`), lo que sugiere un rendimiento preservado en tareas de generación y comprensión de código.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificación especulativa, útil en bucles de agente con múltiples pasos donde la latencia importa.
- Investigación en cuantización: el repositorio incluye `oq_imatrix_report.json` con el detalle de cobertura de expertos y sensibilidad por capas, útil para estudiar el impacto de la precisión mixta en MoE.
- Evaluación comparativa de variantes de cuantización: el autor publica las versiones oQ6-mtp y oQ6h-mtp (rotación Hadamard) al mismo tamaño, lo que permite comparar estrategias de cuantización sobre el mismo modelo base.
- Despliegue de chat multimodal con plantilla Jinja: la carpeta `tokenizer-compat/` facilita integrar el modelo en frameworks que no soportan el codificador Python nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 49 GB de pesos; se necesita un Mac con más de 49 GB de memoria unificada (por ejemplo, 64 GB).
- GPU recomendadas: no aplica GPU dedicada; el modelo está empaquetado para MLX y se ejecuta en Apple Silicon con memoria unificada.
- Cabe en consumer GPU: no disponible para GPU NVIDIA/AMD; en Apple Silicon requiere configuraciones de 64 GB o superiores.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, entrada de imagen y decodificación especulativa MTP). mlx-lm y mlx-vlm estándar no soportan esta arquitectura todavía.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d9beuD/Qwen4-35B-A3B-oQ6e-mtp | 56,8 B (MoE) | no disponible | 6 bits mixta (imatrix) | Apache 2.0 | MLX, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ6-mtp | no disponible | no disponible | 6 bits oQ estándar | Apache 2.0 | MLX, oMLX |
| d9beuD/Qwen4-35B-A3B-oQ6h-mtp | no disponible | no disponible | 6 bits con rotación Hadamard | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (MoE) | no disponible | bf16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no soportan la arquitectura qwen4_moe.
- El tokenizador necesita `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio.
- El modelo está empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA (vLLM, TGI, llama.cpp).
- Necesita más de 49 GB de memoria unificada, lo que excluye la mayoría de Macs de gama consumer.
- La cuantización a 6 bits puede introducir degradación frente al bf16 original, especialmente en los 12 expertos que no recibieron tokens de calibración.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene pocas descargas (94) y ningún like, por lo que no hay validación comunitaria extensa del rendimiento de esta cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6-mtp
- Variante oQh con rotación Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp/blob/main/oq_imatrix_report.json
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp/blob/main/README-tokenizer.md
- Carpeta de compatibilidad del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ6e-mtp/tree/main/tokenizer-compat
