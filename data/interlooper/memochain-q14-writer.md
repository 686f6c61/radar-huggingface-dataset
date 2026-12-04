# Interlooper/memochain-q14-writer

## Resumen

MemoChain Q14 writer es un conjunto de pesos entrenados para MemoChain, un sistema de memoria verificable de tamano constante para modelos de lenguaje desarrollado por Interlooper (repositorio Omodaka9375/memochain). No es un modelo generativo autonomo: es el denominado "writer" de una regla Delta en precision entera (Q14, int16) que comprime cualquier flujo de documentos en un estado fijo de 22.528 bytes (11 cabezas x 32 claves x 32 valores). El archivo `weights.bin` ocupa 3,6 MB y sustituye al writer determinista por defecto que incorpora MemoChain, manteniendo exactamente la misma estructura de capsula de 22 KB.

Su relevancia reside en que el estado resultante es bit-identico entre implementaciones en Python, Rust nativo y la zkVM SP1, lo que permite generar recibos SHA-256 reproducibles y verificables criptograficamente. Segun la model card, la capsula de 22 KB igualo a un profesor de memoria por cross-attention de 4,10 MB (181,8 veces mayor) en QA estilo PersonaMem con Qwen3-8B sobre 4.237 preguntas retenidas: 58,18 % en modo closed-book, 64,69 % con la capsula y 64,76 % con el profesor.

El modelo se publica bajo licencia Apache 2.0, con fecha de creacion el 29 de noviembre de 2026, cero descargas y cero likes en el momento de la consulta. La libreria declarada es `memochain` y el pipeline no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regla Delta entera (Q14, int16) sobre estado fijo de 11 cabezas x 32 claves x 32 valores; no es un transformer |
| Parametros totales | no disponible (pesos de 3,6 MB en `weights.bin`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el estado de memoria es de tamano constante (22.528 bytes) independientemente de la longitud de entrada |
| Tipos de cuantizacion | Q14 fixed-point int16 (formato nativo del writer) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propio (`weights.bin`) con checksum SHA-256 |

## Arquitectura y entrenamiento

MemoChain no es un modelo de lenguaje, sino un mecanismo de memoria externa que pliega un flujo de documentos en una capsula de 22.528 bytes mediante una regla Delta implementada solo con aritmetica entera. El writer Q14 aqui publicado replica la misma estructura de estado que el writer determinista de reserva, pero sus pesos se entrenaron de extremo a extremo a traves de la entropia cruzada de un decoder Qwen3 congelado, sin modelo profesor (destilacion evitada). El entrenamiento uso datos en formato Memorilla pv4 y sesiones de dominio de programacion.

La innovacion principal es la reproducibilidad bit a bit: dado el mismo input y estos pesos, Python, Rust nativo y la zkVM SP1 generan digests de estado identicos, lo que habilita cadenas de recibos SHA-256 verificables. Los detalles de entrenamiento, ablaciones y resultados negativos se documentan en DESIGN.md (fases 1 a 22) del repositorio. El digest esperado de `weights.bin` es `626e2089fe38bc593ebf8421873739438aa47b86408db10bafc4eb424f82d67b`, identico al asset de las releases v0.1.0 y v0.2.0 de GitHub.

## Capacidades

- Compresion de flujos de documentos en un estado de memoria fijo de 22.528 bytes, independiente de la longitud de la entrada.
- Generacion de digests de estado reproducibles y verificables (SHA-256) entre Python, Rust y zkVM SP1.
- Memoria de largo plazo para agentes LLM: recuperacion de informacion de sesiones previas mediante QA sobre la capsula.
- Integracion como proxy compatible con backends OpenAI (`MEMOCHAIN_BACKEND_BASE_URL`), montando los pesos con `MEMOCHAIN_CHECKPOINT`.
- Funcionamiento sin descargas adicionales gracias al writer determinista de reserva cuando no se monta checkpoint.
- Soporte de pruebas criptograficas de integridad mediante cadenas de recibos (receipt chains).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso propias; estas dependen del modelo LLM al que se acople MemoChain.

## Casos de uso

- Memoria persistente para agentes conversacionales: el writer pliega el historial de sesiones en una capsula de 22 KB que se inyecta como contexto, permitiendo recordar interacciones previas sin crecimiento del contexto y con coste de almacenamiento constante.
- Auditoria verificable de agentes: cada estado genera un digest SHA-256 reproducible en zkVM SP1, lo que permite demostrar a terceros que la memoria de un agente no fue alterada entre ejecuciones.
- Sistemas de atencion al cliente con Qwen3-8B u otro backend compatible: la capsula eleva la precision en QA de tipo PersonaMem de 58,18 % a 64,69 %, util para recuperar preferencias del cliente a lo largo de conversaciones largas.
- Asistentes de programacion con memoria de repositorio: el entrenamiento incluyo sesiones de dominio de codigo, por lo que la capsula puede retener decisiones de diseno y convenciones de un proyecto entre sesiones.
- Despliegue en entornos con restricciones de almacenamiento: 22 KB de estado frente a 4,10 MB del profesor de cross-attention (181,8 veces menor) facilitan la operacion en dispositivos embebidos o edge.
- Verificacion de integridad en pipelines CI/CD: el comando `sha256sum -c weights.bin.sha256` y los recibos de estado permiten validar que el checkpoint desplegado coincide con el publicado antes de cada ejecucion.
- Investigacion en memorias de LLM: la publicacion incluye ablaciones y resultados negativos en DESIGN.md, util para reproducir experimentos de memoria de tamano constante.

## Benchmarks y rendimiento

| Benchmark | Closed-book | Con capsula MemoChain | Profesor cross-attention (4,10 MB) |
|---|---|---|---|
| PersonaMem-style QA (Qwen3-8B, 4.237 preguntas retenidas) | 58,18 % | 64,69 % | 64,76 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia del writer: no disponible; el artefacto pesa 3,6 MB y el estado generado es de 22 KB, por lo que el coste de memoria es despreciable frente al del LLM subyacente.
- GPU recomendadas: no aplica al writer; el LLM acoplado (por ejemplo, Qwen3-8B) requiere hardware acorde a su tamano (una RTX 4090 de 24 GB o una A100/H100 para mayor throughput).
- Cabe en cualquier GPU consumer e incluso en CPU para el calculo del estado; el cuello de botella es el backend LLM.
- Opciones de despliegue: contenedor `ghcr.io/omodaka9375/memochain:latest` con el proxy en el puerto 9000, montando `weights.bin` en `/checkpoints/weights.bin` y definiendo `MEMOCHAIN_CHECKPOINT` y `MEMOCHAIN_BACKEND_BASE_URL`. El backend LLM debe exponer una API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Tamano de memoria | Precision QA (PersonaMem-style) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemoChain Q14 writer | Memoria de tamano constante, regla Delta entera | 22 KB | 64,69 % | Apache 2.0 | Hugging Face + GitHub |
| Profesor cross-attention (referencia interna) | Memoria por cross-attention | 4,10 MB | 64,76 % | no disponible | no disponible |
| MemoChain writer determinista de reserva | Memoria de tamano constante, regla Delta entera | 22 KB | no disponible | Apache 2.0 | Incluido en el contenedor |

No se dispone de datos de otros sistemas de memoria de tamano constante comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por si mismo; requiere un backend LLM compatible con la API de OpenAI.
- La mejora medida (64,69 % frente a 64,76 % del profesor) se obtiene en un unico benchmark de estilo PersonaMem con Qwen3-8B; no hay evidencia de generalizacion a otros dominios o idiomas.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre datos Memorilla pv4 y sesiones de codigo, lo que puede sesgar el rendimiento hacia esos dominios.
- Riesgo de alucinacion heredado del LLM subyacente; la capsula solo aporta contexto recuperado, no verifica la veracidad de las respuestas.
- La verificacion bit a bit depende de usar exactamente estos pesos (digest `626e2089...`); cualquier modificacion rompe la reproducibilidad entre Python, Rust y SP1.
- El repositorio presenta 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del backend LLM y de la zkVM SP1 empleados.
- El estado de 22 KB impone un limite de capacidad de memoria; no se documenta su comportamiento con flujos de documentos muy extensos o con consultas que requieran recuperacion de detalles finos.

## Enlaces

- Hugging Face: https://huggingface.co/Interlooper/memochain-q14-writer
- Repositorio GitHub: https://github.com/Omodaka9375/memochain
- Paper (PDF): https://github.com/Omodaka9375/memochain/blob/public/paper/main.pdf
- Documentacion de diseno y ablaciones: https://github.com/Omodaka9375/memochain/blob/public/DESIGN.md
- Imagen de contenedor: ghcr.io/omodaka9375/memochain:latest
- Descarga directa de pesos: https://huggingface.co/Interlooper/memochain-q14-writer/resolve/main/weights.bin
- Checksum: https://huggingface.co/Interlooper/memochain-q14-writer/resolve/main/weights.bin.sha256
