# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw es una cuantizacion EXL3 (ExLlamaV3) a 4,0 bits por peso del modelo multimodal `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, publicada por Honkware el 23 de diciembre de 2026. El modelo base es un modelo de vision-lenguaje (pipeline `image-text-to-text`) de la familia Muse-Glimmer 1.5, orientado a tareas conversacionales que combinan imagen y texto.

La cuantizacion emplea la herramienta `pack-llama` con calibracion general y YAQA de doble cara, y produce un paquete de 17,8 GB (12,7 GiB) en formato EXL3. Segun la model card, frente a la referencia BF16 el build mantiene una perplejidad de 6,55 (+0,51 %) en `wiki2` y de 1,64 (+1,49 %) en `self-gen`, con una KL de 0,0096 y 0,0150 respectivamente.

Es relevante porque permite ejecutar un modelo de aproximadamente 8.900 millones de parametros (metadatos del Hub) con capacidad de vision en GPU de consumo de gama alta, con una perdida de calidad medida y documentada respecto al original en BF16. La ficha tecnica del modelo base no se incluye en la informacion disponible, por lo que varios campos de especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5; familia multimodal image-text-to-text) |
| Parametros totales | 8.873.597.312 (metadatos del Hub); el identificador de repo indica "30B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 4,0 bits por peso (H6); variantes adicionales de la coleccion a 2,5, 3,0, 3,5 y 4,0 bpw, en H5 y H6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion en la model card sobre la arquitectura del modelo base ni sobre sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos del Hub identifican el pipeline como `image-text-to-text` y el tag `vision`, lo que confirma capacidades multimodales de entrada de imagen y texto.

El proceso de cuantizacion si esta documentado: el modelo se convirtio a EXL3 a 4,0 bpw con `pack-llama`, usando calibracion general y YAQA de doble cara con configuracion H6. La model card distingue dos variantes de calibracion: "Standard", que minimiza la deriva general en `wiki2`, y "Self-Calibrated (SC/P)", con mezcla 85/15 de generacion propia y asignacion por sondas, que minimiza la deriva en dominio de chat (`self-gen`). Las metricas se midieron con `qbench` frente a la referencia BF16 sin plantilla (`wiki2`, 32x2048, PPL de referencia 6,51; traza `self-gen`, PPL de referencia 1,61).

## Capacidades

- Generacion de texto conversacional a partir de imagenes y texto (pipeline `image-text-to-text`).
- Comprension de imagenes y respuestas multimodales, segun el tag `vision` del repositorio.
- Conversacion multi-turno, segun el tag `conversational`.
- Inferencia optimizada mediante EXL3 en ExLlamaV3 (libreria `exllamav3`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente de atencion al cliente con soporte de imagenes**: el modelo puede recibir capturas de pantalla o fotos enviadas por el usuario junto con texto y responder en una conversacion multi-turno; su formato EXL3 permite desplegarlo en una GPU de 16 GB.
- **Descripcion y etiquetado de imagenes en lote**: para catalogos de producto o archivos documentales, el modelo genera descripciones textuales a partir de las imagenes, y la cuantizacion a 4,0 bpw reduce el coste por inferencia frente a BF16.
- **Extraccion de informacion de documentos escaneados**: en un pipeline OCR-plus-LLM, el modelo interpreta el texto y la estructura de la imagen del documento y devuelve campos estructurados.
- **Asistente conversacional de escritorio o local**: con 12,7 GiB de VRAM en EXL3, puede ejecutarse en GPUs de consumo de gama alta (por ejemplo, RTX 4090) mediante TabbyAPI u otros cargadores de ExLlamaV3, sin dependencia de la nube.
- **Accesibilidad**: conversion de imagenes en descripciones y respuestas habladas integradas en una aplicacion que combine el modelo con un sintetizador de voz.
- **Prototipado de aplicaciones multimodales**: la coleccion de cuantizaciones de Honkware (desde 2,5 bpw) permite elegir el compromiso entre huella de memoria y calidad para entornos de desarrollo con VRAM limitada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a BF16, medidas con `qbench`:

| Build | Huella | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---|---|---|---|---|
| 2,5 bpw H5 | 12,9 GB (8,1 GiB) | 0,0778 | 6,87 (+5,40 %) | 0,1449 | 1,85 (+14,81 %) |
| 3,0 bpw H5 | 14,5 GB (9,6 GiB) | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| 4,0 bpw H6 (este) | 17,8 GB (12,7 GiB) | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |
| SC 4,0 bpw H6 | 17,8 GB (12,7 GiB) | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |

Referencias BF16: PPL 6,51 en `wiki2` (32x2048, sin plantilla) y PPL 1,61 en la traza `self-gen`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para este build: 12,7 GiB (17,8 GB de pesos en disco), segun la model card.
- Variantes de la coleccion con menor huella: 2,5 bpw H5 con 8,1 GiB y 3,0 bpw H5 con 9,6 GiB, utiles en GPUs de 12 GB o 16 GB.
- GPU recomendadas: con 12,7 GiB de pesos cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) con margen justo, y en GPUs de datacenter como A100 (40/80 GB) o H100. En GPUs de 12 GB solo cabe una variante de menor bpw.
- Opciones de despliegue: ExLlamaV3 como libreria de inferencia; la model card menciona TabbyAPI como cargador. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros modelos de la misma categoria para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- La cuantizacion introduce una deriva medible frente a BF16: +0,51 % de PPL en `wiki2` y +1,49 % en `self-gen` para este build; en variantes de menor bpw la deriva llega a +5,40 % y +14,81 % respectivamente.
- La model card original no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni sesgos del modelo base en la informacion disponible, por lo que deben consultarse en el repositorio `nokeepai/Muse-Glimmer-1.5-30B-Unbound`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que los terminos del modelo base sean compatibles.
- El repositorio tiene 138 descargas y 0 likes, y fue creado el 23 de diciembre de 2026: es una publicacion muy reciente y con validacion comunitaria limitada.
- El campo `inference: false` de la model card indica que la Inferencia gestionada de Hugging Face no esta habilitada para este repositorio.
- El identificador indica "30B" mientras que los metadatos del Hub registran 8.873.597.312 parametros; existe una discrepancia aparente que no se resuelve en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Variante 2,5 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Variante 3,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Variante SC 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante SC 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Variante SC 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Variante SC 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante SC 4,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
