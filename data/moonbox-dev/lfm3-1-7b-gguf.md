# moonbox-dev/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la colección de cuantizaciones GGUF del modelo LFM3 1.7B de Liquid AI, publicada por el usuario moonbox-dev para su uso con llama.cpp en entornos de dispositivo (Metal, CUDA, Vulkan y CPU). El modelo base es un transformer de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) orientado a generación de texto y razonamiento, con un modo de pensamiento previo a la respuesta que llama-server expone como `reasoning_content`.

El repositorio ofrece seis precisiones (F16, BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con ficheros que van de 1,10 GB a 3,47 GB, lo que permite desplegar el modelo desde GPUs de consumo modestas hasta CPU. Cada fichero incluye su hash sha256 y métricas de fidelidad frente al BF16 original (divergencia KL y porcentaje de coincidencia del token más probable), lo que facilita elegir la precisión según la memoria disponible sin renunciar a una calidad verificada.

La relevancia actual de esta ficha es doble: por un lado, es una vía práctica para ejecutar un modelo de la familia LFM3 de Liquid AI en local con llama.cpp; por otro, el autor documenta con rigor el proceso de cuantización (incluida la matriz de importancia con WikiText-2) y marca explícitamente Q4_K_M como experimental por la pérdida de calidad en un modelo de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B); no se detalla la variante interna en la información disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (los prompts de evaluación son 8 en inglés y 4 en chino) |
| Licencia | lfm1.0 (licencia del modelo base, heredada por ser derivado) |
| Formato de pesos | GGUF (un fichero por precisión); modelo solo texto, sin fichero `mmproj` |

## Arquitectura y entrenamiento

El modelo base es LFM3 1.7B de Liquid AI, un transformer de 1,7 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO. Sí se documenta que el modelo "piensa antes de responder": genera un bloque de razonamiento previo a la respuesta final, que llama-server devuelve separado como `reasoning_content`.

Las cuantizaciones se generaron con llama.cpp `b12621` a partir de la revisión `1da06bec6a` del modelo original: `convert_hf_to_gguf.py` produjo el fichero BF16 y `llama-quantize` generó el resto con sus mezclas estándar. Q6_K, Q5_K_M y Q4_K_M se cuantizaron con matriz de importancia calculada con `llama-imatrix` sobre 200 segmentos de 512 tokens de WikiText-2 train (usando el fichero Q8_0); F16 y Q8_0 no la usan. Antes de subir, se verificó que cada tensor del checkpoint original aparece con los mismos valores en el fichero BF16.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia.
- Razonamiento explícito previo a la respuesta (modo de pensamiento), devuelto como `reasoning_content` por llama-server.
- Etiquetas think para delimitar el bloque de razonamiento.
- Ejecución en dispositivo con llama.cpp sobre Metal, CUDA, Vulkan y CPU.
- Compatibilidad con endpoints tipo OpenAI vía `/v1/chat/completions` de llama-server.
- Modelo solo texto: no hay codificador de audio, visión ni codec, y por tanto no se incluye fichero `mmproj`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los prompts de evaluación incluyen inglés y chino, pero no se documenta cobertura oficial de idiomas.

## Casos de uso

- Asistente local en portátil o equipo de sobremesa: con Q4_K_M (1,10 GB) o Q5_K_M (1,26 GB) el modelo cabe en GPUs de consumo y en CPU, permitiendo un chatbot privado sin conexión a servicios externos.
- Razonamiento paso a paso en aplicaciones de soporte técnico: el modo de pensamiento previo permite mostrar al usuario el proceso de deducción y auditar la respuesta final por separado.
- Prototipado rápido de pipelines de generación de texto: al estar en GGUF y ser compatible con llama-server, se puede levantar un endpoint compatible con la API de OpenAI en minutos para pruebas de integración.
- Evaluación de cuantizaciones en investigación: el repositorio incluye métricas de divergencia KL y coincidencia de token frente a BF16, útil para estudiar el impacto de la cuantización en modelos pequeños de 1,7B.
- Despliegue en entornos con recursos limitados (edge, Raspberry Pi, mini-PC): las precisiones Q5_K_M y Q6_K mantienen la fidelidad dentro del umbral del autor con menos de 1,5 GB de pesos.
- Generación de texto en lote sobre CPU: al no requerir GPU y tener un tamaño reducido, es adecuado para tareas de clasificación, resumen o extracción sobre volúmenes moderados de documentos.
- Educación y demos de razonamiento en modelos pequeños: permite ilustrar el funcionamiento de un modo de pensamiento en un modelo que se ejecuta en hardware asequible.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente al fichero BF16 (no benchmarks de tareas estándar como MMLU o HumanEval). La evaluación usa 12 prompts cortos (8 en inglés, 4 en chino) en la plantilla de chat del modelo, respuesta greedy de 64 tokens del BF16 como referencia, y teacher forcing sobre esos tokens con llama-server en CUDA (RTX 3080 Laptop).

| Precision | Tamano | Peso respecto a BF16 | KL de chat | Mismo token superior | Veredicto |
|---|---|---|---|---|---|
| F16 | 3,47 GB | idéntico a BF16 | 0,000007 | 99,9 % | pasa |
| BF16 | 3,47 GB | referencia (286 tensores verificados) | — | — | referencia |
| Q8_0 | 1,85 GB | 0,56 % | 0,0006 | 99,1 % | pasa |
| Q6_K | 1,43 GB | 1,84 % | 0,0035 | 98,0 % | pasa |
| Q5_K_M | 1,26 GB | 3,21 % | 0,0070 | 97,7 % | pasa |
| Q4_K_M | 1,10 GB | 5,96 % | 0,0230 | 95,7 % | experimental (umbral KL 0,01) |

El criterio de aprobado del autor es KL <= 0,01 nats y coincidencia del token superior >= 90 %. Todos los ficheros lo cumplen salvo Q4_K_M, marcado como experimental porque un modelo de 1,7B tiene poco margen para pesos de 4 bits. Q5_K_M es el fichero más pequeño que aprueba. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más el contexto y buffers de llama.cpp; Q4_K_M ~1,1 GB, Q5_K_M ~1,3 GB, Q6_K ~1,4 GB, Q8_0 ~1,9 GB, F16/BF16 ~3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las precisiones bajas; RTX 3080 Laptop (usada por el autor para la evaluación), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, desde GPUs de gama media con 4-6 GB de VRAM en Q4_K_M/Q5_K_M; también en CPU pura.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`), y por compatibilidad de formato GGUF cualquier frontend basado en llama.cpp (Ollama, LM Studio, etc.); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de velocidad, solo la configuración de evaluación (CUDA en RTX 3080 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF (esta ficha) | 1,73B | no disponible | GGUF (6 precisiones) | lfm1.0 | Hugging Face, llama.cpp |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | safetensors | lfm1.0 | Hugging Face |
| Alternativas de ~1,7B en GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de tareas que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría. La comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Q4_K_M está marcado como experimental por el propio autor: su divergencia KL (0,023) supera el umbral de 0,01, por lo que no se recomienda para producción sensible a la calidad.
- Modelo de 1,7B: capacidad limitada para tareas complejas de razonamiento, matemáticas o código en comparación con modelos de mayor tamaño; el riesgo de alucinación es inherente a esta escala.
- Solo texto: no admite entrada de imagen, audio ni vídeo.
- Idiomas soportados no documentados oficialmente; la evaluación usa solo inglés y chino, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible en la información proporcionada; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegar en producción.
- Los ficheros son derivados del modelo original y heredan su licencia; el autor no ofrece garantías adicionales.
- El repositorio tiene pocas descargas (967) y cero likes en el momento de la consulta, lo que limita la validación comunitaria de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
