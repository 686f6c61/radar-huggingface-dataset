# McCalm/eulno-compression-suite

## Resumen

EULNO Shark (`.elp8`) es una suite de compresión sin pérdida desarrollada por McCalm que combina codificación entrópica clásica (rANS-256), transformadas deterministas y modelos de mezcla de bits de tipo context-mixing implementados en aritmética entera. No es un modelo de lenguaje: es un motor de compresión que integra componentes "neuronales" deterministas (mezcladores de bits con expertos, resonadores FWHT y mapas adaptativos de probabilidad) junto a 13 "marchas" o gears (`G0..G12`) más el booster `B1_SHARK_VORTEX`, seleccionadas automáticamente mediante un criterio de Minimum Description Length (MDL).

La versión `v1.4.2-beta` añade `G12_EZF2_RESONATOR`, un mezclador de bits puro entero con pirámide triple VIP-Shadow y caché L3 de 14 bits, además de un empaquetador de directorios ELND v3 alineado a 16 bytes con deduplicación SHA-512 y predicción PCM de segundo orden. El proyecto se distribuye como núcleo C99 con binarios `.dll` para Windows y compilación automática con `gcc` en Linux/macOS, con un fallback en Python puro bit-idéntico.

Su relevancia radica en que demuestra que técnicas de context-mixing y mezcla de expertos enteros pueden alcanzar ratios competitivos en corpus de referencia (enwik8, enwik9) sin usar VRAM ni operaciones en coma flotante, lo que lo hace adecuado para entornos con recursos restringidos y para investigación en compresión neural determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de compresión determinista con 13 gears (`G0..G12`) + `B1_SHARK_VORTEX`; context-mixing entero, rANS-256, BWT, FWHT, predicción PCM y mezcladores de bits con expertos |
| Parametros totales | No disponible (no es un modelo de red neuronal con pesos entrenados en el sentido habitual; el repo ocupa 0.1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas internas: 32 KiB para BWT, 2 slots de 8 KiB para LZP, 256 slots de caché local de página, 32.796 entradas en el vault léxico) |
| Tipos de cuantizacion | No aplica; aritmética entera pura (`0 Float`, `0 VRAM`), con rANS-256 y codificación enumerativa Pascal |
| Idiomas soportados | No disponible (incluye un vault multilingüe de palabras/markup de 32.796 entradas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica; contenedor `.elp8` con cabecera maestra de 88 bytes (SHA-512) o 152 bytes (con Bit-3 Origin Authentication Tag); módulos C99 (`.c`, `.h`) y `.dll` precompilados |

## Arquitectura y entrenamiento

El motor no se entrena con un corpus en el sentido de un LLM. En su lugar, aplica una cascada de transformadas reversibles y modelos probabilísticos deterministas seleccionados por MDL. Cada gear cubre un régimen de datos distinto: `G0_RAW` detecta datos incompresibles mediante doble entropía `H(X)` y `H(ΔX)`; `G1_TURBO_ZIGZAG` aplica diferencias multi-stride con plegado ZigZag; `G2_NIBBLE_TRANSPOSE` descompone en nibbles y transpone matrices 16×64; `G3_TETRA3D` usa un predictor de gradiente tetraédrico causal con runs macro-cero jerárquicos; `G4_BITPLANE_PASCAL` combina bit-planes, XOR de detección de bordes y codificación enumerativa con `C(64, k)` acelerada por CTZ; `G5_MTF_TETRA` acopla Move-To-Front con el predictor tetraédrico; `G6_WHEEL8_SPIRAL` aplica una transformada de fase modular 8 con espejo interno; `G7_BWT_CONTEXT` ejecuta BWT por prefix-doubling con arena estática de 32 KiB más MTF y rANS con contexto de 2 estados.

Los gears superiores introducen los componentes "neuronales" deterministas: `G8_POCKET_AI_V63` es un mezclador de bits con 17 expertos y una cascada de 4 etapas de Adaptive Probability Map (APM); `G10_LOG_DEPTH_COMP` implementa una cascada de contexto de profundidad logarítmica de orden 12; y `G11_SHARK_RESONATOR` combina un vault léxico multilingüe, conmutador adaptativo de espacio de 1 bit, caché de página de 256 slots, LZP de 2 slots de 8 KiB, resonador de estado FWHT de 64 dimensiones y acoplamiento C-ABI con `SHARK_SONAR` (predictor raster numérico 2D columna × posición de dígito). `G9_VRAM_CARAVAN` es un backend opcional de 1024 carriles en GPU, estrictamente opt-in mediante `--use-vram`. La integridad se garantiza con un hash ancla SHA-512 que además siembra la alineación de rueda determinista `S₀ = uint64(H₀[0..7]) mod 8`.

## Capacidades

- Compresión sin pérdida determinista de datos binarios y texto con verificación bit-exacta mediante SHA-512.
- Selección automática de estrategia por MDL entre 13 gears y el booster `B1_SHARK_VORTEX`.
- Detección de datos incompresibles sin expansión de payload (`G0_RAW`).
- Empaquetado recursivo de directorios con scouting por tipo de contenido (texturas DDS, audio RIFF/WAVE, mallas 3D, markup, ejecutables).
- Deduplicación determinista por referencias SHA-512 (`ENTRY_REF`), detección de subficheros embebidos (`ENTRY_SLICE`) y predicción PCM delta de segundo orden biyectiva (`ENTRY_WAV_D2`).
- Alineación estricta a 16 bytes de payload para predictores SIMD y de stride.
- Codificación y decodificación multi-hilo thread-safe mediante arenas C99 paralelas.
- Ejecución con `0 VRAM` y `0 Float`; fallback en Python puro bit-idéntico si no hay compilador C.
- Backend GPU opcional de 1024 carriles (`--use-vram`).
- Protecciones de seguridad en extracción: `O_NOFOLLOW`, comprobación de path traversal con `os.path.commonpath` y guardas contra escape por symlinks.
- Telemetría de progreso `[PREPARE]` y `[RESTORE]`.
- No dispone de generación de texto, razonamiento, tool calling, visión ni capacidades de agente.

## Casos de uso

- Archivado de corpus de investigación: comprimir directorios mixtos de documentos, binarios y bibliotecas con deduplicación SHA-512 y verificación bit-exacta, útil cuando se necesita reproducibilidad criptográfica del archivo.
- Distribución de datasets en entornos sin GPU: el motor opera con `0 VRAM` y aritmética entera, por lo que puede ejecutarse en servidores CPU-only o contenedores sin acelerador.
- Compresión de audio PCM en pipelines de ingest: `ENTRY_WAV_D2` aplica predicción delta de segundo orden biyectiva sobre ficheros RIFF/WAVE, reduciendo tamaño antes de almacenamiento en frío.
- Empaquetado de assets de videojuegos: el scouting detecta texturas DDS, mallas 3D y ejecutables, aplicando la gear adecuada a cada tipo y alineando payloads a 16 bytes para SIMD posterior.
- Compresión de logs y texto técnico en servidores: `G7_BWT_CONTEXT` y `G11_SHARK_RESONATOR` explotan contexto léxico y BWT sobre texto estructurado, con throughput medido de 32,15 MB/s en pack y 53,99 MB/s en extract sobre 15 GB.
- Integración en aplicaciones C/C++ nativas: los módulos `.c` y `.dll` se enlazan directamente sin arrancar Python, adecuado para herramientas de escritorio o servicios embebidos.
- Benchmarking de compresión en enwik8/enwik9: el proyecto reporta 97,79 s y 209.552.561 B en `--mode balanced` y 142,84 s y 203.619.692 B en `--mode max` sobre enwik9, útil como referencia reproducible en investigación de compresión.
- Cumplimiento de integridad en transferencia de datos: la cabecera maestra con SHA-512 y el Bit-3 Origin Authentication Tag permiten verificar reconstrucción en tiempo constante.

## Benchmarks y rendimiento

| Escenario | Modo | Tiempo | Tamano salida | Throughput |
|---|---|---|---|---|
| Corpus de directorios (15,0 GB, 7.392 ficheros) | balanced | no disponible | 7.761.702.827 B (7,22 GiB), reducción +51,82% | 32,15 MB/s pack, 53,99 MB/s extract |
| enwik9 (1.000.000.000 B) | balanced | 97,79 s | 209.552.561 B | 9,75 MB/s |
| enwik9 (1.000.000.000 B) | max | 142,84 s | 203.619.692 B | 6,68 MB/s |

No se han publicado resultados comparativos con otros compresores (zstd, xz, paq, cmix) en la información disponible.

## Requisitos de hardware

- VRAM: 0 VRAM en modo por defecto; `G9_VRAM_CARAVAN` es opcional y requiere GPU compatible con el backend de 1024 carriles.
- GPU recomendadas: no disponible; el proyecto no especifica modelos concretos para el backend VRAM.
- Cabe en cualquier CPU con compilador C99 (gcc) o, en su defecto, en Python puro con rendimiento inferior.
- Despliegue: núcleo C99 enlazable desde C/C++, `.dll` precompiladas en Windows, compilación automática con gcc en Linux/macOS/Hugging Face Spaces, y fallback Python.
- Latencia y throughput: 32,15 MB/s pack y 53,99 MB/s extract en corpus mixto de 15 GB; 9,75 MB/s (balanced) y 6,68 MB/s (max) sobre enwik9 con multi-hilo C99.
- Almacenamiento: el repositorio ocupa 0.1 GB.

## Comparativa con modelos similares

| Herramienta | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EULNO Shark v1.4.2-beta | Suite de compresión determinista con context-mixing entero | No aplica | Ventanas internas de hasta 32 KiB (BWT) | AGPL-3.0 | Hugging Face, eulno.org |
| zstd | Compresor LZ + FSE | No aplica | Ventana configurable | BSD/GPL dual | Amplia |
| xz / LZMA2 | Compresor LZMA | No aplica | Diccionario configurable | Dominio público | Amplia |
| cmix / paq8 | Context-mixing clásico | No aplica | Ventanas variables | GPL/varias | Repositorios comunitarios |

No se dispone de datos comparativos de ratio ni throughput frente a estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, incluida la publicación del código fuente de obras derivadas y de servicios en red que lo usen; puede ser incompatible con productos propietarios.
- Versión `v1.4.2-beta`: el propio autor la etiqueta como beta, por lo que la estabilidad de formato `.elp8` y de la API C-ABI no está garantizada para producción.
- El proyecto no es un modelo de lenguaje ni un modelo neuronal entrenado; no ofrece generación, razonamiento ni comprensión semántica.
- La documentación principal (`EULNO_Funktionsreferenz_DE.md`) está en alemán, lo que puede dificultar su adopción fuera de ese idioma.
- El backend VRAM (`G9_VRAM_CARAVAN`) es opt-in y no se detallan requisitos de GPU ni rendimiento medido.
- Los benchmarks publicados se limitan a enwik9 y a un corpus mixto de 15 GB; no hay comparativas independientes con compresores estándar.
- El fallback en Python puro es bit-idéntico pero presumiblemente mucho más lento que el núcleo C99; no se reportan cifras.
- La extracción de directorios requiere confiar en las guardas de path traversal y symlinks implementadas; conviene revisarlas antes de desplegar sobre archivos no confiables.

## Enlaces

- Hugging Face: https://huggingface.co/McCalm/eulno-compression-suite
- Web del proyecto: https://eulno.org
- Guía de usuario y referencia funcional (DE): docs/manual/EULNO_Funktionsreferenz_DE.md
- Borrador IETF RFC: docs/rfc/draft-heilos-eulno-elp8-00.xml
- DOI Zenodo: 10.5281/zenodo.24521151 (https://doi.org)
