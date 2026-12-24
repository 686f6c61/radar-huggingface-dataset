# karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw

## Resumen

karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw es un checkpoint cuantizado del modelo multimodal meta-models/Muse-Glimmer-1.5-30B en formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion por trellis que el autor define como agnostica al hardware. El modelo es de tipo image-text-to-text (entrada de imagen y texto, salida de texto) y esta pensado para ejecutarse en un presupuesto de 20 GiB de VRAM con un contexto objetivo de 32k tokens y KV cache en q8, tomando como referencia una NVIDIA RTX A4500 (sm_86).

El checkpoint ocupa 15,66 GB a una tasa efectiva de 3,50 bits por peso (bpw), con el repositorio completo en 17,1 GB, lo que lo situa en el rango de inferencia local en GPUs de gama profesional de 20 GB o consumer de 24 GB. Destaca porque incorpora un drafter especulativo DFlash-2 en GGUF (`muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf`, 1,49 GB, 5 capas, B=16) que permite decodificacion especulativa sin perdida con los runtimes AmpereXceed-Dense (`axd`) y VoltaXceed-Dense (`vxd`).

Es relevante ahora, a diciembre de 2026, porque el formato FITQ 1.0 promete portabilidad entre arquitecturas CUDA (sm_70 a sm_120) y Apple Metal sin reconversion especifica, y porque permite ejecutar un modelo etiquetado como de 30B en 20 GiB de VRAM con cuantizacion por debajo de 4 bits. No obstante, el modelo es una derivada publicada por un usuario y el soporte de runtimes se limita por ahora a herramientas de su mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada en la informacion proporcionada) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub; el nombre del modelo indica 30B y no hay explicacion de la discrepancia |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 32k (contexto objetivo declarado para la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,50 bpw; KV cache q8; drafter DFlash-2 en GGUF VTQ_T4 (T4) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | FITQ 1.0 (`.fitq`); GGUF para el drafter especulativo |
| Tamano del checkpoint | 15,66 GB (3,50 bpw); repositorio 17,1 GB |
| Presupuesto de VRAM | 20 GiB |
| Hardware objetivo de referencia | NVIDIA RTX A4500 20 GB (sm_86) |
| Plataformas CUDA soportadas | sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal |
| Pipeline | image-text-to-text |
| Libreria | fitq |
| Verificacion de integridad | fitq verify PASS, SHA-256 53568e8a86cc1bf7cc6422d3... |
| Fecha de publicacion | 2026-12-20 05:31:02 UTC |
| Descargas / likes | 28 descargas, 0 likes |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B en la documentacion proporcionada. La unica informacion arquitectonica concreta se refiere a la capa de cuantizacion: FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de codificacion por trellis deterministico con distribucion de bits variable sobre el presupuesto total de VRAM. Segun la model card, la asignacion de cuantizacion depende exclusivamente del presupuesto de VRAM (20 GiB), del contexto (32k) y del tipo de KV cache (q8), lo que hace que el archivo `.fitq` generado sea identico entre arquitecturas CUDA soportadas y Apple Metal.

La conversion se realizo en el FITQ Model Factory de EPYC2 (equipado con 3x Tesla V100 sm_70) usando el fork publico `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` (Apache-2.0) y compatible bit a bit con la especificacion FITQ 1.0. El repositorio incluye ademas un drafter especulativo DFlash-2 de 5 capas en GGUF, con tamano de bloque B=16, que soporta decodificacion especulativa 100% sin perdida mediante el flag `--no-relax` en `axd` y `vxd`. No se dispone de datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional a partir de entradas multimodal image-text-to-text, segun la etiqueta de pipeline.
- Procesamiento de imagenes y texto conjuntamente, con salida textual.
- Compatibilidad con decodificacion especulativa sin perdida mediante el drafter DFlash-2 incluido.
- Ejecucion en un presupuesto de 20 GiB de VRAM con contexto de 32k tokens.
- Portabilidad de checkpoint entre CUDA sm_70/80/86/89/90/100/120 y Apple Metal sin reconversion.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (la model card esta en ingles y coreano, pero no detalla un listado de idiomas del modelo).
- Modo thinking/especial: no disponible.

## Casos de uso

- Analisis documental con imagen y texto en entornos locales: el pipeline image-text-to-text permite pasar capturas o paginas escaneadas junto a una instruccion y obtener texto descriptivo, con 32k tokens de contexto para varios documentos en una misma conversacion, sin salida a servicios en la nube.
- Asistente conversacional en puesto de trabajo con GPU de 20 GB: la ventana de 32k y el soporte de etiqueta conversational permiten sesiones multi-turno largas en una RTX A4500 o una GPU consumer de 24 GB, manteniendo el modelo completamente en local.
- Generacion y revision de codigo en pipelines de desarrollo: aunque la model card no confirma tool calling, la naturaleza multimodal y la inclusividad del drafter especulativo permiten usarlo como asistente de codigo con baja latencia (`axd --drafter` con `--no-relax` preserva la salida exacta del modelo sin cuantizacion del muestreo).
- Despliegue en infraestructura heterogenea con modelo unico: al ser el archivo `.fitq` hardware-neutral entre sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, un equipo puede servir el mismo checkpoint en estaciones con V100, A100, RTX 40 o H100 sin reconvertir, lo que simplifica la gestion de artefactos.
- Evaluacion comparativa de cuantizaciones de muy baja bitrate (3,5 bpw): su interes tecnico como caso de estudio de trellis quantization permite comparar contra GGUF o AWQ a bitrate similar midiendo si el modelo base pierde capacidades en tareas multimodales.
- Prototipado de aplicaciones de accesibilidad: descripcion de imagenes a texto desde una GPU RTX con 20 GB, util para lectores de pantalla o generacion de pies de foto automaticos con un modelo de 30B cuantizado.
- Decodificacion especulativa en produccion: el drafter DFlash-2 incluido (1,49 GB) es reutilizable con los checkpoints original y sin censura de Muse-Glimmer-1.5-30B, lo que permite acelerar cualquier variante sin volver a entrenar un drafter.
- Investigacion sobre cuantizacion por trellis: el formato FITQ esta documentado en formato abierto y su verificacion `fitq verify` produce un SHA-256 auditable, lo que interesa a grupos que replican resultados de compresion extrema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificacion de integridad (`fitq verify PASS`) y las sumas SHA-256; no aporta MMLU, HumanEval, GSM8K ni ninguna otra metrica de calidad.

## Requisitos de hardware

- VRAM estimada: 20 GiB en el presupuesto declarado, repartidos entre pesos (15,66 GB a 3,50 bpw), KV cache en q8 y el drafter opcional (1,49 GB). Solo el fichero `.fitq` cabe en GPUs de 24 GB con algo de margen para el runtime; en 20 GB entra justo.
- GPUs recomendadas: RTX A4500 20 GB (objetivo de referencia, sm_86), A100 (sm_80), H100 (sm_90), RTX 30/40/50 en versiones con 24 GB o mas, y V100 (sm_70, 32 GB) mediante el fork `fitq-Volta`. No se soportan explicitamente GPUs con menos de 20 GB de VRAM.
- Consumer: cabe en RTX 4090 (24 GB), RTX 3090/3090 Ti (24 GB), RTX 5090 si es compatible con sm_120 y tiene 32 GB. En tarjetas de 16 GB o menos no es adecuado sin reducir contexto.
- Opciones de despliegue: los runtimes `axd` (AmpereXceed-Dense) y `vxd` (VoltaXceed-Dense) del autor soportan oficialmente el formato `.fitq` y la decodificacion especulativa con DFlash-2. No hay soporte documentado en vLLM, llama.cpp, Ollama o TGI para `.fitq`. El drafter DFlash-2 en GGUF es compatible con `axd`/`vxd`, no con llama.cpp.
- Latencia y throughput: no disponible. No hay cifras medidas de tokens por segundo ni de aceleracion esperada del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue disponible |
|---|---|---|---|---|---|
| karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw | 2,77B segun metadatos (30B en nombre) | 32k | FITQ 1.0 3,50 bpw + drafter DFlash-2 GGUF | Apache-2.0 | axd/vxd (runtimes del autor) |
| meta-models/Muse-Glimmer-1.5-30B | 30B (base) | No disponible | Sin cuantizar | Apache-2.0 | No disponible en la info proporcionada |
| Checkpoints sin censura de Muse-Glimmer-1.5-30B | 30B (base) | No disponible | Depende de la variante | Apache-2.0 (heredada) | Compartible con el drafter DFlash-2 |
| Cuantizaciones GGUF de la misma familia | No disponible | No disponible | GGUF (tipos no especificados) | Apache-2.0 | llama.cpp / Ollama (si existe la variante, no confirmado aqui) |

No se dispone de informacion sobre otros modelos directamente comparables de la misma categoria publicados en la documentacion facilitada; la comparativa se limita a las variantes citadas en la propia model card.

## Limitaciones y advertencias

- Discrepancia de parametros: el repositorio declara 2.772.159.744 parametros en metadatos del Hub mientras el nombre y la descripcion indican 30B. No hay explicacion en la model card; conviene verificar el modelo base antes de asumir procedencia o rendimiento de un 30B.
- Ecosistema de ejecucion muy restringido: solo los runtimes `axd` y `vxd` (mismo autor) soportan oficialmente `.fitq`. No hay soporte declarado en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Riesgo de alucinacion y perdida de calidad a 3,50 bpw: cuantizar por debajo de 4 bits introduce degradacion; no hay benchmarks que cuantifiquen cuanto pierde el modelo base en tareas multimodales.
- Sin datos de idiomas ni de seguridad del modelo base: no se puede confirmar el soporte de castellano ni el comportamiento en dominios sensibles.
- Procedencia y gobernanza: modelo publicado por un usuario individual (karwin7664) a partir de un base model llamado meta-models/Muse-Glimmer-1.5-30B; el licenciamiento Apache-2.0 se hereda, pero conviene revisar `LICENSE` del repositorio.
- Hardware: la ejecucion en GPUs con menos de 20 GB de VRAM no esta contemplada; incluso en 20 GB el margen es muy ajustado si se aumenta el contexto o se activa el drafter.
- Totalizacion de datos: la model card contiene secciones en coreano e ingles, y algunas etiquetas de interfaz; no se ha publicado informacion sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Fork FITQ Volta (wjsghk7664): https://github.com/wjsghk7664/fitq-Volta
- Runtime AmpereXceed-Dense (`axd`): https://github.com/wjsghk7664/AmpereXceed-Dense
- Runtime VoltaXceed-Dense (`vxd`): https://github.com/wjsghk7664/VoltaXceed-Dense
- Sumas SHA-256 del repositorio: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw/blob/main/SHA256SUMS.txt
- Licencia del repositorio: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw/blob/main/LICENSE
