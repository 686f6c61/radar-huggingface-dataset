# FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5

## Resumen

Amuse-Glummer-30B-v1-EXL2.5 es un repositorio de cuantizaciones comunitarias en formato EXL2.5 del modelo TheDrummer/Amuse-Glummer-30B-v1, un fine-tune de 30.000 millones de parametros construido sobre Meta Muse Glimmer 1.5 30B. Lo publica el usuario FaustianDeal y no introduce ningun entrenamiento adicional: se limita a convertir el checkpoint BF16 original a pesos EXL2.5 con distintas tasas de bits para reducir el requisito de VRAM sin cambiar el comportamiento del modelo base.

El interes practico del repositorio esta en que ofrece seis variantes (2U, 3U, 4U, 5U, 6U y 8U bits por peso) con cuantizacion Hadamard/AWQ y cuantizacion dinamica de cabezas con HB16, lo que permite desplegar un modelo de 30B en GPUs de consumo o en GPUs de datacenter con margen para contexto largo. No obstante, el propio autor advierte de que las variantes de baja precision son experimentales y de que las pruebas realizadas no establecen calidad relativa, compatibilidad con vision ni equivalencia con benchmarks.

Es relevante ahora porque el formato EXL2.5 requiere un fork especifico de ExLlamaV2 (el de Ready-Art) y soporte para la arquitectura Muse Glimmer, de modo que la ficha sirve para identificar rapidamente la compatibilidad de runtime y el coste de almacenamiento antes de descargar hasta 28,56 GiB por variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Muse Glimmer); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2.5 uniforme, Hadamard/AWQ, cuantizacion dinamica de cabezas HB16; variantes 2U, 3U, 4U, 5U, 6U y 8U |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repo; el modelo base Muse Glimmer es Apache 2.0 y el fine-tune tiene su propia guia comercial (contactar con TheDrummer) |
| Formato de pesos | EXL2.5 (ExLlamaV2 fork de Ready-Art); no es GGUF ni EXL3 |

## Arquitectura y entrenamiento

El modelo subyacente es TheDrummer/Amuse-Glummer-30B-v1, un fine-tune de Meta Muse Glimmer 1.5 30B con 30.000 millones de parametros. Este repositorio no anade entrenamiento: la model card indica explicitamente que no se realizo ningun fine-tuning adicional y que la conversion se hizo directamente desde el checkpoint BF16 (revision `e59d57a4fea9e6d79782451930db916179b2b455`) con el fork de ExLlamaV2 de Ready-Art (commit `2a88a9d8364570a171640b96f4304594f554c9d8`), incluyendo parches locales de compatibilidad para Windows y Blackwell.

La innovacion tecnica del repositorio es la cuantizacion: pesos EXL2.5 uniformes con Hadamard/AWQ y cuantizacion dinamica de cabezas en HB16. La variante de 6U reutilizo las mediciones publicadas por ReadyArt para Glimmer, mientras que el resto de tasas emplearon mediciones nuevas. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ni sobre mecanismos como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno: el repositorio conserva la plantilla de chat original del fine-tune.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base y del fine-tune; no se documentan resultados que las cuantifiquen.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): la model card menciona explicitamente que las pruebas realizadas no establecen compatibilidad con vision; no se confirma ninguna capacidad multimodal.
- Compatibilidad de ejecucion: requiere un runtime con soporte para el fork EXL2.5 de Ready-Art y para la arquitectura Muse Glimmer.

## Casos de uso

- Despliegue local en GPU de consumo: las variantes 2U (10,98 GiB) y 3U (13,91 GiB) permiten cargar un modelo de 30B en GPUs de 16-24 GB de VRAM, util para prototipado y pruebas de chat en estacion de trabajo.
- Servicio de chat autoalojado: las variantes 5U (19,77 GiB) y 6U (22,70 GiB) encajan en GPUs de 24-32 GB y ofrecen un compromiso entre fidelidad al BF16 y huella de memoria para atender conversaciones multi-turno con la plantilla de chat original.
- Evaluacion comparativa de cuantizaciones: al publicar seis tasas de bits con verificacion SHA-256 y comprobaciones de bit-tag sobre 364 tensores por variante, el repo sirve para medir la degradacion de calidad frente al BF16 en tareas concretas antes de fijar una variante en produccion.
- Inferencia de alta fidelidad en datacenter: la variante 8U (28,56 GiB, 4 shards) esta pensada para GPUs con 40-80 GB de VRAM donde la precision de pesos prima sobre el ahorro de memoria.
- Pipelines de generacion de texto por lotes: con ExLlamaV2 como backend, el modelo puede integrarse en procesos de generacion offline (resumenes, reescritura, clasificacion) donde el throughput importa mas que la latencia interactiva.
- Base para fine-tunes posteriores en formato EXL: al estar convertido desde BF16 con metadatos y shards verificados, el repositorio sirve como referencia de conversiones EXL2.5 reproducibles para la arquitectura Muse Glimmer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones de humo de generacion local en una RTX PRO 6000 Blackwell, verificacion de bit-tags uniformes (364 tensores por variante) y verificacion SHA-256 de los shards; el autor indica que estas pruebas no establecen calidad relativa, compatibilidad con vision, rendimiento en contexto largo ni equivalencia con benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): 10,98 GiB (2U), 13,91 GiB (3U), 16,84 GiB (4U), 19,77 GiB (5U), 22,70 GiB (6U) y 28,56 GiB (8U). Hay que sumar la cache KV, cuyo tamano depende del contexto y no se documenta.
- GPU recomendadas: el autor valido las seis variantes en una RTX PRO 6000 Blackwell. Para las variantes 2U-4U son razonables GPUs de consumo de 16-24 GB; para 5U-8U, GPUs de 24-48 GB o superiores.
- Cabe en GPU de consumo: si, las variantes 2U y 3U en GPUs de 16 GB y 24 GB respectivamente, siempre que el runtime soporte EXL2.5 y Muse Glimmer.
- Opciones de despliegue: ExLlamaV2 mediante el fork de Ready-Art (commit `2a88a9d8364570a171640b96f4304594f554c9d8`) con soporte para la arquitectura Muse Glimmer. No son pesos GGUF ni EXL3, por lo que llama.cpp, Ollama y TGI no son compatibles tal cual.
- Latencia y throughput estimados: no disponibles.
- Nota de descarga: cada rama (revision) es un directorio de modelo completo; la rama principal solo contiene el indice y los metadatos, por lo que hay que seleccionar la revision concreta al descargar. El repositorio completo ocupa 121,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-EXL2.5 (este repo) | 30B | no disponible | EXL2.5 (fork Ready-Art) | no disponible; base Apache 2.0 y guia comercial del fine-tune | Hugging Face, 6 variantes de 2U a 8U |
| TheDrummer/Amuse-Glummer-30B-v1 | 30B | no disponible | BF16 (safetensors, presumiblemente) | guia comercial propia de TheDrummer | Hugging Face |
| Meta Muse Glimmer 1.5 30B | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- Las variantes de baja precision (2U, 3U) son experimentales segun el propio autor; no hay evaluacion de calidad frente al BF16.
- Las pruebas de humo no cubren calidad relativa, compatibilidad con vision, rendimiento en contexto largo ni equivalencia con benchmarks.
- Requiere un runtime especifico (fork EXL2.5 de Ready-Art con soporte Muse Glimmer); no funciona en llama.cpp, Ollama, TGI ni con pesos GGUF o EXL3.
- La rama principal no contiene pesos: hay que descargar una revision concreta; el repo completo son 121,1 GB.
- Licencia del repositorio no disponible; el modelo base es Apache 2.0, pero el fine-tune tiene su propia guia de uso comercial que exige contactar con TheDrummer. Verificar antes de cualquier uso comercial.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no documentados en la informacion disponible.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo de contexto largo con garantias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5
- Modelo base (fine-tune): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork de ExLlamaV2 utilizado: https://github.com/Ready-Art/exllamav2-Fork
- Rama 2U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/2U-HAD-AWQ-HB16
- Rama 3U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/3U-HAD-AWQ-HB16
- Rama 4U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/4U-HAD-AWQ-HB16
- Rama 5U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/5U-HAD-AWQ-HB16
- Rama 6U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/6U-HAD-AWQ-HB16
- Rama 8U-HAD-AWQ-HB16: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL2.5/tree/8U-HAD-AWQ-HB16
