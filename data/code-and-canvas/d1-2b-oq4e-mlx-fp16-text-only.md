# code-and-canvas/d1-2B-oQ4e-mlx-fp16-text-only

## Resumen

d1-2B-oQ4e-mlx-fp16-text-only es una cuantizacion oQ4e del modelo de lenguaje de LiquidAI/d1-2B, el modelo de decision de Liquid AI, publicada por el usuario code-and-canvas. No es un modelo conversacional: d1 lee un estado junto con preguntas con nombre en un unico forward pass y devuelve respuestas calibradas sin generar tokens. Esta build elimina la torre de vision y el proyector multimodal del modelo original, por lo que solo procesa texto.

El modelo base pertenece a la familia LFM3 de Liquid AI y cuenta con 1.857.907.456 parametros (aproximadamente 1,86 mil millones). La cuantizacion oQ4e aplica precision mixta guiada por sensibilidad (base de 4 bits con algunos tensores a 5, 6 y 8 bits), grupo de 64, esquema affine y salida en fp16, reduciendo el peso del repositorio a 1,1 GB frente a los 1,8 GB de la build completa oQ4e y los 3,8 GB del bf16 original.

Su relevancia es doble: por un lado muestra el ecosistema de cuantizacion oMLX aplicado a modelos de decision (no generativos) y, por otro, ofrece una variante estrictamente textual pensada para entornos donde la vision no aporta y se quiere ahorrar memoria. Requiere una version de oMLX con el motor de decision d1 (probado con oMLX 0.8.6rc1, mlx-vlm 0.8.1 y MLX 0.32.5) y se sirve en el endpoint `/v1/systemone`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (modelo de decision de Liquid AI; transformer con cabecera de clasificacion, sin generacion autorregresiva) |
| Parametros totales | 1.857.907.456 (1,86 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (precision mixta: base 4 bits, tensores seleccionados a 5, 6 y 8 bits), grupo 64, affine, fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B es un modelo de decision de la familia LFM3: recibe un estado (por ejemplo un texto) y un conjunto de preguntas con nombre, y en un solo forward pass devuelve respuestas calibradas (si/no, eleccion entre opciones o puntuaciones) sin decodificacion de tokens. La build aqui descrita conserva unicamente el modelo de lenguaje: se han eliminado la torre de vision y el proyector multimodal (`vision_tower`, `multi_modal_projector`), de modo que el checkpoint no contiene pesos para esos modulos y oMLX los desactiva al cargar.

La cuantizacion se realizo con `omlx.oq.quantize_oq_streaming` en modo `text_only=True`, nivel 4, imatrix mejorada, grupo de 64, affine y fp16, con precision mixta elegida por sensibilidad. Se aplicaron dos correcciones para que el motor d1 de oMLX pudiera cargar la salida textual: restaurar en `config.json` las claves multimodales que mlx-vlm exige (sin pesos de vision) y renombrar las claves de cuantizacion por capa de `model.language_model.*` a `language_model.model.*`. Ademas se incluye `calibration.json`, que contiene el escalado de temperatura y las tablas de probabilidad de d1 y que oQ no copia por defecto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion y decision textual: responde preguntas de tipo `noul` (si/no), `choice` (eleccion entre opciones) y `score` (puntuacion) sobre un texto de entrada.
- Respuestas calibradas: el modelo devuelve probabilidades calibradas gracias a `calibration.json`, no texto generado.
- Sin generacion de tokens: no es un modelo de chat ni de completado; no admite parametros de muestreo.
- Procesamiento de texto unicamente: cualquier peticion con imagen falla con error (en oMLX 0.8.6rc1, `TypeError: 'NoneType' object is not callable`); no devuelve una suposicion.
- Una pregunta por peticion: el formato de uso probado es una unica pregunta por llamada.
- Sin soporte de tool calling, function calling ni agentes multi-paso documentado.
- Sin capacidades multilingues documentadas.
- Sin modo thinking, vision ni audio en esta build.

## Casos de uso

- Clasificacion de noticias por categoria: el modelo responde preguntas de tipo `choice` sobre el texto de una noticia; en el conjunto de prueba AG News alcanza un 90,2 % de acierto, adecuado para triaje editorial o etiquetado masivo.
- Analisis de sentimiento binario: con preguntas de tipo `noul` sobre resenas (SST-2), obtiene un 91,8 % de acierto, util para monitorizacion de opiniones en tiempo casi real.
- Verificacion de afirmaciones contra un pasaje: preguntas de tipo `noul` sobre un texto de referencia (BoolQ) con un 87,2 % de acierto; sirve para tareas de QA extractivo simple donde no se requiere generacion.
- Puntuacion de calidad o intensidad: preguntas de tipo `score` (SST-5) con un 58,0 % de acierto, apropiado para ordenar o priorizar contenidos cuando basta una escala ordinal.
- Filtrado previo en pipelines de moderacion: al no generar texto y devolver una decision calibrada, encaja como primera etapa de un clasificador de contenido antes de modelos generativos mas costosos.
- Despliegue en entornos con memoria limitada: con 1,1 GB de pesos y fp16, puede ejecutarse en equipos Apple Silicon mediante MLX donde no cabria la build completa con vision.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la deriva de una cuantizacion 4 bits frente al bf16 base en tareas de clasificacion textual.

## Benchmarks y rendimiento

Prueba de deriva de la build text-only sobre 1.600 items (AG News 400, SST-2 400, BoolQ 400, SST-5 400), una pregunta por peticion, precision frente a etiquetas publicas y deriva medida contra el bf16 base en el mismo motor oMLX/MLX:

| Variante | Precision macro % | Log-loss | Coincidencia top-1 vs base % | JS vs base (bits) |
|---|---:|---:|---:|---:|
| base bf16 (MLX) | 82,25 | 0,4706 | n/a | n/a |
| oQ4e text-only (este repo) | 81,81 | 0,4751 | 97,3 | 0,0019 |
| oQ4e full (con vision) | 81,88 | 0,4763 | 98,3 | 0,0013 |
| GGUF Q4_K_M oficial | 82,69 | 0,4695 | 98,1 | 0,0011 |

Precision por tarea (%) de esta build: agnews 90,2; sst2 91,8; boolq 87,2; sst5 58,0 (base: 89,8; 93,2; 88,8; 57,2).

Comparaciones pareadas (IC bootstrap del 95 % sobre items, McNemar exacto):

- Frente a oQ4e full: -0,06 pp [-0,94; +0,81], p = 1,0 (23 frente a 24 items discordantes). Eliminar la vision no cuesta nada medible en texto.
- Frente al bf16 base: -0,44 pp [-1,25; +0,31], p = 0,35.
- Frente a Q4_K_M oficial: -0,88 pp [-1,75; 0,00], p = 0,059 (limite). Esta build es, si acaso, ligeramente inferior a Q4_K_M.

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB de pesos en fp16; el consumo total depende del runtime MLX y del contexto.
- GPU recomendadas: no disponible; el modelo esta empaquetado para MLX, por lo que el hardware objetivo son chips Apple Silicon (series M).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPU NVIDIA o AMD en esta build.
- Opciones de despliegue: oMLX (probado con 0.8.6rc1) sirviendo en `/v1/systemone`, con mlx-vlm 0.8.1 y MLX 0.32.5. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos (la model card indica que el tiempo no se benchmarkeo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision macro (prueba de 1.600 items) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-oQ4e-mlx-fp16-text-only (este repo) | 1,86 B | no disponible | 81,81 % | LFM Open License v1.0 | Hugging Face, MLX/oMLX |
| d1-2B-oQ4e full (con vision) | 1,86 B | no disponible | 81,88 % | LFM Open License v1.0 | Hugging Face, MLX/oMLX |
| d1-2B bf16 (base) | 1,86 B | no disponible | 82,25 % | LFM Open License v1.0 | Hugging Face, MLX |
| d1-2B GGUF Q4_K_M oficial | 1,86 B | no disponible | 82,69 % | LFM Open License v1.0 | Hugging Face, GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es sustituto directo de d1-2B-oQ4e-fp16: la torre de vision y el proyector fueron eliminados; una peticion con imagen falla con error en lugar de devolver una respuesta.
- No es un modelo de chat: no genera tokens y no admite parametros de muestreo.
- Solo se probaron preguntas de tipo `noul`, `choice` y `score`; las preguntas de extraccion de texto, numero o fecha fallan en oMLX 0.8.6rc1 incluso con el bf16 base y no se probaron.
- Una unica pregunta por peticion; no se documenta soporte para lotes de preguntas.
- La evaluacion se limita a 1.600 items de clasificacion con etiquetas publicas, no a la tarea del usuario; BoolQ (pasajes largos) es donde mas afecta la cuantizacion a 4 bits.
- La licencia LFM Open License v1.0 limita el uso comercial a entidades por debajo del umbral de ingresos definido en la licencia.
- El repositorio es un derivado modificado de LiquidAI/d1-2B y no esta afiliado ni respaldado por Liquid AI.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un modelo de decision calibrada, el riesgo se traslada a la calibracion de las probabilidades.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Requiere `calibration.json` para el escalado de temperatura y las tablas de probabilidad; su ausencia degrada la calibracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-mlx-fp16-text-only
- Build completa con vision: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio oMLX: https://github.com/jundot/omlx
