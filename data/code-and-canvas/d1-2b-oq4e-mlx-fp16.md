# code-and-canvas/d1-2B-oQ4e-mlx-fp16

## Resumen

d1-2B-oQ4e-mlx-fp16 es una cuantización de 4 bits del modelo de decisión LiquidAI/d1-2B, publicada por el usuario code-and-canvas mediante la herramienta oMLX. El modelo base lo desarrolla Liquid AI y no es un modelo conversacional al uso: recibe un estado (texto e imágenes) junto con un conjunto de preguntas con nombre y devuelve respuestas calibradas en un único forward pass, sin generación de tokens. Está construido sobre LFM3-VL-2B, la familia de modelos vision-language de Liquid AI orientada a eficiencia.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de "decisión" (system-one) que se aparta del paradigma autoregresivo: no hay muestreo ni parámetros de sampling, sino lectura de probabilidades calibradas. Por otro, el autor incluye un estudio de deriva de cuantización sobre 1.900 ítems fijos que compara su conversión oQ4e/oQ8e con los GGUF oficiales de Liquid AI, lo que permite evaluar con rigor el coste de comprimir el modelo.

El repositorio ocupa 1,8 GB (frente a los 3,8 GB del bf16 original) y contiene 1.918.181.888 parámetros. Requiere una versión de oMLX que incluya el motor de decisión d1 (probado con oMLX 0.8.6rc1, mlx-vlm 0.8.1 y MLX 0.32.5) y se sirve en el endpoint `/v1/systemone`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (lfm3_vl) con cabecera de decisión system-one; pesos en MLX |
| Parámetros totales | 1.918.181.888 (1,92 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits base con precisión mixta: embedding y 32 tensores de atención/FFN-down a 5 bits, 4 tensores FFN-down/K a 6 bits, 4 proyecciones gate de atención a 8 bits; torre de visión y proyector sin cuantizar (F32); tensores no cuantizados y escalas en fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0), etiquetada como "other" |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base d1-2B es un transformer vision-language de 2 mil millones de parámetros derivado de LFM3-VL-2B. Su particularidad arquitectónica es la cabecera de decisión: en lugar de generar texto token a token, procesa el estado y las preguntas nombradas en un único forward pass y produce una distribución de probabilidad sobre las respuestas posibles. El modelo clasifica cada pregunta en tipos como `noul` (sí/no), `choice` (elección entre opciones) y `score` (puntuación en niveles). La calibración de esas probabilidades depende de un fichero `calibration.json` que contiene el escalado de temperatura y las tablas de probabilidad de d1.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se dispone de información en los materiales proporcionados. Respecto a esta conversión concreta, el autor aplica `omlx.oq.quantize_oq_streaming` en nivel 4 con calibración imatrix mejorada (1.024 muestras de 512 tokens), grupo de 64 y esquema afín. La precisión mixta se selecciona por sensibilidad de cada tensor. Un detalle crítico documentado por el autor: oQ no copia `calibration.json` en una conversión nueva, de modo que un rebuild sin ese fichero sirve probabilidades sin calibrar (el argmax no cambia, pero la deriva de probabilidad aumenta de 0,0012 a 0,0057 bits JS).

## Capacidades

- Respuesta a preguntas de tipo sí/no (`noul`) sobre texto e imágenes.
- Elección entre opciones (`choice`) con distribución de probabilidad calibrada sobre cada opción.
- Puntuación en niveles (`score`), por ejemplo escalas de 5 niveles.
- Procesamiento conjunto de texto e imagen (pipeline image-text-to-text).
- Respuesta en un solo forward pass, sin generación autoregresiva ni parámetros de sampling.
- Soporte de múltiples preguntas en una misma petición (atención sobre el conjunto de preguntas, según la model card del base).
- En oMLX 0.8.6rc1: preguntas de extracción de texto, números, fechas y cajas fallan incluso con el bf16 sin cuantizar, por lo que no están soportadas en esta versión del motor.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los modelos conversacionales; es un clasificador-decisor.

## Casos de uso

- Moderación y clasificación de contenido: el modelo puede etiquetar textos o imágenes en categorías predefinidas mediante preguntas `choice`, leyendo la probabilidad calibrada de cada categoría para fijar umbrales de revisión humana.
- Análisis de opiniones y sentimiento: con preguntas `score` de 5 niveles (como en la evaluación SST-5 del autor) se obtiene una puntuación graduada por reseña, útil para paneles de seguimiento.
- Verificación de afirmaciones contra un pasaje: preguntas `noul` sobre un texto de contexto (estilo BoolQ) permiten comprobar si una afirmación se sostiene en el documento; el autor observa que oQ8e rinde mejor en pasajes largos.
- Clasificación de imágenes en categorías: con la torre de visión sin cuantizar, admite preguntas `choice` sobre imágenes (por ejemplo, CIFAR-10 con 10 opciones), adecuado para triaje visual en pipelines de datos.
- Enrutamiento y filtrado en pipelines de datos: al no generar texto y resolver en un forward pass, encaja como paso de decisión de baja latencia antes de un modelo mayor, por ejemplo para descartar documentos o imágenes irrelevantes.
- Etiquetado asistido de datasets: con 1,7 GB y ejecución en MLX sobre Apple Silicon, se puede desplegar localmente para preetiquetar corpus de texto e imagen antes de la revisión manual.
- Evaluación de calibración en investigación: el par de repositorios oQ4e/oQ8e y el estudio de deriva incluido sirven como referencia para medir el impacto de la cuantización en modelos de decisión.

## Benchmarks y rendimiento

El autor publica un test de deriva de cuantización sobre 1.900 ítems fijos (seed 0), una pregunta por petición, puntuando sobre el vector completo de probabilidades:

| Armadura | Exactitud macro % | Exactitud agrupada % | Log-loss | Coincidencia top-1 vs base % | JS vs base (bits) | Cambio medio de probabilidad |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 | 85,05 | 84,47 | 0,4088 | 99,6 | <0,0001 | 0,0026 |
| oQ4e-fp16 (este repo) | 84,63 | 84,05 | 0,4138 | 98,5 | 0,0012 | 0,0177 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 | 0,0024 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 | 0,0027 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 | 0,0173 |
| oQ8e sin calibration.json | 85,05 | 84,47 | 0,4067 | 99,6 | 0,0060 | 0,0440 |
| oQ4e sin calibration.json | 84,63 | 84,05 | 0,4082 | 98,5 | 0,0057 | 0,0416 |

Exactitud por tarea (%):

| Armadura | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 95,7 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Conclusiones del autor: oQ8e es indistinguible del bf16 (deriva igual al ruido entre motores); oQ4e deriva de forma comparable al GGUF Q4_K_M oficial; la diferencia de exactitud entre oQ8e y oQ4e (+0,42 pp agrupada) no es significativa por sí sola (McNemar p = 0,19), aunque la log-loss sí mejora de forma significativa; la brecha se concentra en BoolQ (pasajes largos, +1,50 pp). El Q4_K_M oficial supera a oQ4e en +0,84 pp agrupada (p = 0,017). Límites del estudio: solo preguntas de clasificación, sin ejercitar la atención multi-pregunta ni las preguntas de extracción.

## Requisitos de hardware

- Tamaño del repo: 1,7 GB (frente a 3,8 GB del bf16), por lo que cabe holgadamente en memoria unificada de cualquier Mac con 8 GB o más.
- Ejecución mediante MLX, pensada para Apple Silicon; requiere oMLX 0.8.6rc1 o posterior con el motor d1 (mlx-vlm 0.8.1, MLX 0.32.5).
- No se documentan requisitos de VRAM para GPU CUDA ni soporte en vLLM, llama.cpp, Ollama o TGI para esta conversión concreta; los GGUF oficiales del modelo base sí están disponibles para llama.cpp.
- Latencia y throughput: no disponibles; al resolverse en un único forward pass sin generación de tokens, el coste es el de una pasada de inferencia más el procesado de imagen.
- El fichero `calibration.json` debe estar presente en el directorio del modelo; sin él las probabilidades se sirven sin calibrar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ4e-mlx-fp16 (este) | 1,92 B | no disponible | safetensors MLX 4 bits mixto | lfm1.0 | Requiere oMLX; 1,7 GB |
| LiquidAI/d1-2B (base bf16) | 1,92 B | no disponible | safetensors bf16 | lfm1.0 | Referencia de calidad; 3,8 GB |
| d1-2B GGUF Q4_K_M oficial | 1,92 B | no disponible | GGUF | lfm1.0 | Ejecutable en llama.cpp; +0,84 pp agrupada frente a oQ4e |
| d1-2B-oQ8e-fp16 (mismo autor) | 1,92 B | no disponible | safetensors MLX 8 bits | lfm1.0 | +0,7 GB; indistinguible del bf16 |

No se dispone de comparación con modelos de decisión de otras familias en la información proporcionada.

## Limitaciones y advertencias

- En oMLX 0.8.6rc1 fallan las preguntas de extracción de texto, números, fechas y cajas, incluso con el bf16 original; no deben usarse en producción con esa versión.
- Sin `calibration.json` las probabilidades quedan sin calibrar; el argmax se mantiene, pero la deriva aumenta de forma medible.
- El estudio de deriva cubre solo 1.900 ítems de clasificación y una pregunta por petición; no se ejercita la atención multi-pregunta ni las tareas de extracción.
- oQ4e es ligeramente inferior al GGUF Q4_K_M oficial en exactitud agrupada (+0,84 pp a favor de Q4_K_M, p = 0,017) y pierde 1,75 pp en BoolQ frente al base.
- Es un modelo de decisión, no conversacional: no genera texto libre, no soporta tool calling ni agentes multi-paso.
- La licencia LFM Open License v1.0 impone condiciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar.
- Repositorio no afiliado ni respaldado por Liquid AI; es un derivado modificado (sección 4b de la licencia).
- No se documentan sesgos específicos ni cobertura de idiomas; la evaluación se limita a datasets en inglés (AG News, SST, BoolQ, CIFAR-10).
- Riesgo de alucinación no aplicable en el sentido habitual al no generar texto, pero las probabilidades calibradas pueden inducir decisiones erróneas si se usan sin umbral de confianza.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-mlx-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
