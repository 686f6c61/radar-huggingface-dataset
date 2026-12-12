# code-and-canvas/d1-2B-oQ8e-mlx-fp16

## Resumen

d1-2B-oQ8e-mlx-fp16 es una cuantización de 8 bits del modelo LiquidAI/d1-2B, un modelo de decisión de Liquid AI construido sobre LFM3-VL-2B que procesa texto e imágenes. A diferencia de un modelo conversacional al uso, d1 no genera tokens: recibe un estado (texto o imagen) junto con un conjunto de preguntas con nombre y devuelve, en un único forward pass, respuestas calibradas a cada pregunta. Esta ficha describe la variante cuantizada publicada por el usuario code-and-canvas mediante la herramienta oMLX, orientada a ejecución en Apple Silicon con el framework MLX.

El modelo base tiene 1.918.181.888 parámetros (aproximadamente 2B) y una arquitectura de tipo vision-language con torre de visión y proyector. La cuantización oQ8e reduce el peso de 3,8 GB (bf16) a 2,0 GB manteniendo todas las capas lineales cuantizables y el embedding a 8 bits, con la torre de visión y el proyector también cuantizados a 8 bits en un paso posterior. El resultado es una deriva prácticamente indistinguible del modelo bf16 original según las pruebas del autor.

La relevancia de esta variante radica en que permite servir el modelo de decisión de Liquid AI en hardware de consumo con MLX, manteniendo la calibración de probabilidades que d1 requiere para funcionar correctamente. El repositorio incluye el archivo calibration.json, imprescindible para que las probabilidades servidas no estén sesgadas, y documenta con detalle el proceso de cuantización y las pruebas de deriva realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (lfm3_vl), modelo de decisión con un único forward pass |
| Parametros totales | 1.918.181.888 (aproximadamente 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e (8 bits, affine, group size 64) para capas lineales y embedding; torre de visión y proyector en bf16 con capas lineales a 8 bits; normas, convoluciones y patchifier en bf16 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B es un modelo de decisión construido sobre LFM3-VL-2B de Liquid AI. Su funcionamiento difiere del de un modelo generativo: recibe un estado (texto o imagen) y un conjunto de preguntas con nombre, y en un único forward pass devuelve respuestas calibradas para cada pregunta, sin generación autorregresiva de tokens. Esto implica que no existen parámetros de muestreo (temperatura, top-p, etc.) y que las respuestas se leen directamente de la distribución de probabilidad calculada.

La arquitectura incluye una torre de visión con proyector, un patchifier, capas de atención y capas lineales cuantizables. El proceso de cuantización oQ8e aplicado por el autor utiliza calibración de imatrix mejorada con 1.024 muestras de 512 tokens, grupo de tamaño 64 y tipo affine, manteniendo los tensores no cuantizados y las escalas en fp16. La torre de visión y el proyector se almacenan en bf16 y sus capas lineales se cuantizan a 8 bits en un paso separado, ya que la herramienta oQ no cuantiza la torre de visión por defecto. El archivo calibration.json, que contiene el escalado de temperatura y las tablas de probabilidad de d1, es obligatorio para un funcionamiento correcto y se incluye en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisión sobre texto: responde preguntas de tipo sí/no (noul), elección entre opciones (choice) y puntuación en escala (score) sobre entradas de texto.
- Clasificación y decisión sobre imágenes: las mismas tareas aplicadas a imágenes, con la torre de visión integrada.
- Respuestas calibradas: el modelo devuelve una distribución de probabilidad sobre las respuestas posibles, no una secuencia de texto generada.
- Procesamiento en un único forward pass: no hay generación de tokens, lo que reduce la latencia y elimina la variabilidad de muestreo.
- Soporte de preguntas con nombre: el formato de petición permite asociar un nombre a cada pregunta y obtener respuestas independientes para cada una.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado para decisiones puntuales, no para razonamiento encadenado.

## Casos de uso

- Moderación de contenido: el modelo puede clasificar textos o imágenes como aptos o no aptos mediante preguntas de tipo sí/no, aprovechando su calibración de probabilidades para fijar umbrales de decisión ajustables.
- Clasificación de imágenes en pipelines de visión: con preguntas de tipo choice sobre categorías predefinidas (por ejemplo, tipos de producto o escenas), el modelo devuelve la distribución de probabilidad sobre cada categoría en un solo paso, lo que facilita su integración en sistemas de etiquetado automático.
- Análisis de sentimiento con niveles: las preguntas de tipo score permiten obtener una puntuación ordinal (por ejemplo, de 1 a 5) sobre reseñas o comentarios, con la ventaja de que la salida es una probabilidad calibrada y no un texto generado.
- Verificación de afirmaciones sobre pasajes: el modelo puede responder preguntas de sí/no sobre un texto de contexto (como en BoolQ), útil para sistemas de validación de respuestas o de detección de contradicciones en documentos.
- Enrutamiento de consultas en atención al cliente: dado un mensaje de usuario y un conjunto de categorías posibles, el modelo elige la categoría más probable en un único forward pass, lo que permite derivar la consulta al departamento adecuado con baja latencia.
- Filtrado previo en sistemas de recuperación: el modelo puede puntuar la relevancia de un documento o fragmento respecto a una consulta mediante preguntas de score, actuando como reranker ligero antes de un modelo generativo más costoso.
- Despliegue en Apple Silicon: gracias a la cuantización oQ8e y al formato MLX, el modelo cabe en 2,0 GB y puede ejecutarse en equipos con memoria unificada de gama alta, lo que facilita prototipos locales de clasificación multimodal sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica una prueba de deriva de cuantización sobre 1.900 ítems fijos (semilla 0), con una pregunta por petición, evaluando la precisión macro y agrupada, el log-loss, la coincidencia top-1 con el modelo base y la divergencia Jensen-Shannon respecto al base. Las tareas son agnews (choice de 4 opciones, 400 ítems), cifar10 (choice de 10 opciones sobre imagen, 300 ítems), sst2 (sí/no, 400 ítems), boolq (sí/no sobre pasaje, 400 ítems) y sst5 (score de 5 niveles, 400 ítems).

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

Conclusiones del autor: con calibration.json, oQ8e es indistinguible del base bf16 (deriva igual al ruido entre motores, con diferencias en solo 5 de 1.900 ítems). oQ4e deriva de forma comparable al GGUF Q4_K_M oficial. Sin calibration.json, la deriva aumenta a 0,004-0,006 bits y el desplazamiento medio de probabilidad a 0,04. oQ8e mejora a oQ4e en +0,32 pp agrupados (no significativo de forma aislada) y en log-loss 0,0053 nats (significativo), con la ganancia concentrada en BoolQ (+1,50 pp). oQ4e queda ligeramente por debajo de GGUF Q4_K_M (+0,84 pp para Q4_K_M, p=0,017).

## Requisitos de hardware

- VRAM estimada para inferencia: 2,0 GB de pesos en oQ8e; el espacio adicional para activaciones y contexto depende de la longitud de entrada.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (memoria unificada). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (2,0 GB de pesos más overhead del runtime MLX).
- Opciones de despliegue: oMLX (versión 0.8.6rc1 probada, con mlx-vlm 0.8.1 y MLX 0.32.5), sirviendo el endpoint `/v1/systemone`. No se mencionan otras opciones de despliegue para esta variante.
- Latencia y throughput: no disponibles. Al no generar tokens, la latencia corresponde a un único forward pass, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-oQ8e-mlx-fp16 (esta ficha) | ~2B | No disponible | safetensors MLX | lfm1.0 | Hugging Face |
| LiquidAI/d1-2B (base bf16) | ~2B | No disponible | safetensors | lfm1.0 | Hugging Face |
| d1-2B GGUF Q8_0 / Q4_K_M (oficial) | ~2B | No disponible | GGUF | lfm1.0 | Hugging Face |

La comparación se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de decisión multimodal de tamaño comparable. En las pruebas del autor, oQ8e iguala al base bf16 en precisión y calibración, mientras que GGUF Q8_0 y Q4_K_M ofrecen resultados equivalentes dentro del ruido entre motores. La elección entre formatos depende del hardware: MLX para Apple Silicon y GGUF para llama.cpp.

## Limitaciones y advertencias

- El modelo no es conversacional: no genera texto libre ni mantiene diálogos multi-turno. Solo responde a preguntas con nombre sobre un estado dado.
- En oMLX 0.8.6rc1, las preguntas de extracción de texto, números, fechas y cajas fallan incluso con el modelo bf16 sin cuantizar, por lo que no se probaron en esta variante.
- El archivo calibration.json es obligatorio. Sin él, las probabilidades servidas quedan descalibradas (desplazamiento medio de probabilidad de 0,04), aunque las respuestas argmax no cambian.
- La licencia lfm1.0 (LFM Open License v1.0) impone restricciones que deben revisarse antes de un uso comercial; el repositorio incluye el texto de la licencia sin modificar.
- El repositorio es una obra derivada modificada de LiquidAI/d1-2B y no está afiliado ni respaldado por Liquid AI.
- No se dispone de información sobre sesgos, riesgo de alucinación en tareas fuera de las evaluadas, ni cobertura idiomática.
- El formato MLX limita el despliegue a entornos Apple; no se proporcionan pesos para otras plataformas en este repositorio.
- La cuantización oQ4e muestra una ligera pérdida de precisión en contextos largos (BoolQ, -1,75 pp respecto al base), por lo que para entradas extensas se recomienda oQ8e.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ8e-mlx-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
