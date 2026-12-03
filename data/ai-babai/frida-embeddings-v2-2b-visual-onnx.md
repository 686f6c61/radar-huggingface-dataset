# ai-babai/FRIDA-Embeddings-V2-2B-visual-onnx

## Resumen

FRIDA-Embeddings-V2-2B-visual-onnx es una conversion a formato ONNX del modelo de embeddings multimodales FRIDA-Embeddings-V2-2B, desarrollado originalmente por el equipo ai-forever y exportado por Maksim Popkov bajo la organizacion ai-babai. El modelo resuelve el problema de la recuperacion de documentos visuales: convierte tanto texto como imagenes de paginas en representaciones vectoriales comparables, lo que permite buscar dentro de colecciones de documentos escaneados, PDFs con maquetacion compleja o capturas de pantalla sin necesidad de aplicar OCR previo.

La arquitectura subyacente es Qwen3.5 con una ruta de vision preservada, e incorpora dos cabeceras de recuperacion simultaneas: una densa (embedding de frase de 2048 dimensiones) y otra de interaccion tardia o late interaction (multivector de 128 dimensiones por token, evaluada mediante MaxSim). Esta combinacion permite tanto busquedas semanticas rapidas con similitud coseno como un re-ranking mas preciso a nivel de token.

El modelo es relevante porque ofrece una via de despliegue en produccion sin dependencia de PyTorch: los grafos ONNX exportados en FP32 permiten ejecutar la inferencia con ONNX Runtime y con un adaptador de FastEmbed, manteniendo una paridad numerica muy alta con la implementacion original (coseno minimo de 0,99999999 en embeddings densos). Esta orientado a los idiomas ruso e ingles y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con ruta de vision, dos cabeceras de recuperacion (densa + late interaction) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el adaptador FastEmbed limita a 2048 parches de vision) |
| Tipos de cuantizacion | FP32 (exportacion oficial); otras cuantizaciones no disponibles |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT (incluye aviso Apache 2.0 de Qwen) |
| Formato de pesos | ONNX (`text.onnx`, `image.onnx`, `weights.data` externo compartido) |

## Arquitectura y entrenamiento

El modelo base FRIDA-Embeddings-V2-2B emplea la arquitectura Qwen3.5 con una torre de vision que procesa imagenes de documentos como parches (patches) de dimension 1536, acompanados de una rejilla `image_grid_thw` que describe la geometria de la imagen. Sobre esta base se anaden dos cabeceras: una que produce un embedding denso de 2048 dimensiones por elemento y otra que genera un embedding multivector de 128 dimensiones por token, pensado para la puntuacion MaxSim propia de los modelos de interaccion tardia (estilo ColBERT).

La exportacion a ONNX separa el grafo de texto (`text.onnx`, entradas `input_ids` y `attention_mask` int64) del grafo de imagen (`image.onnx`, que anade `pixel_values` float32 y `image_grid_thw` int64), compartiendo ambos los parametros externos de `weights.data`. La validacion reportada compara la implementacion original de Sentence Transformers con ONNX Runtime 1.32.0 en FP32 sobre un Apple M4 Pro, obteniendo un coseno minimo de 0,99999999 en embeddings densos y de 0,99998583 entre filas de tokens, con una diferencia escalar maxima de 0,0012172. En Linux con NVIDIA A40 y ONNX Runtime GPU (CUDA 13) el coseno minimo por token fue de 0,999472, desactivando TF32 en ambos runtimes. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se aplico RLHF o DPO; estos aspectos deben consultarse en el checkpoint original.

## Capacidades

- Generacion de embeddings de texto con salida densa de 2048 dimensiones, apta para busqueda semantica por similitud coseno.
- Generacion de embeddings multivector de interaccion tardia (128 dimensiones por token) para re-ranking fino mediante MaxSim.
- Recuperacion de documentos visuales: procesa imagenes de paginas completas y las proyecta al mismo espacio que el texto, sin OCR intermedio.
- Procesamiento de una imagen fija o un texto por invocacion (no procesa lotes mixtos en una sola llamada).
- Soporte multilingue limitado a ruso e ingles.
- Integracion con FastEmbed mediante un adaptador que registra el modelo como `frida-embeddings-v2-2b`.
- Compatibilidad con ONNX Runtime (CPU y GPU con CUDAExecutionProvider).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible; se trata de un modelo de embeddings, no de un modelo generativo conversacional.

## Casos de uso

- Busqueda en archivos de PDFs escaneados: el modelo indexa directamente las imagenes de las paginas y permite consultas en lenguaje natural sin pipeline de OCR, lo que reduce errores en documentos con tablas, sellos o maquetacion irregular.
- Recuperacion de documentos juridicos o administrativos en ruso: al soportar ruso de forma nativa, resulta adecuado para corpus de expedientes y normativa donde el OCR suele degradar la calidad.
- Busqueda visual en capturas de pantalla o interfaces: las imagenes de pantallas se convierten en vectores comparables con descripciones textuales, util para soporte tecnico o catalogacion de incidencias.
- Re-ranking de resultados en un buscador existente: la cabecera de interaccion tardia permite una segunda fase de puntuacion MaxSim sobre los candidatos recuperados por la cabecera densa, mejorando la precision sin reindexar todo el corpus.
- Deduplicacion y agrupacion de documentos: los embeddings densos permiten detectar paginas duplicadas o versiones casi identicas de un mismo documento en grandes repositorios.
- Despliegue en infraestructura sin PyTorch: al estar en ONNX, se integra en servicios basados en ONNX Runtime o FastEmbed, lo que facilita entornos de produccion con requisitos de portabilidad o contenedores ligeros.
- Moderacion y clasificacion de contenido multimodal: comparar imagenes y textos contra un conjunto de referencia para etiquetar o filtrar contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de embeddings y no de un modelo generativo. La model card unicamente reporta pruebas de paridad numerica y de recuperacion:

| Prueba | Entorno | Resultado |
|---|---|---|
| Coseno minimo, embeddings densos | Apple M4 Pro, ONNX Runtime 1.32.0 FP32 | 0,99999999 |
| Coseno minimo entre filas de tokens | Apple M4 Pro, ONNX Runtime 1.32.0 FP32 | 0,99998583 |
| Diferencia escalar maxima por token | Apple M4 Pro, ONNX Runtime 1.32.0 FP32 | 0,0012172 |
| Coseno minimo por token | NVIDIA A40, ONNX Runtime GPU 1.32.0, CUDA 13, sin TF32 | 0,999472 |
| Latencia en caliente (3 casos de 266 tokens, 3 repeticiones) | NVIDIA A40, ONNX Runtime GPU | 2,94-3,51 s |
| Coincidencia de rankings denso y MaxSim | Apple M4 Pro | Coincidencia en 3 consultas sobre 5 paginas |

Existen benchmarks de recuperacion de texto ruso, paginas y fotos con rankings por consulta en el repositorio del exportador, pero sus cifras no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: la validacion en NVIDIA A40 alcanzo 16.959 MiB de memoria de dispositivo sumando referencia y adaptador; para una sola sesion en FP32 cabe esperar un consumo en el orden de 8-10 GB, aunque la cifra exacta por sesion no se especifica.
- GPU recomendadas: NVIDIA A40 (validada), A100, H100 para produccion; tarjetas con al menos 16 GB de VRAM para FP32.
- GPU de consumo: una RTX 4090 (24 GB) deberia poder alojar el modelo en FP32, aunque no se ha validado en la informacion disponible; tarjetas de 8-12 GB requeririan cuantizacion, que no se ofrece en este repositorio.
- Opciones de despliegue: ONNX Runtime (CPU y GPU con CUDAExecutionProvider), FastEmbed con el adaptador `frida-embeddings-v2-2b`. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia: mediana en caliente de 2,94-3,51 s para paginas de 266 tokens en A40 con ONNX Runtime GPU; en CPU (Apple M4 Pro) solo se reporta paridad numerica, no latencia.
- Nota de configuracion: para reproducir la paridad con PyTorch hay que pasar `providers=[("CUDAExecutionProvider", {"use_tf32": "0"})]`; con TF32 por defecto no se alcanza el umbral de paridad a nivel de token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-visual-onnx (este) | 2B | no disponible | Texto + imagen | MIT | ONNX |
| FRIDA-Embeddings-V2-2B (original) | 2B | no disponible | Texto + imagen | MIT | PyTorch / safetensors |
| ColPali | no disponible en la informacion | no disponible | Texto + imagen | no disponible | PyTorch |
| ColQwen2 | no disponible en la informacion | no disponible | Texto + imagen | no disponible | PyTorch |

La comparativa se limita a senalar la relacion con el checkpoint original y con la familia de modelos de recuperacion visual basados en interaccion tardia (ColPali, ColQwen2), para los que no se dispone de cifras verificadas en la informacion proporcionada. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Solo procesa un elemento (un texto o una imagen fija) por invocacion; no admite lotes mixtos ni multiples imagenes en una misma llamada.
- El adaptador FastEmbed impone un limite de 2048 parches de vision antes de asignar el tensor de parches; imagenes de muy alta resolucion pueden superar ese umbral.
- Idiomas soportados unicamente ruso e ingles; el rendimiento en castellano u otros idiomas no esta validado.
- La exportacion es FP32 y esta pensada para reproducibilidad y validacion numerica; no se ofrecen variantes cuantizadas en este repositorio, lo que limita el despliegue en hardware modesto.
- Con TF32 activado por defecto no se alcanza la paridad a nivel de token con la implementacion original; es necesario desactivarlo explicitamente.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de recuperaciones erroneas en documentos con maquetacion atipica o baja calidad de imagen.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.5 y de un corpus principalmente ruso e ingles, es previsible un sesgo linguistico y cultural hacia esos dominios.
- La licencia MIT del modelo original se acompana del aviso Apache 2.0 de Qwen, que debe conservarse; conviene revisar ambas antes de un uso comercial.
- El repositorio tiene un tamano de 8,9 GB y muy pocas descargas (41) y likes (0), por lo que la validacion comunitaria es practicamente inexistente.
- La fecha de creacion indicada (2026-12-01) resulta anomala respecto a la informacion disponible; conviene verificar la procedencia y el commit fijado (`bb08c032dd20ce5612ec644a989f90097574aac0`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/FRIDA-Embeddings-V2-2B-visual-onnx
- Modelo base: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- Repositorio del exportador y procedencia: https://github.com/ai-babai/frida-visual-onnx
- Benchmarks de recuperacion (texto ruso, paginas y fotos): https://github.com/ai-babai/frida-visual-onnx/tree/dad58000de00baebc6c5cc63effdee0defa4d47e/benchmarks
- Adaptador FastEmbed y guia de uso: https://github.com/ai-babai/fastembed/blob/3d9c95173cdaa9008f3f501d0801ccb8ad6a3d6d/docs/examples/FRIDA_V2.md
