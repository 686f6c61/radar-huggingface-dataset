# litert-community/Mage-VL

## Resumen

Mage-VL es un modelo de vision-lenguaje (VLM) de 4,7 mil millones de parametros desarrollado por Microsoft, que combina un codificador visual ViT de 24 capas con un decodificador de lenguaje Qwen3-4B. Esta ficha corresponde a la conversion de `microsoft/Mage-VL` al formato **LiteRT-LM** (`.litertlm`) realizada por la comunidad `litert-community`, pensada para inferencia multimodal imagen+texto totalmente en dispositivo (on-device), sin depender de la nube.

La relevancia de esta version radica en que es la primera conversion de Mage-VL disponible en LiteRT-LM, el runtime de Google orientado a edge (moviles, portatiles Apple Silicon y PCs). El paquete cuantiza el decodificador a int4 y el codificador visual y el adaptador a int8, reduciendo el peso total a unos 2,81 GB y permitiendo ejecutar el modelo en un iPhone 17 Pro a ~10 tokens/s con un pico de memoria de ~1,5 GiB.

Segun la model card, el modelo destaca como descripcion general y, muy especialmente, como lector de documentos para su tamano. El contexto de la cache KV esta limitado a 2048 tokens y la entrada de imagen se fija estaticamente a 448x448 pixeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT 24 capas (1024-dim, atencion completa, rope 3D) + adaptador PatchMerger + decodificador Qwen3-4B (36 capas, hidden 2560, GQA kv8) |
| Parametros totales | ~4,7B (modelo base) |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 2048 tokens (cache KV) |
| Tipos de cuantizacion | Decodificador int4 (simetrica, blockwise-128 + OCTAV); ViT y adaptador int8; embedder externo int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos variantes: `Mage-VL.litertlm` (~2,81 GB) y `Mage-VL_mac_gpu_v0200.litertlm` (2,80 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura VLM clasica de fusion mediante adaptador: un codificador visual ViT de 24 capas con dimension 1024, atencion completa y embeddings posicionales rotatorios tridimensionales (rope 3D) procesa la imagen. En esta conversion, la entrada visual se hace estatica a 448x448 pixeles (con normalizacion OpenAI-CLIP integrada en el encoder), lo que produce 784 parches que, tras una fusion 2x2, se convierten en 196 tokens de imagen. Un adaptador PatchMerger (LayerNorm, agrupacion 2x2 y MLP) proyecta esos tokens a la dimension oculta de texto de 2560.

El decodificador de lenguaje es Qwen3-4B, de 36 capas, dimension oculta 2560 y GQA con 8 cabezas KV, cuantizado a int4 con embedder externo en int8. La model card no detalla el proceso de entrenamiento (numero de tokens, composicion del dataset ni si se empleo RLHF o DPO); esa informacion no esta disponible en los datos proporcionados. La innovacion principal de este paquete es la conversion al runtime LiteRT-LM con su ruta `fast_vlm`, que permite ejecutar tanto el encoder visual como el decodificador en hardware de consumo. La variante Mac reorganiza las matrices del decodificador en un grafo con menos pasos por token, logrando 141,9 frente a 94,7 tokens/s en texto solo sobre una GPU Apple M5 Max con LiteRT-LM 0.21.0.

## Capacidades

- Generacion de texto condicionada por imagen y descripcion general de escenas.
- Lectura de documentos: la model card lo describe como un lector de documentos muy bueno para su tamano.
- Respuesta a preguntas visuales (VQA) con respuestas fundamentadas en la imagen, con seguimiento conversacional posterior en texto.
- Razonamiento general y conversacion en texto (heredado de Qwen3-4B), aunque con contexto limitado a 2048 tokens.
- Ejecucion completamente on-device sin conexion a la nube, en movil, macOS, Linux y Windows.
- Integracion como API local compatible con OpenAI mediante `litert-lm serve`.
- Soporte de tool calling y agentes: no disponible / no documentado en la model card.
- Capacidad de audio: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones moviles: por ejemplo, accesibilidad para usuarios con discapacidad visual; el modelo puede generar descripciones de una frase con ~10 tokens/s en un iPhone 17 Pro y sin enviar la imagen a un servidor.
- Lector de documentos en dispositivo: digitalizacion asistida de facturas, recibos o formularios fotografiados; el modelo es especialmente adecuado segun la model card para lectura documental y evita problemas de privacidad al no salir el documento del dispositivo.
- Asistente visual personal para busqueda de productos o inventario: el usuario hace una foto y el modelo describe o responde preguntas sobre el objeto; el footprint de ~1,5 GiB permite ejecutarlo en terminales de gama alta.
- Aplicaciones de campo sin conectividad: tecnicos en zonas sin cobertura identifican componentes o leen etiquetas mediante una imagen y preguntas conversacionales, gracias a la inferencia local.
- Prototipado rapido de aplicaciones edge multimodal: la API local compatible con OpenAI (`litert-lm serve`) permite integrar el modelo en pipelines existentes sin adaptar el codigo cliente.
- Automatizacion en macOS de clasificacion y filtrado de imagenes: con ~66 tokens/s en CPU de Apple Silicon y la variante Mac con soporte GPU, es viable procesar lotes de imagenes en local.
- Investigacion en VLM pequenos: sirve como referencia practica de un VLM de 4,7B cuantizado en int4/int8 que cabe en dispositivos de bolsillo.

## Benchmarks y rendimiento

La model card solo reporta metricas de rendimiento de inferencia, no benchmarks de calidad (MMLU, HumanEval, etc.).

| Plataforma | Decodificacion | Time-to-first-token (turno con imagen) | Inicializacion del motor | Pico de memoria |
|---|---|---|---|---|
| iPhone 17 Pro (CPU, build release) | ~10 tok/s | ~7,5-9 s (incluye codificacion visual + prefill) | 0,8 s en caliente / ~3-4 s primera ejecucion | ~1,5 GiB |
| macOS (Apple Silicon, LiteRT-LM CPU) | ~66 tok/s | ~2 s | ~1 s | no disponible |

Adicionalmente, en texto solo sobre Apple M5 Max con LiteRT-LM 0.21.0: la variante Mac produjo 141,9 tokens/s frente a 94,7 tokens/s de `Mage-VL.litertlm`. Los turnos de seguimiento solo texto en movil tienen ~2 s hasta el primer token. No se han publicado resultados de benchmarks de calidad (MMLU, benchmarks de vision, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el pico observado en iPhone 17 Pro es de ~1,5 GiB para inferencia completa (imagen + texto).
- Peso del modelo: ~2,81 GB (`Mage-VL.litertlm`) o 2,80 GB (variante Mac).
- GPU recomendadas: Apple Silicon (M4 Max, M5 Max probados); GPUs moviles Snapdragon SM8850 (Galaxy S26) y Pixel 9 Pro (Tensor); en Windows y Linux con GPU no hay tests publicados en la model card.
- Cabe en GPU de consumo: si, en iPhone 17 Pro (CPU), moviles Android de gama alta y Mac con Apple Silicon; no hay datos de RTX o GPUs de escritorio discretas.
- Opciones de despliegue: runtime `litert-lm` (CLI `litert-lm run` y servidor `litert-lm serve`); requiere Python >= 3.10 en LiteRT-LM 0.20 y >= 3.11 en 0.21; en Mac el paquete pip ejecuta la parte GPU sobre WebGPU.
- Latencia y throughput: ~10 tok/s en iPhone 17 Pro CPU; ~66 tok/s en macOS CPU; 141,9 tok/s (variante Mac) en Apple M5 Max GPU en texto solo; TTFT de ~7,5-9 s en movil con imagen.

## Comparativa con modelos similares

No hay en la informacion disponible una comparativa con otros VLMs de tamano similar (por ejemplo, familias Qwen2-VL, InternVL o Gemma multimodal) con datos de rendimiento comparables. Se indica como no disponible.

## Limitaciones y advertencias

- Contexto de ventana muy limitado: 2048 tokens de cache KV; las conversaciones largas o documentos voluminosos no caben.
- Entrada de imagen fija a 448x448, lo que limita la resolucion efectiva y puede degradar la lectura de texto pequeno.
- Riesgo de alucinacion: como cualquier VLM, puede generar descripciones incorrectas; se observa en la propia model card un ejemplo donde el modelo describio el sofa como rojo ademas del verde de la manta (variacion entre ejecuciones por temperatura).
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza soporte multilingue mas alla del heredado de Qwen3-4B.
- Variante Mac: el encoder visual no corrio en GPU con LiteRT-LM 0.19; se recomienda `--backend gpu --vision-backend cpu`. Con versiones posteriores a 0.21 conviene medir ambas variantes antes de elegir.
- Cache del CLI `litert-lm`: versiones 0.14.0-0.19.2 pueden conservar descargas incompletas y reutilizarlas sin verificar su tamano; conviene borrar `~/.litert-lm/cache/huggingface/litert-community/Mage-VL/` si hay errores (bus error, exit 138, `too large for file size`).
- Si se descargo `Mage-VL.litertlm` antes del 2026-11-09 (hora de Japon), hay que borrar la copia cacheada, ya que el CLI antiguo no la valida contra el repo.
- Licencia Apache-2.0: uso comercial permitido; verificar las condiciones del modelo base `microsoft/Mage-VL` por si anade restricciones adicionales (no disponible en los datos proporcionados).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Mage-VL
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
