# karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw

## Resumen

Este repositorio no contiene un modelo completo, sino un paquete de tablas Engram cuantizadas (n-gram lookup tables) para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo publica el usuario karwin7664 bajo el esquema FITQ 1.0 (packedrow, 4,06 bits por peso) y ocupa 99,84 GB, lo que supone una reduccion del 50,8 % frente a las tablas originales en FP8 (202,76 GB). Las tablas incluidas corresponden a layers.1.engram.embed.weight y layers.14.engram.embed.weight, con 768.022.850 filas de dimension 256.

El problema que resuelve es el de evitar duplicar ~100-203 GB de tablas Engram identicas en cada release cuantizado del modelo base (2.0, 2.5, 3.0, 3.25 y 3.5 bpw). En lugar de reempaquetarlas en cada variante, este unico paquete compartido se combina con cualquier release FITQ con --table omit mediante el ensamblador open source fitq-engram-assembler, escrito en Python puro sin dependencias externas.

Es relevante porque permite reducir el coste de almacenamiento y descarga de variantes cuantizadas de un modelo grande, manteniendo una fidelidad medida de similitud coseno por fila de 0,99752 frente al original FP8. No obstante, el modelo base DeepSeek-V4.1-Flash-1214 no esta documentado en la informacion disponible, por lo que las especificaciones de arquitectura, parametros o contexto del modelo completo no se pueden confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de tablas Engram (n-gram lookup tables) para un modelo base no disponible |
| Parametros totales | No disponible (el paquete contiene 768.022.850 filas x 256 dimensiones en dos capas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.0 packedrow t4, effort keep64, 4,06 bpw |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | FITQ (fichero engram_4bpw.fitq) |

## Arquitectura y entrenamiento

El repositorio aloja exclusivamente las tablas de embedding Engram de las capas 1 y 14 del modelo base DeepSeek-V4.1-Flash-1214, cuantizadas con el esquema FITQ 1.0 en modo packedrow t4 con effort keep64 a 4,06 bits por peso. Las tablas originales suman 768.022.850 filas de dimension 256 y ocupan 202,76 GB en FP8; tras la cuantizacion pasan a 99,84 GB (92,99 GiB), una reduccion de 102,92 GB.

La fidelidad medida frente al original FP8 es de 0,99752 de similitud coseno por fila, dentro del 0,025 % del resultado con keep1024. El paquete supera la verificacion oficial fitq verify (ok=True, errors=[], warnings=[]). No se dispone de informacion sobre la arquitectura completa del modelo base, los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- El paquete no es un modelo ejecutable por si mismo: contiene unicamente tablas Engram que deben ensamblarse con un modelo base FITQ con --table omit.
- Al ensamblarse, las tablas proporcionan al modelo base las representaciones n-gram de las capas 1 y 14.
- No se dispone de informacion sobre capacidades de generacion de texto, razonamiento, codigo, matematicas o vision del modelo base.
- No se dispone de informacion sobre soporte de tool calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre capacidades multilingues.
- No se dispone de informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- Distribucion de variantes cuantizadas: en lugar de publicar un release de 2,0 bpw con las tablas Engram duplicadas, se publica el modelo con --table omit y este paquete compartido una sola vez, reduciendo el almacenamiento total en ~100 GB por variante.
- Ensamblaje local sin GPU: con fitq-engram-assembler (Python 3.9+ stdlib, I/O en streaming de 8 MiB con verificacion SHA-256) se combina el paquete con el modelo base en una maquina sin PyTorch ni GPU.
- Verificacion de integridad en pipelines de MLOps: el ensamblador y la herramienta fitq verify permiten comprobar SHA-256 y consistencia del checkpoint antes de desplegarlo.
- Despliegue en entornos con almacenamiento limitado: al reducir las tablas de 202,76 GB a 99,84 GB, el checkpoint ensamblado de 2,0 bpw pasa de ~401,4 GB a ~298,5 GB, lo que facilita su almacenamiento en nodos con discos de menor capacidad.
- Reproducibilidad de cuantizaciones: al fijar la tabla Engram a 4,06 bpw con una fidelidad medida de 0,99752, se estandariza la calidad de las tablas entre todas las variantes bpw del modelo.
- Archivado a largo plazo: el paquete unico con SHA-256 documentado (2b57cc4ba261d4934faaeda5f5b800c24ca3d24c32bbc1ccc4bdb8b4239a2c9f) sirve como artefacto de referencia para reconstruir cualquier variante cuantizada en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad es la similitud coseno por fila de 0,99752 frente al original FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo; el paquete por si solo ocupa 99,84 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo documentado es el ensamblaje con fitq-engram-assembler y la verificacion con fitq verify.
- Latencia y throughput: no disponible.
- Requisitos de ensamblaje: Python 3.9 o superior, sin dependencias externas, con I/O en streaming de 8 MiB y verificacion SHA-256.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw | Paquete de tablas Engram cuantizadas | 99,84 GB | No disponible | MIT | Publicado |
| DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 | Modelo base cuantizado con --table omit | 198,65 GB | No disponible | MIT | Publicado |
| DeepSeek-V4.1-Flash-1214 (original) | Modelo base | No disponible | No disponible | MIT | Referenciado |

No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin ensamblarlo con un modelo base FITQ con --table omit no puede ejecutarse.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia MIT del paquete deriva de la licencia del modelo base; conviene revisar los terminos del modelo original antes de uso comercial.
- La cuantizacion a 4,06 bpw introduce una perdida de fidelidad medida (similitud coseno 0,99752), no identica al original FP8.
- El paquete solo cubre las capas 1 y 14; otras capas o componentes del modelo base no estan incluidos.
- El modelo base DeepSeek-V4.1-Flash-1214 no esta documentado en la informacion disponible, por lo que no se pueden confirmar sus especificaciones ni su comportamiento en produccion.
- Las variantes 2,5, 3,0, 3,25 y 3,5 bpw se anuncian como proximas, no disponibles en el momento de la publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Ensamblador: https://github.com/wjsghk7664/fitq-engram-assembler
- Variante 2.0 bpw: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4
- Fichero SHA256SUMS.txt: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw/blob/main/LICENSE
