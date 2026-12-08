# code-and-canvas/d1-2B-oQ8e-fp16

## Resumen

d1-2B-oQ8e-fp16 es una cuantización de 8 bits del modelo LiquidAI/d1-2B, un modelo de decisión de Liquid AI construido sobre LFM3-VL-2B que procesa texto e imágenes. A diferencia de un modelo conversacional al uso, d1 no genera tokens: recibe un estado y un conjunto de preguntas con nombre en un único forward pass y devuelve respuestas calibradas (sí/no, elección entre opciones o puntuaciones). Esta ficha describe la variante publicada por code-and-canvas, no el modelo original.

La cuantización se ha realizado con la herramienta oMLX en nivel 8 (oQ8e), con calibración imatrix mejorada sobre 1.024 muestras de 512 tokens, tamaño de grupo 64 y esquema affine, almacenando tensores no cuantizados y escalas en fp16. El resultado ocupa 2,4 GB frente a los 3,8 GB del bf16 original. El modelo base tiene 1.918.181.888 parámetros y está pensado para tareas de clasificación y decisión multimodal, no para generación libre de texto.

La relevancia de esta publicación es doble: por un lado, demuestra que una cuantización de 8 bits puede ser indistinguible del modelo bf16 original en tareas de decisión si se conserva el fichero de calibración (`calibration.json`); por otro, documenta con rigor un test de deriva sobre 1.900 ítems que compara oQ8e, oQ4e y los GGUF oficiales. Es un caso útil para quien despliegue modelos de decisión en Apple Silicon con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con torre de visión; modelo de decisión de un solo forward pass |
| Parametros totales | 1.918.181.888 (1,92 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, affine, grupo 64); el modelo base admite GGUF Q4_K_M, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (librería MLX); repo de 2,6 GB |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B se apoya en LFM3-VL-2B, un transformer multimodal con torre de visión y proyector. La innovación central de d1 es que no es un modelo generativo: en un único forward pass lee un estado y un conjunto de preguntas con nombre y emite respuestas calibradas, sin decodificación autorregresiva. Esa naturaleza "system-one" (respuesta directa, sin cadena de razonamiento) lo diferencia de los LLM conversacionales y explica que no existan parámetros de sampling.

Esta variante concreta no ha sido reentrenada: es una cuantización del checkpoint bf16 de LiquidAI/d1-2B (snapshot 8d1a2371...). Se cuantizaron a 8 bits todas las capas lineales cuantizables y el embedding del modelo de lenguaje; la torre de visión y el proyector se conservan sin cuantizar en F32. Los ficheros Python, tokenizer, processor, plantilla de chat y `calibration.json` se copian sin cambios del original. Detalle crítico: `calibration.json` contiene el escalado de temperatura y las tablas de probabilidad de d1, y oMLX 0.8.6rc1 no lo copia automáticamente, de modo que una conversión nueva sin ese fichero sirve probabilidades sin calibrar (aunque el argmax no cambia).

## Capacidades

- Respuestas de decisión sobre texto e imágenes: preguntas de tipo `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación en niveles).
- Procesamiento multimodal: acepta imágenes junto al estado textual (pipeline image-text-to-text).
- Respuesta en un solo forward pass, sin generación de tokens ni parámetros de muestreo.
- Preguntas con nombre sobre un mismo estado, con atención conjunta al conjunto de preguntas (aunque en el test de esta ficha se envió una pregunta por petición).
- Respuestas calibradas con vector de probabilidad completo por respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo system-one, sin cadena de razonamiento).
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio: visión sí; thinking y audio no aplican.

## Casos de uso

- Moderación y clasificación de contenido: enviar un texto o una imagen como estado y formular preguntas `noul` o `choice` para decidir si un contenido cumple una política, aprovechando que el modelo devuelve probabilidades calibradas y no texto libre.
- Triaje de imágenes en pipelines de datos: clasificar imágenes (por ejemplo, categorías tipo CIFAR-10) con preguntas `choice` de 10 opciones, útil para etiquetado asistido o filtrado previo.
- Análisis de sentimiento con matices: usar preguntas `score` de 5 niveles (tipo SST-5) para obtener una intensidad de sentimiento en lugar de una etiqueta binaria, con la distribución de probabilidad como señal de confianza.
- Verificación de afirmaciones sobre pasajes: plantear preguntas `noul` sobre un texto largo (tipo BoolQ) para responder si una afirmación se sostiene; el test muestra que oQ8e rinde mejor que oQ4e precisamente en pasajes largos.
- Enrutamiento de decisiones en agentes: integrar d1 como "árbitro" que decide entre opciones discretas (qué herramienta usar, si escalar a humano) sin coste de generación, dentro de un sistema mayor.
- Clasificación de noticias o tickets: preguntas `choice` de 4 categorías (tipo AG News) para encaminar documentos entrantes a colas o equipos.
- Despliegue local en Apple Silicon: servir el modelo con oMLX en un Mac para tareas de decisión de baja latencia (0,23-0,35 s por petición en el test del autor) sin depender de GPU dedicada.

## Benchmarks y rendimiento

Test de deriva de cuantización del autor: 1.900 ítems fijos (seed 0), una pregunta por petición, evaluados sobre el vector completo de probabilidades.

| Arm | Macro acc % | Pooled acc % | Log-loss | Top-1 agree vs base % | JS vs base (bits) | Mean abs prob shift |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 (esta ficha) | 85,05 | 84,47 | 0,4088 | 99,6 | <0,0001 | 0,0026 |
| oQ4e-fp16 | 84,63 | 84,05 | 0,4138 | 98,5 | 0,0012 | 0,0177 |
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
| oQ4e | 90,0 | 95,7 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Conclusiones del autor: oQ8e es indistinguible del bf16 base (deriva igual al ruido entre motores, difiere en 5 de 1.900 ítems); oQ4e deriva de forma comparable al GGUF Q4_K_M oficial; la ventaja de oQ8e sobre oQ4e se concentra en BoolQ (+1,50 pp, p = 0,031 sin corregir) y en log-loss (mejora de 0,0052 nats, significativa). Q4_K_M supera a oQ4e en +0,84 pp pooled (p = 0,017). No se han publicado benchmarks de MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 2,6 GB y el modelo cuantizado 2,4 GB (frente a 3,8 GB del bf16). En inferencia, el peso en memoria ronda esos 2,4 GB más overhead de MLX.
- GPU recomendadas: el formato es MLX, por lo que el objetivo natural son chips Apple Silicon (M1/M2/M3/M4). Con GPU NVIDIA no es directamente utilizable sin convertir a otro formato (por ejemplo, GGUF del modelo base para llama.cpp).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente (8 GB en adelante es viable dado el tamaño); en NVIDIA, la variante GGUF Q8_0 del modelo base cabe en tarjetas de 8 GB o más.
- Opciones de despliegue: oMLX (versión con motor d1, probado con 0.8.6rc1, mlx-vlm 0.8.1 y MLX 0.32.5) sirviendo en `/v1/systemone`; para el modelo base, llama.cpp con los GGUF oficiales.
- Latencia: el autor reporta 0,23-0,35 s de mediana por petición en todas las variantes, en una sola máquina y con peticiones individuales; no se midió throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ8e-fp16 (esta ficha) | 1,92 B | no disponible | safetensors MLX | LFM 1.0 | 8 bits, indistinguible del bf16 en el test del autor |
| LiquidAI/d1-2B (bf16) | 1,92 B | no disponible | safetensors | LFM 1.0 | Referencia sin cuantizar, 3,8 GB |
| d1-2B GGUF Q8_0 | 1,92 B | no disponible | GGUF | LFM 1.0 | Para llama.cpp, drift equivalente a oQ8e |
| d1-2B GGUF Q4_K_M | 1,92 B | no disponible | GGUF | LFM 1.0 | 4 bits, algo mejor que oQ4e en pooled (+0,84 pp) |

No se dispone de datos para comparar con modelos de decisión de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional ni generativo: no produce texto libre, solo respuestas de decisión (`noul`, `choice`, `score`). No sirve para chat, redacción ni código.
- En oMLX 0.8.6rc1 fallan las preguntas de extracción de texto, número, fecha y caja (box), incluso con el bf16 original; no se probaron en esta cuantización.
- El test de deriva usó una sola pregunta por petición, por lo que no ejercita la atención conjunta sobre un conjunto de preguntas de d1.
- El test cubre solo preguntas de clasificación sobre datasets públicos; la precisión no garantiza el comportamiento en tareas propias.
- `calibration.json` es obligatorio para probabilidades calibradas: sin él, la deriva sube a 0,004-0,006 bits (desplazamiento medio de probabilidad 0,04), aunque el argmax no cambia.
- La licencia LFM Open License v1.0 (lfm1.0) impone condiciones al uso comercial; hay que revisar el fichero LICENSE antes de desplegar en producción.
- El repositorio es un derivado modificado no afiliado ni respaldado por Liquid AI (aviso de la sección 4b de la licencia).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de clasificación, el riesgo se traslada a etiquetas erróneas con alta confianza.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Solo funciona con versiones de oMLX que incluyan el motor d1; otras versiones o herramientas no lo servirán correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ8e-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
