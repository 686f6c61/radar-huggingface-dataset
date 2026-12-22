# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X-ROCmFPX es una cuantización en formato GGUF del modelo HuggingFaceBio/Carbon-X, un modelo de lenguaje de 14.800 millones de parámetros especializado en comprensión y generación de ADN. La cuantización la publica el usuario Harsha001 y utiliza los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp orientado a GPU AMD (Vulkan y HIP/ROCm), con variantes ROCmFP4 optimizadas para Strix Halo (gfx1151).

El modelo resuelve un problema muy concreto: aceptar secuencias de ADN en bruto dentro de un mensaje de chat convencional y responder en inglés sobre efectos de variantes, regiones reguladoras, grupos de organismos o siguientes bases. Su relevancia radica en combinar un tokenizador híbrido que detecta y segmenta automáticamente secuencias de bases en tokens de 6 nucleótidos con un formato de cuantización de 4 y 6 bits pensado para ejecutarse en hardware AMD con memoria unificada.

El repositorio ocupa 45 GB e incluye cuatro archivos (8 bits, 6 bits y dos variantes de 4 bits) con métricas de divergencia KL frente al modelo BF16 de referencia. El autor recomienda el archivo de 6 bits (`Q6_0_ROCMFPX`) por su fidelidad al original en ADN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base HuggingFaceBio/Carbon-X; tokenizador híbrido de ADN) |
| Parametros totales | 14.822.046.720 (14,8 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 40960`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits), Q4_0_ROCMFP4_STRIX (4 bits), Q4_0_ROCMFP4_FAST (4 bits) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos propietarios ROCmFPX; requiere fork de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base HuggingFaceBio/Carbon-X en la información proporcionada. Lo que sí se documenta es que el modelo fue post-entrenado y evaluado con el modo de razonamiento desactivado (etiquetas think deshabilitadas mediante `enable_thinking: false`), y que los ajustes de muestreo recomendados por Hugging Face Bio son temperatura 0,6, top-p 0,95, top-k 20 y min-p 0.

La innovación técnica destacable de esta cuantización es el soporte del tokenizador híbrido de ADN en el fork ROCmFPX: las secuencias de A/C/G/T en el prompt se etiquetan como ADN y se dividen automáticamente en tokens de 6 bases. El autor verificó sobre 9 cadenas de prueba (ejemplos de la model card, bases en minúscula, longitudes no múltiplos de 6, códigos de ambigüedad como `N`, bloques separados por espacios, palabras cortas como "CAT", el formato de chat y 1.000 bases de ADN humano) que llama.cpp producía exactamente los mismos token ids que el tokenizador Python de Hugging Face Bio.

El proceso de cuantización consistió en convertir el modelo a BF16, generar una matriz de importancia sobre texto de calibración general (`calibration_datav3`, fragmentos de 512 tokens) y cuantizar con `llama-quantize --imatrix`. En los archivos de 4 bits, los tensores de embedding y de salida (que contienen los tokens de ADN) se mantienen en `Q8_0` estándar; con esos tensores a 4 bits los archivos eran 0,6 GB más pequeños pero claramente peores (KLD en ADN de 0,129 y coincidencia de top-1 del 63,0 %), por lo que no se publicaron. La variante `Q3_0_ROCMFPX` (8,5 GB, KLD de texto 0,134 y KLD de ADN 0,169) tampoco se publicó por alejarse demasiado del BF16.

## Capacidades

- Generación de texto en inglés a partir de prompts que pueden incluir secuencias de ADN en bruto.
- Predicción de efectos de variantes (variant effect prediction): el modelo identifica la posición del cambio y describe la consecuencia, por ejemplo "The variant changes position 21 from A to T, so GAG becomes GTG".
- Análisis de regiones reguladoras y clasificación de grupos de organismos.
- Predicción de siguientes bases en secuencias genómicas.
- Tokenización híbrida automática de ADN: detecta tramos de A/C/G/T y los segmenta en tokens de 6 bases sin preprocesado manual.
- Etiquetas think soportadas pero desactivadas por defecto; el modelo se post-entrenó y evaluó sin razonamiento explícito.
- Conversación multi-turno en formato chat (compatible con `--jinja` y plantilla de chat en llama.cpp).
- Soporte de tool calling, agentes y capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Anotación preliminar de variantes en pipelines de genómica: el modelo recibe un fragmento de referencia y una variante en formato de texto y devuelve una descripción en inglés del cambio y su efecto local, útil como primera pasada antes de validación con herramientas especializadas.
- Asistente de exploración de secuencias para investigadores: permite pegar directamente tramos de ADN en un chat y preguntar por regiones reguladoras o grupos de organismos sin escribir código de tokenización, gracias al tokenizador híbrido.
- Predicción de siguientes bases en tareas de modelado de lenguaje genómico: el modelo puede completar secuencias de ADN y servir como línea base en experimentos de continuación de genoma.
- Despliegue local en estaciones de trabajo con GPU AMD: los archivos de 4 bits (8,7 GB) y 6 bits (12,2 GB) caben en GPUs de consumo con 12-16 GB o en equipos con memoria unificada como Strix Halo, lo que permite trabajar con datos genómicos potencialmente sensibles sin salir del equipo.
- Integración en servidores de inferencia autoalojados: `llama-server` del fork ROCmFPX expone una API compatible con endpoints de chat y admite contextos de hasta 40.960 tokens según el ejemplo de ejecución, adecuado para fragmentos genómicos largos.
- Evaluación comparativa de cuantizaciones: las métricas de KLD y coincidencia de top-1 publicadas permiten a un equipo decidir entre fidelidad (8 bits, 15,3 GB) y huella de memoria (4 bits, 8,7 GB) según su presupuesto de VRAM.
- Educación y divulgación en bioinformática: el modelo responde en inglés sobre cambios concretos en una secuencia, lo que facilita explicar conceptos de variantes a audiencias no expertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que las métricas publicadas miden cuánto cambia cada cuantización las predicciones del modelo, no la exactitud en tareas.

Métricas de fidelidad frente al BF16 (perplejidad 9,2710 en WikiText-2 y 1446,4 en ADN humano):

| Archivo | Tamano | Text KLD | Text same top | DNA KLD | DNA same top |
|---|---:|---:|---:|---:|---:|
| `Carbon-X-Q8_0_ROCMFPX.gguf` | 15,3 GB | 0,0032 | 97,24 % | 0,0238 | 79,54 % |
| `Carbon-X-Q6_K_ROCMFPX.gguf` | 12,2 GB | 0,0084 | 95,57 % | 0,0290 | 78,72 % |
| `Carbon-X-Q4_0_ROCMFP4_STRIX.gguf` | 8,7 GB | 0,0721 | 88,78 % | 0,0968 | 71,85 % |
| `Carbon-X-Q4_0_ROCMFP4_FAST.gguf` | 8,7 GB | 0,0734 | 88,68 % | 0,0963 | 72,01 % |

Referencia comparativa: un `Q4_K_M` estándar (9,6 GB, misma matriz de importancia y embedding/salida en `Q8_0`) midió KLD de texto 0,0334 y KLD de ADN 0,0486, aproximadamente la mitad de pérdida que los archivos ROCmFPX de 4 bits. Para 4 bits sin necesidad de los tipos ROCmFPX, el autor recomienda el `carbon-x-q4_k_m.gguf` de Hugging Face Bio.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,3 GB (8 bits), 12,2 GB (6 bits), 8,7 GB (4 bits), más el margen para la caché KV según longitud de contexto (el ejemplo usa 40.960 tokens).
- GPU recomendadas: AMD con soporte ROCm/HIP o Vulkan; el autor cita explícitamente `gfx1151` (Strix Halo) para la variante `STRIX` y `gfx1100` (RX 7900) como objetivo de compilación.
- Cabe en GPU de consumo: sí, los archivos de 4 bits (8,7 GB) y 6 bits (12,2 GB) caben en GPUs con 12-16 GB de VRAM; el de 8 bits requiere al menos 16 GB.
- Opciones de despliegue: únicamente el fork ROCmFPX de llama.cpp (`llama-server`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de peso; para ellos hay que usar `Carbon-X-GGUF` de Hugging Face Bio.
- Latencia y throughput: no disponible para este modelo. El autor menciona de pasada que otro modelo distinto (DeepSeek-V4.1-Flash-1214) alcanza unos 21 tokens por segundo en un Strix Halo de 128 GB, dato que no aplica a Carbon-X.
- Advertencia del autor: estos archivos no se han probado todavía en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon-X-ROCmFPX (este) | 14,8 B | no disponible | GGUF ROCmFPX (4/6/8 bits) | Apache 2.0 | Solo fork ROCmFPX de llama.cpp |
| HuggingFaceBio/Carbon-X (BF16) | 14,8 B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face, requiere GPU con BF16 |
| HuggingFaceBio/Carbon-X-GGUF | 14,8 B | no disponible | GGUF estándar (incluye Q4_K_M) | Apache 2.0 | llama.cpp estándar, LM Studio, Ollama |
| Carbon-X Q4_K_M (referencia del autor) | 14,8 B | no disponible | GGUF Q4_K_M (9,6 GB) | Apache 2.0 | llama.cpp estándar; mejor fidelidad que los 4 bits ROCmFPX |

No se dispone de comparación con otros modelos de lenguaje genómico en la información proporcionada.

## Limitaciones y advertencias

- El autor anuncia (13 de diciembre de 2026) que los archivos del repositorio se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el repositorio y el README permanecerán como documentación.
- Los archivos solo cargan en una compilación ROCmFPX de llama.cpp; no funcionan en llama.cpp estándar, LM Studio ni Ollama.
- No se han probado en hardware AMD, según el propio autor.
- No es una versión oficial de Hugging Face Bio; todo el mérito del modelo corresponde a sus autores.
- El archivo de 6 bits se llama `Q6_K` para que Hugging Face lo liste como cuantización de 6 bits, pero sus pesos son del tipo `Q6_0_ROCMFPX`, no un `Q6_K` estándar, y requieren el mismo fork.
- Los archivos de 4 bits pierden claramente más fidelidad en ADN que el de 6 bits (KLD de ADN 0,0968 frente a 0,0290); para 4 bits sin los tipos ROCmFPX, el `Q4_K_M` de Hugging Face Bio es mejor opción.
- La secuencia genómica bruta es casi aleatoria, por lo que la coincidencia de top-1 en ADN es baja incluso en 8 bits (79,54 %); el autor recomienda comparar KLD en esa tarea.
- El modelo solo está documentado en inglés; el soporte de otros idiomas no disponible.
- Riesgo de alucinación en predicciones biológicas: las métricas publicadas no miden exactitud en tareas, solo divergencia respecto al BF16, por lo que no hay garantía de corrección en anotaciones de variantes.
- El modo de razonamiento está desactivado por defecto y el modelo se post-entrenó sin él; activarlo puede degradar la calidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Fork ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- PR de llama.cpp con el tokenizador híbrido de ADN: https://github.com/ggml-org/llama.cpp/pull/30825
- Modelo mencionado en el aviso del README: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
