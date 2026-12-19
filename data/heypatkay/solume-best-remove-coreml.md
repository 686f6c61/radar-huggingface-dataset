# heypatkay/solume-best-remove-coreml

## Resumen

`heypatkay/solume-best-remove-coreml` es un paquete de dos modelos convertidos a Core ML que implementa la funcion "Generative Remove" (eliminacion generativa de objetos) de Solume, una aplicacion de fotografia para macOS. El pipeline encadena dos redes: primero un modelo de relleno (Fill) basado en FLUX.2 [klein] 4B de Black Forest Labs con el LoRA `erase_v1` de eliminacion de objetos, y despues un modelo de detalle (Detail) basado en SeedVR2 3B de ByteDance Seed que actua como red de un solo paso sobre un tile de 960 px.

El modelo resuelve un problema muy concreto: borrar un objeto de una fotografia del usuario y reconstruir la zona de forma plausible, con un prompt fijo pre-codificado y sin intervencion del usuario. Es relevante porque demuestra un flujo de conversion de modelos de difusion de gran tamano (FLUX.2 4B, SeedVR2 3B) a Core ML con pesos int8 y formas fijas para ejecucion local en Apple silicon, algo poco habitual en modelos de inpainting de esta escala.

No es un modelo de lenguaje: no genera texto ni codigo. Su unica entrada es una imagen con una region a eliminar y su salida es la imagen reconstruida. El repositorio pesa 8,0 GB y solo contiene los modelos convertidos, la licencia y la model card; no incluye fotos ni datos de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de difusion encadenados: Fill (FLUX.2 [klein] 4B, transformer + VAE, con LoRA `erase_v1` fusionado junto a las capas) y Detail (SeedVR2 3B, red de un paso sobre un tile de 960 px) |
| Parametros totales | 4B (Fill, FLUX.2 [klein] 4B) + 3B (Detail, SeedVR2 3B); el paquete incluye ademas codificadores y decodificadores VAE de ambos |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen; Fill trabaja a lado 1024 px y Detail sobre un tile de 960 px) |
| Tipos de cuantizacion | pesos int8 en ML Program; el prompt embedding del LoRA se convierte a fp32 (`prompts.bin`, `prompts.json`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el prompt es fijo y pre-codificado) |
| Licencia | Apache License 2.0 |
| Formato de pesos | Core ML ML Package (`Fill.mlpackage`, `FillEncoder.mlpackage`, `FillDecoder.mlpackage`, `Detail.mlpackage`) con pesos en `weight.bin` y manifiestos `Manifest.json` |

## Arquitectura y entrenamiento

El paquete combina dos etapas. La etapa **Fill** parte de FLUX.2 [klein] 4B de Black Forest Labs (revision `e7b7dc27f91deacad38e78976d1f2b499d76a294`), un transformer de difusion con su VAE, al que se le anade el LoRA `erase_v1` de `slopshop/erase-v1` (revision `0bb45298a0f4dde0affed10c73f8ad05ad26de48`) colocado junto a las capas del transformer, con la fuerza del LoRA como entrada del modelo. El prompt del LoRA se pre-codifica y se entrega como tensor fp32 (`prompts.bin`). El lado de trabajo es 1024 px.

La etapa **Detail** usa SeedVR2 3B de ByteDance Seed, tomado de `numz/SeedVR2_comfyUI` (revision `09ced71023636e9bc8cdf9cdecfb2625d1e691e8`), como red de un solo paso sobre un unico tile de 960 px. En la conversion se pliegan el prompt y el time embedding liberados de SeedVR2 dentro de la red.

La conversion se realizo con `scripts/remove-models/convert_best_remove.py` y `convert_seedvr2.py` (commit `ca750330` de Solume) el 2026-12-18, usando torch 2.16.0, coremltools 9.0, diffusers 0.43.0, transformers 5.27.1, safetensors 0.8.0 y numpy 2.5.5 sobre macOS 27 (Apple silicon). Los transformers y SeedVR2 3B se pasaron de safetensors de PyTorch a ML Program con pesos int8 y formas fijas; se convirtieron los codificadores y decodificadores VAE de ambos modelos. No se ha hecho fine-tuning de ningun peso. Todos los archivos de `best-remove/` fueron modificados respecto a los originales (aviso de cambios exigido por la seccion 4(b) de Apache-2.0).

## Capacidades

- Eliminacion generativa de objetos en imagenes (object removal / inpainting) mediante relleno de la region enmascarada.
- Generacion de imagen a partir de imagen con mascara (pipeline `image-to-image`).
- Reconstruccion de detalle fino tras el relleno, gracias a la etapa SeedVR2 de un paso.
- Prompt fijo pre-codificado: el usuario no escribe texto; Solume solo borra una region de su propia foto con un unico prompt.
- Ejecucion local en Apple silicon via Core ML (formas fijas, pesos int8).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni video.
- Verificacion de integridad: Solume instala los archivos solo si coinciden en tamano y SHA-256 con los fijados en la app.

## Casos de uso

- Retoque fotografico personal en macOS: un usuario marca un objeto no deseado (una persona al fondo, un cartel, un cable) y Solume ejecuta Fill + Detail para reconstruir la zona. La ventana fija de 1024 px de Fill y el tile de 960 px de Detail encajan con fotos de consumo redimensionadas.
- Limpieza de fondos en catalogos de producto: eliminar elementos de atrezo o etiquetas de una foto de producto para obtener una imagen limpia sobre fondo neutro, con el pipeline ejecutandose en local sin subir la imagen a la nube.
- Preparacion de imagenes para impresion o publicacion: quitar marcas de agua propias, manchas o elementos temporales antes de exportar, aprovechando que Detail recupera textura y grano tras el relleno.
- Automatizacion por lotes en una app de escritorio: procesar carpetas de fotos con una mascara generada por un detector de objetos (por ejemplo, un modelo de segmentacion previo) y pasar cada imagen por el paquete Core ML, ya que las formas fijas facilitan el batching predecible.
- Prototipado de funciones de edicion en apps macOS: integrar el pipeline como referencia de calidad "best remove" dentro de una app propia, comparando con variantes mas ligeras, dado que el repositorio incluye los SHA-256 de cada archivo para fijar versiones.
- Investigacion sobre conversion de difusion a Core ML: usar los scripts y el esquema de nombres (`Fill`, `FillEncoder`, `FillDecoder`, `Detail`) como ejemplo reproducible de conversion de FLUX.2 4B y SeedVR2 3B a ML Program con int8 y formas fijas.
- Privacidad en edicion de fotos sensibles: el procesamiento ocurre en el dispositivo, sin enviar imagenes a servidores externos, lo que resulta adecuado para fotos personales o documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete ocupa 8,0 GB en disco. Los pesos de Fill (`weight.bin` del transformer) son 3,93 GB en int8; `FillEncoder` 137,7 MB; `FillDecoder` 198,5 MB. Los archivos de `Detail` no aparecen completos en la informacion disponible, pero el total del repo es de 8,0 GB.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita. Por el tamano de los pesos (4B + 3B en int8, mas VAE y activaciones a lado 1024 px y tile 960 px), es razonable esperar varios GB de memoria unificada, pero no hay cifra publicada.
- GPU recomendadas: el modelo esta convertido a Core ML para Apple silicon (macOS 27). No hay soporte documentado para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA.
- Cabe en equipos consumer Apple silicon; el modelo card no especifica modelos de chip ni cantidad minima de memoria unificada.
- Opciones de despliegue: Core ML en macOS (integracion nativa en la app Solume). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `heypatkay/solume-best-remove-coreml` | Pipeline de inpainting/object removal en Core ML (FLUX.2 [klein] 4B + LoRA erase_v1 + SeedVR2 3B) | 4B + 3B | Lado 1024 px (Fill), tile 960 px (Detail) | Apache-2.0 | Hugging Face, formato Core ML para macOS |
| `black-forest-labs/FLUX.2-klein-4B` | Modelo base de difusion texto-a-imagen / imagen-a-imagen | 4B | no disponible | Apache-2.0 | Hugging Face, safetensors PyTorch |
| `slopshop/erase-v1` | LoRA de eliminacion de objetos sobre FLUX.2 | no disponible (LoRA) | no disponible | Apache-2.0 (segun el modelo card) | Hugging Face, safetensors |
| `ByteDance-Seed/SeedVR2-3B` | Red de restauracion/detalle de video e imagen | 3B | Tile de 960 px en esta conversion | Apache-2.0 (segun el modelo card) | Hugging Face, safetensors |

La comparativa directa con otros pipelines de eliminacion de objetos en Core ML no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto libres; el prompt del LoRA esta pre-codificado y es fijo.
- Resolucion fija: Fill trabaja a lado 1024 px y Detail sobre un unico tile de 960 px; no hay soporte documentado para resoluciones arbitrarias sin reescalado previo.
- Riesgo de artefactos o alucinacion visual en la region rellenada, especialmente con fondos complejos, texto o patrones repetitivos; no hay metricas publicadas de calidad.
- La licencia Apache-2.0 permite uso comercial, pero la model card de FLUX.2 [klein] 4B pide a los desplegadores considerar filtros para entradas y salidas daninas. Solume solo borra una region de la foto del usuario con un prompt fijo.
- La conversion no esta hecha, afiliada ni respaldada por Black Forest Labs, ByteDance ni los autores de `erase_v1`.
- Todos los archivos de `best-remove/` fueron modificados respecto a los originales (cuantizacion int8, formas fijas, fusion del LoRA y plegado de embeddings); no se ha hecho fine-tuning, pero los resultados pueden diferir de los modelos originales en PyTorch.
- Dependencia de plataforma: Core ML y macOS 27 con Apple silicon; no es portable a Linux, Windows ni GPU NVIDIA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso ni de validacion por terceros.
- Los archivos de `Detail` no aparecen listados completos en la informacion disponible, por lo que no se pueden verificar sus tamanos individuales.
- No se dispone de informacion sobre sesgos, idiomas ni comportamiento multilingue, al no ser un modelo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/heypatkay/solume-best-remove-coreml
- Modelo base Fill: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- LoRA de eliminacion de objetos: https://huggingface.co/slopshop/erase-v1
- Modelo base Detail: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Pesos de SeedVR2 usados en la conversion: https://huggingface.co/numz/SeedVR2_comfyUI
