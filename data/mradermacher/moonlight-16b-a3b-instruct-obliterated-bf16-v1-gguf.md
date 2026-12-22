# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1, publicada por el usuario mradermacher. El modelo subyacente deriva de Moonlight-16B-A3B-Instruct de MoonshotAI, un transformer de mezcla de expertos (MoE) con aproximadamente 15.960 millones de parametros totales, en una variante "obliterada" o "abliterated" que elimina la direccion de rechazo para reducir las negaciones del modelo. Esta ficha describe la version GGUF cuantizada, orientada a inferencia local con llama.cpp y derivados.

La relevancia de esta publicacion radica en que ofrece el modelo en formatos GGUF de 6,7 GB (Q2_K) a 17,1 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo y en CPU, algo inviable con el BF16 original (unos 32 GB de pesos). La licencia declarada en los metadatos es MIT, aunque el campo license aparece como "other" y enlaza a la licencia de MoonshotAI. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 15.960.110.208 (aprox. 16B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes ponderadas/imatrix en repositorio i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT en tags; campo license: other con enlace a la licencia de MoonshotAI |
| Formato de pesos | GGUF (repo de 114,9 GB con todos los quants); BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Moonlight-16B-A3B-Instruct de MoonshotAI, una arquitectura de mezcla de expertos con unos 16.000 millones de parametros totales y un subconjunto activo por token (la designacion A3B apunta a unos 3.000 millones activos, aunque este dato no se confirma en la informacion disponible). Sobre ese modelo, el autor OBLITERATUS aplico una tecnica de "abliteration" que modifica los pesos para suprimir el comportamiento de rechazo, y publico el resultado en BF16 como Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1.

mradermacher ha generado cuantizaciones GGUF estaticas a partir de esa version BF16, con 11 niveles de cuantizacion y un repositorio adicional de cuantizaciones ponderadas/imatrix (i1-GGUF). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Moonlight-16B-A3B-Instruct (capacidades del base no detalladas en la informacion).
- Comportamiento "abliterated": menor tendencia a rechazar peticiones, al haberse eliminado la direccion de rechazo.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers para el modelo base.
- Ejecucion local mediante formatos GGUF en llama.cpp y derivados.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones Q4_K_S (9,8 GB) o Q4_K_M (10,6 GB) el modelo cabe en GPUs de 12-16 GB de VRAM, permitiendo ejecutar un MoE de 16B en un equipo domestico.
- Despliegue en CPU con llama.cpp: la version Q2_K (6,7 GB) o Q3_K_S (7,7 GB) permite ejecutar el modelo en servidores sin GPU, util para prototipos y entornos de desarrollo.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve para estudiar el efecto de eliminar la direccion de rechazo en un MoE, comparando respuestas frente al modelo original.
- Generacion de texto en ingles en pipelines offline: integrable via llama.cpp o servidores compatibles con la API de OpenAI (endpoints_compatible) para tareas de redaccion y resumen.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 niveles para medir el compromiso calidad/tamano, con graficas de perplejidad referenciadas en la model card.
- Experimentacion educativa: permite a desarrolladores e investigadores probar un MoE de ~16B en hardware modesto sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado):
  - Q2_K (6,7 GB): ~8 GB de VRAM.
  - Q3_K_S (7,7 GB): ~9 GB.
  - Q4_K_S (9,8 GB) / Q4_K_M (10,6 GB): ~11-12 GB.
  - Q5_K_M (12,1 GB): ~13-14 GB.
  - Q6_K (14,4 GB): ~16 GB.
  - Q8_0 (17,1 GB): ~18-19 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0; RTX 4080/4070 Ti (16 GB) para Q5_K_M; RTX 3060 12 GB o RTX 4070 para Q4_K_M; GPUs de 8 GB para Q2_K/Q3_K_S.
- Cabe en GPU de consumo: si, desde Q2_K (8 GB) hasta Q8_0 (24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con endpoints (tag endpoints_compatible); el modelo base BF16 se usa con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF (este) | ~16B totales (MoE) | no disponible | MIT / other | GGUF (11 quants) | Variante abliterated, solo ingles |
| Moonlight-16B-A3B-Instruct (MoonshotAI) | ~16B totales (MoE) | no disponible | MIT (segun enlace de licencia) | BF16/safetensors | Modelo original con alineacion estandar |
| OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 | ~16B totales (MoE) | no disponible | no disponible | BF16 | Base directa de esta cuantizacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo: el modelo puede responder a peticiones que el original rechazaria, con implicaciones de seguridad y cumplimiento en produccion.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de benchmarks que permitan cuantificarlo.
- La licencia es ambigua: los tags indican MIT, pero el campo license es "other" y enlaza a la licencia de MoonshotAI; conviene revisar los terminos del modelo base antes de uso comercial.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; la propia model card marca Q3_K_M como "lower quality".
- Los archivos GGUF multiparte pueden requerir concatenacion previa; consultar la documentacion de llama.cpp.
- El contexto maximo no esta documentado en la informacion disponible, por lo que no debe asumirse una ventana larga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Repositorio i1-GGUF (quants ponderados): https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Modelo base BF16: https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Modelo original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia original: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Pagina de descargas del autor: https://hf.tst.eu/model#Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-GGUF
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
