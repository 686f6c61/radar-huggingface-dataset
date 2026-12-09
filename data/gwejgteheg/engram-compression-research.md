# gwejgteheg/engram-compression-research

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un códec de compresión sin pérdida para tablas Engram en formato BF16, junto con una tabla Engram comprimida del modelo Qwen4-35B-A3B. Lo publica el usuario gwejgteheg como prueba de concepto y está etiquetado con la licencia Apache 2.0. El objetivo es reducir el espacio en disco que ocupan los pesos de precisión completa sin alterar ni un bit de la información original.

El problema que aborda es concreto: la tabla Engram BF16 de Qwen4-35B-A3B ocupa 41 GB y la mayor parte de su redundancia está en el campo exponente. Aplicando un modelo entrópico de orden 0 con rANS sobre la magnitud de 15 bits, el autor consigue un ratio de compresión de 0,6545 (un 34,5 % menos), superando a zstd -19 (22 %) y xz -9 (30 %). El resultado se acerca al de cuantizar la tabla a Q8 (26,8 GB frente a 21,8 GB), pero manteniendo la precisión BF16 intacta.

La relevancia es acotada pero real: sirve para almacenamiento en frío de pesos de precisión completa, para distribuir tablas Engram por red con menos ancho de banda y como base para integrar descompresión en el pipeline de carga de llama.cpp. No es un modelo entrenado ni inferible por sí mismo; es una herramienta de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de compresión sin pérdida (rANS de orden 0) sobre tabla Engram BF16; no es un modelo neuronal |
| Parametros totales | no disponible (el modelo de origen, Qwen4-35B-A3B, no se detalla en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin pérdida (ratio 0,6545); referencia comparativa a Q8 de la tabla Engram (21,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `engram-BF16.gguf_file`), contenedor propio `.er` con cabecera `ENGRANS1` |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal. El códec se apoya en una observación estadística medida sobre una muestra de 512 MiB de la tabla: el bit de signo tiene entropía 0,9999 bits, el exponente de 8 bits 2,5481 bits, la mantisa condicionada al exponente 6,9211 bits y el valor completo de 16 bits 10,4690 bits. Eso fija un límite teórico de orden 0 de ratio 0,6543, y el códec lo alcanza con un 0,03 % de margen.

La implementación almacena el signo en crudo (1 bit por valor) y codifica entrópicamente la magnitud de 15 bits con un modelo rANS estático de orden 0: estado de 32 bits, cuatro flujos intercalados y tablas de frecuencia escaladas a 2^20. Los datos se dividen en 610 bloques independientes de 2^25 valores, cada uno con su propia tabla, lo que permite paralelizar con OpenMP y hace el formato seekable. El contenedor incluye una cabecera de 64 bytes, los bytes de cabecera GGUF en crudo, un chunk por bloque y un índice de 16 bytes por bloque (offset y longitud). La innovación respecto a DFloat11 (arXiv:2504.11651) es usar rANS sobre la magnitud completa en lugar de Huffman sobre el exponente; está pensado para almacenamiento, no para descompresión al vuelo en GPU.

## Capacidades

- Compresión sin pérdida de tablas Engram BF16 con verificación round-trip por fila.
- Descompresión paralela con OpenMP y verificación in situ contra el fichero original (`ver`), sin fichero temporal.
- Codificación configurable: precisión de tablas de frecuencia (`-T`), valores por bloque (`-b`), bytes de cabecera en crudo (`-H`) y número de hilos (`-j`).
- Formato seekable por bloques independientes, apto para acceso parcial.
- Fallback sin compilar el códec: transformadas de plano `split3`/`join3` y `split2`/`join2` combinadas con zstd -19 --long=27.
- Integración con llama.cpp: el fichero descomprimido se pasa con `--ple` o se renombra como tabla del quant correspondiente.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling: no es un modelo generativo.

## Casos de uso

- Almacenamiento en frío de pesos de precisión completa: guardar la tabla Engram BF16 en 26,8 GB en lugar de 41 GB permite archivar más variantes en el mismo volumen sin renunciar a la precisión original, algo relevante cuando se conservan checkpoints de referencia.
- Distribución de tablas Engram por red: reducir el tamaño un 34,5 % baja el ancho de banda y el tiempo de descarga de 41 GB a 26,8 GB, con verificación sha256 disponible para integridad.
- Pipeline de carga en llama.cpp: el fichero `.er` se descomprime a un GGUF estándar y se pasa con `--ple` o se renombra como tabla del quant; encaja en scripts de arranque previos a la inferencia.
- Archivado reproducible con verificación: el subcomando `ver` compara in situ contra el original y evita ficheros temporales, útil en pipelines de CI que validan artefactos.
- Investigación sobre compresión de pesos: el código y las tablas de entropía publicadas sirven de base para experimentar con otros modelos o con variantes del códec (por ejemplo, cambiar `-T` o el tamaño de bloque).
- Sustituto de cuantización cuando se exige BF16: frente a la tabla Q8 (21,8 GB), esta opción ocupa más (26,8 GB) pero conserva la precisión completa, útil si se quiere evitar cualquier pérdida aunque Unsloth indique que Q8 no aporta ganancias medibles.

## Benchmarks y rendimiento

Muestra de 512 MiB de los datos del tensor, con verificación round-trip por fila:

| Metodo | Ratio | Encode | Decode |
|---|---|---|---|
| zstd -19 | 0,7759 | 45,9 s | 0,59 s |
| zstd -19 --long=27 | 0,7711 | 45,3 s | 0,86 s |
| xz -9 | 0,6995 | 197,9 s | 20,6 s |
| bzip2 -9 | 0,6923 | 44,5 s | 23,2 s |
| byte shuffle (`split2`) + zstd -19 | 0,6677 | 87,2 s | 0,31 s |
| `split3` + zstd -19 --long, signo en crudo | 0,6624 | 115,8 s | 0,62 s |
| rANS orden 0 (este codec) | 0,6546 | 0,81 s | 0,37 s |

Fichero completo en un Ryzen 9 3900X de 24 núcleos: encode 67 s (609 MB/s), decode y verificación 50 s (814 MB/s). El decodificado consume unos 106 MB de RAM por hilo. Como referencia adicional, sobre una porción de 256 MiB de la misma tabla, `lz4 -9` llega a 0,9916 y una codificación estilo DFloat11 (Huffman sobre el exponente, signo y mantisa en crudo) alcanza 0,6615.

## Requisitos de hardware

- VRAM: no aplica; es una herramienta de CPU. El decodificado usa unos 106 MB de RAM por hilo.
- Disco: unos 41 GB libres para descomprimir el fichero completo; el `.er` comprimido ocupa 26,8 GB.
- CPU: cualquier x86-64 con soporte OpenMP; `-march=native` optimiza para la CPU local, se puede omitir para un binario portable.
- GPU: no requerida para el códec; el fichero resultante se usa después en llama.cpp, que sí puede aprovechar GPU según el quant.
- Despliegue: compilación con `gcc` o `clang` (`-O3 -march=native -fopenmp`); el resultado se integra en llama.cpp con `--ple`. Alternativa sin compilar: `split3` más zstd -19 --long=27.
- Rendimiento medido: encode 609 MB/s y decode 814 MB/s en 24 núcleos; en la muestra de 512 MiB, 0,81 s de encode y 0,37 s de decode.

## Comparativa con modelos similares

| Alternativa | Tipo | Ratio | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este códec (rANS orden 0) | Códec de almacenamiento | 0,6546 | 0,81 s encode / 0,37 s decode (512 MiB) | Apache 2.0 | Hugging Face |
| DFloat11 (arXiv:2504.11651) | Huffman sobre exponente, descompresión en GPU | 0,6615 (medido en 256 MiB) | no disponible | no disponible | Paper |
| zstd -19 --long=27 | Compresor general | 0,7711 | 45,3 s / 0,86 s | BSD | Estándar |
| xz -9 | Compresor general | 0,6995 | 197,9 s / 20,6 s | Dominio público | Estándar |
| Tabla Engram Q8 (Unsloth) | Cuantización con pérdida | 21,8 GB (frente a 26,8 GB) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes; cualquier expectativa en ese sentido es un error de categoría.
- El códec está especializado en tablas Engram BF16; su ratio depende de la distribución del exponente y no se garantiza en otros tensores o arquitecturas.
- El ratio de 0,6545 se midió sobre una muestra de 512 MiB y se confirma en el fichero completo, pero no hay validación en otros modelos.
- El decodificado requiere unos 41 GB de disco libre y un compilador con OpenMP; el fallback con zstd evita compilar pero empeora el ratio (0,6624).
- La tabla comprimida corresponde a Qwen4-35B-A3B; no se incluyen pesos del modelo ni información sobre sesgos, alucinación o idiomas, que dependen del modelo de origen.
- Licencia Apache 2.0 permite uso comercial del códec, pero la tabla subyacente y el modelo Qwen4-35B-A3B pueden tener condiciones propias que no se detallan aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una prueba de concepto sin validación comunitaria.
- El autor reconoce que la aplicación es "bastante nicho"; conviene tratarlo como experimento reproducible más que como componente de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gwejgteheg/engram-compression-research
- Paper DFloat11: https://arxiv.org/abs/2504.11651
- Notas de Unsloth sobre Engram en Qwen4-35B-A3B: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/README.md
- Tabla Engram BF16 de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/main/engram/Qwen4-35B-A3B-engram-BF16.gguf_file
