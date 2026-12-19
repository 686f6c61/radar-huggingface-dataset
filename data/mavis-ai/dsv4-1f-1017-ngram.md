# mavis-ai/DSv4.1F-1017-NGram

## Resumen

DSv4.1F-1017-NGram es un repositorio de artefactos publicado por mavis-ai que contiene las dos tablas n-gram (Engram) del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek-AI, correspondientes a las capas 1 y 14. No es un modelo completo, sino un componente extraido del checkpoint oficial y redistribuido en un formato reorganizado para su uso con la pila R.E.V.I.S. sobre Apple silicon. Cada fila de las tablas almacena 256 valores en FP8 (E4M3) seguidos de 8 escalas E8M0, con una escala por cada 32 valores, de modo que la reconstruccion (valor x escala) es exacta y no se ha redondeado ningun dato.

El paquete ocupa 202,8 GB en total, repartidos en dos ficheros safetensors de aproximadamente 101,4 GB cada uno (384.006.168 filas la tabla de la capa 1 y 384.016.682 filas la de la capa 14), mas un mapa de tokens comprimido de 517.120 bytes con 99.092 clases. Es un requisito obligatorio para el pack cuantizado mavis-ai/DSv4.1F-1017-Q2.5T (R.E.V.I.S. v1.3.5 y posteriores): debe colocarse junto al directorio del pack y una sola copia sirve para todos los niveles del modelo.

Su relevancia es acotada pero clara: permite reproducir el comportamiento de las tablas Engram del checkpoint original de DeepSeek-V4.1-Flash-1017 en hardware Apple sin descargar el modelo completo, y documenta de forma verificable la procedencia (revision upstream `1bae0e1088993b9b82de08f59de5be5a34e42170`, shards `model-00047` y `model-00048-of-00048`) mediante hashes y sumas SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas n-gram (Engram) extraidas de un transformer multimodal; no es un modelo autonomo |
| Parametros totales | No disponible (el repo contiene 2 tablas de 384.006.168 y 384.016.682 filas x 256 valores FP8) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) con escala E8M0 por cada 32 valores; unica anchura de bits publicada |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cabecera de 4.096 bytes por fichero) + `engram-token-map.bin` + `engram-artifact.json` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es una copia reorganizada ("re-laid") de dos tensores Engram del checkpoint oficial DeepSeek-V4.1-Flash-1017. Cada fila de las tablas se recompone como un registro de 264 bytes: 256 valores FP8 E4M3 seguidos de 8 escalas E8M0, con una escala compartida por cada grupo de 32 valores. El autor indica explicitamente que ningun valor fue modificado y que el producto valor x escala es exacto, por lo que no hay perdida adicional respecto al checkpoint original.

Los ficheros incluidos son `engram-L01.safetensors` (tabla de la capa 1, 101.377.632.448 bytes), `engram-L14.safetensors` (tabla de la capa 14, 101.380.408.144 bytes), `engram-token-map.bin` (mapa de tokens comprimido oficial, int32 x 129.280 con 99.092 clases) y `engram-artifact.json` (constantes de hash, shard de origen, digest de cada tabla y digest del payload). El repositorio incluye un fichero `SHA256SUMS` para verificar la integridad tras la descarga. No se documentan datos de entrenamiento, tokens vistos ni tecnicas de alineacion, porque el material es un extracto de pesos y no una ficha de entrenamiento.

## Capacidades

- Almacenamiento y recuperacion de las tablas n-gram (Engram) de las capas 1 y 14 de DeepSeek-V4.1-Flash-1017 en formato FP8 E4M3 con escalas E8M0.
- Integracion con la pila R.E.V.I.S. (v1.3.5 y posteriores) sobre Apple silicon: Q.E.L.V.A.R.I. localiza el directorio por sus ficheros, con cualquier nombre de carpeta.
- Compatibilidad con todos los niveles (tiers) del pack mavis-ai/DSv4.1F-1017-Q2.5T con una sola copia de las tablas.
- Mapa de tokens comprimido oficial (129.280 entradas, 99.092 clases) para la correspondencia token-clase.
- Verificacion de procedencia e integridad mediante hashes y `SHA256SUMS`.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente por si mismo: esas funciones residen en el modelo base y en el pack cuantizado.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1017 cuantizado en Apple silicon: colocar este directorio junto al pack Q2.5T permite a R.E.V.I.S. v1.3.5+ cargar las tablas Engram requeridas sin descargar el checkpoint completo de 202,8 GB adicionales.
- Reproduccion de inferencia multimodal en Mac: el pipeline declarado es image-text-to-text y las tablas Engram forman parte del mecanismo n-gram del modelo base, por lo que este repositorio es un prerequisito para ejecutar ese pipeline en hardware Apple.
- Auditoria de procedencia de pesos: `engram-artifact.json` y `SHA256SUMS` permiten verificar que las tablas corresponden a la revision `1bae0e1088993b9b82de08f59de5be5a34e42170` y a los shards `model-00047`/`model-00048-of-00048` del checkpoint oficial.
- Migracion desde instalaciones antiguas: si el pack anterior contenia la carpeta `engram/`, moverla fuera del pack (con cualquier nombre) la convierte en este repositorio sin nueva descarga; util para actualizar a v1.3.5 sin re-bajar 202,8 GB.
- Investigacion sobre tablas n-gram en LLM: el formato fila a fila (256 valores FP8 + 8 escalas E8M0) facilita el analisis directo de los tensores Engram y de la distribucion de escalas por bloque de 32.
- Servido de un unico juego de tablas para varios tiers: en entornos con varios niveles de cuantizacion del mismo modelo, una sola copia de este directorio sirve a todos, simplificando el almacenamiento en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene unicamente tensores de tablas n-gram y metadatos; no se proporcionan metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- Almacenamiento: 202,8 GB para el repositorio completo (dos safetensors de ~101,4 GB cada uno, mas ficheros auxiliares de menos de 1 MB).
- VRAM/RAM para inferencia: no disponible como modelo autonomo; las tablas se cargan como parte del pack Q2.5T en Apple silicon, cuyo requisito de memoria no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. El autor orienta el uso a Apple silicon (tag `apple-silicon`), no a GPUs NVIDIA.
- Cabe en GPU consumer: no disponible; el tamano de 202,8 GB excede la memoria de cualquier GPU consumer actual si se cargara completo en memoria.
- Opciones de despliegue: pila R.E.V.I.S. (v1.3.5+) con Q.E.L.V.A.R.I. sobre Apple silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/DSv4.1F-1017-NGram | Tablas Engram extraidas (FP8 E4M3 + E8M0) | 202,8 GB (2 tablas) | No disponible | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Modelo completo multimodal (image-text-to-text) | No disponible | No disponible | No disponible en la informacion | Hugging Face (upstream) |
| mavis-ai/DSv4.1F-1017-Q2.5T | Pack cuantizado que requiere este repositorio | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo de artefacto, tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo utilizable por si solo: sin el pack Q2.5T y la pila R.E.V.I.S. no genera texto ni realiza ninguna tarea de inferencia.
- Requiere R.E.V.I.S. v1.3.5 o posterior; las versiones anteriores esperaban la carpeta `engram/` dentro del pack y v1.3.5 ya no lee tablas dentro del pack.
- Unica anchura de bits publicada (FP8 E4M3 con escalas E8M0); no hay versiones en otras precisiones, lo que limita el ajuste de memoria en entornos con menos RAM.
- Tamano muy elevado (202,8 GB) para un componente auxiliar; en discos de capacidad limitada puede ser inviable.
- El autor declara no reclamar la propiedad del modelo; todos los derechos pertenecen a DeepSeek-AI y la redistribucion se hace bajo licencia MIT. Conviene verificar las condiciones del modelo base para usos comerciales.
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica, ya que el repositorio no contiene un modelo generativo.
- La fecha de creacion del repositorio (2026-12-09) y el modelo base DeepSeek-V4.1-Flash-1017 no permiten contrastar su comportamiento con benchmarks publicos en la informacion disponible.
- Riesgo de integridad si la descarga se interrumpe: debe comprobarse el directorio contra `SHA256SUMS` antes de usar las tablas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mavis-ai/DSv4.1F-1017-NGram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack que lo requiere: https://huggingface.co/mavis-ai/DSv4.1F-1017-Q2.5T
- Revision upstream citada: `1bae0e1088993b9b82de08f59de5be5a34e42170` (shards `model-00047` y `model-00048-of-00048` de DeepSeek-V4.1-Flash-1017)
- Licencia: fichero `LICENSE` del repositorio (MIT)
