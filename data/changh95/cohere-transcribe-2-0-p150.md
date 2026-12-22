# changh95/cohere-transcribe-2.0-p150

## Resumen

`changh95/cohere-transcribe-2.0-p150` es un port nativo (bare-metal) en C++20 del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0`, adaptado para ejecutarse sobre una única tarjeta Tenstorrent Blackhole p150 (120 Tensix tiles, 8 canales GDDR6, 32 GiB). El modelo base es un encoder FastConformer de 48 capas con 2,15B parámetros, un decoder Transformer de 8 capas y cabezas de alineamiento de fronteras de palabra a resolución de 10 ms.

El port se distribuye como un binario estático de C++ de 2,2 MB con firmware RISC-V BRISC/TRISC embebido, sin dependencias de Python, PyTorch, `tt-metal` ni Docker en tiempo de ejecución. Expone un servidor HTTP compatible con la API de OpenAI (`/v1/audio/transcriptions`, `/v1/audio/align`, `/v1/models`, `/health`) y ofrece transcripción multilingüe en 14 idiomas con marcas de tiempo a nivel de palabra, exportación de subtítulos SRT/VTT y alineamiento forzado independiente del decoder.

Su relevancia radica en demostrar inferencia de un modelo ASR de 2,15B parámetros sobre aceleradores Tenstorrent con rendimiento de 18x–27x en tiempo real y paridad exacta carácter a carácter con la referencia PyTorch en el perfil `accurate` (28/28 clips oficiales), lo que lo convierte en una alternativa de despliegue edge de bajo consumo sin pila de software Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (48 capas) + decoder Transformer (8 capas) + cabezas de alineamiento (CTC en capa 8 y Conv1d dilatada en capa 24) |
| Parametros totales | 2,15B (modelo base `CohereLabs/cohere-transcribe-2.0`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio de longitud arbitraria mediante chunking por energia con `max_audio_clip_s = 35` y `overlap_chunk_s = 5`) |
| Tipos de cuantizacion | BFP8 (perfil `default`, 2 fases) + cabeza CTC BF16; BF16 completo (perfil `accurate`) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) + `auto` para identificación automática de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Imágenes de dispositivo locales de 8 canales (cache convertida desde el checkpoint upstream); checkpoint upstream de 4,3 GiB |
| Hardware objetivo | Tenstorrent Blackhole p150 (120 Tensix tiles, 32 GiB GDDR6) |
| Formato de distribución | Binario estático C++20 de 2,2 MB con firmware RISC-V embebido |
| Resolución de timestamps | 10 ms (palabra) y 80 ms (CTC) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura encoder-decoder típica de ASR moderno: un encoder FastConformer de 48 capas que procesa la señal de audio y un decoder Transformer de 8 capas que genera la transcripción. Sobre el encoder se añaden dos cabezas de alineamiento que permiten obtener marcas de tiempo de frontera de palabra sin una pasada adicional: una cabeza CTC en la capa 8 y una cabeza Conv1d dilatada en la capa 24, ambas con resolución de 10 ms. El port mantiene esta arquitectura íntegra y la ejecuta sobre los Tensix tiles del Blackhole p150 mediante firmware RISC-V BRISC/TRISC embebido en el binario.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El port en sí no reentrena el modelo: convierte el checkpoint upstream a imágenes de dispositivo locales (2,1–4,0 GiB según perfil) y ejecuta inferencia con dos perfiles de precisión. El perfil `default` usa BFP8 en dos fases con cabeza CTC en BF16 (2,13 GiB de DRAM, fidelidad de logits del decoder KL = 3,1e-7); el perfil `accurate` usa BF16 completo en las 48 capas del encoder, las 8 del decoder y las cabezas de alineamiento (3,98 GiB de DRAM, ~4% de sobrecoste de latencia). La innovación destacable es la captura de timestamps de 10 ms durante la única pasada del encoder, más un endpoint `/v1/audio/align` que realiza alineamiento forzado sin ejecutar el decoder.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Identificación automática de idioma (`auto` o parámetro omitido).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms (cabeza CTC capa 8 + Conv1d dilatada capa 24) y de 80 ms (solo CTC), capturadas en la misma pasada del encoder.
- Alineamiento forzado independiente del decoder mediante `/v1/audio/align`, con rendimiento de 33x en tiempo real.
- Exportación de subtítulos en formatos SRT y VTT, además de `json`, `verbose_json` y `text`.
- Dos estilos de transcripción: `verbatim` (por defecto) y `clean`.
- Procesamiento de audio de longitud arbitraria mediante chunking automático por puntos de silencio (audio > 30 s) con costura consciente del idioma y alineamiento de timestamps entre chunks.
- API HTTP compatible con OpenAI: `/v1/audio/transcriptions` (multipart/form-data y JSON con `audio_base64`), `/v1/audio/align`, `/v1/models` y `/health`.
- Decodificación nativa de WAV PCM/IEEE-float en C++20; soporte de MP3, FLAC, OGG, M4A, Opus, WebM y MP4 mediante `ffmpeg` opcional en `PATH`.
- No se mencionan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR y alineamiento.

## Casos de uso

- **Subtitulado automático de vídeo y audio**: el modelo genera SRT/VTT con timestamps de 10 ms por palabra, adecuado para plataformas de vídeo, podcasts y archivos audiovisuales que requieren sincronización precisa de subtítulos sin post-procesado.
- **Transcripción de reuniones y llamadas multilingües**: con 14 idiomas y detección automática de idioma, puede procesar conversaciones mixtas o grabaciones de equipos distribuidos, usando el chunking automático para sesiones de más de 30 s.
- **Alineamiento forzado para datasets de voz**: el endpoint `/v1/audio/align` permite obtener timestamps de palabras sobre transcripciones ya existentes sin ejecutar el decoder, útil para construir corpus etiquetados o validar transcripciones en pipelines de datos.
- **Despliegue edge en hardware Tenstorrent**: el binario estático de 2,2 MB sin Python ni Docker se integra en entornos bare-metal con una Blackhole p150, reduciendo la superficie de ataque y las dependencias en producción.
- **Servicio de transcripción compatible con OpenAI**: al exponer `/v1/audio/transcriptions`, puede sustituir a la API de Whisper en aplicaciones existentes sin cambiar el cliente, manteniendo el formato `verbose_json` y los parámetros de granularidad de timestamps.
- **Procesamiento de archivos de audio largos**: el chunking por energía con solapamiento de 5 s y costura consciente del idioma permite transcribir grabaciones de duración arbitraria manteniendo coherencia entre segmentos.
- **Integración en pipelines de accesibilidad**: generación de transcripciones y subtítulos para contenido educativo o institucional en los 14 idiomas soportados, con modo `clean` para texto legible.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a la ejecución sobre una Tenstorrent Blackhole p150:

| Perfil | Precisión de pesos | DRAM del dispositivo | Carga en frío | Suite oficial 14 idiomas (28 clips) | RTFx agregado (ts 10 ms) |
|---|---|---|---|---|---|
| `default` | BFP8 (2 fases) + cabeza CTC BF16 | 2,13 GiB | ~4,5 s | 26 / 28 exactos | 18,5x (hasta 27,3x solo texto) |
| `accurate` | BF16 completo (2 fases) | 3,98 GiB | ~8,4 s | 28 / 28 exactos (100%) | 17,7x (hasta 25,9x solo texto) |

Ejemplo concreto en inglés (`media/demo_en.wav`, 10,02 s): 536 ms de transcripción con timestamps de 10 ms (18,7x RTFx) y 250 ms en alineamiento forzado (40,1x RTFx). El alineamiento forzado independiente alcanza 33x en tiempo real. La fidelidad del decoder en el perfil `default` se reporta con KL = 3,1e-7 y paridad de timestamps de 0,00 s frente a la referencia PyTorch.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER por idioma) en la información disponible; los únicos datos son la tasa de coincidencia exacta carácter a carácter sobre los 28 clips oficiales y las métricas de RTFx.

## Requisitos de hardware

- **Hardware obligatorio**: una Tenstorrent Blackhole p150 (120 Tensix tiles, 32 GiB GDDR6) accesible en `/dev/tenstorrent/0`. No es ejecutable en GPU convencional ni en CPU.
- **DRAM del dispositivo**: 2,13 GiB en perfil `default`; 3,98 GiB en perfil `accurate`.
- **Host**: Linux `x86_64` con AVX2 (`x86-64-v3`), `glibc >= 2.35` (Ubuntu 22.04+) y `tt-kmd >= 2.10.0`.
- **Memoria DMA**: se recomienda una hugepage libre de 1 GiB (`hugepagesz=1G hugepages=1`) para lectura DMA por PCIe; si no está disponible, el motor usa automáticamente un buffer DMA KMD de 4 MiB.
- **Disco y RAM**: ~10 GiB de disco libre (checkpoint upstream de 4,3 GiB + cache de imágenes de dispositivo de 2,1–4,0 GiB) y >= 8 GiB de RAM en el host.
- **Opciones de despliegue**: binario estático C++20 con servidor HTTP compatible con OpenAI (`run.sh --profile default --port 8000`); no requiere vLLM, llama.cpp, Ollama, TGI, Python, PyTorch, `tt-metal` ni Docker en tiempo de ejecución. `ffmpeg` es opcional para formatos de audio distintos de WAV.
- **Latencia y throughput**: carga en frío de ~4,5 s (`default`) y ~8,4 s (`accurate`); arranques posteriores ~5 s; throughput de 18,5x–27,3x en tiempo real (`default`) y 17,7x–25,9x (`accurate`); alineamiento forzado a 33x en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que la comparación se limita a características estructurales frente al modelo base upstream.

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Ejecución |
|---|---|---|---|---|---|
| `changh95/cohere-transcribe-2.0-p150` | 2,15B | Audio de longitud arbitraria (chunking > 30 s) | 14 + auto | Apache 2.0 | Blackhole p150, binario C++ estático |
| `CohereLabs/cohere-transcribe-2.0` | 2,15B | No disponible | 14 + auto (según port) | Apache 2.0 | Stack Python/PyTorch/`tt-metal` |
| Whisper large-v3 (referencia de categoría) | No disponible en la información | No disponible | No disponible | No disponible | GPU/CPU convencional |

No se han publicado comparativas de WER ni de latencia frente a Whisper u otros modelos ASR en la información disponible.

## Limitaciones y advertencias

- **Dependencia de hardware propietario**: solo funciona sobre Tenstorrent Blackhole p150; no hay ruta de ejecución en GPU NVIDIA/AMD ni en CPU.
- **Requisitos de host estrictos**: Linux x86_64 con AVX2, `glibc >= 2.35` y `tt-kmd >= 2.10.0`; no hay soporte para Windows, macOS ni arquitecturas ARM.
- **Cobertura lingüística limitada a 14 idiomas**: no se documenta comportamiento fuera de esos idiomas ni calidad por idioma (no hay WER publicado).
- **Riesgo de alucinación en ASR**: no se han publicado métricas de WER ni tasas de inserción de texto en silencios o audio ruidoso; en producción conviene validar con muestras propias.
- **Sesgos**: no se documentan sesgos conocidos del modelo base ni del port en la información disponible.
- **Formatos de audio**: solo WAV PCM/IEEE-float se decodifica de forma nativa; el resto de contenedores requiere `ffmpeg` instalado en `PATH` o pasado con `--ffmpeg PATH`.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` y de los datasets de demo (FLEURS, CC BY 4.0) si se redistribuyen.
- **Repo sin métricas de comunidad**: 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente (creado el 2026-12-21) y no hay evidencia de uso en producción.
- **Paridad exacta condicionada al perfil**: el 100% de coincidencia carácter a carácter (28/28) solo se alcanza con el perfil `accurate`; el perfil `default` obtiene 26/28.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/cohere-transcribe-2.0-p150
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Documentación de serving (referenciada en la model card): `SERVING.md` dentro del repositorio
- Ejemplo de salida JSON (referenciado): `media/demo_p150.json` dentro del repositorio
- Atribución de datos de demo (referenciada): `media/ATTRIBUTION.md` dentro del repositorio
- Cliente de ejemplo (referenciado): `examples/quickstart.py` dentro del repositorio
