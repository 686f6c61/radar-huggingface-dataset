# hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking

## Resumen

Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking es una cuantización GGUF en precisión mixta del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario hhjuyh. Se trata de un artefacto derivado, no de un modelo entrenado desde cero: parte de los dos shards UD-Q6_K de Unsloth y les aplica una transformación de rango uno denominada Hierophant, que proyecta direcciones de pesos para reducir comportamientos de rechazo, con un factor de escala 2.0. El resultado es un único fichero GGUF de 45,82 GiB con 912 tensores.

El modelo base emplea una arquitectura `qwen4exp` de tipo mezcla de expertos (MoE) con 40 bloques principales más un bloque MTP (multi-token prediction), tamaño oculto de 2048, 256 expertos enrutados con 8 activos y cuatro flujos residuales. El límite de contexto declarado en las cabeceras GGUF es de 1.048.576 tokens, si bien la validación local del autor se realizó con 8192 tokens.

Su relevancia es acotada: se publica como experimento de transformación de pesos sobre un modelo de gran tamaño, con plantilla de chat configurada por defecto en "low reasoning effort". No dispone de descargas ni valoraciones, y el propio autor advierte que las puntuaciones que cita son evaluaciones históricas de usuario, no benchmarks estandarizados ni reproducidos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (MoE transformer con 40 bloques principales + 1 bloque MTP, hidden size 2048, 4 flujos residuales) |
| Parametros totales | no disponible (el nombre indica 35B) |
| Parametros activos | no disponible (el nombre indica A3B, 8 expertos activos de 256) |
| Longitud de contexto | 1.048.576 tokens (límite en cabecera); validación local a 8192 |
| Tipos de cuantizacion | Q6_K en precisión mixta (tensores base: 80 Q8_0, 41 Q6_K, 1 BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo); herramienta Hierophant bajo GPL, licencia separada |
| Formato de pesos | GGUF (fichero único, 912 tensores, 49.202.639.072 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques principales y un bloque adicional de predicción multi-token (MTP), tamaño oculto 2048, 256 expertos enrutados de los que se activan 8 por token, y cuatro flujos residuales. Incluye una gran tabla de embeddings Engram por capa y los pesos MTP dentro del fichero GGUF. El tokenizador es el contenedor GPT-2 BPE original con `tokenizer.ggml.pre=qwen4`, 248.320 tokens, EOS 248046 y padding 248044, con inserción automática de BOS/EOS desactivada.

No hubo entrenamiento ni ajuste fino por gradiente en esta publicación. La transformación Hierophant consistió en una captura de direcciones específica del checkpoint sobre el origen UD-Q6_K, con 64 prompts dañinos y 64 inofensivos, último token del prompt, thinking desactivado, direcciones por capa, proyección de dirección inofensiva activada, peso unitario, rango uno y adaptador en F32. La captura se ejecutó en CPU con 12 hilos y contexto 2048, cubriendo las 40 capas principales. El adaptador resultante tiene 244 factores F32 finitos para 122 tensores objetivo (embedding de tokens, proyecciones down de expertos y compartidas, salida de atención, salida SSM y una proyección de valor PLE). El merger aplica el delta de rango uno a escala 2.0 sobre los pesos cuantizados originales y escribe tensores independientes. El autor advierte explícitamente que se trata de una transformación de pesos por proyección, no de un ajuste fino ni de un preentrenamiento nuevo, y que la convolución PLE normalizada puede reintroducir componentes que la proyección de bajo rango no elimina del todo.

## Capacidades

- Generación de texto y razonamiento en modo "low thinking" por defecto, configurable mediante plantilla de chat.
- Razonamiento multi-paso y modo de pensamiento con etiquetas think, dado que el modelo base es de la familia Qwen4.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles en la información).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta cuantización).
- Uso como agente con contexto largo potencial (hasta 1.048.576 tokens en cabecera, calidad no validada más allá de 8192).
- Predicción multi-token (MTP) integrada en los pesos.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre transformaciones de pesos: el fichero permite reproducir y auditar el efecto de la proyección Hierophant a escala 2.0 sobre un MoE cuantizado, comparando con el Q4_K_M del mismo autor.
- Despliegue local con llama.cpp: al ser un GGUF único, se puede cargar en llama.cpp b12969 o posterior (commit 74e7f4465) para pruebas de inferencia en estación de trabajo con suficiente memoria.
- Evaluación de reducción de rechazos: útil para medir empíricamente si la transformación de rango uno altera las respuestas ante prompts sensibles, con las cautelas del propio autor.
- Prototipado de asistentes con razonamiento ligero: la plantilla por defecto en "low reasoning effort" reduce el coste de tokens de pensamiento en tareas conversacionales.
- Experimentación con contexto largo: permite probar cargas con ventanas de hasta 8192 tokens de forma validada, y explorar límites superiores sin garantía de calidad.
- Integración en pipelines de generación de texto vía llama.cpp o LM Studio CUDA 2.86.0 o superior, que ya reconocen el pre-tokenizador `qwen4`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones que cita son evaluaciones históricas ejecutadas por usuarios, no benchmarks estandarizados ni reproducidos de forma independiente, por lo que no se presentan aquí.

## Requisitos de hardware

- Tamaño del fichero: 45,82 GiB (49.202.639.072 bytes); el consumo real de RAM/VRAM es mayor por cachés de contexto, buffers de runtime y la tabla Engram.
- Para cargar el modelo completo en GPU se necesita una GPU con al menos 48 GB de VRAM (A100 80GB, H100 80GB, RTX A6000 48GB) o reparto entre varias GPU.
- No cabe en GPU de consumo de 24 GB (RTX 4090, 3090) sin offload parcial a RAM del sistema; con offload puede ejecutarse, con latencia elevada.
- Opciones de despliegue: llama.cpp (versión b12969 o posterior), LM Studio con CUDA 2.86.0 o superior. vLLM y TGI no se documentan para este formato GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: versiones antiguas de LM Studio fallan con `unknown pre-tokenizer type: 'qwen4'`; se requiere un runtime que soporte el pre-tokenizador qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hierophant Q6_K (este) | 35B (A3B, MoE) | 1.048.576 (cabecera) | GGUF Q6_K mixto | Apache-2.0 | Transformación Hierophant escala 2.0, low thinking |
| Qwen4-35B-A3B-Hierophant Q4_K_M (mismo autor) | 35B (A3B, MoE) | 1.048.576 (cabecera) | GGUF Q4_K_M | Apache-2.0 | 12.766.366.720 bytes menos (25,95% menor) |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B, MoE) | 1.048.576 | safetensors | Apache-2.0 | Modelo original sin transformación |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q6_K) | 35B (A3B, MoE) | 1.048.576 | GGUF Q6_K | Apache-2.0 | Origen de la cuantización, dos shards |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La transformación Hierophant es una proyección de pesos de rango uno, no un ajuste fino; el autor advierte que no elimina de forma general todos los comportamientos de rechazo y que la convolución PLE normalizada puede reintroducir componentes no eliminados.
- No se debe aplicar de nuevo el adaptador Hierophant sobre este fichero; ya está incorporado a escala 2.0.
- La calidad en contexto largo no está validada: solo se probó a 8192 tokens pese a que la cabecera declara 1.048.576.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta publicación.
- Sesgos del modelo base no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del modelo original.
- Licencia Apache-2.0 para el modelo, pero la herramienta Hierophant se distribuye bajo GPL con licencia separada (`LICENSE-Hierophant-tool`); revisar antes de uso comercial de los artefactos derivados.
- El autor no reclama autoría sobre Qwen ni sobre la cuantización original de Unsloth.
- Sin descargas ni validación comunitaria: no hay evidencia independiente de calidad o estabilidad.
- Requiere runtimes recientes que soporten el pre-tokenizador `qwen4`; versiones antiguas fallan al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q6_K-Low-Thinking
- Repositorio Q4_K_M del mismo autor: https://huggingface.co/hhjuyh/Qwen4-35B-A3B-Hierophant-Q4_K_M-Low-Thinking
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización origen de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión concreta de los shards UD-Q6_K: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q6_K
- Herramienta Hierophant: https://github.com/khimaros/hierophant
