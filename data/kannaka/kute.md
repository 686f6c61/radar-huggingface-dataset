# Kannaka/kute

## Resumen

KUTE (Kannaka Universal Tokenization Engine) no es un modelo de lenguaje, sino un motor de tokenización experimental escrito en Rust que entrena, almacena, intercambia y aplica vocabularios sobre datos que van más allá del texto: bytes, registros estructurados y secuencias de eventos. Lo desarrolla el proyecto Kannaka Labs y se distribuye con licencia dual MIT o Apache-2.0. El repositorio de Hugging Face es un espejo del código fuente en GitHub (commit `620f8c505348cf0a5dceca1a383a0091b491a974`) y **no contiene pesos de modelo**.

La relevancia actual del proyecto radica en su propuesta de formato versionado y verificable de vocabularios (KVF 0.1), con digests de contenido y validación estricta, junto con implementaciones de BPE a nivel de byte y BPE sobre símbolos nombrados (como eventos). En la versión v0.9 (experimental, con cambios de formato y API posibles antes de 1.0) incluye CLI, bindings de Python, exportación al formato de tiktoken, un servidor MCP de solo lectura y un protocolo peer-to-peer con TLS 1.3 y firmas Ed25519.

El proyecto publica benchmarks frente a la librería `tokenizers` de Hugging Face sobre enwik8: con BPE a nivel de byte y 32.768 tokens, reporta entre un 0,8 % y un 5,6 % menos de tokens según se iguale o no el patrón de división, y una codificación entre 4 y 10 veces más rápida en los escenarios medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: motor de tokenización en Rust (BPE a nivel de byte, sequence-BPE, bytes, char, dictionary) |
| Parametros totales | No aplica (no hay pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el motor opera sobre bytes y símbolos, no sobre idiomas) |
| Licencia | Dual MIT o Apache-2.0 |
| Formato de pesos | No hay pesos; formato de vocabulario propio KVF 0.1, con exportación al formato de tiktoken |

## Arquitectura y entrenamiento

KUTE es un workspace de Rust con una interfaz genérica de tokenizador y un registro que permite añadir algoritmos y adaptadores sin modificar el núcleo. Los algoritmos disponibles son `bpe` (BPE a nivel de byte en Rust nativo), `sequence-bpe` (BPE sobre símbolos nombrados, por ejemplo eventos) y las líneas base `bytes`, `char` y `dictionary`; `rustbpe` existe como backend de referencia construido por separado. Los adaptadores cubren `binary` y `text` (ambos exactos a nivel de byte), `json`, `jsonl` (canonicalizante) y `jsonl-events` (conserva un campo por registro).

El formato KVF 0.1 incluye digests de contenido, vectores de prueba opcionales y validación estricta. El proyecto incorpora además contenedores de tokens en dos formas: identificadores varint simples y una forma comprimida (`kute encode --compress`) que, en el caso de texto grande del conjunto de pruebas, resulta más pequeña que gzip del original, aunque en mensajes cortos el contenedor comprimido es mayor. Los cuatro vocabularios de ejemplo incluidos en `examples/vocabularies/` se entrenaron con datos **sintéticos** y solo sirven para probar las herramientas. Existe un contrato experimental de adaptador para investigación en Holographic Resonance Medium (HRM), pero es únicamente una interfaz.

## Capacidades

- Entrenamiento y aplicación de vocabularios BPE a nivel de byte y BPE sobre secuencias de símbolos.
- Codificación y decodificación exactas a nivel de byte para adaptadores binarios y de texto.
- Canonicalización de JSON y JSONL, y conservación de un campo por registro en flujos de eventos.
- Exportación de vocabularios al formato de tiktoken, con coincidencia identificador a identificador en el vocabulario exportado.
- Contenedor comprimido de tokens (`--compress`) para reducir el tamaño frente a gzip en textos grandes.
- Descubrimiento de patrones recurrentes en flujos de eventos (`kute discover`), con soporte, evidencia y comprobación en datos reservados, sin necesidad de tokenizador.
- Codificación con escape de símbolos desconocidos (`kute encode --unknown escape`) y modo `strict` que los rechaza.
- Evolución de vocabularios (`kute evolve`): añade símbolos o secuencias nuevas sin alterar los identificadores existentes.
- Protocolo peer-to-peer (`kute peer serve` / `kute peer send`) con acuerdo por digest, transferencia y extensión conjunta de vocabularios, TLS 1.3 con certificado en ambos lados, firmas Ed25519 y protección frente a mensajes repetidos.
- Servidor MCP de solo lectura (`kute mcp --vocab file.kvf`) que expone codificación, decodificación, inspección, comparación y descubrimiento como herramientas sobre entrada y salida estándar.
- Firma y verificación de vocabularios con Ed25519 (`kute keygen`, `kute sign`, `kute verify`).
- Interfaz web local integrada en el binario (`kute serve --studio`), servida solo en la máquina local.

## Casos de uso

- Tokenización de texto en pipelines de entrenamiento: el motor entrena vocabularios BPE a nivel de byte sobre corpus propios y los guarda en KVF con digest de contenido, lo que permite verificar que el vocabulario usado en entrenamiento y en inferencia es idéntico.
- Procesamiento de registros estructurados: los adaptadores `json` y `jsonl` canonicalizan registros antes de tokenizarlos, útil en pipelines de datos donde la representación debe ser determinista entre ejecuciones.
- Análisis de flujos de eventos y logs: `kute discover` detecta patrones recurrentes con soporte y evidencia, y `sequence-bpe` construye vocabularios sobre símbolos de evento, adecuado para telemetría o registros de auditoría.
- Interoperabilidad con tiktoken: la exportación al formato de tiktoken permite reutilizar vocabularios KUTE en herramientas que ya hablan ese formato, con coincidencia identificador a identificador en el vocabulario exportado.
- Transporte comprimido de tokens entre servicios: `kute encode --compress` reduce el tamaño del contenedor en textos grandes, lo que resulta útil para transmitir secuencias tokenizadas entre procesos o nodos.
- Sincronización de vocabularios entre nodos: `kute peer serve` y `kute peer send` permiten que dos procesos acuerden un vocabulario por digest, lo transfieran si hace falta y lo extiendan conjuntamente, con TLS 1.3 y firmas Ed25519 cuando se configura.
- Integración en agentes mediante MCP: `kute mcp` expone codificación, decodificación, inspección, comparación y descubrimiento como herramientas MCP de solo lectura, con entradas y salidas acotadas.
- Integración en Python: los bindings permiten llamar al motor desde scripts de análisis o de preparación de datos sin salir del ecosistema Python.

## Benchmarks y rendimiento

Los datos publicados comparan KUTE 0.5.0 con `tokenizers` 0.23.2 en BPE a nivel de byte, 32.768 tokens, entrenado sobre 90 MB de enwik8 y aplicado a 10 MB no vistos. Diez ejecuciones por herramienta, llamadas desde Python, en dos máquinas (medianas):

| Metrica | Portatil 8 hilos | Sobremesa 24 hilos |
|---|---|---|
| Entrenamiento (KUTE frente a tokenizers) | 14,6 s frente a 27,0 s | 9,7 s frente a 10,8 s |
| Codificacion del texto reservado | 0,31 s frente a 2,99 s | 0,23 s frente a 0,89 s |
| Tokens del texto reservado | 2.551.171 frente a 2.703.872 | igual |

Con el patrón de división igualado, `tokenizers` necesita 2.571.668 tokens para el mismo texto, de modo que la ventaja de KUTE en número de tokens baja al 0,8 %. En esa ejecución igualada, en el portátil y con el entrenador publicado en v0.7, KUTE entrenó en 4,2 s frente a 29,9 s y codificó en 0,30 s frente a 3,01 s. Ambos decodifican exactamente al texto de entrada. La ejecución en sobremesa la realizó la sesión de revisión del proyecto con el mismo script y los mismos wheels.

## Requisitos de hardware

- No es un modelo neuronal: no requiere VRAM ni GPU para inferencia.
- El motor está escrito en Rust y se ejecuta en CPU; los benchmarks se hicieron en un portátil de 8 hilos y en un sobremesa de 24 hilos.
- La codificación de textos largos aprovecha todos los núcleos disponibles.
- Instalación mediante `pip install kute-engine`; el proyecto también se distribuye como workspace de Rust con CLI (`kute`).
- No se dispone de datos de latencia ni de throughput más allá de los tiempos de los benchmarks citados.

## Comparativa con modelos similares

| Herramienta | Enfoque | Datos de comparacion | Licencia |
|---|---|---|---|
| KUTE 0.5.0 | Motor Rust de tokenizacion (BPE byte-level, sequence-BPE, adaptadores binario/texto/JSON/JSONL) | 2.551.171 tokens; entrenamiento 14,6 s y codificacion 0,31 s en portatil de 8 hilos | MIT o Apache-2.0 |
| Hugging Face `tokenizers` 0.23.2 | Libreria Rust/Python de tokenizacion | 2.703.872 tokens; entrenamiento 27,0 s y codificacion 2,99 s en el mismo portatil | Apache-2.0 |
| tiktoken | Tokenizador de OpenAI; KUTE exporta a su formato | KUTE reporta coincidencia identificador a identificador y mayor velocidad en la misma maquina, sin cifras publicadas | MIT |

No se dispone de comparaciones con otros motores de tokenizacion en la informacion suministrada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene pesos; la ficha se incluye por aparecer en Hugging Face con etiqueta de tokenizador.
- Estado experimental (v0.9): los formatos y las API pueden cambiar antes de la version 1.0; `docs/stability.md` detalla que cambia y como.
- Los cuatro vocabularios de ejemplo se entrenaron con datos sinteticos y solo sirven para probar las herramientas.
- La ventaja de KUTE en numero de tokens (5,6 %) se reduce al 0,8 % cuando se iguala el patron de division de texto; la diferencia principal es la velocidad.
- El contenedor comprimido (`--compress`) es mayor que el simple en mensajes cortos, y en ambos casos la cabecera que nombra el vocabulario domina el tamaño.
- Las firmas Ed25519 solo se comprueban si se ejecuta `kute verify` con las claves de confianza o se sirve con `kute peer serve --require-signature-from`.
- El servidor peer solo acepta vocabularios o propuestas nuevas si se le indica (`--accept-vocabularies`, `--accept-proposals`); las conexiones sin TLS exigen `--insecure-plain` explicito.
- El contrato de adaptador para Holographic Resonance Medium (HRM) es solo una interfaz, sin implementacion asociada.
- No hay datos sobre idiomas soportados, sesgos ni alucinacion porque el motor no produce texto.
- Licencia dual MIT o Apache-2.0: uso comercial permitido bajo los terminos de cualquiera de las dos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kannaka/kute
- Codigo fuente en GitHub: https://github.com/kannaka-labs/kute
- Commit espejo: `620f8c505348cf0a5dceca1a383a0091b491a974`
- Documentacion de estabilidad: `docs/stability.md` (en el repositorio)
- Especificacion KVF 0.1: `specifications/kvf/KVF-0.1.md` (en el repositorio)
- Documentacion MCP: `docs/mcp.md` (en el repositorio)
- Documentacion de firmas: `docs/signing.md` (en el repositorio)
- Especificacion del protocolo peer: `specifications/protocol` (en el repositorio)
- Benchmarks y metodo para reproducirlos: `benchmarks/README.md` (en el repositorio)
- Ejemplos de vocabularios: `examples/vocabularies/` (en el repositorio)
- Instalacion: `pip install kute-engine`
