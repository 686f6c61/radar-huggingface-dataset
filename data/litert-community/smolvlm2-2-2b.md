# litert-community/SmolVLM2-2.2B

## Resumen

SmolVLM2-2.2B en formato LiteRT-LM es una conversion del modelo multimodal HuggingFaceTB/SmolVLM2-2.2B-Instruct, publicada por la comunidad litert-community, lista para inferencia local de imagen y texto en dispositivos de borde. El modelo combina un codificador visual SigLIP con un decodificador de lenguaje SmolLM2-1.7B de arquitectura Llama, empaquetados en un unico fichero `.litertlm` para el runtime LiteRT-LM de Google.

La relevancia de esta variante reside en la cuantizacion agresiva y en la compilacion de grafos para GPU: el decodificador usa pesos int4, el codificador visual int8 y el calculo es puramente entero, con una ventana de contexto de 2048 tokens. En un Galaxy S26 logra 36,1 tokens/s de decodificacion y 483 tokens/s de prefill con 1.024 tokens, segun la model card.

Al tratarse de la variante mas grande de la familia SmolVLM2, ofrece respuestas visuales mas coherentes y ancladas a la imagen que SmolVLM2-500M, manteniendo un despliegue totalmente offline y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador SigLIP + conector pixel-shuffle y capa lineal + decodificador SmolLM2-1.7B (Llama) |
| Parametros totales | 2,2B (denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantizacion | Decodificador int4 (blockwise-32 + OCTAV); codificador visual int8; embedding atado en INT8 externalizado; computo entero |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Entrada de imagen | Redimensionada a 384x384, patch 14 (729 patches, sin CLS), 81 tokens de imagen |
| Tamano del repositorio | 7,6 GB |
| Modelo base | HuggingFaceTB/SmolVLM2-2.2B-Instruct |
| Runtime | LiteRT-LM (libreria `litert-lm`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura estandar de vision-lenguaje: un codificador visual SigLIP que procesa imagenes de 384x384 con patches de 14 pixeles (729 patches, sin token CLS), seguido de un conector pixel-shuffle de factor 3 mas una proyeccion lineal que comprime la salida a 81 tokens de imagen. Esos tokens se alimentan a un decodificador de lenguaje SmolLM2-1.7B, de arquitectura Llama con dimension 2048 y 24 capas. La normalizacion de la imagen ((x-0.5)/0.5) esta integrada en el codificador visual.

Esta variante no ha sido reentrenada: es una conversion del modelo base realizada con litert-torch para ejecutarse en LiteRT-LM, con pesos cuantizados a int4 en el decodificador (bloque de 32 + OCTAV) e int8 en el encoder visual. El 15 de noviembre de 2026 se sustituyo el fichero por uno con los grafos de prefill y decode reescritos para GPU, sin cambios en los pesos. No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text): descripcion de imagenes, respuestas visuales ancladas al contenido.
- Preguntas y respuestas visuales (VQA) sobre una imagen, con respuestas coherentes segun la model card.
- Conversacion interactiva en el CLI de litert-lm al omitir el flag `--prompt`.
- Aceptacion de multiples imagenes pasando `--attachment` varias veces (con la advertencia de la nota de una sola imagen).
- Ejecucion totalmente offline en dispositivos de borde (movil, escritorio) con el runtime LiteRT-LM.
- Exposicion como API local compatible con OpenAI mediante `litert-lm serve`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, agentes y modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones moviles: el modelo genera un pie de foto en una frase a partir de una foto (por ejemplo, "dos gatos tumbados sobre una manta rosa"), ejecutandose en el propio dispositivo sin conexion, con una latencia de TTFT de 0,18 s con GPU en un Apple M4 Max.
- Asistencia de accesibilidad: un usuario con discapacidad visual puede pasar una foto capturada con la camara del movil y recibir una respuesta en lenguaje natural sobre lo que hay en ella, gracias al codificador SigLIP que reduce cada imagen a 81 tokens y a los 2048 tokens de contexto para el intercambio.
- Verificacion visual en aplicaciones de campo (por ejemplo, inventario, inspeccion de equipos o lectura de etiquetas): el modelo procesa la imagen y responde a una pregunta concreta localmente, util donde no hay cobertura o la privacidad de la imagen impide enviarla a la nube.
- Clasificacion y filtrado de imagenes en el propio dispositivo: con un prefill de 483 tokens/s en Galaxy S26, se pueden procesar imagenes de manera secuencial para etiquetarlas o moderarlas antes de tomar decisiones locales.
- Prototipado multiplataforma con API local: `litert-lm serve` expone el modelo como API compatible con OpenAI, lo que permite integrarlo en aplicaciones de escritorio o moviles como backend de vision sin depender de servicios externos.
- Analisis de capturas o documentos con una imagen por consulta: el modelo responde a preguntas puntuales sobre el contenido de la imagen dentro de su ventana de 2048 tokens, adecuado para consultas cortas en entornos de escritorio con Metal (134,7 tokens/s de decodificacion en M4 Max).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento aportados son mediciones de inferencia:

| Dispositivo | Backend | Prefill (256 tokens) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 119 tok/s | 33,6 tok/s | 2,34 s |
| Apple M4 Max (macOS) | GPU (Metal) | 1608 tok/s | 134,7 tok/s | 0,18 s |
| Galaxy S26 | GPU | 483 tok/s (1024 tokens) | 36,1 tok/s | no disponible |

Notas: la medicion en M4 Max corresponde a un fichero anterior, con `litert-lm benchmark` 0.15.0, `-p 256 -d 256 --runs 3`, max-num-tokens 4096 y sin incluir el coste del codificador visual (se ejecuta una vez por imagen). La medicion en Galaxy S26 es de tres iteraciones con prefill de 1024 tokens y generacion de 256 tokens, LiteRT-LM v0.19.0; en la model card solo se muestra el valor mediano de la fila GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita; el repositorio ocupa 7,6 GB y el modelo esta cuantizado a int4 en el decodificador e int8 en el encoder visual, lo que reduce el peso en memoria respecto al modelo en punto flotante.
- GPU aconsejadas: Apple M4 Max (Metal) y Samsung Galaxy S26 GPU, unicos dispositivos con mediciones; no se proporcionan datos para A100, H100 o RTX 4090.
- Dispositivos de consumo: existe una medicion en Galaxy S26 (movil) con 36,1 tokens/s de decodificacion; no hay datos para tarjetas consumer de escritorio como la RTX 4090.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`; `litert-lm run`, `litert-lm serve`, `litert-lm benchmark`); en la model card no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,18 s con GPU Metal y 2,34 s con CPU en M4 Max (prefill de 256 tokens); 483 tokens/s de prefill y 36,1 tokens/s de decode en Galaxy S26.
- Notas de ejecucion: en escritorio solo se probo en macOS; la vision encoder corre una vez por imagen y no esta incluida en las cifras de benchmark del texto.
- Precaución: el CLI de litert-lm (0.14.0 a 0.19.2) puede reutilizar un fichero descargado de forma incompleta o la version anterior al 15 de noviembre de 2026 en la cache local sin verificar su tamano; borre el fichero de cache y repita la descarga si aparece un bus error o un error de tamano de fichero.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2-2.2B (LiteRT-LM) | SigLIP + SmolLM2-1.7B | 2048 | 36,1 tok/s en Galaxy S26 GPU; 134,7 tok/s en M4 Max GPU | Apache 2.0 | Hugging Face (litert-community) |
| SmolVLM2-500M (LiteRT-LM) | VLM SmolVLM2 | no disponible | no disponible; la model card indica que el 2.2B es notablemente mas capaz | no disponible | Hugging Face (litert-community) |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | SigLIP + SmolLM2-1.7B, pesos sin cuantizar LiteRT-LM | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base de Hugging Face es la referencia sin cuantizacion; la version de litert-community esta compilada para el runtime LiteRT-LM y es la adecuada para despliegues on-device. La variante 500M de la misma familia es una alternativa mas ligera, aunque menos capaz segun la propia model card.

## Limitaciones y advertencias

- Contexto de 2048 tokens de KV cache: no es apto para conversaciones o documentos largos.
- Una vez codificada, la imagen ocupa 81 tokens; imagenes de resolucion superior a 384x384 se redimensionan, por lo que se pierde detalle fino.
- La model card menciona una "nota de una sola imagen": aunque `--attachment` se puede pasar varias veces, el soporte multi-imagen puede no estar probado o presentar problemas.
- Riesgo de aluhinacion: no evaluado en la informacion disponible; la model card solo afirma respuestas "coherentes y ancladas a la imagen" en VQA de una imagen, sin mediciones cuantitativas.
- En escritorio solo se probo en macOS; otros sistemas operativos no estan verificados.
- Los datos de benchmark no se midieron con este fichero actual: la tabla de M4 Max corresponde a un fichero anterior y la fila de Galaxy S26 se describe como mediana sin desglose completo.
- Riesgo operativo de cache: el CLI litert-lm puede ejecutar un fichero viejo o incompleto sin verificacion; conviene borrar la cache tras cambios.
- Sesgos y limitaciones linguisticas: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, sin restricciones de uso comercial indicadas; al derivar del modelo de Hugging Face, conviene revisar tambien la licencia de la base.

## Enlaces

- Hugging Face (litert-community): https://huggingface.co/litert-community/SmolVLM2-2.2B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Variante 500M: https://huggingface.co/litert-community/SmolVLM2-500M
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Imagen COCO de ejemplo: http://images.cocodataset.org/val2017/000000039769.jpg
