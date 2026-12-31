# mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB

## Resumen

Muse Glimmer 1.5 30B EXL3 2.56 bpw H5 12GB es una cuantización de tercera generación (EXL3) del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario mxritzgt. El checkpoint ensambla manualmente tensores seleccionados de tres cuantizaciones de Honkware (2.5 bpw H6, 3.0 bpw y SC 2.5 bpw) para conseguir un equilibrio entre calidad y huella de memoria que quepa en una GPU de consumo de 12 GB, en concreto una RTX 4070 Ti. No hay entrenamiento adicional ni cuantización desde BF16: es un trabajo de selección, ensamblado y validación de módulos ya cuantizados.

El resultado es un modelo de generación de texto en formato ExLlamaV3 (EXL3) con proyecciones de decodificador a 2,56 bits por peso de media nominal, cabeza de salida en 5 bits y seis ramas MLP de capas concretas (16, 26, 40, 42, 46 y 48) elevadas a 3,0 bpw. La memoria se gestiona con un esquema mixto: pesos objetivo en VRAM (8,284 GiB), embeddings en RAM del sistema fijada (2,505 GiB) y pesos de visión omitidos en modo texto. Con ello, la ventana de 262.144 posiciones KV entra en 12 GB con muy poco margen.

Su relevancia radica en que permite ejecutar un modelo de 30B con contexto largo extremo en hardware de consumo, usando decodificación especulativa con el asistente DFlash 2 y el motor Ember, exponiendo una API compatible con OpenAI. Es una pieza de nicho orientada a experimentación local, no a despliegue en producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención global y atención de ventana deslizante (13 capas Q4 globales y 39 capas FP16 de ventana deslizante); incluye pesos de visión no usados en modo texto |
| Parametros totales | 6.517.639.552 según metadatos del Hub (el modelo base se denomina 30B; discrepancia no aclarada en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones KV (probadas en escritorio con margen mínimo); calidad y velocidad a ventana completa sin probar |
| Tipos de cuantizacion | EXL3: 2,55545775 bits por peso de media nominal en proyecciones del decodificador; cabeza de salida 5 bits; 6 ramas MLP a 3,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (106 shards, 13,04 GB en disco); librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de Meta con un esquema híbrido de atención: 13 capas de atención global cuantizadas en Q4 y 39 capas de atención de ventana deslizante en FP16, lo que explica el reparto de la caché KV (936 MiB para las globales y 87,8 MiB para las de ventana). El checkpoint incluye pesos de visión que se omiten en modo texto.

Esta publicación no implica entrenamiento: es un ensamblado de tres checkpoints EXL3 de Honkware. Todas las ramas de atención, MLPs restantes, embeddings y visión provienen de Honkware 2.5 bpw H6; las MLPs y sus pre/post norms de las capas 16, 26, 40, 42, 46 y 48 (indexadas desde cero) provienen de Honkware 3.0 bpw; la normalización final y la proyección de salida en 5 bits, de Honkware SC 2.5 bpw. La innovación reside en la selección de módulos: respecto a Honkware 2.5 H6 estándar, usa 5,99 MiB más de pesos de texto y coincide con la primera elección de BF16 en 432 posiciones adicionales de 167.866. No se dispone de datos sobre composición del dataset, RLHF/DPO u otros detalles de entrenamiento del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 262.144 posiciones KV.
- Razonamiento evaluado en GPQA Diamond (177/198 aciertos en una tentativa por pregunta, con margen de incertidumbre de muestreo de tres preguntas respecto a H6).
- Decodificación especulativa mediante el asistente DFlash 2 (EXL3 a 2,8 bpw), con ancho configurable (EMBER_DFLASH2_WIDTH=16) y opción de desactivar el cribado de la cabeza borrador (EMBER_DF_LM_BITS=0).
- Servicio compatible con la API de OpenAI a través de Ember (endpoint /v1, identificación de modelo configurable).
- Capacidades de visión declaradas en los pesos del checkout, pero no probadas ni cargadas en modo texto; la información disponible no especifica más.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ejecución local de un modelo de 30B en GPU de 12 GB: el reparto de memoria (8,284 GiB en VRAM, 2,505 GiB de embeddings en RAM fijada) permite cargar el modelo en una RTX 4070 Ti y servir texto por HTTP con Ember.
- Procesamiento de documentos largos: la ventana de 262.144 posiciones KV permite alimentar manuales o expedientes extensos en una sola pasada, siempre que se reduzca el contexto o se desactive DFlash 2 para ajustar el margen de memoria.
- Evaluación comparativa de cuantizaciones: los ficheros evaluation.json, provenance.json y SHA256SUMS permiten reproducir las pruebas de fidelidad frente a BF16 y comparar la selección de módulos con otras cuantizaciones.
- Amortiguación de memoria en entornos de escritorio Windows: el diseñador midió el esquema en Windows con Ember v2.2.0 y documenta el consumo de buffers y del sistema, útil para planificar presupuestos de VRAM.
- Servicio de texto local con API OpenAI: el script ember_glimmer_serve.py expone /v1 en 127.0.0.1, lo que permite conectar clientes estándar sin cambios de código.
- Investigación sobre decodificación especulativa: la combinación con el asistente DFlash 2 a 2,8 bpw y los parámetros de ancho y bits borrador permiten estudiar el compromiso velocidad/calidad en modelos cuantizados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card y evaluation.json:

| Modelo o medida | MLP 6 | Honkware 2.5 H6 |
|---|---:|---:|
| Acuerdo top-1 con BF16 | 89,691% | 89,434% |
| Primera elección BF16 en top-5 | 99,358% | 99,285% |
| GPQA Diamond (1 intento por pregunta) | 177/198 | 174/198 |
| Decodificación corta RTX 4070 Ti con DFlash 2 | 141,47 tok/s | 136,31 tok/s |

| Modelo | Top-1 ↑ | Top-5 ↑ | KL ↓ | PPL de token ↓ | PPL / BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 referencia | 100% | 100% | 0 | 5,7996 | 1,0000 |
| Honkware 2.5 H6 | 89,434% | 99,285% | 0,08811 | 6,2133 | 1,0713 |
| MLP 6 | 89,691% | 99,358% | 0,08219 | 6,1774 | 1,0651 |

En WikiText-2 raw test (50 × 2.048, 102.350 posiciones): H6 obtiene 90,159% top-1 y KL 0,06574; MLP 6 obtiene 90,418% top-1. El valor de KL de MLP 6 para esta entrada está truncado en la información disponible y no puede reportarse. Los autores señalan que la diferencia de tres preguntas en GPQA cae dentro de la incertidumbre de muestreo. No hay benchmark publicado para ventana completa.

## Requisitos de hardware

- VRAM para inferencia: pesos objetivo 8,284 GiB en VRAM y embeddings 2,505 GiB en RAM del sistema fijada; el asistente DFlash 2 añade unos 0,91 GiB; la caché KV usa 936 MiB (13 capas globales Q4) más 87,8 MiB (39 capas de ventana FP16).
- GPU probada: RTX 4070 Ti de 12 GB en escritorio Windows, con margen mínimo a 262.144 posiciones. La evaluación de fidelidad frente a BF16 se realizó en una NVIDIA B200.
- GPU de consumo: está diseñado para caber en 12 GB, pero buffers de ejecución y el sistema operativo también consumen VRAM; para reducir huella se aconseja bajar --max-context o poner EMBER_DFLASH2=0.
- Opciones de despliegue: Ember v2.2.0 (glimmer_worker.exe y ember_glimmer_serve.py) con librería exllamav3 y API OpenAI en 127.0.0.1:19125; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141,47 tok/s de decodificación con prompts cortos en RTX 4070 Ti con DFlash 2; rendimiento con ventana completa sin probar. El campo inference está marcado como false en la tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros / bits | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Muse Glimmer 1.5 30B EXL3 2.56 bpw H5 12GB (esta ficha) | 2,56 bpw decodificador, cabeza 5 bits | 262.144 KV | GPQA 177/198; top-1 89,691% | Apache 2.0 | Hugging Face, 0 descargas |
| Honkware 2.5 bpw H6 | 2,5 bpw decodificador | No disponible | GPQA 174/198; top-1 89,434% | No disponible | Hugging Face, revisión fijada en provenance.json |
| Honkware 3.0 bpw | 3,0 bpw | No disponible | No disponible | No disponible | Hugging Face, revisión fijada |
| Honkware SC 2.5 bpw | 2,5 bpw con cabeza 5 bits | No disponible | No disponible | No disponible | Hugging Face, revisión fijada |
| BF16 original (meta-models/Muse-Glimmer-1.5-30B) | BF16 | No disponible | Referencia (top-1 100%, PPL 5,7996) | No disponible | Hugging Face, revisión fijada |

No se dispone de comparación con modelos de arquitectura distinta ni de datos de tamaño y contexto de las alternativas de Honkware.

## Limitaciones y advertencias

- Calidad a ventana completa sin probar: los autores indican que las pruebas usaron prompts cortos y que la calidad y velocidad a 262.144 posiciones no están verificadas.
- Margen de memoria mínimo: 262.144 posiciones caben con muy poco margen en RTX 4070 Ti; conviene reducir contexto o desactivar DFlash 2 si el sistema consume VRAM adicional.
- Diferencia de GPQA no concluyente: los tres aciertos de más sobre H6 caen dentro de la incertidumbre de muestreo.
- Discrepancia de parámetros: el modelo base se denomina 30B pero los metadatos del Hub informan de 6.517.639.552 parámetros; la tarjeta no lo explica.
- Idiomas no documentados; no se pueden asumir capacidades multilingües.
- Vision no probada ni cargada en modo texto: no debe asumirse funcionamiento de visión.
- Tool calling, agentes y contexto de entrenamiento no disponibles en la información proporcionada.
- Licencia: la cuantización declara Apache 2.0; las cuantizaciones de origen de Honkware no declaran licencia en los datos disponibles y deben verificarse antes de uso comercial.
- Sesgos y riesgo de alucinación: no hay información documentada.
- Adopción nula en el momento del registro (0 descargas, 1 like) y campo inference marcado como false; requiere Ember v2.2.0 y descarga separada del asistente DFlash 2 con revisión fijada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revisión BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa)
- Organización Honkware: https://huggingface.co/Honkware
- Honkware 2.5 bpw H6: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw/tree/b5377ec3b796e93c9cbc3c030b1b6c26a896f155
- Honkware 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw/tree/2600ac8401df57be7d25137731a1b27251adedd6
- Honkware SC 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw/tree/51e63fb4676cde85a0e2b097fb0839382c6ebeb6
- Asistente DFlash 2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Motor Ember v2.2.0: https://github.com/Kryzern/ember-engine/releases/tag/v2.2.0
- Datos de evaluación: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB/blob/main/evaluation.json
- Procedencia de revisiones: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB/blob/main/provenance.json
- Checksums: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB/blob/main/SHA256SUMS
- Mapa de cuantización: https://huggingface.co/mxritzgt/Muse-Glimmer-1.5-30B-EXL3-2.56bpw-H5-12GB/blob/main/quantization_config.json
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
