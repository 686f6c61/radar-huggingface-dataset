# aliemresenel/serce

## Resumen

Serçe es una suite de modelos de voz compacta y bilingüe (turco-inglés) desarrollada por aliemresenel, diseñada para ejecutarse localmente en CPU mediante un motor de inferencia en C11 llamado también Serçe (repositorio AliEmreSenel/serce). Incluye síntesis de voz (text-to-speech) con clonación de voz zero-shot a 24 kHz, un modelo TTS rápido solo en turco y un modelo de reconocimiento automático del habla (ASR) bilingüe destilado.

El modelo está orientado a entornos de borde: Raspberry Pi, dispositivos con CPU de escritorio y plataformas sin GPU. Los pesos más pequeños (TTS turco cuantizado) ocupan 3,9 MB, lo que permite ejecuciones locales con latencias bajas incluso en hardware modesto. El componente bilingüe suma además un router de idioma por carácter para gestionar el cambio de código en mitad de una frase (code-switching).

El lanzamiento es relevante porque demuestra que una suite ASR/TTS bilingüe funcional puede caber en decenas de megabytes y ejecutarse sobre CPU sin GPU dedicada. La puntuación UTMOS reportada para el TTS bilingüe en hablantes moderados es de 3,892 (EN: 4,281; TR: 3,471), con una similitud de hablante ECAPA de 0,744 en el conjunto `speakers-test`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS: generador flow-matching de ritmo, tono y mel + vocoder neural direct-mel Wavehax + router de idioma por carácter. ASR: Conformer/transducer destilado |
| Parámetros totales | TTS bilingüe: 2.899.702 (2.235.242 síntesis + 664.460 encoder de hablante, más router ligero); vocoder Wavehax: 389.025; ASR bilingüe: no disponible; TTS turco rápido: no disponible; `voice_clone.pt`: no disponible (bundle de 2,98 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de secuencia de voz; no se reporta longitud de contexto textual) |
| Tipos de cuantización | Mixta `SERCEW02`: FP32/FP16/`S8_COL`/`S6_COL` (modelo bilingüe) y FP32/`S6_COL` (ASR); TTS turco rápido: FP32/`S8_COL`/`S6_COL` |
| Idiomas soportados | Turco (tr) e inglés (en), con code-switching en mitad de frase en el TTS bilingüe |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `serce.weights` / `serce-asr.weights` (`SERCEW01`, tensores FP32), `serce-q.weights` / `serce-asr-q.weights` (`SERCEW02`, cuantizados mixtos), `tr/serce-tr.weights` y `tr/serce-tr-q.weights`; `voice_clone.pt` (PyTorch, `weights_only=True`); voces en `.bin` (124 KB); `lexicon.tsv` (1,96 MB, derivado de CMUdict); `manifest.json` con grupos de ficheros y SHA-256 |

## Arquitectura y entrenamiento

El TTS bilingüe utiliza un generador de tipo flow-matching que predice ritmo, tono y representaciones mel a partir del texto, seguido de un vocoder neural direct-mel Wavehax con 389.025 parámetros que convierte la representación mel en audio a 24 kHz. El sistema incorpora un router de idioma a nivel de carácter para decidir, en frases que mezclan turco e inglés, qué vocabulario y qué reglas de pronunciación aplicar; ese router y la totalidad de los tensores (472 en FP32) están empaquetados en el formato propietario `SERCEW01`.

El ASR bilingüe es un Conformer/transducer destilado con vocabulario BPE de 512 tokens (en reposo a 16 kHz). El bundle de clonación `voice_clone.pt` contiene un `SpeakerEncoder`, un `VoiceAdapter` y un `ReferenceEncoder` que convierten unos segundos de audio en un fichero `.bin` de 124 KB (vector de hablante de 256 dimensiones más 321 × 96 dimensiones de tokens de referencia). No consta información pública sobre número de horas de audio de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (TTS) a 24 kHz en turco e inglés, con soporte de code-switching en mitad de frase (p. ej. "Bu akşamki meeting'i kaçırdım ama the slides look great").
- Clonación de voz zero-shot: registro de una voz a partir de 5-10 segundos de audio limpio, que se materializa en un fichero `.bin` de 124 KB reutilizable por el motor C.
- Voces incorporadas: cuatro voces bilingües por defecto (`woman-1`, `woman-2`, `woman-3`, `man-1`, 124 KB cada una), más once voces en el modelo rápido turco (`woman-1`..`woman-6`, `man-1`..`man-5`).
- Reconocimiento automático del habla (ASR) bilingüe TR+EN a 16 kHz con vocabulario BPE-512.
- Modelo TTS turco rápido (7,6 MB FP32 / 3,9 MB cuantizado) con 11 voces propias para uso de baja latencia.
- Cuantización mixta que reduce el tamaño unas 2,6 veces y aporta 1,3-1,7 veces más velocidad con una deriva de envolvente espectral de 0,39-0,56 dB.
- Motor C11 embebido sin dependencias pesadas: compilación con CMake, descarga automática de pesos desde Hugging Face a través de `manifest.json`.
- Compatibilidad con ARMv6 (`SMLAD`), ARMv7 (NEON) y ARM64, orientada a Raspberry Pi.
- No se mencionan capacidades de razonamiento textual, código, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Asistentes por voz en dispositivos embebidos (Raspberry Pi, terminales IoT): el motor C11 sin GPU permite síntesis y reconocimiento íntegros en local, con pesos de 3,9-7,0 MB y soporte ARMv6/ARMv7/ARM64, lo que reduce la dependencia de la nube y la latencia de red.
- Atención al cliente telefónica bilingüe TR/EN: el soporte de code-switching en mitad de frase permite reproducir text-to-speech con marcas o términos técnicos en inglés dentro de una frase en turco, escenario habitual en soporte técnico bilingüe.
- Accesibilidad (lectores de pantalla): el modelo TTS turco rápido (309× tiempo real FP32, 390× cuantizado en una sola línea de Ryzen 5 5600H) permite generar vocalizaciones rápidas en dispositivos de asistencia de bajo coste.
- Notebook para investigación sobre code-switching: el benchmark RUEG (22 clips reales con cambio de código) y la métrica UTMOS/CER/ECAPA permiten utilizar Serçe como referencia reproducible, con todos los pesos en un repositorio de 0,1 GB.
- Transparencia y consentimiento en accesibilidad de hablante: la clonación de voz zero-shot con 5-10 s de audio y ficheros `.bin` de 124 KB facilita crear una voz personalizada para pacientes con disartria sin enviar muestras a terceros.
- Pruebas de reconocimiento del habla en entornos sin GPU: el ASR cuantizado (4,8 MB) alcanza 5/5 coincidencia exacta con FP32 (CER medio 0,0000) y 159× tiempo real en AVX2, adecuado para transcripción offline de clips cortos en portátiles.
- Control de voz local en robótica educativa o prototipos: la combinación de ASR + TTS en un único motor C con `manifest.json` facilita integrarse en placas ARM como Raspberry Pi sin cadena profunda de Python.

## Benchmarks y rendimiento

### TTS bilingüe (configuración por defecto v2: 8 pasos Euler, guidance 1,6, temperatura de sonido 0,25, temperatura de ritmo 0,6, temperatura de tono 0,75)

| Benchmark | Copy UTMOS (EN / TR) | TTS UTMOS (EN / TR) | Similitud de hablante (ECAPA) | WER / CER ASR |
|---|---:|---:|---:|---:|
| `speakers-test` (25 hablantes) | 3,723 (3,994 / 3,428) | 3,892 (4,281 / 3,471) | 0,744 | — |
| Antalia (12 clips TR limpios) | 2,420 | 3,122 | 0,609 | — |
| RUEG (22 clips reales con code-switching) | — | 3,318 | 0,255 | 42,78% / 13,18% |

La inteligibilidad de RUEG se mide con `serce-asr.weights`.

### ASR bilingüe (`serce-asr.weights`)

Evaluado sobre conjuntos de test FLEURS (held-out) con el motor C nativo y decodificación beam:

| Split | WER |
|---|---:|
| FLEURS turco (`tr_tr`) | 23,81% |
| FLEURS inglés (`en_us`) | 37,79% |

### Velocidad en CPU

Medido ceñido a un núcleo de Ryzen 5 5600H (párrafo bilingüe de 9,1 s, párrafo turco rápido de 8,8 s, ASR sobre clip de 9,1 s):

| ISA | TTS bilingüe (FP32 → `--quant`) | TTS turco rápido (FP32 → `--quant`) | ASR bilingüe (FP32 → `--quant`) |
|---|---:|---:|---:|
| AVX2 (GCC) | 10,3× → 14,2× | 309× → 390× | 108× → 159× |
| SSSE3 | 4,0× → 6,6× | 131× → 202× | 47× → 81× |
| SSE2 | 3,9× → 6,0× | 129× → 184× | 47× → 70× |

En cuantizado (`SERCEW02`) el ASR mantiene 5/5 coincidencia exacta (CER medio 0,0000 frente a FP32) y una deriva de la envolvente espectral de 0,39-0,56 dB.

## Requisitos de hardware

- VRAM/GPU: no requiere GPU. El motor C11 está diseñado para CPU.
- CPU objetivo: AVX2 (recomendado, 14,2× tiempo real en TTS bilingüe, 390× en turco rápido, 159× en ASR); compatible con SSSE3 (6,6× / 202× / 81×) y SSE2 (6,0× / 184× / 70×).
- Memoria: los pesos pesan 3,9-20,7 MB; el repositorio completo ocupa 0,1 GB.
- Consumo de CPU de referencia: un solo núcleo de Ryzen 5 5600H a 9,1 s de audio bilingüe.
- Plataformas ARM: Raspberry Pi con compilación ARMv6 (`SMLAD`), ARMv7 (NEON) y ARM64; los tiempos en Raspberry Pi no se han medido todavía.
- Despliegue: binario C11 (`./build/serce`) compilado con CMake; descarga automática de pesos vía `manifest.json`; no consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Clonación de voz: script auxiliar `clone_voice.py` que carga `voice_clone.pt` (PyTorch `weights_only=True`); se recomienda muestra de 5-10 s.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia estructural, los modelos TTS multilingües más conocidos (p. ej. XTTS v2) superan ampliamente la huella de Serçe (varios GB frente a 7-12 MB) y no existe en la información una comparativa de rendimiento con esos modelos; por tanto, la comparativa directa queda marcada como "no disponible".

| Modelo | Parámetros TTS | Contexto / longitud | Licencia | Disponibilidad |
|---|---|---|---|---|
| Serçe (TTS bilingüe) | 2,90 M (síntesis 2,24 M + encoder 0,66 M + vocoder 0,39 M) | Audio a 24 kHz; longitud de contexto no disponible | CC-BY-4.0 | Hugging Face, repo C11 |
| Serçe TTS turco rápido | No disponible | Audio a 24 kHz; longitud de contexto no disponible | CC-BY-4.0 | Hugging Face, dentro de la suite |
| Serçe ASR bilingüe | No disponible (20,7 MB FP32 / 4,8 MB cuantizado) | Audio a 16 kHz, vocabulario BPE-512 | CC-BY-4.0 | Hugging Face, motor C11 |
| Alternativas de TTS/ASR de código abierto | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El WER del ASR bilingüe es alto en inglés (37,79% en FLEURS `en_us`, frente a 23,81% en turco) y el CER con code-switching en RUEG es del 13,18%, con una similitud de hablante ECAPA de solo 0,255 en ese conjunto, lo que anticipa pérdida de calidad fuera de condiciones de estudio.
- La ficha no ofrece información sobre sesgos demográficos, acento, edad o género; la cobertura documentada es de clips turcos limpios y clips RUEG, por lo que serán necesarias pruebas propias antes de producción.
- No se documenta longitud de contexto textual ni manejo de secuencias largas; no se garantiza comportamiento más allá de los fragmentos evaluados (9,1 s de audio y párrafos cortos).
- La licencia CC-BY-4.0 exige atribución; el autor no añade cláusulas adicionales de uso comercial, pero conviene revisar la licencia de CMUdict (BSD-2-Clause) que acompaña a `lexicon.tsv` en caso de redistribuir la pronunciación inglesa.
- Las marcas de cuantización propietarias `SERCEW01`/`SERCEW02` y los ficheros `.bin` de voz son formatos del motor C11 del autor; no hay exportación documentada a formatos estándar como GGUF o ONNX en la información disponible.
- Los tiempos reportados corresponden a un único núcleo de Ryzen 5 5600H; no hay benchmarks en Raspberry Pi ni en ARM, por lo que las velocidades en borde siguen sin validar.
- El proyecto tiene 0 descargas y 2 likes en Hugging Face en el momento de la ficha; el ecosistema y la documentación son muy recientes (26-28 de diciembre de 2026) y no existe garantía de soporte a largo plazo.
- La clonación de voz con muestras de 5-10 s plantea riesgos de suplantación; el autor no documenta mitigaciones (marcas de agua, detección de audio sintético) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/aliemresenel/serce
- Repositorio del motor C11: https://github.com/AliEmreSenel/serce
- Sección Raspberry Pi del repositorio: https://github.com/AliEmreSenel/serce#raspberry-pi
- `manifest.json` (grupos de ficheros, tamaños y SHA-256): incluido en el repositorio de Hugging Face
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
