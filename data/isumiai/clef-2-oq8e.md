# IsumiAI/clef-2-oQ8e

## Resumen

clef-2-oQ8e es una cuantización mixta de precisión en formato MLX del modelo Cloudflare/clef-2, un modelo de decisión multimodal desarrollado por Cloudflare. A diferencia de los modelos generativos convencionales, Clef-2 recibe un estado (texto o imagen) junto con un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve una probabilidad para cada opción permitida en un único forward pass, sin generar texto. Esto lo convierte en una herramienta especializada para clasificación estructurada, enrutamiento y toma de decisiones automatizada.

El modelo base emplea un backbone Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. IsumiAI ha convertido los pesos originales en BF16 (113,6 GB) a una cuantización oQ8e calibrada con matriz de importancia (61,1 GB, un 46% menos), manteniendo la cabeza de esquema conjunta (`joint_head.safetensors`) en BF16 sin modificar. La conversión se realizó con oMLX 0.8.6rc1 sobre un Apple M5 Ultra.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue eficiente en hardware Apple Silicon para un modelo de decisión que, de otro modo, requeriría más de 100 GB de pesos en BF16. La licencia Apache 2.0 facilita su integración en producción, y el pipeline `image-text-to-text` indica capacidades multimodales, aunque el autor solo ha probado solicitudes de texto en esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta |
| Parametros totales | 55.964.637.075 (aproximadamente 56.000 millones) |
| Parametros activos | Aproximadamente 3.000 millones (MoE, segun nomenclatura A3B del backbone) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e (8 bits, calibracion por matriz de importancia, grupo 64); cabeza conjunta en BF16 |
| Idiomas soportados | No disponible (la evaluacion de fidelidad incluye ingles, chino y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 56.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre este backbone se anade una cabeza de esquema conjunta (`joint_head.safetensors`) que transforma el estado oculto en probabilidades sobre opciones tipadas: `noul` (probabilidad de verdadero), `choice` (seleccion entre opciones con criterios) y `score` (nivel esperado con probabilidades por nivel). La capa MTP (multi-token prediction) se omite en esta conversion porque Clef-2 no genera texto.

La cuantizacion oQ8e aplica 8 bits con calibracion mediante matriz de importancia y grupo de tamano 64 por defecto. La capa de salida y el mezclador de hiperconexion carecian de entradas de calibracion y usan cuantizacion simple. Se elimino la clave `dropout` de `joint_head_config.json` (solo relevante en entrenamiento) porque oMLX 0.8.6rc1 la rechaza; Cloudflare la fija a 0 por defecto en `load_release_model`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion estructurada multimodal: recibe un estado (texto o imagen) y un esquema de preguntas tipadas, devolviendo probabilidades por opcion en un unico forward pass.
- Preguntas de tipo `choice`: selecciona entre opciones definidas con criterios, devolviendo opcion, confianza y probabilidades.
- Preguntas de tipo `score`: devuelve el nivel esperado y las probabilidades por nivel (por ejemplo, urgencia en tres niveles).
- Preguntas de tipo `noul`: devuelve la probabilidad de que una condicion sea verdadera.
- Capacidad multimodal segun pipeline `image-text-to-text`, aunque el autor solo ha probado solicitudes de texto en esta version.
- Soporte multilingue parcial: la evaluacion incluye peticiones en ingles, chino y japones.
- No genera texto: no soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional.
- Integracion via endpoint `/v1/systemone` en oMLX 0.8.6rc1 o superior.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un esquema con preguntas `choice` (departamento: facturacion, tecnico) y `score` (urgencia), devolviendo probabilidades que permiten asignar el ticket automaticamente sin generar texto.
- Triaje de incidencias en produccion: con una pregunta `noul` ("esta caido un servicio?") y un `score` de severidad, se puede priorizar alertas en un pipeline de monitorizacion.
- Clasificacion de correo no deseado: usando `noul` para "es spam?" y `choice` para categoria, el modelo devuelve probabilidades calibradas que permiten umbrales ajustables.
- Analisis de resenas de clientes: esquema con `score` de sentimiento y `choice` de tematica para agregar opiniones a escala sin generacion de texto.
- Seleccion de herramienta en agentes: pregunta `choice` sobre que tool invocar dado un estado, aprovechando la salida probabilistica para decisiones con umbral de confianza.
- Verificacion de coherencia (NLI): pregunta `noul` sobre si una hipotesis se sigue de una premisa, util en pipelines de validacion documental.
- Procesamiento de facturas: con capacidad image-text-to-text declarada, el modelo podria clasificar documentos, aunque el autor solo ha validado texto en esta version.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comprobacion de fidelidad frente al checkpoint BF16 original en PyTorch (CPU), no un benchmark:

| Modelo | Misma opcion top que PyTorch BF16 | Brecha media | Brecha maxima | Tamano del backbone |
|---|---|---|---|---|
| BF16 original en oMLX | 73 / 74 | 0,012 | 0,104 | 113,6 GB |
| oQ4e | 72 / 74 | 0,012 | 0,088 | 34,7 GB |
| oQ6e | 73 / 74 | 0,009 | 0,056 | 48,0 GB |
| oQ8e (este modelo) | 73 / 74 | 0,012 | 0,081 | 61,1 GB |

El conjunto de prueba consta de 24 solicitudes de texto en ingles, chino y japones (tickets, facturas, spam, resenas, codigo, eleccion de herramienta, NLI, triaje), con 74 preguntas en total. Las discrepancias en la opcion top se produjeron en preguntas donde la referencia en PyTorch tenia confianza inferior a 0,53.

## Requisitos de hardware

- VRAM estimada: el backbone oQ8e ocupa 61,1 GB; la cabeza conjunta en BF16 anade varios GB. Se requiere un equipo con al menos 64-70 GB de memoria unificada o VRAM disponible.
- GPU recomendadas: el formato es MLX, por lo que el destino principal son chips Apple Silicon (M-series). En GPUs NVIDIA no es directamente compatible sin conversion.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (RTX 4090 con 24 GB no es suficiente para los 61,1 GB). Requiere Apple Silicon con memoria unificada alta (por ejemplo, M5 Ultra usado en la conversion) o configuraciones multi-GPU con conversion previa.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior mediante el endpoint `/v1/systemone`, con Trust Remote Code activado (el tokenizer de Qwen4 se distribuye como codigo personalizado). No se mencionan vLLM, llama.cpp ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que oMLX prellena en bloques de 2048 tokens y que prompts mas largos o solicitudes divididas con trafico concurrente desplazan las probabilidades ligeramente (brecha media de aproximadamente 0,01 en una prueba de bloque de 64 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-oQ8e (este) | 56.000 M totales / 3.000 M activos | No disponible | Decision multimodal con esquema tipado | Apache 2.0 | MLX, oMLX |
| Cloudflare/clef-2 (BF16) | 56.000 M totales / 3.000 M activos | No disponible | Decision multimodal con esquema tipado | Apache 2.0 | PyTorch BF16 |
| IsumiAI/clef-2-oQ6e | 56.000 M totales / 3.000 M activos | No disponible | Decision multimodal, cuantizacion 6 bits | Apache 2.0 | MLX, oMLX |
| IsumiAI/clef-2-oQ4e | 56.000 M totales / 3.000 M activos | No disponible | Decision multimodal, cuantizacion 4 bits | Apache 2.0 | MLX, oMLX |

No se dispone de informacion sobre modelos comparables de otros autores con el mismo enfoque de decision estructurada.

## Limitaciones y advertencias

- El modelo no genera texto: no es adecuado para tareas generativas, tool calling conversacional ni razonamiento multi-paso clasico.
- Solo se han probado solicitudes de texto en esta version, pese a la etiqueta `image-text-to-text`; el soporte multimodal real no esta validado.
- La fidelidad frente a PyTorch BF16 muestra una brecha maxima de 0,081 en probabilidades; parte de la diferencia proviene del runtime oMLX, no solo de la cuantizacion.
- El prellenado en bloques de 2048 tokens y la concurrencia con trafico de chat pueden alterar ligeramente las probabilidades (aproximadamente 0,01 de brecha media).
- Requiere Trust Remote Code activado por el tokenizer personalizado de Qwen4, lo que implica ejecutar codigo del repositorio.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay soporte directo en CUDA.
- Riesgo de alucinacion: al no generar texto, el riesgo se traslada a calibracion de probabilidades; en preguntas con baja confianza la opcion top puede diferir de la referencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones del modelo base de Cloudflare.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsumiAI/clef-2-oQ8e
- Modelo base Cloudflare/clef-2: https://huggingface.co/Cloudflare/clef-2
- Cuantizacion oQ4e: https://huggingface.co/IsumiAI/clef-2-oQ4e
- Cuantizacion oQ6e: https://huggingface.co/IsumiAI/clef-2-oQ6e
- Repositorio del modelo base (revision referenciada): https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
