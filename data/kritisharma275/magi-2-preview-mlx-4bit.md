# kritisharma275/MAGI-2-preview-MLX-4bit

## Resumen

MAGI-2-preview-MLX-4bit es un port a MLX del modelo MAGI-2 Preview de Sand AI, un modelo generativo de 114.000 millones de parametros que produce video con audio sincronizado a partir de descripciones textuales. El port, publicado por el usuario kritisharma275, reescribe las 40 capas del transformer original en MLX para que pueda ejecutarse en Macs con Apple Silicon y memoria unificada, algo imposible con el checkpoint original de 212 GB.

La relevancia de esta ficha es doble: por un lado documenta un modelo de generacion texto-a-video de gran escala con salida de audio integrada (no solo video mudo), y por otro documenta un caso poco frecuente de port a MLX de un modelo de difusion/transformador de 114B, con cuantizacion mixta 4-bit/8-bit y verificaciones numericas frente a la implementacion de referencia en PyTorch.

El modelo base usa una arquitectura de mezcla de expertos (MoE) de 40 capas, con un codificador de texto Qwen3.5-27B, un decodificador de video turbo y un decodificador de audio basado en Stable Audio. Genera clips de 10 segundos a 272p o 540p, a 12,5 fps y con audio a 44,1 kHz. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 40 capas con mezcla de expertos (MoE), mas codificador de texto Qwen3.5-27B y decodificadores de video y audio |
| Parametros totales | 114.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el codificador de texto procesa prompts de hasta 1.640 tokens en las pruebas) |
| Tipos de cuantizacion | 4-bit en expertos enrutados, 8-bit en el resto de matrices grandes, grupo de tamano 64; normas, routers, gates y adaptadores en precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (pesos convertidos desde el checkpoint original); el repo ocupa 67,1 GB |
| Tamano del checkpoint original | 212 GB |
| Tamano del port | 62 GB de pesos |
| Modalidad | Texto a video con audio (text-to-video, text-to-audio-video) |
| Resolucion de salida | 272p (448x256) y 540p (896x512) |
| Duracion del clip | 10 segundos |
| Frames y fps | 125 frames a 12,5 fps |
| Audio | 44,1 kHz |
| Libreria | MLX |

## Arquitectura y entrenamiento

El modelo base MAGI-2 Preview de Sand AI es un transformer de 40 capas con mezcla de expertos. La informacion disponible no detalla el numero de parametros activos por token ni la composicion exacta del dataset de entrenamiento, ni si se aplicaron fases de RLHF o DPO. El pipeline completo consta de cuatro etapas: un codificador de texto Qwen3.5-27B (52 GB) que transforma la descripcion en caracteristicas textuales, el transformer generativo de 40 capas, un decodificador de video turbo (1,7 GB) y un decodificador de audio Stable Audio (4,5 GB).

La innovacion tecnica principal de este port es la reescritura de las 40 capas del transformer en MLX, con una estrategia de cuantizacion mixta: los expertos enrutados se almacenan a 4 bits y las matrices grandes restantes a 8 bits, con grupo de tamano 64, mientras que normas, routers, gates y adaptadores pequenos se mantienen en precision completa. Esto reduce el checkpoint de 212 GB a 62 GB. El sampler, el guidance, el codificador de texto y ambos decodificadores siguen ejecutandose con el codigo original de Sand AI sobre PyTorch (CPU o Metal). El autor incluye un script `tools/convert_checkpoint.py` para reconstruir los pesos desde el checkpoint original.

Las verificaciones numericas publicadas por el autor comparan el port con el codigo PyTorch de Sand AI: con modelos pequenos aleatorios y longitudes de prompt reales (1.640 y 429 tokens), la prueba totalmente densa coincide dentro del 1% y la prueba de expertos dentro del 11% (la diferencia proviene de expertos que puntuan casi igual con pesos aleatorios y se seleccionan de forma distinta). En comparacion a precision completa sobre entradas reales y un paso de muestreo, la prediccion final coincide dentro del 3,2-3,5% para video y del 1,3-2,0% para audio, sin que ninguna capa individual difiera mas del 2%. Frente al modelo a precision completa, el modelo 4-bit queda dentro del 3,8% en video y del 3,0% en audio; con expertos a 8 bits, las diferencias son del 3,2% y del 1,6%.

## Capacidades

- Generacion de video a partir de texto con audio sincronizado integrado (no solo video mudo).
- Generacion de clips de 10 segundos a 272p o 540p, 125 frames a 12,5 fps.
- Generacion de audio a 44,1 kHz asociado al video (musica, sonidos de ambiente, voz).
- Reescritura y expansion automatica del prompt: la etapa `enhance` transforma una descripcion corta en la descripcion larga y estructurada con la que fue entrenado el modelo, usando el propio Qwen3.5-27B o cualquier servidor compatible con la API de OpenAI (probado con Ollama).
- Aceptacion de prompts detallados en formato propio de Sand AI mediante `--prompt-file`, que omite la etapa de reescritura.
- Control de la generacion mediante semilla (`--seed`), numero de pasos de muestreo (`--steps`) y suavizado de audio (`--audio-smooth`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Prototipado de clips publicitarios: generar un video de 10 segundos con audio a partir de una descripcion de producto, usando la etapa `enhance` para convertir un brief corto en una descripcion detallada que produzca resultados coherentes.
- Previsualizacion de storyboards en produccion audiovisual: iterar rapidamente sobre variantes de una escena (con `--seed` distinto) para validar encuadre, iluminacion y ambiente sonoro antes de rodar.
- Generacion de contenido para redes sociales: clips cortos con sonido integrado que no requieren una fase separada de doblaje o musicalizacion.
- Investigacion en generacion multimodal: el port permite estudiar el comportamiento de un modelo MoE de 114B en hardware Apple Silicon y comparar sus salidas con la implementacion de referencia en PyTorch incluida en el repo.
- Pruebas de cuantizacion en modelos generativos de gran escala: la documentacion de diferencias numericas entre 4-bit, 8-bit y precision completa sobre entradas reales sirve como referencia metodologica para otros ports.
- Creacion de demos locales sin conexion: todo el pipeline (codificador de texto, transformer, decodificadores) se ejecuta en local en un Mac con 128 GB de memoria unificada, sin enviar prompts a servicios externos.
- Experimentacion con reescritura de prompts: la posibilidad de apuntar `MAGI2_PE_BASE_URL` a un servidor local compatible con OpenAI permite sustituir el modelo de expansion de prompts por otro y medir el impacto en la calidad del clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones de velocidad y memoria en un M5 Max con 128 GB de memoria unificada:

| Resolucion | Pasos | Tiempo de generacion | Memoria pico |
|---|---|---|---|
| 272p (448x256) | 30 | 55 min | 85,7 GB |
| 272p (448x256) | 50 | 89 min | 85,7 GB |
| 540p (896x512) | 50 | 7,7 h | 100,6 GB |

Desglose de etapas en el mismo equipo: la reescritura del prompt tarda unos 7 minutos (103 segundos usando Ollama como backend), la codificacion unos 25 segundos, la decodificacion menos de 1 minuto. Cada paso de muestreo ejecuta el modelo dos veces (con y sin prompt) para el guidance.

## Requisitos de hardware

- Mac con Apple Silicon y 128 GB de memoria unificada como minimo. El pico de memoria es de 86 GB a 272p y de 101 GB a 540p.
- Espacio en disco: unos 125 GB libres (62 GB de pesos del port y 58 GB de las partes descargadas de Sand AI).
- Python 3.12 y `ffmpeg`.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en configuraciones de memoria unificada inferiores a 128 GB.
- Despliegue mediante el propio repositorio (`run.py`) con MLX; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI para el modelo generativo. Ollama solo se documenta como backend alternativo para la etapa de reescritura de prompts.
- Latencia y throughput: ver tabla de la seccion anterior. A 540p el coste es aproximadamente 5 veces mayor que a 272p.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `sand-ai/MAGI-2-preview` (212 GB, precision original) es la alternativa directa, aunque no puede ejecutarse en Apple Silicon sin este port. Para el resto de alternativas de generacion texto-a-video con audio no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAGI-2-preview-MLX-4bit | 114B (MoE) | no disponible | Apache 2.0 | MLX, Apple Silicon 128 GB |
| sand-ai/MAGI-2-preview | 114B (MoE) | no disponible | Apache 2.0 | Checkpoint original de 212 GB |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Burbujeo en el audio con prompts detallados: con prompts largos y con mucha carga sonora, el audio en bruto presenta un flutter de aproximadamente 9-10 veces por segundo. El autor no ha identificado la causa; no desaparece aumentando pasos (30, 50, 100), usando expertos a 5 bits, ejecutando el codificador de texto en CPU en lugar de Metal ni generando a 540p. MAGI-2 en Higgsfield, con el mismo prompt, no muestra el problema.
- Los prompts cortos producen clips notablemente peores: musica o voces no solicitadas y sujetos que abandonan el encuadre a mitad del clip. Se recomienda usar prompts detallados o la etapa `enhance`.
- Requisito de hardware muy restrictivo: 128 GB de memoria unificada y unos 125 GB de disco. No es viable en GPUs de consumo ni en Macs con menos memoria.
- Coste computacional alto: 55 minutos por clip de 10 segundos a 272p y 30 pasos; 7,7 horas a 540p y 50 pasos.
- Diferencias numericas frente al modelo original: hasta un 3,8% en video y un 3,0% en audio frente a precision completa en un paso de muestreo; la prueba de expertos con modelos aleatorios muestra hasta un 11% de divergencia por seleccion distinta de expertos.
- Riesgo de alucinacion visual y sonora inherente a los modelos generativos: el modelo puede inventar elementos no descritos en el prompt.
- No hay informacion sobre sesgos demograficos, culturales o linguisticos del modelo base, ni sobre la composicion del dataset de entrenamiento.
- No se documenta soporte multilingue; la informacion disponible no especifica que idiomas maneja el codificador de texto para las descripciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor del port no ofrece garantias sobre el comportamiento del modelo convertido ni sobre los derechos de los contenidos generados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un port reciente (creado el 3 de diciembre de 2026) sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kritisharma275/MAGI-2-preview-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/sand-ai/MAGI-2-preview
- Muestra de video incluida en el repo: https://huggingface.co/kritisharma275/MAGI-2-preview-MLX-4bit/resolve/main/samples/beach_retriever_272p.mp4
- Codigo de inferencia de Sand AI: clonado por `setup_magi2.py` en `upstream/` a un commit fijado (no se proporciona la URL del repositorio en la informacion disponible)
- Script de conversion de pesos: `tools/convert_checkpoint.py` dentro del repo
- Pruebas de comparacion con PyTorch: `tests/real_model_compare.py` dentro del repo
