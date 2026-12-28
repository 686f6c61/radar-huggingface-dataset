# HoppouAI/Runo-Models

## Resumen

Runo-Models es un repositorio de modelos en formato GGUF publicados por HoppouAI que reúne todo el conjunto de pesos necesario para ejecutar Runo, su cadena de generación musical, y su motor de inferencia runo.cpp. Incluye dos pilas principales de texto-a-música: ACE Music v1 Flash (planificación de canción, escritura de partitura, tokens musicales y renderizado) y YuE2, así como los modelos auxiliares de escucha (transcripción a partitura, tokenizadores de audio, alineador de letras), separadores de pistas y varios fine tunes de ACE-Step 1.5 XL propios.

El repositorio no es un modelo único sino una colección curada de conversiones a GGUF con una disposición de carpetas que coincide con la carpeta `models` de Runo. El grueso de los pesos corresponde a Flash (compositor LM en 16, 8 y 4 bits, DiT de 5,9 GB y decoder de 0,7 GB), YuE2 (3B y 4,6B en Q8_0 con VAE) y los XL de ACE-Step 1.5 (5,3 GB cada uno en Q8_0). El tamaño total del repo es de 117,7 GB.

Su relevancia actual es práctica: centraliza modelos que, según el autor, nadie más aloja en este formato y con este layout de tensores, de modo que un único `hf download` prepara un entorno de generación musical local completo con cuantización GGUF, ejecutable sobre CPU o GPU según la variante elegida. No obstante, la licencia es mixta y debe revisarse componente a componente antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: compositor LM tipo transformer (Flash, ACE-Step XL), DiT de renderizado, decoder de audio, VAE; Y salientes (YuE2 3B / FTW 4,6B y tokenizadores de audio). No se detalla la arquitectura interna de cada componente. |
| Parametros totales | No disponible. El autor indica el tamaño de cada archivo (p. ej. compositor Flash de 4,1 GB en 16 bits, YuE2 3B y FTW 4,6B en Q8_0), pero no el recuento de parámetros de cada componente. |
| Parametros activos | No disponible (no se declara que ningún componente sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compositor Flash: 16 bits (`lm.gguf`, 4,1 GB), Q8_0 (`lm-Q8_0.gguf`, 2,3 GB), Q4_K_M (`lm-Q4_K_M.gguf`, 1,6 GB); variantes King Balance y King Diverse en los tres formatos; drafter en Q8_0; YuE2 y YuE2-FTW en Q8_0; VAE y modelos de escucha en F16; ACE-Step XL en Q8_0; separadores de pistas en F16. |
| Idiomas soportados | No disponible. El repositorio se orienta a letra cantada y texto musical; no se enumeran idiomas. |
| Licencia | Mixta (`license: other`, `license_name: mixed`). Incluye componentes Apache-2.0 (AceSpecEncoderV2) y pesos de terceros con licencias propias; debe verificarse cada componente. |
| Formato de pesos | GGUF (principal), con un LoRA aparte en safetensors (`audiotok-lora.safetensors`) |

## Arquitectura y entrenamiento

El repositorio agrupa varias arquitecturas especializadas en generar música. ACE Music v1 Flash se descompone en un compositor de tipo modelo de lenguaje (`lm.gguf`) que planifica la canción, escribe la partitura y produce tokens musicales, un DiT (`dit.gguf`, 5,9 GB) que renderiza esos tokens en latentes y un decoder (`decoder.gguf`, 0,7 GB) que convierte latentes en audio. Se incluye un drafter Q8_0 (1,2 GB) para decodificación especulativa del compositor y un codificador de latentes MS2 (`encoder-ms2.gguf`) que permite usar canciones reales como referencia para versiones y covers, más un codificador antiguo AceSpecEncoderV2 (`encoder.gguf`). Un LoRA (`audiotok-lora.safetensors`) y su proyector (`audiotok-proj.gguf`) permiten al compositor "escuchar" audio, y existen compositores con este complemento fusionado.

YuE2 se presenta como un modelo que escribe una guía de canción (lead sheet) y la canta: hay una variante de 3B y un fine tune mayor, FTW de 4,6B, ambos en Q8_0, acompañados de VAE (`yue2-vae-f16.gguf`) y una versión legacy. Los modelos de escucha en `common/` incluyen SheetSage2 y SheetSage2-Refined (transcripción a partitura, 1,4 GB cada uno), tres tokenizadores de audio (MERT estándar, Wannabe V3 y Flash, entre 0,9 y 1,2 GB) y un alineador de letras CTC (`lyrics-ctc-f16.gguf`). Los separadores de pistas son BS-RoFormer en varias variantes (voces/instrumental, karaoke, 6 pistas, dereverb y MVSEP mega). En la raíz se distribuyen cuatro fine tunes XL de ACE-Step 1.5 (HoppouAI Fast V1, HoppouAI V1, HoppouAI V2 y Turbo Studio), todos en Q8_0 de 5,3 GB.

No se ofrecen datos sobre el volumen de entrenamiento, la composición de datasets, ni sobre RLHF o DPO. El autor sí advierte una restricción técnica importante: estos GGUF están convertidos para runo.cpp y usan un layout de tensores distinto del de otras compilaciones GGUF de YuE2 y Flash, por lo que no son intercambiables. Los modelos estándar de ACE-Step 1.5 (turbo, sft, base, XL, compositores, codificador de texto y VAE) no se copian aquí y provienen de Serveurperso/ACE-Step-1.5-GGUF.

## Capacidades

- Generación de música a partir de texto: planificación de canción, partitura y renderizado a audio mediante la pila Flash.
- Generación de música cantada con letra mediante YuE2 y su fine tune FTW de 4,6B.
- Covers y referencias a partir de una canción real, usando el codificador de latentes MS2.
- Comprensión de audio: transcripción de canciones a partitura (SheetSage2 / SheetSage2-Refined) y tokenización de audio (MERT estándar, Wannabe V3 y Flash).
- Alineación de letras para letras sincronizadas (`lyrics-ctc-f16.gguf`).
- Separación de pistas: voces/instrumental, karaoke, 6 stems, eliminación de reverberación y separación mega MVSEP.
- Filtrado opcional de siseo (`hissyfilter.gguf`) sobre canciones terminadas.
- Compositores alternativos seleccionables: King Balance y King Diverse, en 16, 8 y 4 bits.
- Decodificación especulativa mediante un modelo drafter Q8_0 para acelerar la composición.
- Adaptación del compositor para "escuchar" audio (LoRA audiotok y variantes fusionadas).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni agentes.

## Casos de uso

- Generación musical local sin servicios en la nube: la pila Flash completa (compositor + DiT + decoder, unos 6,7 GB en 16 bits o unos 4,9 GB con compositor en 4 bits) permite crear canciones desde una descripción de texto en un equipo de escritorio; es adecuado porque formato GGUF y runo.cpp están pensados para inferencia local.
- Creación de covers y estilos a partir de audio existente: el codificador MS2 convierte una canción real en latentes de Flash que sirven de referencia; resulta útil para estudiar variaciones de género o reorquestar piezas propias.
- Producción de canciones cantadas con letra: YuE2 (3B, 3,8 GB en Q8_0) o FTW (4,6B, 4,9 GB en Q8_0) escriben la guía y la cantan; encaja en proyectos que necesitan voces generadas sin paneles de control propietarios.
- Transcripción automática de canciones a partitura: SheetSage2-Refined (1,4 GB, F16, usado por defecto según el autor) permite archivar partituras de un catálogo musical o generar material de estudio.
- Creación de letras sincronizadas para karaoke: combinación de `lyrics-ctc-f16.gguf` con la separación de karaoke (`bs-roformer-karaoke-becruily-F16.gguf`, 0,10 GB) para aislar la voz principal y temporizar cada línea.
- Remezcla y postproducción con separación de pistas: los BS-RoFormer de 6 stems (0,35 GB) y MVSEP mega (1,4 GB) permiten extraer batería, bajo, voz y otros elementos para reequilibrar una mezcla.
- Ajuste del control compositivo: elegir entre los compositores King Balance y King Diverse (cada uno en 16, 8 y 4 bits) o los fine tunes XL de ACE-Step 1.5 (HoppouAI Fast V1, V1, V2 y Turbo Studio, 5,3 GB cada uno) para variar el balance o la diversidad creativa de las salidas.
- Limpieza rápida de salidas: aplicar `hissyfilter.gguf` sobre canciones generadas o grabadas para reducir ruido de fondo antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

Los requisitos se estiman a partir de los tamaños de archivo declarados, no de recuentos de parámetros; el autor no publica VRAM ni latencias.

- Pila Flash mínima recomendada: compositor Q4_K_M (1,6 GB) + DiT (5,9 GB) + decoder (0,7 GB) ≈ 8,2 GB de pesos; con cuantizaciones y buffers intermedias conviene reservar entre 9 y 10 GB de memoria. Con compositor en 16 bits (4,1 GB) la suma de pesos ronda los 10,7 GB.
- Opciones de compositor más ligeras: `lm-Q8_0.gguf` (2,3 GB) o `lm-Q4_K_M.gguf` (1,6 GB); las variantes King Balance y King Diverse tienen los mismos tamaños.
- Aceleración opcional: `drafter-Q8_0.gguf` añade 1,2 GB y sirve para decodificación especulativa.
- Extras de Flash: `encoder-ms2.gguf` (0,08 GB), `encoder.gguf` (0,19 GB), `translator.gguf` (0,09 GB), LoRA de audio (0,13 GB) + proyector (0,03 GB), o los compositores fusionados `lm-audiotok` (4,1 GB en 16 bits o 2,3 GB en Q8_0).
- YuE2: 3,8 GB (3B Q8_0) o 4,9 GB (FTW 4,6B Q8_0) más el VAE de 0,27 GB.
- Modelos de escucha compartidos: SheetSage2 / SheetSage2-Refined de 1,4 GB cada uno, tokenizadores de 0,9 a 1,2 GB y alineador de letras de 1,2 GB.
- ACE-Step XL: 5,3 GB por fine tune en Q8_0; se puede cargar uno a la vez.
- Separadores de pistas: entre 0,10 GB (karaoke y dereverb) y 1,4 GB (MVSEP mega).
- Descarga completa del repositorio: 117,7 GB, por lo que se recomienda descargar solo las carpetas o archivos necesarios con `--include`.
- GPU recomendadas: no disponibles, el autor no las especifica. Por tamaño, una GPU de 16 GB como la RTX 4090 permite cargar la pila Flash completa en 16 bits o Q8_0; GPUs de 8 a 12 GB obligan a compositor en 4 bits y comparten memoria con el DiT. Las variantes de 20 a 40 GB permiten mantener cargados a la vez la pila Flash y un modelo de escucha.
- Opciones de despliegue: el formato está diseñado para runo.cpp (motor propio del autor) y la aplicación Runo; la compatibilidad con llama.cpp, vLLM, Ollama o TGI no está documentada y el autor advierte que otros GGUF de YuE2 y Flash usan un layout de tensores diferente, por lo que no son intercambiables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Runo-Models (Flash + YuE2 + ACE-Step XL) | Serveurperso/ACE-Step-1.5-GGUF | Modelos de música propietarios en la nube (p. ej. ACE Music v1 Flash servido por API) | YuE2 estándar (GGUF fuera de runo.cpp) |
|---|---|---|---|---|
| Qué aporta | Conjunto curado de pesos GGUF para runo.cpp y Runo, con escucha, separadores y fine tunes propios | Conversiones GGUF de ACE-Step 1.5 turbo, sft, base, XL, compositores, codificador de texto y VAE | No requiere hardware propio; acceso por API | Pesos de YuE2 en otros layouts GGUF |
| Formato | GGUF; un LoRA aparte en safetensors | GGUF | No aplica (servicio) | GGUF |
| Tamaños | Compositores de 1,6 a 4,1 GB; DiT 5,9 GB; decoder 0,7 GB; YuE2 de 3,8 a 4,9 GB; XL 5,3 GB | No disponible en esta ficha | No aplica | Según compilación; no compatible con runo.cpp |
| Licencia | Mixta; revisar componente a componente | No disponible en esta ficha | Comercial propietaria | Según autor original |
| Ejecución local | Sí, con runo.cpp / Runo | Sí, en motores compatibles con esos GGUF | No | Sí, en motores compatibles con su layout |
| Intercambiabilidad | No con otras compilaciones GGUF de YuE2 y Flash (layout de tensores distinto) | No con runo.cpp | No | No con runo.cpp |

Comparativa adicional: los fine tunes XL de HoppouAI (Fast V1, V1 y V2) conviven en la raíz con el XL Turbo Studio; todos ocupan 5,3 GB en Q8_0, por lo que la elección depende de preferencias cualitativas no documentadas en el repositorio.

## Limitaciones y advertencias

- Licencia mixta: el campo es `license: other` con `license_name: mixed`; cada componente conserva su licencia original (por ejemplo, AceSpecEncoderV2 es Apache-2.0, y King Balance procede de longyu1315). Es obligatorio verificar los términos comerciales de cada archivo antes de usarlo en producción.
- Restricción de motor: los GGUF están convertidos para runo.cpp y llevan un layout de tensores propio. Otras compilaciones GGUF de YuE2 y Flash no cargarán en runo.cpp, y estos archivos no cargarán en esos motores. No hay soporte documentado para llama.cpp, vLLM u Ollama.
- Repositorio de gran volumen (117,7 GB): descargar todo el conjunto puede no ser viable; conviene seleccionar carpetas concretas.
- Dependencias ausentes: los modelos estándar de ACE-Step 1.5 (turbo, sft, base, XL, compositores, codificador de texto y VAE) no están incluidos y deben obtenerse de Serveurperso/ACE-Step-1.5-GGUF.
- Comportamiento variable del LoRA de audio: el autor indica que en configuraciones de 4 bits el adaptador puede leerse mal y recomienda usar `lm-audiotok-Q8_0.gguf`, lo que implica un consumo de memoria mayor.
- Sin datos de idiomas, longitud de contexto, benchmarks ni parámetros: la evaluación cuantitativa del rendimiento y de los sesgos no está disponible y debe realizarse con pruebas propias.
- Riesgo de alucinación y calidad subjetiva: al no haber benchmarks ni evaluación publicada, la fidelidad de la música, la calidad de la letra y la estabilidad de las transcripciones no pueden garantizarse sin validación empírica.
- Modelos de escucha y separadores: provienen de terceros (SheetSage, MERT y BS-RoFormer) y sus licencias no se describen en detalle; aplican las mismas precauciones.
- El repositorio mezcla pesos de tamaño y función muy distintos; cargar simultáneamente varios modelos de escucha y la pila Flash puede agotar la memoria de una GPU doméstica.
- No se documenta tool calling, agentes, visión ni razonamiento, por lo que no debe esperarse nada fuera del dominio de audio y música.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HoppouAI/Runo-Models
- Proyecto Runo: https://github.com/HoppouAI/Runo
- Motor runo.cpp: https://github.com/HoppouAI/runo.cpp
- ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Conversiones GGUF de ACE-Step 1.5 (Serveurperso): https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- ACE Music v1 Flash (producto original): https://acemusic.ai
- ACE-Music-V1-Flash-utils (AceSpecEncoderV2, romananderson): https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- ACE-Music-v1-Flash-MS2-Latent-Encoder (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
- ACE-Music-v1-Flash-hissyfilter (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- king-balance-preview (longyu1315): https://huggingface.co/longyu1315/king-balance-preview
