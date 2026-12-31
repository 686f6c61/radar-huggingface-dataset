# Helsinki-NLP/opus-mt-tc-big-itc-tr

## Resumen

opus-mt-tc-big-itc-tr es un modelo de traduccion automatica neuronal desarrollado por el grupo de Tecnologia del Lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas italicas (catalan, espanol, frances, gallego, italiano, occitano, portugues y rumano) hacia turco, cubriendo ocho pares de idiomas con un unico modelo multi-source.

El modelo sigue la arquitectura transformer-big de Marian NMT y cuenta con 236.366.001 parametros, lo que lo situa en la gama "big" del ecosistema OPUS-MT, orientada a maximizar la calidad de traduccion frente a los modelos base de menor tamano. Forma parte de la familia opus-mt-tc, entrenada sobre datos paralelos de OPUS con pipelines de OPUS-MT-train y convertida a PyTorch para su uso directo con la libreria transformers.

Su relevancia practica radica en que ofrece traduccion hacia turco de calidad competitiva (hasta 45,2 BLEU en espanol-turco sobre Tatoeba) con una licencia permisiva (Apache 2.0 o CC-BY 4.0) y un coste de inferencia reducido, lo que lo hace apto para despliegues en produccion, traduccion de contenidos multilingues europeos y pipelines de localizacion sin dependencia de APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 236.366.001 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante; convertible a int8/fp16 mediante herramientas estandar, no documentado por el autor) |
| Idiomas soportados | Origen: ca, es, fr, gl, it, oc, pt, ro (y lad/lad_Latn segun la model card); destino: tr |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

Datos adicionales: tamano del repositorio 3,1 GB; fecha de publicacion 2022-07-28; pipeline de Hugging Face: translation.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer encoder-decoder de tipo seq2seq, implementada originalmente en Marian NMT (framework en C++) y convertida posteriormente a PyTorch para su integracion en transformers. Corresponde a la variante "big" de la configuracion transformer de OPUS-MT, con 236 millones de parametros, lo que supone una mayor capacidad que los modelos base de la misma familia.

Los datos de entrenamiento provienen del corpus OPUS, una coleccion de datos paralelos multilingues de acceso abierto, y el entrenamiento siguio los procedimientos estandar de OPUS-MT-train. El modelo es multi-source: acepta texto en cualquiera de las ocho lenguas italicas de origen y produce turco como salida, con la etiqueta de idioma de destino gestionada por el prefijo correspondiente. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada.

## Capacidades

- Traduccion automatica multilingue: ocho direcciones hacia turco (catalan, espanol, frances, gallego, italiano, occitano, portugues y rumano -> turco).
- Traduccion de texto general: articulos, documentacion tecnica, contenido web y textos de dominio comun.
- Modelo multi-source: un unico artefacto cubre todos los pares de idiomas italicos hacia turco, simplificando la gestion de despliegues.
- Compatible con la libreria transformers (pipeline de translation) y con frameworks de despliegue estandar.
- Soporte de inferencia por lotes mediante PyTorch o TensorFlow.
- No dispone de capacidad de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Localizacion de software y documentacion hacia turco: traducir cadenas de interfaz y documentacion tecnica desde espanol, frances o italiano con un solo modelo, reduciendo la integracion de multiples motores.
- Traduccion de contenido editorial multilingue europeo: articulos en catalan, gallego o portugues pueden traducirse a turco dentro de un pipeline de CMS mediante la API de transformers y procesamiento por lotes.
- Atencion al cliente multilingue: traduccion de conversaciones de soporte en tiempo real desde varias lenguas italicas al turco, con latencia baja en GPU de gama media.
- Generacion de subtitulos y post-edicion: traduccion de guiones o subtitulos desde italiano, frances o espanol al turco, aprovechando la disponibilidad de pesos ligeros en cuantizacion para despliegue en CPU.
- Investigacion en traduccion automatica: linea base reproducible y de licencia abierta para comparar con modelos neuronales mas recientes (LLMs, NLLB) en evaluaciones BLEU/chr-F sobre FLORES y Tatoeba.
- Extraccion de informacion multilingue: normalizacion previa de contenido en lenguas italicas hacia turco antes de un pipeline de analisis o indexacion semantica.
- Catalogo de comercio electronico: traduccion masiva de fichas de producto respecto a un unico idioma destino, aprovechando el formato multi-source del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Par de idiomas | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-tur | flores101-devtest | 21,7 | 0,54892 |
| fra-tur | flores101-devtest | 21,7 | 0,55342 |
| glg-tur | flores101-devtest | 20,6 | 0,53936 |
| ita-tur | flores101-devtest | 18,4 | 0,52842 |
| oci-tur | flores101-devtest | 17,6 | 0,50618 |
| por-tur | flores101-devtest | 23,5 | 0,56396 |
| ron-tur | flores101-devtest | 21,5 | 0,55409 |
| spa-tur | flores101-devtest | 16,5 | 0,51066 |
| fra-tur | tatoeba-test-v2021-08-07 | 34,8 | 0,63006 |
| ita-tur | tatoeba-test-v2021-08-07 | 34,9 | 0,59991 |
| por-tur | tatoeba-test-v2021-08-07 | 40,1 | 0,67836 |
| ron-tur | tatoeba-test-v2021-08-07 | 35,5 | 0,64031 |
| spa-tur | tatoeba-test-v2021-08-07 | 45,2 | 0,71524 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (236 millones de parametros) mas memoria de activaciones; en la practica, 1-2 GB de VRAM permiten inferencia por lotes moderados.
- VRAM estimada en fp32: alrededor de 1 GB solo para pesos, mas activaciones; se recomienda 2-4 GB.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.). Con cuantizacion int8 puede ejecutarse incluso en CPU.
- GPU recomendadas para produccion: NVIDIA T4, A100, H100 o L4 para alto throughput; RTX 4090 para entornos de desarrollo o inferencia local.
- Opciones de despliegue: Hugging Face transformers (pipeline de translation), servidores de inferencia compatibles con transformers (TGI), ONNX Runtime, y ejecucion en CPU via PyTorch. Marian NMT nativo con los pesos originales. llama.cpp/Ollama no son aplicables de forma nativa a este formato de modelo seq2seq sin conversion adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Direcciones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-itc-tr | 236 M | 8 -> turco | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face, transformers |
| opus-mt-tc-big-tr-itc (contraparte inversa de la familia) | No disponible | turco -> italicas | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos opus-mt base (variante no "big") | Inferior a 236 M (no disponible) | Pares individuales | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| NLLB-200 (Meta) | Hasta 54 B (distribuido en varias tallas) | 200 idiomas | No disponible | CC-BY-NC 4.0 | Hugging Face |

Comparativa cualitativa: frente a los modelos opus-mt base, la variante big ofrece mayor calidad a cambio de un mayor coste computacional (236 M frente a decenas de millones de parametros). Frente a NLLB-200, este modelo es mucho mas ligero y de licencia comercial permisiva, aunque cubre un conjunto reducido de pares de idiomas hacia turco. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores en terminologia especializada, nombres propios y textos tecnicos muy especificos, comun en modelos NMT entrenados sobre datos generales.
- Sesgos derivados de los corpus OPUS, que pueden estar desbalanceados entre idiomas y dominios; la calidad en occitano, gallego y catalan puede ser inferior a la de espanol o portugues.
- Longitud de contexto no documentada: textos largos pueden requerir segmentacion previa en frases o parrafos para evitar degradacion de calidad.
- El modelo solo traduce hacia turco; no soporta direccion inversa turco -> italicas en este artefacto.
- Licencia doble (Apache 2.0 o CC-BY 4.0): el uso comercial es posible, pero conviene verificar las obligaciones de atribucion si se elige la variante CC-BY.
- Validar la calidad en el dominio especifico de produccion mediante una muestra humana o metricas automaticas antes de desplegarlo de forma masiva.
- Los resultados de benchmarks declarados por el autor no estan verificados externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-tr
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Modelo original (opusTCv20210807_transformer-big_2022-07-28.zip): https://object.pouta.csc.fi/
