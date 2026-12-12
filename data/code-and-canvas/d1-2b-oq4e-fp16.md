# code-and-canvas/d1-2B-oQ4e-fp16

## Resumen

d1-2B-oQ4e-fp16 es una cuantización de 4 bits del modelo de decisión LiquidAI/d1-2B, publicada por el usuario code-and-canvas mediante la herramienta oMLX. d1 no es un modelo conversacional al uso: recibe un estado (texto o imagen) junto con un conjunto de preguntas con nombre y devuelve respuestas calibradas en un único forward pass, sin generación de tokens autorregresiva. Está construido sobre LFM3-VL-2B, el modelo visión-lenguaje de Liquid AI, y se sirve a través del endpoint `/v1/systemone` de oMLX.

El interés de esta ficha reside en que documenta un proceso de cuantización poco habitual (oQ4e con calibración por imatrix mejorada) sobre un modelo de decisión en lugar de un generador de texto, con un estudio de deriva (drift) frente al modelo base bf16 y frente a las cuantizaciones GGUF oficiales. El resultado es un artefacto de 1,2 GB (frente a 3,8 GB del bf16) que preserva las respuestas argmax en el 98,4 % de los ítems evaluados.

La relevancia práctica es acotada pero específica: sirve para desplegar clasificación y decisión multimodal calibrada en Apple Silicon con MLX, no para chat ni generación libre. El modelo hereda la licencia LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (LFM3-VL-2B) con cabecera de decisión; inferencia en un solo forward pass |
| Parametros totales | 1.918.181.888 (1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit base con precisión mixta (5, 6 y 8 bits por tensor); torre de visión en bf16 con lineales a 8-bit; escalas y tensores no cuantizados en fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (librería mlx); cuantización afín, group size 64 |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B es un modelo de decisión construido sobre LFM3-VL-2B. Su funcionamiento no es generativo: dado un estado (texto o imagen) y una lista de preguntas con nombre, produce en un único forward pass una distribución de probabilidad sobre las respuestas posibles de cada pregunta. Soporta tipos de pregunta `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación en niveles). No existen parámetros de muestreo porque no hay decodificación de tokens.

Esta cuantización concreta se generó con `omlx.oq.quantize_oq_streaming`, nivel 4, calibración imatrix mejorada con 1.024 muestras de 512 tokens, grupo 64 y esquema afín. La precisión se asignó por sensibilidad: embedding y 32 tensores de atención/FFN-down a 5 bits, 4 tensores FFN-down/K a 6 bits y 4 proyecciones gate de atención a 8 bits. La torre de visión y el proyector se almacenan en bf16 con sus capas lineales cuantizadas a 8 bits en un paso separado, ya que oQ no cuantiza la torre de visión de forma nativa. Las normas, kernels de convolución y el patchifier permanecen en bf16. El archivo `calibration.json`, que contiene el escalado de temperatura y las tablas de probabilidad del modelo, es obligatorio: sin él las probabilidades se sirven sin calibrar (las respuestas argmax no cambian, pero la calibración sí se degrada).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de texto: preguntas de elección múltiple y sí/no sobre pasajes o textos cortos.
- Clasificación de imágenes: preguntas de elección sobre imágenes (evaluado con CIFAR-10 a 224 px).
- Puntuación ordinal: preguntas de tipo `score` con cinco niveles (evaluado con SST-5).
- Respuestas calibradas: devuelve vectores de probabilidad completos, no solo la etiqueta ganadora.
- Lectura de pasajes largos: preguntas sí/no sobre un contexto textual extendido (evaluado con BoolQ).
- Inferencia en un solo paso: sin generación autorregresiva, lo que reduce latencia y elimina la varianza de muestreo.
- Multimodalidad texto-imagen en el mismo pipeline (`image-text-to-text`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo conversacional.
- La extracción de texto, números, fechas y cajas no funciona en oMLX 0.8.6rc1 según la model card, ni siquiera con el bf16 sin cuantizar.

## Casos de uso

- Moderación de contenido con umbral calibrado: el modelo devuelve probabilidades calibradas para preguntas sí/no, lo que permite fijar umbrales de decisión ajustados a la tasa de falsos positivos deseada en lugar de depender de una etiqueta dura.
- Clasificación de imágenes en pipelines de catalogación: con preguntas de elección múltiple sobre imágenes a 224 px, adecuado para etiquetado automático de productos o control de calidad visual en local.
- Análisis de sentimiento ordinal: las preguntas de tipo `score` con cinco niveles permiten mapear reseñas a una escala graduada, útil para paneles de satisfacción donde importa la intensidad y no solo la polaridad.
- Verificación de afirmaciones sobre documentos: preguntas sí/no sobre un pasaje (estilo BoolQ) para comprobar si un texto respalda una afirmación, con la ventaja de que el modelo no genera texto y por tanto no alucina contenido nuevo.
- Enrutado de decisiones en un pipeline mayor: usar las probabilidades de una pregunta de elección para dirigir el flujo hacia distintos procesadores posteriores, aprovechando que la inferencia es un único forward pass de baja latencia.
- Despliegue en Apple Silicon para prototipado: al estar en formato MLX y ocupar 1,2 GB, cabe en un Mac con memoria unificada modesta y permite iterar sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un test de deriva reproducible de 1.900 ítems que sirve como referencia para validar otras conversiones del mismo modelo base.

## Benchmarks y rendimiento

El autor publica un test de deriva de cuantización sobre 1.900 ítems fijos (semilla 0), una pregunta por petición, puntuado sobre el vector completo de probabilidades. Compara el bf16 base en MLX, las cuantizaciones oQ4e y oQ8e, y las GGUF oficiales en llama.cpp b12977.

| Arm | Macro acc % | Pooled acc % | Log-loss | Top-1 agree vs base % | JS vs base (bits) | Mean abs prob shift |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 | 85,05 | 84,47 | 0,4092 | 99,6 | <0,0001 | 0,0031 |
| oQ4e-fp16 | 84,77 | 84,16 | 0,4143 | 98,4 | 0,0012 | 0,0181 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 | 0,0024 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 | 0,0027 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 | 0,0173 |

Precisión por tarea (%):

| Arm | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 96,3 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Conclusiones del autor: oQ8e es indistinguible del bf16 base (deriva igual al ruido entre motores, 5 ítems de diferencia sobre 1.900); oQ4e deriva de forma comparable al GGUF Q4_K_M oficial (JS 0,0012 frente a 0,0010). La diferencia oQ8e frente a oQ4e es de +0,32 pp agrupados (IC 95 % de -0,26 a +0,89, McNemar p = 0,36, no significativa por sí sola), con mejor log-loss de 0,0053 nats (significativo). La brecha se concentra en BoolQ (pasajes largos): +1,50 pp a favor de oQ8e. Frente a GGUF Q4_K_M, oQ4e queda 0,84 pp por debajo en agrupado (p = 0,017). La ausencia de `calibration.json` en las primeras builds produjo una deriva de 0,004-0,006 bits y un desplazamiento medio de probabilidad de 0,04.

## Requisitos de hardware

- VRAM/memoria estimada: 1,2 GB de pesos en esta cuantización oQ4e-fp16 (el bf16 de origen ocupa 3,8 GB). Añadir margen para activaciones y el contexto.
- Al ser formato MLX, el destino natural es Apple Silicon con memoria unificada; no se ha validado en GPU NVIDIA según la información disponible.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada en la práctica, dado el tamaño del artefacto.
- Despliegue: oMLX 0.8.6rc1 (probado con mlx-vlm 0.8.1 y MLX 0.32.5), sirviendo en `/v1/systemone`. No es compatible con vLLM, TGI ni llama.cpp en este formato.
- Latencia y throughput: no disponibles. Al ser un único forward pass sin generación de tokens, la latencia por petición es sustancialmente menor que la de un modelo generativo de tamaño comparable, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ4e-fp16 (esta ficha) | 1,92 B | no disponible | safetensors/MLX | LFM 1.0 | Cuantización 4-bit mixta, requiere oMLX |
| LiquidAI/d1-2B (bf16) | 1,92 B | no disponible | safetensors | LFM 1.0 | Modelo base sin cuantizar, 3,8 GB |
| d1-2B GGUF Q4_K_M (oficial) | 1,92 B | no disponible | GGUF | LFM 1.0 | Para llama.cpp; +0,84 pp agrupado frente a oQ4e |
| d1-2B oQ8e-fp16 (mismo autor) | 1,92 B | no disponible | safetensors/MLX | LFM 1.0 | 2,0 GB aprox.; indistinguible del bf16 base |

No se dispone de comparación con modelos de decisión de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto libre, no soporta chat multi-turno, tool calling ni agentes.
- La extracción de texto, números, fechas y cajas falla en oMLX 0.8.6rc1 incluso con el bf16 sin cuantizar; no se evaluó en esta cuantización.
- `calibration.json` es obligatorio para mantener la calibración de probabilidades; sin él, las respuestas argmax no cambian pero las probabilidades se desvían (0,04 de desplazamiento medio).
- El formato MLX limita el despliegue a Apple Silicon y a oMLX; no hay soporte para vLLM, TGI ni llama.cpp.
- La cuantización 4-bit introduce una deriva medible: 98,4 % de coincidencia top-1 con el base y pérdida de precisión concentrada en pasajes largos (BoolQ -1,75 pp frente al base).
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial; el repositorio incluye el archivo LICENSE sin modificar y declara no estar afiliado ni respaldado por Liquid AI.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo base en la documentación disponible.
- El repositorio tiene 30 descargas y 0 likes en el momento de la consulta; es un artefacto de terceros, no una publicación oficial de Liquid AI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
