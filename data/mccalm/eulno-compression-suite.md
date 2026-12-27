# McCalm/eulno-compression-suite

## Resumen
enshark (`.elp8`, nombre en clave EULNO) es un archivador de ficheros sin perdida y un motor de compresion determinista desarrollado por McCalm, actualmente en version v2.1.0-beta. A diferencia de los modelos neuronales convencionales, funciona con aritmetica entera pura (conjunto Z), sin operaciones en coma flotante y sin necesidad de VRAM en GPU, lo que lo hace apto para entornos de CPU y despliegues con requisitos estrictos de reproducibilidad.

El sistema combina una fase de deduplicacion mediante Gear-Hash CDC, un cerebro de enrutado autonomo denominado "3D Tetrahedron Pyramid AI Brain" (SBW2 v4, sellado con PRV1), 23 operadores biyectivos de 32 KiB orientados a cache L1 y 7 recolectores de entropia implementados en C99. Cada bloque de datos se inspecciona con 36 sensores de geometria y fisica de senal (S00..S35) y se enruta hacia el pipeline optimo segun su dominio: texto, datos tabulares, binarios, pesos de modelos, mallas 3D o flujos ya comprimidos.

Su relevancia actual radica en la propuesta de un motor de compresion neural determinista, auditable y verificable (con huellas SBW1, borrador de RFC IETF y DOI en Zenodo), que ademas incorpora cifrado autenticado XChaCha20-Poly1305 y derivacion de claves Argon2id. Esta orientado a compresion de repositorios de codigo, datasets, logs y tensores `.safetensors`, no a generacion de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de compresion determinista con enrutado neural (3D Tetrahedron Pyramid AI Brain, SBW2 v4), 23 operadores biyectivos de 32 KiB y 7 recolectores de entropia C99; aritmetica entera pura (Z), sin coma flotante |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventana de lookahead configurable de 16 KiB (balanced) o 32 KiB (max), y horizonte LZP de hasta 256 KiB en perfil max |
| Tipos de cuantizacion | no disponible; el motor opera con aritmetica entera y tablas neurales escalables (1x, 16x, 64x segun perfil) y lleva un operador especifico para pesos FP32/FP16 |
| Idiomas soportados | no disponible (el dominio de texto multilingue se menciona como caso de uso, sin listado de idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (formato de archivo propietario `.elp8`; soporta entrada de `.safetensors` y ejecutables PE) |

## Arquitectura y entrenamiento
enshark no es una red neuronal generativa sino un motor de compresion hibrido que combina algoritmos clasicos y componentes de aprendizaje de tablas. El flujo de trabajo incluye: deduplicacion por Gear-Hash CDC sin dependencia de fase (`shark_deduplicate.dll`), seleccion de pipeline mediante el cerebro piramidal SBW2 v4 sobre 36 sensores de geometria y fisica de senal, aplicacion de uno o varios de los 23 operadores biyectivos (`IDENT`, `E8E9`, `AFFINE`, `GRAY3`, `MTF256`, `HOLOSPLIT`, `CURV1`, `ZIGZAG`, `NIBBLE`, `XOR4`, `XOR8`, `FP32`, `CURV2`, `PHASE4`, `HAAR`, `SIMPLEX2D`, `TETRA3D`, `HELIX3D`, `BITPLANE`, `PRIME251`, entre otros) y, por ultimo, codificacion de entropia mediante uno de los 7 recolectores C99 (`COL_00_RAW_BYPASS` a `COL_06_LDR22_MAX`).

Los recolectores incluyen un mezclador de bits `rANS-256` con 17 expertos adaptativos al contexto y LZP de hasta 256 KiB (`COL_01_TEXT_RANS_CTX`), BWT/MTF con Markov de dos estados (`COL_04_BWT_CONTEXT`), un diccionario autoaprendido de 16.384 entradas con transformada FWHT de 64 dimensiones (`COL_03_WORD_SONAR` y `COL_06_LDR22_MAX`), deduplicacion macro con Pyramid-LZ multi-escala (`COL_02_BINARY_PYRLZ`) y una cascada de ondas en Z/256Z para pesos float (`COL_05_VORTEX_WAVE`). Hay una compuerta de salida temprana por entropia (H0, H1) que deriva los flujos incompresibles a `COL_00_RAW_BYPASS`. No se detalla en la informacion disponible si hubo entrenamiento con datos etiquetados, RLHF/DPO ni el numero de tokens empleados; se trata de un motor determinista con tablas autoaprendidas en tiempo de compresion.

## Capacidades
- Compresion sin perdida de ficheros individuales y arboles de directorios completos en archivos `.elp8` autoverificables.
- Enrutado adaptativo por dominio: texto y codigo fuente, datos tabulares y CSV, ejecutables PE/DLL, pesos `.safetensors` FP32/FP16, mallas 3D, bitmasks y flujos cifrados o ya comprimidos.
- Deduplicacion CDC por Gear-Hash de 32 bytes sin dependencia de fase.
- Compuerta temprana de entropia para evitar gasto de CPU/RAM en datos incompresibles.
- Perfiles de operacion: `fast`, `balanced` (por defecto), `max` y `competition`, con distintos niveles de lookahead, escala de tablas neurales y politicas de concurrencia.
- Cifrado autenticado XChaCha20-Poly1305 y derivacion de claves con Argon2id.
- Modo determinista de un solo nucleo (`--single-core`) para reproducibilidad en benchmarks.
- Huellas criptograficas SBW1 para verificacion de integridad y autoria.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni vision; no es un LLM.

## Casos de uso
- Archivo de repositorios de codigo fuente: el recolector `COL_01_TEXT_RANS_CTX` con mezclador de 17 expertos y LZP de hasta 256 KiB resulta adecuado para comprimir arboles de proyecto completos en modo `max`.
- Compresion de datasets de texto y registros (enwik8, enwik9, logs): el pipeline BWT/MTF con Markov de dos estados (`COL_04_BWT_CONTEXT`) y el diccionario de 16.384 entradas de `COL_03_WORD_SONAR` estan disenados para este dominio.
- Reduccion de tamano de pesos de modelos en `.safetensors`: el operador FP32/FP16 con alineamiento de exponentes IEEE-754 y la cascada de ondas `COL_05_VORTEX_WAVE` permiten comprimir tensores sin perdida antes de almacenarlos o transportarlos.
- Gestion de copias de seguridad de ejecutables y DLL en Windows: el pipeline `E8E9`/`CURV1`/`XOR` con normalizacion de anillos `0xE8/0xE9` y deduplicacion CDC reduce el espacio de binarios repetidos entre versiones.
- Archivado seguro de datos sensibles: el cifrado XChaCha20-Poly1305 con Argon2id permite almacenar archivos `.elp8` cifrados y autenticados en un unico formato.
- Ingesta de flujos de telemetria o sensores: el perfil `fast` con enrutado Top-1 y pool compartido O(1) esta pensado para alto rendimiento en logs y series temporales.
- Almacenamiento de mallas 3D y campos de sensores: los operadores `TETRA3D` y `HELIX3D` con codificacion de fase cilindrica estan orientados a geometria volumetrica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los corpus enwik8 y enwik9 como cargas de trabajo de referencia y los perfiles de operacion, pero no incluye cifras de ratio de compresion, velocidad o comparativas numericas.

## Requisitos de hardware
- VRAM: no requiere VRAM; el motor es de CPU con aritmetica entera (etiqueta `zero-vram`).
- GPU recomendadas: no aplica; no hay soporte de GPU descrito.
- Cabe en cualquier CPU consumer; el consumo de RAM depende del perfil: `fast` usa pool compartido O(1), `balanced` reserva un 15 % de RAM para el sistema, y `max` activa guardas de cache L3 y RAM adaptativa.
- Opciones de despliegue: ejecutable nativo C99 en Windows (DLLs `shark_math.dll`, `shark_worker.dll`, `shark_deduplicate.dll`), con modo `--single-core` para ejecucion determinista; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| enshark (`.elp8`) | Archivador y motor de compresion determinista | Enrutado neural entero, 23 operadores, 7 recolectores rANS/BWT/LZP/FWHT | AGPL-3.0 | v2.1.0-beta |
| Zstandard | Compresor generalista | FSE y LZ77 | BSD-3 | Estable |
| xz / LZMA2 | Compresor generalista | LZMA, BWT y rango | Dominio publico / LGPL | Estable |
| Brotli | Compresor web | LZ77 y Huffman estatico | MIT | Estable |

Las alternativas comparadas son motores de compresion sin perdida generalistas; no se dispone de datos de rendimiento comparativos para enshark.

## Limitaciones y advertencias
- Version en estado beta (v2.1.0-beta), con arquitectura y cifras de rendimiento aun no validadas publicamente.
- La licencia AGPL-3.0 es copyleft fuerte; su uso integrado en productos propietarios o como servicio en red exige revisar obligaciones de liberacion de codigo fuente.
- La ausencia de benchmarks publicados impide afirmar ventajas de ratio o velocidad frente a Zstandard, xz o Brotli.
- El rango de domains cubierto es amplio pero la documentacion disponible no detalla casos de fallo, ni sesgos ni tasas de error.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, lo que reduce la evidencia de uso en produccion.
- Los enlaces externos (enshark.org, eulno.org, DOI de Zenodo, borrador IETF) no estan verificados en esta ficha.
- El modelo no ofrece idiomas ni contexto de generacion; no debe confundirse con un LLM.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/McCalm/eulno-compression-suite
- Web del proyecto: https://enshark.org
- Portal de archivos: https://eulno.org
- Huellas SBW1: SBW1_OFFICIAL_FINGERPRINTS.md
- Especificacion AI Brain (EN): docs/manual/ENSHARK_SPEC_AI_BRAIN_EN.md
- Especificacion AI Brain (DE): docs/manual/ENSHARK_SPEC_AI_BRAIN_DE.md
- Referencia funcional (EN): docs/manual/ENSHARK_FUNCTIONAL_REFERENCE_EN.md
- Referencia funcional (DE): docs/manual/ENSHARK_FUNKTIONSREFERENZ_DE.md
- Borrador IETF RFC: docs/rfc/draft-heilos-eulno-elp8-00.xml
- DOI Zenodo: https://doi.org/10.5281/zenodo.24521151
