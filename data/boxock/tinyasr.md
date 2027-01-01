# boxock/TinyASR

## Resumen
TinyASR es una coleccion de modelos y libreria de reconocimiento automatico del habla (ASR) multilingue, distribuida en un repositorio de Hugging Face gestionado por el usuario boxock como copia de seguridad del proyecto original TelegramMessenger/TinyASR. Incluye 38 paquetes de idiomas en modelos cuantizados en INT4 con arquitectura Zipformer y checkpoints en float32, cubriendo 75 idiomas y variantes de escritura. Cada modelo cuantizado ocupa entre 30 y 38 MiB comprimido y unos 100 MiB en RAM, lo que lo hace apto para inferencia en dispositivos moviles, escritorio y navegador mediante WebAssembly.

El modelo resuelve el problema de la transcripcion de voz multilingue de baja latencia y bajo consumo en entornos con recursos limitados, ofreciendo modo streaming con actualizaciones en tiempo real de la frase abierta y una segunda pasada de mayor precision sobre el contexto completo. Incorpora funcionalidades listas para produccion como puntuacion, mayusculas, marcas de tiempo por palabra, segmentacion automatica de parrafos en textos largos, deteccion de actividad de voz (Silero VAD) y deteccion de idioma hablado mediante un modelo auxiliar (tinylid) que cubre 78 idiomas.

El proyecto es relevante ahora por su enfoque en inferencia en el dispositivo con una huella muy reducida y su soporte de aceleracion SIMD en ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128), lo que permite desplegar ASR multilingue sin dependencias externas ni servidores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (variantes Zapformer) con cuantizacion INT4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (modelos de runtime); checkpoints en float32 |
| Idiomas soportados | 75 idiomas y variantes de escritura (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32 en checkpoints), .tzf.gz (modelos de runtime cuantizados) |

## Arquitectura y entrenamiento
TinyASR emplea modelos Zipformer, una variante de arquitectura de codificacion de audio orientada a ASR, con cuantizacion INT4 en los modelos de runtime. Se distribuyen 40 checkpoints en float32: 30 checkpoints originales de entrenamiento/master como `model.safetensors` y 10 checkpoints de runtime descomprimidos como `model.dequantized.safetensors`, junto con `config.json`, `tokens.json`, tokenizadores SentencePiece recuperados y un manifiesto en `checkpoints/manifest.json`. El repositorio incluye scripts de entrenamiento que cubren preparacion de datos, entrenamiento de tokenizador, entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints, entrenamiento con soporte de cuantizacion (QAT) y exportacion a `.tzf.gz`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. Las caracteristicas tecnicas destacadas documentadas son la inferencia en streaming con actualizaciones en tiempo real de la frase abierta y una segunda pasada de mayor precision sobre grabaciones completas, junto con kernels SIMD optimizados para ARM, x86_64 y WebAssembly, y un modelo auxiliar `tinylid` de identificacion de idioma hablado (78 idiomas, encoder de Whisper-tiny en 4 bits, ~4 MiB) que solo procesa el habla detectada por Silero VAD.

## Capacidades
- Reconocimiento automatico del habla multilingue en 75 idiomas y variantes de escritura.
- Modo streaming con actualizaciones en tiempo real de la frase en curso.
- Segunda pasada de mayor precision sobre grabaciones completas.
- Puntuacion, mayusculas y marcas de tiempo por palabra.
- Segmentacion automatica de parrafos en textos largos (>300 caracteres) mediante `tinypar` (700 KB).
- Deteccion de actividad de voz integrada (Silero VAD) y deteccion de fin de turno.
- Identificacion de idioma hablado mediante `tinylid` (78 idiomas, ~4 MiB).
- Inferencia en dispositivo sin dependencias externas, con SIMD para ARM, x86_64 y WebAssembly.
- Soporte de aceleracion en movil (Samsung Galaxy Z Fold7) y en navegador (Chrome/WASM).
- Ajuste fino y entrenamiento desde checkpoints float32 mediante scripts incluidos.
- Exportacion de modelos a formato de runtime `.tzf.gz` tras cuantizacion con QAT.

## Casos de uso
- Transcripcion en movil: integracion de la libreria Rust con APIs C en aplicaciones Android/iOS para dictado offline y transcripcion de notas de voz, con modelos de 30-38 MiB y ~100 MiB en RAM que caben en memoria de dispositivo sin conexion.
- Transcripcion en navegador: uso del build WebAssembly con SIMD128 en Chrome (~60 veces tiempo real en M5 Pro con 4 hilos) para transcripcion en cliente sin enviar audio a servidores.
- Subtitulado y actas en tiempo real: modo streaming con actualizaciones de la frase abierta y marcas de tiempo por palabra para generacion de subtitulos o actas de reuniones multilingues.
- Atencion al cliente y centros de llamadas: deteccion de fin de turno con Silero VAD y segmentacion de parrafos para transcribir conversaciones largas y alimentar sistemas de analitica o agentes conversacionales.
- Identificacion de idioma y enrutamiento: combinacion de `tinylid` (78 idiomas) con el ASR para detectar el idioma hablado y seleccionar automaticamente el paquete de idioma correspondiente.
- Capacidades de busqueda y accesibilidad: transcripcion offline de audio en aplicaciones de accesibilidad, con puntuacion y mayusculas listas para mostrar o indexar.
- Integracion en pipelines de audio en servidores con recursos limitados: modelos INT4 con inferencia multihilo en CPU x86_64 con AVX-VNNI o AVX-512 VNNI para procesamiento por lotes sin GPU.
- Ajuste fino para dominios especificos: uso de los checkpoints float32 en `checkpoints/float32` y scripts en `train/` para adaptar el modelo a vocabulario especializado.

## Benchmarks y rendimiento
Se han publicado resultados parciales en la model card. La tabla muestra WER / CER en FLEURS y Common Voice 17 para el modelo de 31.9 MiB, comparado con MLKit, Apple Speech y Apple Dict:

| Tamano | Idioma | Dataset | tinyasr (WER / CER) | MLKit (WER / CER) | Apple Speech (WER / CER) | Apple Dict (WER / CER) |
|---|---|---|---|---|---|---|
| 31.9 MiB | Ingles | FLEURS | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 |
| 31.9 MiB | Ingles | Common Voice 17 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | FLEURS | 5.1 / 1.4 | 11.6 / 3.4 | no disponible en el fragmento | no disponible en el fragmento |

El resto de resultados del benchmark completo esta disponible en https://dkaraush.github.io/tinyasr/benchmark.html, pero no se incluye en la informacion proporcionada. Rendimiento de inferencia documentado: ~39 veces tiempo real en Samsung Galaxy Z Fold7, ~120 veces tiempo real en Apple Silicon (M5 Pro, 4 hilos) y ~60 veces tiempo real en Chrome (M5 Pro, 4 hilos) en modo de segunda pasada con contexto completo (`beam=4`).

## Requisitos de hardware
- VRAM/modelo: los modelos de runtime cuantizados en INT4 ocupan 30-38 MiB cada uno; el consumo en RAM es de ~100 MiB por modelo. No se especifica VRAM para inferencia (la libreria es de CPU con SIMD; no se documenta soporte de GPU).
- GPU recomendadas: no se documentan GPU; la inferencia esta optimizada para CPU en ARM (i8mm, dotprod, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).
- Compatibilidad con hardware consumer: si, cabe en moviles modernos (Samsung Galaxy Z Fold7), Apple Silicon (M5 Pro) y en navegador mediante WebAssembly; tambien en CPU x86_64 consumer con AVX2 o superior.
- Opciones de despliegue: libreria Rust con C API (build desde github.com/dkaraush/tinyasr con `--features c-api`); modelos distribuidos en `.tzf.gz` para runtime; checkpoints float32 en safetensors para entrenamiento o ajuste fino; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~39 veces tiempo real en Samsung Galaxy Z Fold7; ~120 veces tiempo real en Apple Silicon M5 Pro con 4 hilos; ~60 veces tiempo real en Chrome con M5 Pro y 4 hilos, en modo segunda pasada con `beam=4`.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR | 30-38 MiB (INT4) | 75 | no disponible | apache-2.0 | Hugging Face (copia boxock; original TelegramMessenger/TinyASR) |
| MLKit | no disponible | no disponible | no disponible | propietaria | SDK de Google |
| Apple Speech | no disponible | no disponible | no disponible | propietaria | Frameworks de Apple |
| Apple Dict | no disponible | no disponible | no disponible | propietaria | Frameworks de Apple |

En FLEURS en ingles, TinyASR (7.8 / 3.4) supera a MLKit (11.6 / 5.6) y queda cerca de Apple Speech (7.4 / 3.2); en Common Voice 17 en ingles, TinyASR (13.5 / 6.6) obtiene mejor resultado que MLKit (22.3 / 12.9) y Apple Dict (20.4 / 11.7), pero peor que Apple Speech (11.7 / 5.8). En FLEURS en ruso, TinyASR (5.1 / 1.4) supera a MLKit (11.6 / 3.4). No se dispone de datos comparativos de otros modelos abiertos equivalentes.

## Limitaciones y advertencias
- La model card indica que esta ficha corresponde a una copia de seguridad del proyecto original TelegramMessenger/TinyASR; el mantenimiento real depende del autor original.
- No se documentan sesgos conocidos ni limitaciones linguisticas especificas por idioma.
- No se especifica la tasa de alucinacion esperada en ASR ni el comportamiento en audio ruidoso o con acentos no representados.
- No se dispone de informacion sobre el tamano de contexto en terminos de duracion de audio ni sobre el limite maximo de segmento procesable.
- La licencia apache-2.0 permite uso comercial, pero el autor original no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en produccion regulado.
- La inferencia se documenta en CPU con SIMD; no se mencionan kernels para GPU, lo que puede limitar escenarios de alto throughput en servidores con aceleradores.
- El repositorio es grande (11.4 GB) por incluir checkpoints float32, mientras que los modelos de runtime cuantizados son ligeros; es necesario descargar los archivos concretos.
- No se documenta la cobertura por idioma de forma homogenea (38 paquetes de runtime frente a 75 idiomas declarados), por lo que algunos idiomas pueden tener menos recursos o precision.

## Enlaces
- Hugging Face: https://huggingface.co/boxock/TinyASR
- Hugging Face original: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en vivo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Sitio del autor de la copia: https://boxock.com
