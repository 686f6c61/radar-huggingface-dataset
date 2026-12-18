# HoppouAI/Runo-Models

## Resumen

Runo-Models es un repositorio de pesos en formato GGUF mantenido por HoppouAI que reúne los ficheros que necesita el motor de inferencia runo.cpp para generación y procesamiento de música. No es un modelo único, sino una colección curada de conversiones y checkpoints: modelos ACE-Step 1.5 XL, YuE2 3B y FTW 4.6B, el modelo ACE Music v1 Flash y sus componentes auxiliares (codificadores de audio, alineador de letras, separadores de stems BS-RoFormer, transcriptores SheetSage2 y tokenizadores MERT).

Su relevancia práctica es de infraestructura: el diseño de carpetas replica la carpeta `models` de Runo, de modo que una sola descarga deja el entorno completo y funcional. El repo ocupa 117,7 GB y agrupa pesos con licencias heterogéneas (la licencia declarada es "mixed"), por lo que cada componente conserva las condiciones de su modelo original.

La información pública disponible no incluye detalles de arquitectura por componente, número de parámetros de la mayoría de ficheros ni resultados de benchmarks. Esta ficha documenta lo que el autor declara explícitamente y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de modelos: DiT, LM compositor derivado de Qwen3.5-2B-Base, codificadores de audio, separadores BS-RoFormer, transcriptores SheetSage2) |
| Parametros totales | No disponible (se citan YuE2 3B y FTW 4.6B; el resto sin especificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en 16, 8 y 4 bits (compositores de Flash); f16 en el alineador de letras; resto sin especificar |
| Idiomas soportados | No disponible |
| Licencia | Mixta ("mixed"): ACE Music v1 Flash Community License, CC BY-NC 4.0 (YuE2, SheetSage2), MIT (alineador), Apache-2.0 en código de componentes de mcnameface |
| Formato de pesos | GGUF (layout específico para runo.cpp) |

## Arquitectura y entrenamiento

El repositorio no describe un entrenamiento propio, sino conversiones a GGUF de modelos de terceros para el motor runo.cpp. Los bloques principales son: ACE-Step 1.5 XL en variantes HoppouAI Fast V1, HoppouAI V1, HoppouAI V2 y Turbo Studio, junto con cinco modelos BS-RoFormer para separación de stems (vocals, karaoke, 6 stem, dereverb, mega); YuE2 3B y FTW 4.6B con sus VAE estándar y legacy; y la familia Flash, que incluye un DiT, decoder, codificador de audio AceSpecEncoderV2, traductor, drafter, compositor en 16/8/4 bits, un add-on para que el compositor lea audio, un codificador latente MS2 y un filtro de siseo. El compositor de Flash deriva de Qwen3.5-2B-Base (Apache-2.0) y el autor indica que entrenó sobre él el compositor de tokens de audio y el proyector.

La carpeta `common/` agrupa modelos compartidos entre YuE2 y Flash: SheetSage2 y SheetSage2-Refined para transcribir canciones a partitura, tres tokenizadores de audio MERT (stock, Wannabe V3 y uno ajustado por el autor para Flash) y un alineador de letras basado en w2v-bert-2.0-music-lyrics-ctc convertido a GGUF f16. El autor advierte que estos GGUF usan un layout específico de runo.cpp y no son intercambiables con otras builds GGUF de YuE2 o Flash.

## Capacidades

- Generación de música a partir de texto mediante la familia ACE-Step 1.5 y ACE Music v1 Flash.
- Conversión de audio real a latentes de Flash mediante el codificador AceSpecEncoderV2 incluido.
- Composición con modelos alternativos: King Balance y King Diverse, post-entrenamientos de ACE Music v1 Flash disponibles en 16, 8 y 4 bits.
- Separación de stems con BS-RoFormer en cinco variantes (vocals, karaoke, 6 stem, dereverb, mega).
- Transcripción de canciones a partitura con SheetSage2 y SheetSage2-Refined.
- Tokenización de audio con MERT (tres variantes).
- Alineación temporal de letras para letras sincronizadas.
- Filtrado de siseo mediante el modelo Hissyfilter incluido.
- Traducción incluida en la carpeta Flash (`translator.gguf`, propio del autor).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento general.

## Casos de uso

- Generación musical local con runo.cpp: descargar el repo completo con `hf download HoppouAI/Runo-Models --local-dir models` deja la carpeta de modelos lista para producir canciones con ACE-Step XL o Flash sin depender de servicios en la nube.
- Separación de pistas para producción: los cinco modelos BS-RoFormer permiten extraer voces, karaoke, seis stems, eliminar reverberación o separar de forma agresiva según la necesidad de mezcla o remezcla.
- Transcripción a partitura: SheetSage2 y SheetSage2-Refined convierten una canción en notación, útil para análisis musicológico, educación o generación de partituras de referencia.
- Letras sincronizadas: el alineador CTC basado en w2v-bert-2.0 asigna marcas temporales a cada línea de letra, aplicable a reproductores con karaoke o subtítulos musicales.
- Audio a audio con Flash: el codificador de audio convierte una grabación real en latentes que el compositor de Flash puede usar como condición, habilitando variaciones, continuaciones o estilos derivados de una canción existente.
- Despliegue con restricciones de VRAM: los compositores en 8 y 4 bits de Flash y de King Balance/King Diverse permiten ejecutar el pipeline en equipos con menos memoria que las versiones de 16 bits.
- Limpieza de grabaciones: el filtro de siseo Hissyfilter puede aplicarse como paso previo a la generación o al análisis para reducir ruido de fondo en las entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 117,7 GB en disco, pero el autor no publica requisitos de memoria por componente y advierte que el tamaño del repo no debe usarse para inferir el tamaño de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la existencia de compositores en 8 y 4 bits sugiere que el autor contempla equipos con memoria limitada, pero no se especifican modelos de GPU.
- Opciones de despliegue: runo.cpp es el motor de destino. El repositorio declara `endpoints_compatible` como tag, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; de hecho, el autor advierte que otras builds GGUF de YuE2 y Flash no cargan en runo.cpp ni viceversa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Runo-Models (HoppouAI) | No disponible (YuE2 3B, FTW 4.6B citados) | No disponible | Sin benchmarks publicados | Mixta | GGUF para runo.cpp |
| ACE-Step 1.5 GGUF (Serveurperso) | No disponible | No disponible | No disponible | Según ACE-Step 1.5 | GGUF, fuente de los modelos stock |
| ACE Music v1 Flash (ACE-Music) | Compositor derivado de Qwen3.5-2B-Base | No disponible | No disponible | ACE Music v1 Flash Community License | Pesos originales en HF |
| YuE2 (m-a-p) | 3B | No disponible | No disponible | CC BY-NC 4.0 o similar | Pesos originales en HF |

La comparativa se limita a los modelos de origen citados por el autor; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Licencia mixta: cada componente mantiene la licencia de su origen. ACE Music v1 Flash exige mostrar "ACE Music" enlazado a https://acemusic.ai en cualquier salida mostrada a terceros, y un servicio alojado cuyo propósito principal sea la generación musical requiere una licencia separada de TimeDomain, Inc.
- YuE2, SheetSage2, los fine-tunes de YuE2 y el tokenizador ajustado para Flash son no comerciales (CC BY-NC 4.0 o similar), lo que impide su uso en productos comerciales.
- Los ficheros de `flash/` (salvo `encoder.gguf`, `encoder-ms2.gguf`, `hissyfilter.gguf`, `lm-king-balance*.gguf`, `lm-king-diverse*.gguf` y `translator.gguf`) son versiones modificadas de los pesos de ACE-Music/ACE-Music-V1-Flash, con compositores de 8 y 4 bits cuantizados y compositor de tokens de audio y proyector entrenados por el autor.
- Incompatibilidad de formato: estos GGUF no cargan en otras builds de YuE2 o Flash, y otras builds GGUF no cargan en runo.cpp.
- El repositorio no incluye los modelos stock de ACE-Step 1.5 (turbo, sft, base, XL, compositores, text encoder y VAE), que se descargan aparte desde Serveurperso/ACE-Step-1.5-GGUF.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto; al tratarse de modelos de audio, los riesgos típicos de modelos de lenguaje no son directamente aplicables, pero tampoco están evaluados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del tamaño del repo.
- La fecha de creación y actualización del repo (diciembre de 2026) y el copyright de 2026 de TimeDomain, Inc. aparecen tal cual en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HoppouAI/Runo-Models
- ACE-Step 1.5 (GitHub): https://github.com/ace-step/ACE-Step-1.5
- ACE-Step 1.5 GGUF (Serveurperso): https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- ACE Music: https://acemusic.ai
- ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- ACE-Music-V1-Flash-utils (romananderson): https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- ACE-Music-v1-Flash-MS2-Latent-Encoder (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
- ACE-Music-v1-Flash-hissyfilter (mcnameface): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- king-balance-preview (longyu1315): https://huggingface.co/longyu1315/king-balance-preview
- king-diverse-preview (longyu1315): https://huggingface.co/longyu1315/king-diverse-preview
- YuE2 (m-a-p): https://huggingface.co/m-a-p
- w2v-bert-2.0-music-lyrics-ctc (mrfakename): https://huggingface.co/mrfakename/w2v-bert-2.0-music-lyrics-ctc
