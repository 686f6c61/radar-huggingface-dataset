# kevinzhow/mili-tts

## Resumen

mili-tts es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por kevinzhow, publicado bajo licencia Apache 2.0 y diseñado para inferencia en dispositivo (on-device). Su propuesta diferencial es un tronco congelado extremadamente pequeño (unos 5,07 MB en Q8_0, 4,83 MiB) acompañado de adaptadores FiLM de voz de 126 KiB que pueden intercambiarse en memoria en 0,043 ms sin recargar el modelo. La versión v0.3.0 introduce por primera vez soporte bilingüe chino-inglés (`zh-en-l1-1`) además del modelo dedicado de mandarín (`zh-l1-1`).

El proyecto se distribuye como pesos GGUF compatibles con el runtime en Rust `simulacra-inc/chibi-runtime`, con decodificación a 24 kHz y tres voces bilingües (suqing y linxi femeninas, luchuan masculina) alineadas a −18,80 LUFS para evitar saltos de sonoridad al cambiar de voz. Incluye además un frontend neuronal de polifonía y prosodia para chino (`mili-yomi-zh` v3) que gestiona homógrafos y pausas de enumeración.

Es relevante porque ofrece un TTS bilingüe con calidad de producción en menos de 6 MB de pesos totales, ejecutable en navegador vía WebAssembly y en dispositivos sin GPU dedicada, compitiendo en el nicho de modelos de voz para entornos restringidos donde los TTS de cientos de millones de parámetros no son viables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tronco congelado con adaptadores FiLM intercambiables (familia chibi-tts), frontend neuronal de polifonía/prosodia |
| Parámetros totales | No disponible (el autor no publica recuento; pliegue Q8_0 del tronco bilingüe: 5,07 MB / 4,83 MiB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q4_1, F16 (tronco bilingüe solo Q8_0 y F16) |
| Idiomas soportados | Chino (mandarín) e inglés (modelo `zh-en-l1-1`); solo chino (modelo `zh-l1-1`) |
| Licencia | Apache 2.0 (uso comercial y no comercial) |
| Formato de pesos | GGUF (safetensors también presentes en el repositorio según metadatos) |

## Arquitectura y entrenamiento

mili-tts emplea una arquitectura de tronco congelado común a todas las voces y adaptadores de voz específicos implementados como capas FiLM (`.film.gguf`). En la versión bilingüe v0.3.x, un único tronco `zh-en-l1-1` Q8_0 de 4,83 MiB produce el audio y tres adaptadores de 126 KiB (suqing, linxi y luchuan) modulan la identidad vocal; el intercambio en memoria es bit-exacto y cuesta 0,043 ms, lo que permite cambiar de voz sin recargar modelo ni asignar memoria nueva. El modelo `zh-l1-1` mantiene versiones dedicadas por voz (Q8_0, Q4_1 y F16) y una variante `duo` heredada de v1 que agrupa suqing y luchuan.

El frontend `mili-yomi-zh` v3 aporta el procesamiento de polifonía y prosodia: resuelve homógrafos (por ejemplo `"live"` como `/laɪv/` en el frontend inglés), pausas tras puntos y enumeraciones (`：`/`:` reinterpretados como `…`) y la segmentación de frases. El autor describe datos de entrenamiento sobre AISHELL-3 (equipo base de 165 hablantes) y ajustes de pérdida como `unvoiced-harmonic loss`, penalización de ruido de fase (`phase_noise=1.0`) y un conjunto `erhua180` para la variante erhua del mandarín. No se detalla el número total de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en mandarín e inglés con salida a 24 kHz.
- Bilingüismo en el mismo modelo (`zh-en-l1-1`) con velocidades por defecto calibradas: `zh=0.98`, `en=0.92`, `cs=0.95`.
- Tres voces con identidad diferenciada: suqing (femenina), linxi (femenina) y luchuan (masculina).
- Intercambio en caliente de voz mediante adaptador FiLM sin recarga del tronco.
- Frontend neuronal de polifonía, homógrafos y prosodia (`mili-yomi-zh` v3).
- Normalización de sonoridad entre voces a −18,80 LUFS y limitación de picos.
- Control de ruido de fase configurable (`pn1p0`) para suprimir artefactos metálicos y zumbidos.
- Ejecución on-device y en navegador vía WebAssembly.
- Compatibilidad de pesos con `simulacra-inc/chibi-runtime`.
- No incluye visión, audio de entrada (ASR), tool calling, capacidades de agente ni razonamiento textual; es un modelo exclusivamente de TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el tronco Q8_0 de 4,83 MiB permite cargar el TTS en microcontroladores con varios MB de RAM o en Raspberry Pi sin aceleración, generando locuciones bilingües zh/en en tiempo real.
- Lectura en voz alta en aplicaciones móviles o de escritorio: la inclusión de pesos en formatos Q4_1 (2,96 MiB por voz) y Q8_0 (4,82 MiB) permite empaquetar varias voces dentro del binario de una app sin engordar el instalador.
- Locución de contenidos educativos en mandarín e inglés: el frontend `mili-yomi-zh` maneja homógrafos y pausas de enumeración, útil para materiales de aprendizaje de idiomas o resúmenes de noticias que mezclan términos en inglés.
- Sistemas de accesibilidad basados en navegador: la demo WebAssembly permite TTS sin backend, reduciendo latencia y protegiendo la privacidad del texto del usuario.
- Interfaces por voz para vehículos o electrodomésticos: el intercambio de voz en 0,043 ms y la alineación a −18,80 LUFS permiten cambiar la personalidad vocal (informe, alerta, confirmación) sin transiciones audibles.
- Doblaje y prototipado de contenidos cortos: las tres voces permiten construir diálogos zh-en con coherencia de sonoridad, adecuados para bocetos de podcast o anuncios antes de contratar locución real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay tablas de MOS, MCD, WER ni comparativas numéricas con otros TTS). El autor sí reporta métricas propias de calidad:

| Métrica reportada | Valor |
|---|---|
| Pops de pulso aislado en inicio de vocal, `luchuan` v0.3.1 sobre 119 ZH no vistas | 11,63/min → 0,81/min |
| Pops sobre 120 casos ZH/EN/CS | 14,13/min → 0,69/min |
| Pops en `eval30` | 0/30 |
| Golpes de limitador | 0 |
| Sonoridad objetivo | −18,80 LUFS |
| Error de frontend chino moderno (`merge_neural`, 2.992 casos a ciegas) | 58 → 33 errores |
| Incremento de interrogación en inglés `s02` | +2,7 → +11,4 Hz |
| Tiempo de intercambio de adaptador FiLM | 0,043 ms (bit-exacto) |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en todas las configuraciones; el tronco bilingüe Q8_0 ocupa 4,83 MiB y cada adaptador 126 KiB, con picos de memoria acotados por el runtime.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Puede ejecutarse en cualquier A100, H100, RTX 4090 o RTX 3060 sin aprovechamiento de tensor cores.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, y también en CPU, Raspberry Pi, navegador con WebAssembly y dispositivos móviles.
- Opciones de despliegue: `simulacra-inc/chibi-runtime` (Rust), demo WebAssembly en el repositorio de GitHub y descarga directa de GGUF con `hf download` fijando una revisión (`v0.3.1`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el único dato temporal publicado es el tiempo de intercambio de voz (0,043 ms).

## Comparativa con modelos similares

| Modelo | Enfoque | Tamaño de pesos | Idiomas | Licencia |
|---|---|---|---|---|
| mili-tts v0.3.1 | TTS on-device, tronco congelado + adaptadores FiLM | 5,07 MB (Q8_0 tronco) + 126 KiB por voz | zh, en | Apache 2.0 |
| Piper (rhasspy/piper) | TTS on-device con voces VITS | Decenas de MB por voz (aprox. 60 MB) | Multilingüe | MIT |
| Kokoro-82M | TTS neuronal ligero | 82 M parámetros | Varios | Apache 2.0 |
| XTTS v2 (Coqui) | TTS multilingüe con clonación | Cientos de MB | Multilingüe | Licencia restrictiva (CPML) |

La principal ventaja de mili-tts frente a Piper y Kokoro-82M es el tamaño (5 MB frente a decenas o cientos de MB) y el cambio de voz sin recarga. La contrapartida es un soporte de idiomas y voces más limitado (tres voces fijas, sin clonación) y menos documentación pública de evaluación. Las cifras de los modelos comparados se incluyen a título orientativo; no hay benchmarks comparativos publicados que permitan equipararlos directamente.

## Limitaciones y advertencias

- Soporte de idiomas restringido a chino (mandarín) e inglés; no hay evidencia de otros idiomas ni de acentos regionales fuera del mandarín estándar.
- Todas las voces son fijas (suqing, linxi, luchuan); no hay clonación de voz ni adaptación a hablante.
- El autor reconoce artefactos residuales: zumbido de baja frecuencia en algunas locuciones de `luchuan` y artefactos metálicos que se han reducido pero no eliminado en suqing y linxi.
- Riesgo de error en el frontend de polifonía: incluso tras la mejora, se reportan 33 errores sobre 2.992 casos a ciegas, por lo que textos con homógrafos o nombres propios raros pueden pronunciarse mal.
- Los datos de entrenamiento se apoyan en AISHELL-3 (165 hablantes de mandarín); posibles sesgos de género y acento no han sido evaluados en la documentación.
- No hay evaluación objetiva publicada (MOS, WER, MCD) que permita estimar la fiabilidad en producción más allá de métricas caseras del autor.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero obliga a mantener avisos de licencia y atribución.
- Depende del runtime `simulacra-inc/chibi-runtime`; sin él, los GGUF no son directamente utilizables en los motores TTS convencionales.
- Las versiones se actualizan con frecuencia (v0.1.0 del 29 de diciembre a v0.3.1 del 31 de diciembre); conviene fijar revisión (`--revision v0.3.1`) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/kevinzhow/mili-tts
- Repositorio GitHub: https://github.com/kevinzhow/mili-tts
- Demo en navegador (WebAssembly): https://kevinzhow.github.io/mili-tts/
- Releases: https://github.com/kevinzhow/mili-tts/releases
- Runtime compatible: https://github.com/simulacra-inc/chibi-runtime
- Versión v0.3.1 en Hugging Face: https://huggingface.co/kevinzhow/mili-tts/tree/v0.3.1
- Descarga directa del adaptador `luchuan` v0.3.0 (corregida en v0.3.1): https://huggingface.co/kevinzhow/mili-tts/resolve/v0.3.1/mili-tts-zh-en/mili-tts-zh-en-v0.3.0-luchuan-pn1p0-q8_0.film.gguf
