# MahdiAlikhah/rishe-models

## Resumen

Rishe models es un conjunto de paquetes de modelos ONNX para procesamiento de lenguaje natural en persa (farsi), desarrollado por MahdiAlikhah como parte de Rishe, un motor de NLP escrito en Rust. El repositorio agrupa cuatro tareas linguisticas independientes (etiquetado de partes de la oracion, reconocimiento de entidades nombradas, deteccion de ezafe y analisis de dependencias) y un paquete fusionado que sirve las tres primeras desde un unico backbone compartido, ademas de dos paquetes de embeddings estaticos de palabras en persa.

Todos los clasificadores de tarea se basan en el encoder `HooshvareLab/albert-fa-zwnj-base-v2`, con unos 11,7 millones de parametros, y se exportan a ONNX en fp32 para su ejecucion con ONNX Runtime o tract. El paquete `merged-compact` integra las cabezas de POS, NER y ezafe sobre un mismo encoder, reduciendo el tamano de 135 MB a 45,1 MB con una perdida media de 0,0068 puntos de F1.

La relevancia del proyecto radica en su enfoque en eficiencia y despliegue ligero: los paquetes son pequenos (entre 42 y 48 MB cada uno), se pueden usar de forma independiente y estan pensados para integrarse en un motor Rust sin dependencias pesadas. Los resultados publicados en tareas de POS, NER y ezafe superan a herramientas de referencia como Hazm y Shekar en varios conjuntos de datos persas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (encoder transformer) para tareas; Word2Vec skip-gram para embeddings |
| Parametros totales | Aproximadamente 11,7 M en el backbone ALBERT (cada paquete de tarea) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 192 tokens (POS, NER, depparse); 128 tokens (ezafe) |
| Tipos de cuantizacion | No disponible (exportacion en fp32 ONNX) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache-2.0 (packs de tareas POS, NER, ezafe y merged); CC BY-SA 4.0 (depparse y embeddings) |
| Formato de pesos | ONNX (fp32); embeddings en `.vec` (texto word2vec) y `.rvec` (binario compacto, IEEE 754 binary16) |

## Arquitectura y entrenamiento

Los cuatro paquetes de tareas parten del encoder `HooshvareLab/albert-fa-zwnj-base-v2`, un ALBERT preentrenado en persa. El autor ajusto un modelo por tarea y exporto cada uno a ONNX en fp32. Los clasificadores de tokens usan tamano de lote 1 con eje de secuencia dinamico; el analizador de dependencias emplea una secuencia fija de 192 tokens con eje de palabras dinamico. El paquete `merged-compact` entrena conjuntamente las cabezas de POS, NER y ezafe sobre un unico encoder, exportado como un grafo con tres salidas, de modo que el encoder se almacena una sola vez.

Los embeddings estaticos son modelos Word2Vec skip-gram de 300 dimensiones. La version v2 se entreno sobre 150.000 articulos de Wikipedia persa: 3.830.930 frases, 57.661.561 tokens y 15 epocas, con un vocabulario de 68.144 palabras. La version v1 se entreno sobre 30.000 articulos con 38.864 palabras. La v2 se distribuye tanto en formato texto `.vec` como en `.rvec`, un binario compacto que almacena cada valor como IEEE 754 binary16 y lo decodifica a `f32` al cargar. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Etiquetado de partes de la oracion (POS) con 16 etiquetas UPOS.
- Reconocimiento de entidades nombradas (NER) con 21 etiquetas BIO.
- Deteccion de ezafe (marcador gramatical persa) con dos etiquetas: `NO_EZAFE` y `EZAFE`.
- Analisis de dependencias sintacticas con 45 relaciones UD (Universal Dependencies), mediante arbol de expansion maxima de raiz unica (single-root MST).
- Embeddings estaticos de palabras en persa de 300 dimensiones (68.144 palabras en v2).
- Ejecucion via ONNX Runtime o tract, sin necesidad de framework de deep learning completo.
- Paquete fusionado que sirve POS, NER y ezafe simultaneamente desde un unico backbone.
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; el modelo es exclusivamente de analisis linguistico.

## Casos de uso

- Analisis morfosintactico en pipelines de NLP persa: el paquete `pos-compact` etiqueta cada token con su categoria gramatical (16 etiquetas UPOS), adecuado para preprocesar corpus persas antes de tareas de extraccion o clasificacion.
- Extraccion de entidades en documentos persas: `ner-compact` identifica entidades nombradas con esquema BIO (21 etiquetas), util para indexar nombres de personas, organizaciones y lugares en buscadores o sistemas de informacion.
- Correccion y anotacion de ezafe: el paquete `ezafe-compact` detecta la presencia del ezafe en texto persa, relevante para sistemas de sintesis de voz (G2P) y para herramientas de ensenanza del idioma.
- Analisis sintactico de oraciones persas: `depparse-compact` genera arboles de dependencias con 45 relaciones UD, aplicable a la construccion de treebanks, analisis de sentimiento basado en estructura o extraccion de relaciones.
- Procesamiento ligero en produccion: los paquetes ONNX de 45 MB se ejecutan con ONNX Runtime o tract en entornos con recursos limitados, sin GPU, integrandose en servicios Rust o microservicios.
- Similitud lexica y busqueda semantica en persa: los embeddings Word2Vec de 300 dimensiones permiten calcular similitud entre palabras, expandir consultas o alimentar clasificadores ligeros sobre texto persa.
- Paquete fusionado para aplicaciones multianaliticas: `merged-compact` ofrece POS, NER y ezafe en una sola pasada con un unico encoder, reduciendo el coste de descarga y memoria en aplicaciones que necesitan las tres tareas a la vez.

## Benchmarks y rendimiento

Resultados de los paquetes de tarea individuales (cada modelo evaluado por separado):

| Tarea | Conjunto de datos | Rishe | Shekar | Hazm |
|---|---|---|---|---|
| POS micro F1 | UD-Seraji | 94,89 | 82,50 | 90,66 |
| POS micro F1 | UD-PerDT | 96,80 | 97,39 | 84,90 |
| NER exact-span F1 | PEYMA test | 94,05 | 57,14 | N/A |
| NER entity F1 | PEYMA+Arman mixed | 92,48 | N/A | N/A |
| Ezafe F1 | HomoRich held-out | 94,86 | N/A | N/A |

Resultados de `merged-compact` (un backbone, tres cabezas) frente a los paquetes separados:

| Tarea | Conjunto de datos | merged | paquete separado | delta |
|---|---|---|---|---|
| POS micro F1 | UD-Seraji | 94,04 | 94,89 | -0,85 |
| POS micro F1 | UD-PerDT | 96,96 | 96,80 | +0,16 |
| NER entity F1 | PEYMA+Arman mixed | 92,68 | 92,48 | +0,20 |
| Ezafe F1 | HomoRich held-out | 93,34 | 94,86 | -1,52 |

Analisis de dependencias (single-root MST, puntuacion incluida):

| Treebank de test | UAS | LAS | LAS sin puntuacion |
|---|---:|---:|---:|
| UD-Seraji | 85,38 | 77,99 | 78,18 |
| UD-PerDT | 91,84 | 87,31 | 87,33 |

Media ± desviacion tipica muestral de LAS sobre semillas 42, 43 y 44: 76,70 ± 1,18 en Seraji y 87,71 ± 0,43 en PerDT. El parser publicado corresponde a la semilla 42. Segun el autor, queda por debajo de Hazm y spaCy `trf` (escala BERT) y por encima de spaCy `sm` en PerDT.

## Requisitos de hardware

- VRAM estimada: los paquetes de tarea son ONNX fp32 de 44,8 a 48,1 MB; la inferencia puede ejecutarse en CPU sin GPU dedicada. No se dispone de cifras de VRAM especificas en la informacion proporcionada.
- GPU recomendadas: no disponible; el diseno ONNX Runtime/tract sugiere despliegue en CPU como escenario principal.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano reducido de los modelos (aproximadamente 11,7 M de parametros).
- Opciones de despliegue: ONNX Runtime y tract (motor usado internamente por Rishe). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelos de analisis.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Los embeddings se cargan con `rishe.Embeddings` sin ONNX; el paquete v2 ocupa 42 MB en `.rvec` y 236 MB en `.vec`, y el v1 ocupa 135 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (POS/KНER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rishe (paquetes ONNX) | ALBERT fine-tuned por tarea | ~11,7 M | 192 / 128 tokens | POS Seraji 94,89; NER PEYMA 94,05 | Apache-2.0 / CC BY-SA 4.0 | Hugging Face, ONNX |
| Hazm | Herramienta NLP persa | No disponible | No disponible | POS Seraji 90,66; PerDT 84,90 | No disponible | Libreria Python |
| Shekar | Herramienta NLP persa | No disponible | No disponible | POS Seraji 82,50; PerDT 97,39; NER PEYMA 57,14 | No disponible | Libreria Python |
| spaCy `trf` (persa) | Transformer | No disponible | No disponible | Superior a Rishe en depparse segun el autor | No disponible | Libreria Python |

Los datos de parametros, contexto y licencia de Hazm, Shekar y spaCy `trf` no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre persa (farsi); no soporta otros idiomas.
- El contexto maximo es de 192 tokens (128 para ezafe), lo que limita el analisis a oraciones o fragmentos cortos.
- El analisis de dependencias queda por debajo de Hazm y spaCy `trf` en escala BERT, segun el propio autor; es un modelo compacto, no de maxima precision.
- `merged-compact` pierde 1,52 puntos de F1 en ezafe respecto al paquete separado; para maxima precision en ezafe debe usarse `ezafe-compact`.
- Las licencias son mixtas: Apache-2.0 para POS, NER, ezafe y merged, pero CC BY-SA 4.0 para depparse y embeddings, lo que impone obligaciones de atribucion y compartir igual en esos componentes.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (no es un modelo generativo) ni latencia en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.
- Al ser modelos de analisis linguistico, no generan texto ni responden a instrucciones; su uso esta restringido a las tareas para las que fueron entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/MahdiAlikhah/rishe-models
- Repositorio GitHub de Rishe: https://github.com/MahdiAlikhah/rishe
- Modelo base: https://huggingface.co/HooshvareLab/albert-fa-zwnj-base-v2
- Dataset PEYMA-ARMAN-Mixed: https://huggingface.co/datasets/AliFartout/PEYMA-ARMAN-Mixed
- Dataset HomoRich-G2P-Persian: https://huggingface.co/datasets/MahtaFetrat/HomoRich-G2P-Persian
