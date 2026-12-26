# HushyHq/hushy-cleanup-2b-r5d2blr2-4bit

## Resumen

Hushy Cleanup 2B (r5d2blr2, 4-bit) es un modelo de generacion de texto afinado por HushyHq a partir de Qwen/Qwen3.5-2B para limpiar transcripciones de dictado: convierte una transcripcion cruda de voz en el mensaje que el hablante queria escribir. Elimina muletillas, resuelve reinicios y correcciones habladas, arregla gramatica y puntuacion, convierte numeros hablados a digitos y estructura listas y parrafos, conservando cada hecho, nombre, numero y negacion del original.

Es relevante porque forma parte de Hushy, una aplicacion de dictado para macOS que ejecuta el modelo localmente en Apple silicon: el modelo se distribuye en formato MLX con cuantizacion affine de 4 bits (grupo 64, 1,06 GB en cuatro archivos), de modo que la limpieza de transcripciones ocurre en el dispositivo sin enviar audio ni texto a la nube. La ficha del modelo indica que Hushy lo descarga en Macs con 16 GB de memoria o mas.

El modelo no es de proposito general: esta entrenado para un unico prompt de sistema (`intent-call-v4`) y un unico formato de mensaje de usuario (`Transcript: ...` seguido de `Output:`), y devuelve un unico objeto JSON `{"text": "..."}`. La ficha del repositorio registra 37 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B), ajuste LoRA fusionado en la base |
| Parametros totales | ~2B (modelo base Qwen/Qwen3.5-2B); recuento exacto no disponible |
| Parametros activos | No procede (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX); 1,06 GB de pesos en cuatro archivos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | cc-by-sa-4.0 (modelo base: Apache-2.0) |
| Formato de pesos | MLX safetensors (libreria `mlx`, `safetensors`) |
| Tamano del repositorio | 1,1 GB |
| Metodo de ajuste | LoRA, rank 32, learning rate 2e-4, 2 epocas, bf16, fusionado en la base |
| Datos de entrenamiento | 7.002 filas de entrenamiento, 255 de validacion |
| Modo de decodificacion | Greedy (`temp=0.0`), `enable_thinking=False`, salida JSON restringida por gramatica |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se especializa mediante un ajuste LoRA de rango 32, learning rate 2e-4, durante 2 epocas en bf16, fusionado despues en los pesos base. El resultado se exporta a MLX con cuantizacion affine de 4 bits y group size 64, en cuatro archivos que suman 1,06 GB. No hay innovaciones de arquitectura propias sobre la base: la especializacion viene del conjunto de datos (7.002 filas de entrenamiento, 255 de validacion) y del formato de prompt.

El entrenamiento fija un prompt de sistema unico (`intent-call-v4`, definido en `Sources/MurmurCore/Cleanup/IntentCleanupPrompt.swift`) y un formato de entrada `Transcript: <texto>\nOutput:`. La salida esperada es un objeto JSON con la clave `text`. La ficha indica que un prompt distinto degrada la salida porque el modelo aprendio ese texto exacto; la aplicacion renderiza la plantilla de chat con `enable_thinking=False`, decodifica de forma greedy y restringe la respuesta a la forma JSON mediante una gramatica. No se indica en la informacion disponible si hubo RLHF, DPO ni otra fase de alineamiento.

## Capacidades

- Limpieza de transcripciones de dictado: eliminacion de muletillas, resolucion de reinicios y frases abandonadas, y correccion hablada (se queda con lo que el hablante acaba diciendo).
- Correccion de gramatica y puntuacion, con division en parrafos cuando el mensaje es largo.
- Conversion de numeros hablados a digitos: horas, fechas, importes, porcentajes, anos y numeros de telefono, sin adivinar ni eliminar digitos.
- Formateo de listas: listas con guiones (`- `) e listas ordenadas (`1.`, `2.`), respetando el orden hablado y aplicando direcciones de formato del tipo "make that bullets" o "new paragraph".
- Reparacion de palabras mal transcritas cuando el contexto lo permite.
- Uso de un bloque previo `About this person` como referencia (grafia de nombres y terminos, habitos de puntuacion), sin incorporar hechos que no esten en la transcripcion.
- Salida estructurada: JSON `{"text": "..."}`, compatible con gramatica de decodificacion restringida.
- Generacion de texto conversacional (pipeline `text-generation`).
- No dispone de capacidades de vision, audio ni tool calling segun la informacion disponible.
- No acepta las lineas de registro de Hushy (Casual, Professional, Prompt): solo el modelo de 4B se entreno con ellas.

## Casos de uso

- Dictado en escritorio Mac (integracion en Hushy): la aplicacion reconoce voz en el equipo y ejecuta este modelo de 2B en 4-bit MLX para devolver el mensaje limpio; es adecuado porque esta disenado para ese prompt y ese formato exactos y cabe en Macs con 16 GB de memoria.
- Correos y mensajes de chat dictados: convierte una transcripcion con reinicios y correcciones ("mover a jueves, no, perdon, viernes a las tres") en una frase final con fecha y hora en digitos, sin inventar datos.
- Notas de reuniones y listas de tareas: al enumerar tres o mas elementos o pasos, genera listas con guiones o numeradas en el orden hablado, lo que reduce el post-proceso manual.
- Transcripcion de llamadas con numeros criticos: la especificacion exige conservar todos los digitos de telefonos e importes; util en entornos con alta densidad de datos numericos donde eliminar un digito es inaceptable.
- Limpieza por lotes de transcripciones ya existentes: al ser un modelo de 2B cuantizado a 4 bits y con decodificacion greedy, puede procesar ficheros de transcripciones en un Mac Apple silicon sin GPU dedicada.
- Normalizacion de texto antes de alimentar otros pipelines: la salida JSON con una unica clave `text` permite encadenar el modelo delante de clasificadores, resumidores o sistemas de busqueda que requieran texto limpio.
- Prototipado de aplicaciones de dictado en local: como pesos y prompt son los mismos que descarga la aplicacion Hushy, sirve para reproducir el comportamiento en un entorno propio con `mlx-lm`.

## Benchmarks y rendimiento

Los datos provienen del diario de entrenamiento de los mantenedores, que no es publico; la tabla publica solo resultados sobre conjuntos publicos.

| Prueba | Resultado | Configuracion |
|---|---|---|
| `handy-eval300`, coincidencias exactas | 234 de 300 | Mediante la app Hushy en un M4 Pro, 2026-10-22 |
| Disfl-QA test, coincidencias exactas | 204 de 500 | 4-bit, prompt v3, servido en el PC de entrenamiento, 2026-10-23 |
| Tiempo hasta el primer token | No disponible (dato truncado en la model card) | - |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 1,1 GB con 1,06 GB de pesos en 4-bit; no hay cifra oficial de memoria de inferencia publicada.
- La ficha indica que Hushy descarga este modelo en Apple silicon con 16 GB de memoria o mas; en equipos con 24 GB o mas y chip Pro, Max o Ultra descarga ademas el modelo de 4B y usa el 2B mientras el 4B esta listo.
- GPU recomendadas: no hay datos especificos para GPUs NVIDIA o AMD en la informacion proporcionada; el formato es MLX, orientado a Apple silicon.
- Opciones de despliegue: `mlx-lm` (`pip install mlx-lm`, carga con `load("HushyHq/hushy-cleanup-2b-r5d2blr2-4bit")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX limita el despliegue directo fuera de Apple silicon.
- Latencia y throughput: no disponibles completos; la model card trunca la seccion de evaluacion justo en "Time to first to".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento disponible | Notas |
|---|---|---|---|---|---|---|
| Hushy cleanup 2B r5d2blr2 4-bit | ~2B | No disponible | MLX 4-bit | cc-by-sa-4.0 | Handy-eval300: 234/300; Disfl-QA: 204/500 | Fine-tune de tarea sobre Qwen/Qwen3.5-2B |
| Hushy cleanup 4B r10d 6-bit | ~4B (segun nombre) | No disponible | MLX 6-bit | No disponible en la informacion dada | No disponible | Mismo proyecto; solo el 4B acepta lineas de registro (Casual, Professional, Prompt) |
| Qwen/Qwen3.5-2B | ~2B | No disponible | Safetensors | Apache-2.0 | No disponible | Modelo base sin afinado; no sigue el prompt ni el formato JSON de limpieza de transcripciones |

No se dispone en la informacion proporcionada de otros modelos comparables de limpieza de transcripciones para dictado.

## Limitaciones y advertencias

- Entrenado solo en ingles (`en`); no hay soporte multilingue declarado.
- Dependencia estricta del prompt: un prompt de sistema o formato de usuario distinto de `intent-call-v4` y `Transcript: ...\nOutput:` produce salidas peores.
- La salida es JSON con una unica clave `text`; sin gramatica de decodificacion, hay que extraer del primer `{` al ultimo `}`. No debe responderse ni resumirse la transcripcion.
- Riesgo de alucinacion: el prompt exige no anadir nada que el hablante no haya dicho y conservar hechos, nombres, numeros y negaciones, pero la precision medida es de 234/300 en handy-eval300, lo que implica un 22 % de no coincidencias exactas.
- No acepta las lineas de registro de Hushy (Casual, Professional, Prompt); solo el modelo de 4B las soporta.
- El bloque `About this person` puede contener texto del entorno del usuario; el modelo debe tratarlo solo como referencia, pero en produccion conviene auditar que no se filtren datos del bloque a la salida.
- Licencia cc-by-sa-4.0: comparte-alike y atribucion obligatorias, lo que condiciona el uso comercial y derivados; el modelo base es Apache-2.0, pero el check point afinado publica como cc-by-sa-4.0.
- Formato MLX: depende de libreria `mlx` y de Apple silicon para ejecucion directa; no se documenta conversion a GGUF ni compatibilidad con herramientas CUDA.
- Dato incompleto: la model card reduce la seccion de evaluacion en el tiempo hasta el primer token y solo presenta resultados sobre conjuntos publicos; el diario de entrenamiento no es publico.
- El modelo no ha sido validado mas alla del uso previsto de limpieza de dictado; no es un modelo de proposito general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HushyHq/hushy-cleanup-2b-r5d2blr2-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo hermano de 4B: https://huggingface.co/HushyHq/hushy-cleanup-4b-r10d-6bit
- Aplicacion Hushy (GitHub): https://github.com/HushyHq/hushy
- Prompt de sistema `intent-call-v4`: https://github.com/HushyHq/hushy/blob/main/Sources/MurmurCore/Cleanup/IntentCleanupPrompt.swift
- Construccion del bloque de persona: https://github.com/HushyHq/hushy/blob/main/Sources/MurmurCore/Memory/PersonBlock.swift
