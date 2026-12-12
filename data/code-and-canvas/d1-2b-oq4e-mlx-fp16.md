# code-and-canvas/d1-2B-oQ4e-mlx-fp16

## Resumen

d1-2B es un modelo de decisión desarrollado por Liquid AI sobre su arquitectura LFM3-VL-2B. A diferencia de un modelo conversacional al uso, d1 no genera tokens: recibe un estado (texto o imagen) junto con un conjunto de preguntas nombradas y devuelve, en un único forward pass, respuestas calibradas a cada una de ellas. Está pensado para tareas de clasificación, elección entre opciones, puntuación y extracción estructurada, con la particularidad de que expone directamente la distribución de probabilidad de cada respuesta en lugar de muestrear texto.

La ficha que nos ocupa, `code-and-canvas/d1-2B-oQ4e-mlx-fp16`, no es el modelo original sino una cuantización derivada realizada con la herramienta oMLX (nivel oQ4e, calibración imatrix mejorada) sobre los pesos bf16 de `LiquidAI/d1-2B`. El resultado ocupa 1,2 GB frente a los 3,8 GB del original y está empaquetado en formato MLX para ejecutarse en Apple Silicon. Incluye además una torre de visión cuantizada a 8 bits y un fichero `calibration.json` imprescindible para que las probabilidades servidas estén correctamente calibradas.

La relevancia de esta ficha es doble: por un lado documenta un modelo de decisión poco convencional (system-one, sin generación autorregresiva); por otro, aporta un estudio de deriva de cuantización con 1.900 ítems fijos comparando oQ4e, oQ8e y los GGUF oficiales de Liquid AI, lo que permite evaluar con rigor el coste real de comprimir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (transformer multimodal texto+imagen), modelo de decisión sin generación autorregresiva |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits base con precisión mixta: 5, 6 y 8 bits por sensibilidad); torre de visión y proyector en bf16 con capas lineales a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), derivada modificada sujeta a la sección 4b |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 1,3 GB (pesos cuantizados: 1,2 GB; fuente bf16: 3,8 GB) |
| Libreria | mlx (oMLX 0.8.6rc1, mlx-vlm 0.8.1, MLX 0.32.5) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/d1-2B` se construye sobre LFM3-VL-2B, un transformer multimodal que procesa texto e imágenes. La innovación principal de d1 no está en el entrenamiento sino en el modo de inferencia: el modelo lee un estado y un conjunto de preguntas con nombre en un solo forward pass y emite respuestas calibradas (sí/no, elección múltiple, puntuación por niveles) sin decodificación token a token. Esto elimina los parámetros de muestreo y hace que la salida sea determinista y directamente interpretable como distribución de probabilidad.

Esta ficha concreta es una cuantización, no un reentrenamiento. El proceso aplicó `omlx.oq.quantize_oq_streaming` en nivel 4 con calibración imatrix mejorada (1.024 muestras × 512 tokens, grupo 64, affine). La precisión se asignó por sensibilidad: embeddings y 32 tensores de atención/FFN-down a 5 bits, 4 tensores FFN-down/K a 6 bits y 4 proyecciones de compuerta de atención a 8 bits; los tensores no cuantizados y las escalas se guardan en fp16. La torre de visión y el proyector se mantuvieron en bf16 con sus capas lineales a 8 bits en un paso separado, ya que oQ no cuantiza la torre de visión. El fichero `calibration.json`, que contiene el escalado de temperatura y las tablas de probabilidad de d1, se copia sin modificar del original y es obligatorio para servir probabilidades calibradas.

## Capacidades

- Clasificación de texto: preguntas de tipo elección (`choice`) sobre categorías, validado en AG News con 4 opciones.
- Clasificación de imágenes: preguntas de elección sobre imágenes de 224 px, validado en CIFAR-10 con 10 clases.
- Preguntas de sí/no (`noul`): validado en SST-2 y en BoolQ (sí/no sobre un pasaje).
- Puntuación por niveles (`score`): escala de 5 niveles, validado en SST-5.
- Lectura de pasajes largos: capacidad de responder preguntas de sí/no sobre un contexto textual extenso (BoolQ), donde la cuantización a 8 bits muestra ventaja frente a 4 bits.
- Extracción de texto, números, fechas y cajas: la model card indica que estas preguntas fallan en oMLX 0.8.6rc1 incluso con el modelo bf16 original, por lo que no se probaron.
- Sin tool calling, sin modo agente, sin generación de texto libre ni razonamiento multi-paso: el modelo no genera tokens.
- Sin capacidades de audio.

## Casos de uso

- Moderación y clasificación de contenido: enviar un texto y una pregunta de elección entre categorías (spam, tóxico, neutro) aprovechando que la respuesta es una distribución de probabilidad, lo que permite fijar umbrales de confianza en lugar de depender de texto generado.
- Etiquetado de imágenes en pipelines de datos: usar la torre de visión para clasificar imágenes de 224 px en un conjunto fijo de clases con un único forward pass, adecuado para preetiquetar grandes lotes en Apple Silicon.
- Enrutamiento de consultas en atención al cliente: plantear preguntas de elección sobre la intención del usuario (facturación, soporte técnico, reclamación) y usar la probabilidad de cada opción para derivar a un agente o a otro.
- Análisis de sentimiento por niveles: aprovechar las preguntas de tipo `score` de 5 niveles para obtener una intensidad de sentimiento graduada en lugar de una etiqueta binaria, útil en encuestas o reseñas.
- Verificación de afirmaciones sobre documentos: formular preguntas de sí/no sobre un pasaje (estilo BoolQ) para comprobar si un texto respalda una afirmación, con la ventaja de que oQ8e mantiene mejor la precisión en contextos largos.
- Investigación sobre cuantización en MLX: el repositorio incluye el estudio de deriva con 1.900 ítems, útil como referencia para quien evalúe el impacto de oQ4e frente a GGUF Q4_K_M en modelos multimodales pequeños.
- Prototipado local en Mac: al ocupar 1,2 GB, el modelo cabe holgadamente en la memoria unificada de un Mac moderno y permite iterar sobre tareas de decisión sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica un test de deriva de cuantización con 1.900 ítems fijos (semilla 0), una pregunta por petición, puntuando sobre el vector completo de probabilidad de cada respuesta. La comparación incluye el base bf16 en MLX, oQ4e, oQ8e y los GGUF oficiales de Liquid AI en llama.cpp b12977.

| Arm | Macro acc % | Pooled acc % | Log-loss | Top-1 agree vs base % | JS vs base (bits) | Mean abs prob shift |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 | 85,05 | 84,47 | 0,4092 | 99,6 | <0,0001 | 0,0031 |
| oQ4e-fp16 | 84,77 | 84,16 | 0,4143 | 98,4 | 0,0012 | 0,0181 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 | 0,0024 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 | 0,0027 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 | 0,0173 |
| oQ8e sin calibration.json | 85,05 | 84,47 | 0,4067 | 99,6 | 0,0060 | 0,0440 |
| oQ4e sin calibration.json | 84,63 | 84,05 | 0,4082 | 98,5 | 0,0057 | 0,0416 |

Precisión por tarea (%):

| Arm | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 96,3 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Conclusiones del autor: con `calibration.json`, oQ8e es indistinguible del base bf16 (deriva igual al ruido entre motores); oQ4e deriva de forma comparable a GGUF Q4_K_M (JS 0,0012 frente a 0,0010). oQ8e mejora a oQ4e en log-loss de forma significativa (0,0053 nats) y concentra la ganancia de precisión en BoolQ (+1,50 pp, p=0,031), mientras que oQ4e pierde 1,75 pp en BoolQ frente al base. Q4_K_M supera a oQ4e en 0,84 pp agrupado (p=0,017). Sin `calibration.json`, la deriva aumenta a 0,004-0,006 bits y el desplazamiento medio de probabilidad a 0,04.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,2 GB para los pesos oQ4e en fp16; el repositorio completo ocupa 1,3 GB. El base bf16 requiere 3,8 GB.
- Entorno de ejecución: exclusivamente MLX sobre Apple Silicon (oMLX 0.8.6rc1, mlx-vlm 0.8.1, MLX 0.32.5). No es compatible con CUDA ni con llama.cpp en este formato.
- GPU recomendadas: no aplica GPU dedicada; requiere un Mac con chip Apple Silicon. Cabe en cualquier Mac con memoria unificada de 8 GB o superior.
- Cabe en consumer GPU: no en el sentido habitual (NVIDIA/AMD); el formato MLX está atado a Apple Silicon.
- Opciones de despliegue: servidor oMLX con endpoint `/v1/systemone`; no hay soporte para vLLM, TGI, llama.cpp ni Ollama con estos pesos. Para llama.cpp existen los GGUF oficiales de Liquid AI.
- Latencia y throughput: no disponibles. Al no haber generación autorregresiva, la inferencia se resuelve en un único forward pass, lo que en la práctica reduce la latencia frente a modelos de chat del mismo tamaño, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ4e-mlx-fp16 (esta ficha) | 1,92 B | no disponible | safetensors MLX | LFM 1.0 | Cuantización 4 bits comunitaria, solo Apple Silicon |
| LiquidAI/d1-2B (base) | 1,92 B | no disponible | safetensors bf16 | LFM 1.0 | Modelo original de decisión, 3,8 GB |
| d1-2B GGUF Q4_K_M (oficial) | 1,92 B | no disponible | GGUF | LFM 1.0 | +0,84 pp agrupado frente a oQ4e; ejecutable en llama.cpp |
| d1-2B GGUF Q8_0 (oficial) | 1,92 B | no disponible | GGUF | LFM 1.0 | Deriva indistinguible del base, mayor tamaño |

No se dispone de datos para comparar con modelos de decisión de otros fabricantes ni con modelos conversacionales del mismo tamaño, ya que la tarea (un forward pass sin generación) no es directamente equiparable.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto libre ni mantiene conversaciones multi-turno. Intentar usarlo como chatbot produce resultados incorrectos.
- Las preguntas de extracción de texto, números, fechas y cajas fallan en oMLX 0.8.6rc1 incluso con el modelo bf16 original; no deben usarse en producción con esta versión.
- Solo se han validado los tipos `noul`, `choice` y `score` en oMLX 0.8.6rc1.
- El fichero `calibration.json` es obligatorio: sin él, las probabilidades servidas están mal calibradas (desplazamiento medio de 0,04) aunque el argmax no cambie. Una conversión oQ nueva no lo copia automáticamente.
- oQ4e pierde precisión en contextos largos (BoolQ: -1,75 pp frente al base, p=0,016); para pasajes extensos conviene oQ8e.
- El formato MLX limita el despliegue a Apple Silicon; no hay ruta a CUDA, ROCm ni servidores x86 con GPU.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá de lo que herede LFM3-VL-2B.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones específicas; el repositorio es una derivada modificada sujeta a la sección 4b y no está afiliado ni respaldado por Liquid AI. Revisar los términos antes de uso comercial.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a la calibración de probabilidades; con cuantizaciones agresivas o sin `calibration.json` las confianzas pueden estar sobreestimadas.
- Sesgos: no documentados en la información disponible; el modelo hereda los del dataset de entrenamiento de LFM3-VL-2B, no especificado.
- Repositorio con 30 descargas y 0 likes: ecosistema muy reducido, sin validación independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-mlx-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
- Licencia LFM Open License v1.0: incluida en el repositorio como fichero LICENSE
