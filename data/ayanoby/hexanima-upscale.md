# ayanoby/hexanima-upscale

## Resumen

HexAnima upscale es un paquete de artefactos de inferencia (no un modelo entrenado desde cero) publicado por el desarrollador ayanoby para ejecutar dos superresolvedores de imagen en la NPU Hexagon V69 de los SoC Qualcomm Snapdragon 8 Gen 1 y 8+ Gen 1. El repositorio contiene binarios de contexto QNN HTP en fp16 de dos generadores Real-ESRGAN (RealESRGAN_x4plus con 23 bloques RRDBNet y RealESRGAN_x4plus_anime_6B con 6 bloques) y una conversión completa de SeedVR2-3B, el transformer de difusión de un solo paso de ByteDance, repackado en bloques DiT con tiles HMX int8 y VAE en contextos QNN.

El problema que resuelve es la ausencia de pesos ejecutables en aceleradores móviles especializados: los ficheros no son ONNX ni PyTorch genéricos, sino binarios compilados para una generación concreta de chip. Cada contexto Real-ESRGAN acepta un tile fijo de 128x128 px y devuelve 512x512 px; la app HexAnima (Android) se encarga de trocear imágenes mayores con solapamientos mezclados. SeedVR2 redimensiona a la resolución objetivo, codifica con VAE, restaura con un DiT de 32 bloques en un solo paso y decodifica, permitiendo ampliaciones de 2x a 4x hasta unos 4 megapíxeles.

Es relevante ahora porque demuestra un pipeline completo PyTorch → ONNX → qairt-converter → qnn-context-binary-generator sobre hardware móvil de consumo, con métricas de fidelidad verificadas en dispositivo (PSNR 44,7 dB para Real-ESRGAN y 37,1 dB para el decodificador de SeedVR2 frente a la referencia en CPU). El repo ocupa 3,6 GB y se distribuye bajo licencias BSD-3-Clause y Apache-2.0 según el componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Real-ESRGAN (RRDBNet, 23 bloques en x4plus y 6 bloques en anime_6B); SeedVR2-3B (DiT de 32 bloques con window attention + VAE) |
| Parametros totales | no disponible (el paquete no publica recuento; el tamaño de los binarios va de 10,6 MB a 159 MB por bloque) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, entrada por tiles de 128x128 px en Real-ESRGAN y tiles de 512 px en el VAE de SeedVR2) |
| Tipos de cuantizacion | fp16 (contextos QNN HTP de Real-ESRGAN y VAE) e int8 con tiles HMX (bloques DiT de SeedVR2) |
| Idiomas soportados | no disponible (no procesa texto; el token de texto de SeedVR2 es un componente interno) |
| Licencia | BSD-3-Clause (Real-ESRGAN) y Apache-2.0 (SeedVR2-3B); el repo declara `bsd-3-clause-and-apache-2.0` |
| Formato de pesos | binarios de contexto QNN HTP (`.bin`) para Hexagon V69; no son safetensors, GGUF ni ONNX genéricos |

## Arquitectura y entrenamiento

Real-ESRGAN es una red de superresolución basada en RRDBNet con bloques residuales densos; la variante x4plus usa 23 bloques y la anime_6B solo 6, orientada a ilustración. Los pesos originales de Xintao Wang se convirtieron de PyTorch a ONNX (opset 17, tile fijo de 128 px), después a fp16 con `qairt-converter` y finalmente a binario de contexto con `qnn-context-binary-generator` (objetivo v69, modo burst). El resultado se validó contra la salida de PyTorch en el propio teléfono, obteniendo PSNR 44,7 dB. Los ficheros pesan 38.706.040 B (x4plus) y 10.578.456 B (anime_6B).

SeedVR2-3B es un transformer de difusión de un solo paso para superresolución, con 32 bloques DiT y atención por ventanas. La conversión repacka los bloques en tiles HMX int8 (159 MB para los bloques 0-9 y 79 MB para los 10-31), añade capas de entrada/salida, token de texto y normalización final en `seedvr2/pack/glue/`, y compila el encoder y decoder VAE como contextos QNN HTP fp16 con tiles de 512 px (76 MB y 114 MB respectivamente). El total ronda los 3,3 GB y se documenta con tamaños y sha256 en `seedvr2/manifest.json`. No se detalla en la información disponible el dataset de entrenamiento original de ninguno de los dos modelos ni si hubo RLHF o DPO (no aplica en superresolución).

## Capacidades

- Superresolución de imagen 4x con Real-ESRGAN x4plus sobre tiles de 128x128 px de entrada y salida de 512x512 px.
- Superresolución orientada a anime e ilustración con RealESRGAN_x4plus_anime_6B, más ligera (6 bloques).
- Superresolución de un solo paso con SeedVR2-3B, con factores de 2x a 4x y hasta aproximadamente 4 megapíxeles de salida.
- Restauración de detalle mediante VAE encoder/decoder en la NPU (tiles de 512 px).
- Ejecución acelerada en NPU Hexagon V69 (Snapdragon 8 Gen 1 / 8+ Gen 1) con contextos QNN HTP.
- Troceado con solapamientos mezclados gestionado por la app HexAnima para imágenes mayores que un tile.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un paquete de visión puro.

## Casos de uso

- Mejora de fotos en aplicaciones Android: la app HexAnima envía tiles de 128x128 px a `kup_photo_t128.bin` y recompone la imagen con solapamientos, aprovechando la NPU para no cargar la CPU.
- Restauración de ilustración y anime en móvil: `kup_anime_t128.bin` con solo 6 bloques reduce el coste por tile, adecuado para previsualizaciones rápidas en galerías.
- Ampliación de capturas y material gráfico hasta 4 MP: SeedVR2-3B permite 2x-4x en un solo paso, útil para preparar imágenes para impresión o pantallas de alta densidad.
- Integración en pipelines de edición fotográfica móvil: el VAE de SeedVR2 (encoder/decoder en fp16) puede reutilizarse para tareas de codificación/decodificación dentro de la app.
- Prototipado de despliegue QNN: los binarios y el manifiesto con sha256 sirven como referencia para validar conversiones PyTorch → ONNX → QNN en otros modelos.
- Investigación sobre aceleración en NPU móvil: comparar PSNR en dispositivo (44,7 dB y 37,1 dB) frente a referencias en CPU permite medir la pérdida por cuantización fp16/int8.
- Distribución de artefactos para apps Android concretas: el repo actúa como almacén de pesos listos para descargar en la app, evitando conversiones en el dispositivo.

## Benchmarks y rendimiento

| Metrica | Componente | Resultado |
|---|---|---|
| PSNR frente a PyTorch en dispositivo | Real-ESRGAN (x4plus y anime_6B) | 44,7 dB |
| PSNR del decoder frente a referencia CPU | SeedVR2-3B VAE decoder | 37,1 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son modelos de lenguaje. Tampoco se aportan cifras de latencia o throughput por tile.

## Requisitos de hardware

- NPU Hexagon V69 exclusivamente: Snapdragon 8 Gen 1 y 8+ Gen 1. Los binarios no funcionan en otras generaciones ni en GPU/CPU genéricas.
- Almacenamiento: 3,6 GB de repo; los contextos Real-ESRGAN ocupan 38,7 MB y 10,6 MB, y SeedVR2 ronda 3,3 GB.
- Memoria: no disponible en la información proporcionada; depende de la app y del tamaño de imagen.
- No cabe en GPU de escritorio (A100, H100, RTX 4090) ni en consumer GPU: son binarios QNN, no pesos portables.
- Despliegue: únicamente mediante la app HexAnima en Android; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexAnima upscale (este repo) | no disponible | tiles 128x128 px (Real-ESRGAN) y 512 px (VAE) | binarios QNN HTP v69 | BSD-3-Clause + Apache-2.0 | Hugging Face, solo NPU Hexagon V69 |
| Real-ESRGAN original (Xintao Wang) | ~16,7 M (x4plus) | imágenes completas | PyTorch `.pth` | BSD-3-Clause | GitHub, portable a GPU/CPU |
| SeedVR2-3B original (ByteDance) | 3B | imágenes de hasta varios MP | safetensors/PyTorch | Apache-2.0 | Hugging Face, GPU |
| Otros upscalers móviles (p. ej. ESRGAN lite) | variable | tiles variables | TFLite/NCNN | variable | depende del proyecto |

La comparativa con alternativas móviles concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware: solo ejecuta en Hexagon V69 (Snapdragon 8 Gen 1 / 8+ Gen 1); no es portable a otros SoC ni a escritorio.
- No son pesos generales: el autor indica explícitamente que no son ONNX ni PyTorch reutilizables.
- Entrada fija por tile en Real-ESRGAN (128x128 px); imágenes mayores requieren troceado con solapamientos, lo que puede introducir costuras si la app no los mezcla correctamente.
- Riesgo de artefactos y alucinación visual en superresolución: detalles inventados en texturas, texto o rostros, especialmente con factores altos.
- Sesgos heredados de los datasets de entrenamiento originales de Real-ESRGAN y SeedVR2 (no documentados aquí).
- Uso comercial sujeto a las licencias BSD-3-Clause (Real-ESRGAN, Copyright 2021 Xintao Wang) y Apache-2.0 (SeedVR2, Copyright ByteDance); las copias convertidas deben conservar avisos y atribución.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, repo actualizado por última vez en noviembre de 2026.
- No apto para tareas de texto, razonamiento ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ayanoby/hexanima-upscale
- App HexAnima: https://github.com/ayanoby/hexanima
- SeedVR2-3B original: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Licencia incluida en el repo: `LICENSE` (BSD-3-Clause) y `seedvr2/LICENSE` / `seedvr2/NOTICE` (Apache-2.0)
- Manifiesto de ficheros: `seedvr2/manifest.json`
