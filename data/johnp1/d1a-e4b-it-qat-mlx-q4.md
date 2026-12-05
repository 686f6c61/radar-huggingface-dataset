# JohnP1/d1a-e4b-it-qat-mlx-q4

## Resumen

D1A-E4B-it QAT · MLX 4-bit es una adaptación del modelo base google/gemma-4-E4B-it-qat-w4a16-ct, publicada por el desarrollador independiente JohnP1. No es un modelo generativo al uso: es un modelo de decisión ("decision model") entrenado para recibir un documento y un conjunto de preguntas de tipo sí/no, elección múltiple o puntuación, y devolver una probabilidad calibrada para cada opción en un único forward pass, sin generar texto. Esto garantiza que toda respuesta sea una opción válida del conjunto planteado.

El modelo se distribuye en formato MLX 4-bit para Apple Silicon, con un tamaño de repositorio de 5,6 GB y 7.463.013.418 parámetros totales almacenados. Los pesos int4 se conservan bit a bit desde el tronco QAT de Google (343 capas lineales int4, error de desquantización 0.0), y el adaptador D1A se reentrenó específicamente sobre ese tronco cuantizado, de modo que el modelo 4-bit es el modelo entrenado y no una copia redondeada desde bf16.

Su relevancia actual radica en dos factores: por un lado, ofrece inferencia de decisión calibrada en local sobre hardware de Apple, con un consumo de 4,4 GB más 0,9 GB de encoders; por otro, el reentrenamiento corrige un fallo de PyTorch que leía como ceros los embeddings por capa de Gemma 4 para identificadores de token superiores a 199.729 (puntuación y dígitos, el 28,5% de los tokens de entrenamiento de la versión anterior). La ficha se basa exclusivamente en la información publicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (E4B), con adaptador de decisión D1A; tronco QAT int4 |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), tronco QAT w4a16; la variante v0.6 equivalente se distribuye en 8-bit |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit empaquetado |

## Arquitectura y entrenamiento

El modelo parte del tronco google/gemma-4-E4B-it-qat-w4a16-ct (revisión 6cd26aaa), un transformer multimodal de Gemma 4 con cuantización consciente del entrenamiento (QAT) en int4. Sobre ese tronco se entrena un adaptador D1A orientado a clasificación y calibración: en lugar de generar texto, el modelo produce una distribución de probabilidad sobre las opciones de cada pregunta, lo que permite obtener decisiones calibradas en un solo paso. La build MLX conserva las 343 capas lineales int4 del tronco original con las mismas palabras empaquetadas y escalas, sin recuantizar desde bf16.

El reentrenamiento del adaptador responde a dos motivos documentados. Primero, los pesos QAT difieren de los bf16 sobre los que se entrenó el adaptador v0.6; en el modelo E2B, mover ese adaptador sin cambios al tronco QAT provocó pérdida de precisión y cambió el 9,6% de las respuestas claras. Segundo, la versión v0.6 se entrenó con PyTorch en una GPU de Apple, donde un bug leía como ceros los embeddings por capa de Gemma 4 para identificadores de token desde 199.729, afectando al 28,5% de los tokens de entrenamiento. El reentrenamiento corrige esa lectura. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición del dataset más allá de las suites de evaluación citadas.

## Capacidades

- Decisiones calibradas: devuelve una probabilidad por opción para preguntas de sí/no, elección múltiple o puntuación, sin texto generado.
- Chat en formato OpenAI mediante /v1/chat/completions, con soporte de streaming.
- Procesamiento multimodal de fotos, clips de voz y vídeo a través de /v1/systemone/media.
- Clasificación de pull requests: etiquetas, severidad y radio de impacto (blast radius).
- Enrutamiento (routing) de peticiones o categorías con alta precisión en las suites internas.
- Extracción de aserciones y fechas en documentos, y detección de información no determinable (unknowable).
- Capacidades multilingües limitadas a inglés y japonés.
- Despliegue en local sobre Apple Silicon mediante MLX.

## Casos de uso

- Etiquetado automático de pull requests: el modelo clasifica etiquetas, severidad y radio de impacto de cada PR, integrándose en el flujo de revisión de GitHub; en la suite pr-labels test alcanza 81,0% de precisión.
- Enrutamiento de tickets o peticiones: asigna cada entrada a la categoría correcta con probabilidad calibrada, útil en mesas de ayuda o sistemas de triaje con 95,2% y 98,9% en las suites de routing.
- Verificación documental: dado un contrato o formulario y preguntas de sí/no, devuelve la probabilidad de cada respuesta, adecuado para validación de campos y aserciones (94,1% en night2 assertion).
- Detección de información ausente: identifica cuándo un documento no contiene el dato solicitado (67,2% en night2 unknowable), útil para evitar respuestas inventadas en pipelines de extracción.
- Análisis de imágenes y vídeo en local: con /v1/systemone/media puede responder preguntas sobre fotos o clips, por ejemplo verificar el estado de un paquete en una imagen de reparto.
- Procesamiento de voz para triaje: transcribe y evalúa clips de voz para marcar urgencia, aunque la card documenta un caso de error en una grabación sobre un paquete dañado.
- Clasificación de texto en japonés: con 79,7% en ja-jglue test, sirve para tareas de clasificación y decisión en entornos japoneses.
- Despliegue en portátiles Apple: al ocupar 4,4 GB más 0,9 GB de encoders, permite ejecutar decisiones calibradas sin conexión en un Mac con chip M1 Max o superior.

## Benchmarks y rendimiento

Los datos provienen de la scorecard del 2026-10-28, medida con scripts/quality_gate.py y scripts/decide.py sobre un Apple M1 Max. La precisión se expresa en porcentaje y las diferencias en puntos con intervalos bootstrap del 95% pareados.

| Suite | n | Esta build | Δ vs D1A-E4B-it v0.6 | Δ vs adaptador v0.6 en este tronco |
|---|---|---|---|---|
| devtools-v1 | 1.074 | 74,6 | +0,2 [-1,1, +1,5] | +0,3 [-1,0, +1,6] |
| documents-v1 | 920 | 88,9 | +0,3 [-1,1, +1,7] | +1,1 [-0,2, +2,4] |
| external semif-v1 | 144 | 88,9 | -2,1 [-5,6, +0,7] | -1,4 [-4,9, +2,1] |
| external typesafe-v1 | 102 | 79,4 | -7,8 [-11,7, -3,6] | -1,0 [-5,8, +4,3] |
| external wanli-v1 | 256 | 72,3 | -1,6 [-3,9, +0,8] | +0,4 [-2,3, +3,1] |
| external wanli-v2 | 1.002 | 72,1 | -0,5 [-1,9, +0,9] | +1,6 [+0,1, +3,1] |
| hard-v1 | 1.083 | 76,8 | +1,2 [-0,4, +2,9] | +3,4 [+1,7, +5,4] |
| ja-jglue development | 1.500 | 80,7 | -0,1 [-1,3, +1,1] | +1,0 [-0,2, +2,3] |
| ja-jglue test | 1.500 | 79,7 | +1,2 [+0,0, +2,4] | +1,7 [+0,4, +3,0] |
| night2 assertion | 1.020 | 94,1 | +0,9 [-0,3, +2,0] | +1,7 [+0,7, +2,7] |
| night2 dates | 900 | 90,0 | -1,2 [-2,7, +0,2] | +0,9 [-0,2, +2,0] |
| night2 unknowable | 525 | 67,2 | +0,6 [-0,8, +1,9] | +0,6 [-1,0, +2,3] |
| pr-labels development | 2.030 | 80,5 | +0,9 [-0,1, +1,9] | +1,7 [+0,4, +3,0] |
| pr-labels development-ja | 198 | 78,8 | +3,5 [-0,5, +7,2] | -0,5 [-5,0, +4,1] |
| pr-labels real17 | 51 | 64,7 | -3,9 [-11,8, +3,9] | +0,0 [-7,8, +7,8] |
| pr-labels test | 2.045 | 81,0 | +1,6 [+0,5, +2,7] | +4,4 [+3,0, +5,9] |
| pr-labels test-ja | 193 | 76,2 | -0,5 [-2,7, +1,6] | +3,1 [-1,0, +7,4] |
| routing factory-development | 640 | 95,2 | +1,7 [+0,3, +3,0] | +0,6 [-0,9, +2,2] |
| routing generic-development | 270 | 98,9 | +1,5 [+0,4, +3,0] | +1,1 [+0,0, +2,6] |

En el agregado de 21 líneas, la build queda nivelada con v0.6: -0,16 puntos [-0,88, +0,51]. Frente al adaptador v0.6 movido sin cambios al mismo tronco QAT, la mejora es de +1,19 [+0,50, +1,87], con 6 victorias significativas y ninguna pérdida significativa. La calibración empeora en transfer-v4 (ECE 0,081 a 0,105). La latencia por decisión es similar a v0.6 en 8-bit (ratio 1,01) con 5,3 GB frente a 7,0 GB. En las 14 peticiones de demostración multimodales, 26 de 28 respuestas coinciden con v0.6.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,4 GB para el modelo más 0,9 GB de encoders en la build 4-bit; la variante v0.6 en 8-bit requiere 6,1 GB más 0,9 GB.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se realizaron en un Apple M1 Max.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA en la información disponible.
- Cabe en equipos consumer de Apple con memoria unificada suficiente; no se especifica el mínimo exacto.
- Opciones de despliegue: librería MLX y los endpoints /v1/systemone, /v1/chat/completions y /v1/systemone/media.
- Latencia: aproximadamente la misma por decisión que v0.6 en 8-bit (ratio 1,01); no se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1A-E4B-it QAT MLX 4-bit | 7.463.013.418 | no disponible | Nivelado con v0.6 en 21 suites; +1,19 frente al adaptador v0.6 en el mismo tronco | apache-2.0 | Hugging Face, MLX |
| D1A-E4B-it v0.6 (MLX 8-bit) | no disponible | no disponible | Referencia de comparación; ECE 0,081 en transfer-v4 | no disponible | Hugging Face |
| D1A-E2B-it QAT MLX 4-bit | no disponible | no disponible | Pérdida de precisión al mover el adaptador v0.6 sin reentrenar | no disponible | Hugging Face |
| google/gemma-4-E4B-it-qat-w4a16-ct | no disponible | no disponible | Modelo base generativo multimodal | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de decisión alternativos ajenos a la familia D1A en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: se publicó antes de que terminaran sus puertas de calidad, aunque ambas ya se han ejecutado sobre todas las suites D1A.
- Pérdida significativa en la suite externa typesafe-v1 (-7,8 puntos), atribuida al tronco 4-bit y no al reentrenamiento.
- Calibración más laxa en transfer-v4 (ECE 0,105 frente a 0,081), lo que afecta a la fiabilidad de las probabilidades fuera de distribución.
- Con los offsets de severidad activados detecta menos pull requests P1 (29 de 47 frente a 39 de 47), aunque con mayor precisión (0,30 frente a 0,22).
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano.
- No es un modelo generativo: no produce texto libre, solo distribuciones sobre opciones predefinidas.
- Errores documentados en multimodal: un paquete intacto en un buzón leído como "en un taquilla de reparto" y un clip de voz sobre un paquete dañado marcado como urgente sin serlo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base de Google.
- Sin datos publicados sobre sesgos, alucinación en sentido generativo ni límites de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e4b-it-qat-mlx-q4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Variante E2B QAT: https://huggingface.co/JohnP1/d1a-e2b-it-qat-mlx-q4
- Repositorio del proyecto: https://github.com/jonpol01/d1a
- Issue sobre el bug de embeddings: https://github.com/jonpol01/d1a/issues/353
- Issue de PyTorch relacionado: https://github.com/pytorch/pytorch/issues/188756
- Issue de la suite typesafe: https://github.com/jonpol01/d1a/issues/361
- Scorecard completo: https://github.com/jonpol01/d1a/blob/main/docs/reports/2026-10-28-e4b-it-qat-scorecard.md
