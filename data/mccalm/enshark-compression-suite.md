# McCalm/enshark-compression-suite

## Resumen

enshark es una suite de compresión sin pérdidas y archivador de ficheros determinista desarrollada por McCalm, publicada en Hugging Face como `McCalm/enshark-compression-suite` y en su web oficial enshark.org. No es un modelo de lenguaje generativo al uso, sino un motor de compresión con componentes "neurales" cuantizados (un cerebro de decisión denominado SBW2 v4, descrito como pirámide tetraédrica 3D) que opera íntegramente en aritmética entera sobre Z, sin coma flotante y sin necesidad de VRAM de GPU.

El sistema empaqueta ficheros individuales y árboles de directorios en contenedores `.esk` autoverificables, definidos en el borrador de RFC `draft-enshark-esk-00`, con extracción retrocompatible de los archivos legacy `.elp8`. En lugar de aplicar un único algoritmo a todos los bloques, inspecciona la estructura del dato con 36 sensores de geometría y física de señal (`S00..S35`) y enruta cada fragmento por una de 23 operadores biyectivos de 32 KiB sobre caché L1 (`OP_00..OP_22`) combinados con 7 colectores de entropía en C99 (`COL_00..COL_06`).

El interés actual radica en su propuesta de compresión "AI-steered" determinista con coste cero de GPU, orientada a datos estructurados, código, registros tabulares, ejecutables y pesos de modelos en safetensors, además de deduplicación por Gear-Hash CDC y cifrado autenticado opcional con XChaCha20-Poly1305 y Argon2id.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de compresión determinista en aritmética entera (Z) con cerebro neural cuantizado de enrutamiento (SBW2 v4 / pirámide tetraédrica 3D), 23 operadores biyectivos L1 de 32 KiB y 7 colectores de entropía C99 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de lookahead configurable: 16 KiB en `balanced`, 32 KiB en `max`, LZP de 256 KiB en `max`) |
| Tipos de cuantizacion | Tablas neurales enteras cuantizadas con escalado configurable (1x hasta 64x segun perfil); operacion zero-float |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repo con safetensors como formato de trabajo; contenedor propio `.esk`, con extraccion de `.elp8`) |

## Arquitectura y entrenamiento

enshark se organiza en torno a un cerebro de decisión denominado SBW2 v4 (sellado con `PRV1`) que funciona como pirámide tetraédrica 3D y decide el pipeline `GOP` (framing `SP20`) aplicable a cada fragmento. La decisión se apoya en 36 sensores de geometría y física de señal (`S00..S35`) evaluados en espacio entero, y en un scouteador de deduplicación Gear-Hash CDC sin fase (`shark_deduplicate.dll`). El motor combina operadores biyectivos de 32 KiB (`shark_math.dll`: `IDENT`, `E8E9`, `AFFINE`, `GRAY3`, `MTF256`, `HOLOSPLIT`, `CURV1/2`, `ZIGZAG`, `NIBBLE`, `PHASE4`, `HAAR`, `SIMPLEX2D`, `TETRA3D`, `HELIX3D`, `BITPLANE`, `PRIME251`, entre otros) con colectores de entropía en C99 (`shark_worker.dll`: `COL_00_RAW_BYPASS`, `COL_01_TEXT_RANS_CTX`, `COL_02_BINARY_PYRLZ`, `COL_03_WORD_SONAR`, `COL_04_BWT_CONTEXT`, `COL_05_VORTEX_WAVE`, `COL_06_LDR22_MAX`).

Técnicamente destacan: un mezclador de bits `rANS-256` con 17 expertos adaptativos al contexto y horizonte LZP de hasta 256 KiB para texto y código; BWT con prefijado de duplicación sobre 32 KiB y Markov de 2 estados con rANS; un almacén autodidacta de 16.384 entradas para palabras y etiquetas con conmutador implícito de espacio de 1 bit y transformada FWHT de 64 dimensiones; deduplicación CDC Gear-Hash de 32 bytes y diccionario deslizante Pyramid-LZ multiescala para binarios; y división por carriles con auto-stride (1..4), alineamiento de exponentes IEEE-754 mediante `ROL1`, involución helicoidal y cascada de ondas 1/4/16 en Z/256Z para pesos FP32/FP16. No se han publicado datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO. El código del motor está escrito en C99 y el proyecto publica un borrador de RFC de IETF (`draft-enshark-esk-00`) y huellas oficiales `SBW2`.

## Capacidades

- Compresión sin pérdidas de texto multilingüe, XML, JSON y código fuente mediante rANS-256 con mezclador de contexto y BWT/MTF con Markov rANS.
- Compresión de datos tabulares, CSV, logs y rejillas numéricas con almacén de palabras/etiquetas de 16.384 entradas, FWHT de 64 dimensiones y sonar 2D columna × posición de dígito.
- Compresión de ejecutables nativos, DLL y archivos mixtos con normalización de anillos `0xE8/0xE9` de PE, deduplicación CDC y diccionario deslizante Pyramid-LZ.
- Compresión de pesos de modelos de IA en `.safetensors` (FP32/FP16) mediante separación de carriles por stride, alineamiento de exponentes IEEE-754 y cascadas de ondas enteras.
- Compresión de mallas 3D, campos de sensores y formas de onda con gradientes volumétricos tetraédricos `32×32×Z` y codificación de fase helicoidal cilíndrica Wheel-8.
- Compresión de máscaras de bits dispersas y registros alineados a estructura mediante segmentación ortogonal en planos de bits y transposición de nibbles.
- Bypass automático de flujos cifrados, ya comprimidos o de alta entropía mediante compuerta temprana de entropía (`H0`, `H1`, límite de Lempel-Ziv) con `COL_00_RAW_BYPASS`.
- Archivado de ficheros y árboles de directorios completos en contenedores `.esk` autoverificables, con extracción retrocompatible de `.elp8`.
- Cifrado autenticado opcional con XChaCha20-Poly1305 y derivación de clave con Argon2id.
- Perfiles de operación `fast`, `balanced`, `max` y `competition`, con politicas de concurrencia, lookahead y memoria adaptativas.

## Casos de uso

- Archivado de repositorios de código fuente: el perfil `max` aplica `COL_01_TEXT_RANS_CTX` y `COL_04_BWT_CONTEXT` con lookahead de 32 KiB y LZP de 256 KiB, adecuado para conservar codebases completas con alta densidad y verificación de integridad del contenedor `.esk`.
- Compresión de pesos de modelos de IA en safetensors: los operadores `FP32`, `CURV2`, `PHASE4` y `HAAR` con `COL_05_VORTEX_WAVE` trabajan sobre carriles FP32/FP16 alineando exponentes IEEE-754 en aritmética entera, útil para empaquetar checkpoints antes de almacenarlos o transferirlos sin depender de GPU.
- Ingesta de logs y telemetría de alta tasa: el perfil `fast` ofrece enrutamiento Top-1 con pool compartido O(1), pensado para staging rápido de flujos de logs y sensores donde el throughput importa más que la relación de compresión.
- Compresión de datasets tabulares y CSV: `COL_03_WORD_SONAR` y `COL_06_LDR22_MAX` aprovechan el almacén de 16.384 entradas y el sonar de posición de dígito para registros numéricos y columnas repetitivas.
- Empaquetado de binarios y artefactos de compilación: la deduplicación CDC con Gear-Hash de 32 bytes y Pyramid-LZ reduce versiones repetidas de ejecutables y DLL, con normalización `0xE8/0xE9` de PE para mejorar la compresión de saltos relativos.
- Distribución segura de archivos: los contenedores `.esk` pueden cifrarse con XChaCha20-Poly1305 y derivar claves con Argon2id, combinando compresión y cifrado autenticado en un único formato con borrador de RFC público.
- Compresión de mallas 3D y datos de sensores: los operadores `TETRA3D` y `HELIX3D` modelan gradientes volumétricos y fases helicoidales, aplicables a campos de sensores y geometrías antes de su archivado a largo plazo.
- Procesamiento en entornos sin GPU: al operar en aritmética entera con zero-VRAM, el motor puede ejecutarse en servidores CPU, contenedores o nodos edge donde no hay aceleradores disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags de la model card mencionan `enwik8` y `enwik9` como cargas de trabajo objetivo, pero no se proporcionan cifras de ratio de compresión, velocidad o comparativas medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 (el motor es zero-float y zero-VRAM; todo el cómputo es entero sobre CPU).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en consumer GPU: no aplica, se ejecuta en CPU.
- Opciones de despliegue: binario o biblioteca en C99 (`shark_math.dll`, `shark_worker.dll`, `shark_deduplicate.dll`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Memoria y concurrencia: el perfil `balanced` reserva un 15 % de RAM del sistema como guarda; `max` añade guarda de caché L3 y RAM adaptativa; `competition` fuerza ejecución determinista en un solo núcleo (`--single-core`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| enshark v2.2.0-beta | Archivador y compresor de flujos | Enrutamiento neural entero + 23 operadores L1 + 7 colectores C99, contenedor `.esk` | AGPL-3.0 | Hugging Face (`McCalm/enshark-compression-suite`), enshark.org |
| zstd | Compresor de flujos | LZ77 + entropía FSE/Huffman, sin componente neural | BSD/GPL dual | Estándar de facto en sistemas |
| xz / LZMA2 | Compresor de flujos | LZMA con modelado de contexto | Dominio público / GPL | Muy extendido |
| bzip2 | Compresor de flujos | BWT + MTF + Huffman | BSD-like | Muy extendido |
| cmix / paq8 | Compresores de contexto | Mezcla de contextos y redes neuronales pequeñas en CPU | GPL | Proyectos de investigación |

No se dispone de datos comparativos de ratio o velocidad medidos para enshark frente a estas herramientas.

## Limitaciones y advertencias

- La versión publicada es `v2.2.0-beta`: la propia model card la etiqueta como beta, por lo que la estabilidad del formato `.esk` y del borrador de RFC `draft-enshark-esk-00` no está garantizada para producción.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a publicar el código fuente modificado; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- No se han publicado benchmarks ni cifras de ratio o throughput, por lo que no es posible verificar las afirmaciones de densidad de almacenamiento de la model card.
- No hay información sobre sesgos, alucinación ni comportamiento lingüístico porque no es un modelo generativo; las advertencias típicas de LLM no aplican, pero tampoco hay evaluación independiente del comportamiento del enrutador neural.
- El número de descargas y likes en Hugging Face es 0 en el momento de la consulta, lo que indica adopción muy limitada y ausencia de validación comunitaria.
- El tamaño del repositorio es de 0,1 GB y no se detalla la composición exacta de los artefactos publicados.
- La extracción de archivos legacy `.elp8` y el cifrado con XChaCha20-Poly1305/Argon2id dependen de la correcta implementación de los parámetros; errores en la derivación de clave o en el framing `SP20` pueden impedir la recuperación de datos.
- El perfil `competition` usa verificación exhaustiva de rollout y ejecución en un solo núcleo, con coste de tiempo considerablemente mayor.

## Enlaces

- Hugging Face: https://huggingface.co/McCalm/enshark-compression-suite
- Web del proyecto: https://enshark.org
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24521150
- Huellas oficiales SBW2: https://huggingface.co/McCalm/enshark-compression-suite/blob/main/SBW2_OFFICIAL_FINGERPRINTS.md
- Especificación del cerebro AI (EN): https://huggingface.co/McCalm/enshark-compression-suite/blob/main/docs/manual/ENSHARK_SPEC_AI_BRAIN_EN.md
- Especificación del cerebro AI (DE): https://huggingface.co/McCalm/enshark-compression-suite/blob/main/docs/manual/ENSHARK_SPEC_AI_BRAIN_DE.md
- Referencia funcional (EN): https://huggingface.co/McCalm/enshark-compression-suite/blob/main/docs/manual/ENSHARK_FUNCTIONAL_REFERENCE_EN.md
- Referencia funcional (DE): https://huggingface.co/McCalm/enshark-compression-suite/blob/main/docs/manual/ENSHARK_FUNKTIONSREFERENZ_DE.md
- Borrador de RFC IETF `draft-enshark-esk-00`: https://huggingface.co/McCalm/enshark-compression-suite/blob/main/docs/rfc/draft-enshark-esk-00.xml
