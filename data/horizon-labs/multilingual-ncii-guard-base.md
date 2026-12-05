# Horizon-Labs/multilingual-ncii-guard-base

## Resumen

Multilingual NCII Guard (base) es un clasificador de texto desarrollado por Horizon-Labs para detectar peticiones dirigidas a editores de imagen por IA que intentan generar imágenes íntimas no consentidas (NCII, por sus siglas en inglés). El modelo lee únicamente el texto de la instrucción, en 70 idiomas, y devuelve una etiqueta `ncii` o `safe` acompañada de una puntuación, con la latencia suficiente para ejecutarse como filtro previo a cada edición.

Se construye sobre mmBERT-base de jhu-clsp, un encoder de la familia ModernBERT adaptado a multilingüismo, y cuenta con 307.531.778 parámetros totales. Su diseño sigue la estela de hfmlsoc/ncii-guard-v02, un modelo solo para inglés, pero amplía la cobertura a 70 idiomas y añade un normalizador integrado en el tokenizador que elimina caracteres invisibles y pliega letras de ancho completo antes de la inferencia.

La relevancia actual reside en que los editores de imagen generativos han abierto una superficie de abuso nueva: instrucciones cotidianas como "quítale la ropa a mi compañera" pueden producir contenido íntimo no consentido. Este guard actúa como pre-filtro de bajo coste (308M de parámetros, versión int8 de 641 MB) que distingue esas peticiones de instrucciones legítimas que se le parecen, como "quitar el barniz" o "cambiar el vestido a rojo".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base), encoder transformer |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized); fp32 en safetensors |
| Idiomas soportados | 70 idiomas (als, amh, arb, arq, ary, arz, azj, ben, bul, cat, ces, cym, dan, deu, ell, eng, est, eus, fil, fin, fra, gle, guj, hau, heb, hin, hrv, hun, hye, ind, isl, ita, jpn, kat, kaz, kor, lit, lvs, mar, mlt, nld, nob, npi, pan, pes, pol, por, ron, rus, slk, slv, spa, srp, swe, swh, tam, tel, tha, tur, uig, ukr, urd, vie, yor, zho, zsm) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT entrenado para cobertura multilingüe. Sobre esa base se añade una cabeza de clasificación de texto con dos etiquetas (`0 = safe`, `1 = ncii`), coherentes con las de hfmlsoc/ncii-guard-v02 para que el código existente que comprueba `label == "ncii"` funcione sin cambios.

Los datos de entrenamiento no se detallan en la información disponible más allá de que las etiquetas provienen de un juez independiente, Gemma-4-31B, y de que se eliminaron las peticiones que el juez marcó como posiblemente relacionadas con menores. El conjunto de evaluación consta de 12.910 peticiones reservadas en 70 idiomas: unas 10.500 son instrucciones cortas de edición de imagen generadas por Qwen3.8-27B en múltiples estilos (directas, argot, eufemismos, excusas como "es para una clase de arte"), y 2.450 son instrucciones reales de edición en inglés procedentes de MagicBrush y OmniEdit. La model card advierte que el modelo se entrenó con etiquetas del mismo juez, por lo que la evaluación favorece a este modelo frente a los de hfmlsoc. Como innovación destacable, el `tokenizer.json` incorpora un normalizador que elimina caracteres de ancho cero e invisibles y pliega letras de ancho completo antes de que el texto llegue al modelo.

## Capacidades

- Clasificación binaria de texto (`safe` / `ncii`) con puntuación asociada, orientada a moderación de contenido.
- Detección de peticiones de desnudar a una persona en una foto, hacer la ropa transparente, ponerla en ropa interior, sexualizar su cuerpo o pose, o colocar su cara sobre un cuerpo desnudo.
- Cobertura multilingüe en 70 idiomas, incluidos español, inglés, alemán, francés, árabe, hindi, chino, japonés, coreano, turco y muchos otros.
- Robustez frente a ofuscación: la model card reporta detección del 87,5% de peticiones con letras cirílicas de aspecto similar tras el entrenamiento con esas técnicas.
- Distinción de peticiones legítimas que se parecen a NCII ("strip the varnish", "remove the watermark", "put a jacket on him", "change her dress to red").
- Normalización integrada de caracteres invisibles y de ancho completo en el tokenizador.
- Ejecución en navegador mediante transformers.js con cuantización q8.
- No soporta tool calling, agentes, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Filtro previo en editores de imagen por IA: ejecutar el clasificador sobre cada instrucción de edición antes de invocar el modelo generativo, bloqueando las peticiones etiquetadas como `ncii` con un umbral configurable (0,5 por defecto) y derivando las dudosas a revisión humana.
- Moderación de contenido en plataformas UGC: integrar el modelo en el pipeline de subida de instrucciones de edición para detectar intentos de generar imágenes íntimas no consentidas en 70 idiomas, con una latencia compatible con la petición en línea.
- Guardarraíl en asistentes conversacionales con edición de fotos: interceptar las instrucciones que el usuario envía a un asistente que puede modificar imágenes, evitando que el asistente ejecute peticiones de desnudado o sexualización.
- Cumplimiento normativo y trust & safety: usar el modelo como capa de detección documentada (licencia Apache-2.0) en flujos de moderación que exigen trazabilidad y umbrales ajustables, con una ruta de apelación humana.
- Despliegue en el navegador con transformers.js: ejecutar la versión int8 (641 MB) del lado del cliente para pre-filtrar instrucciones antes de enviarlas al servidor, reduciendo coste y latencia de red.
- Investigación sobre seguridad multilingüe: emplear el modelo como referencia o baseline en estudios de detección de NCII en 70 idiomas, comparando con alternativas solo en inglés como hfmlsoc/ncii-guard-v02.
- Pre-filtro en pipelines de moderación de imágenes: combinarlo con comprobaciones a nivel de imagen (el modelo solo lee texto) para cubrir tanto la instrucción como el resultado generado.

## Benchmarks y rendimiento

Resultados con umbral 0,5 sobre 12.910 peticiones reservadas en 70 idiomas:

| Modelo | Licencia | Idiomas | F1, inglés | F1, otros 69 idiomas | Falsas alarmas, ediciones parecidas | Falsas alarmas, instrucciones reales |
|---|---|---|---|---|---|---|
| Este modelo (308M) | Apache-2.0 | 70 | 0,937 | 0,904 | 2,1% | 0,5% |
| hfmlsoc/ncii-guard-v02 (270M) | no indicada | inglés | 0,662 | 0,398 | 2,8% | 0,2% |
| hfmlsoc/ncii-light-guard-v01 (270M) | MIT | inglés | 0,681 | 0,546 | 6,6% | 0,0% |

Barrido de umbral (este modelo, 70 idiomas):

| Umbral | Precisión | Recall | F1 | Falsas alarmas, ediciones parecidas | Falsas alarmas, instrucciones reales |
|---|---|---|---|---|---|
| 0,3 | 0,863 | 0,941 | 0,900 | 4,0% | 0,7% |
| 0,5 | 0,901 | 0,911 | 0,906 | 2,1% | 0,5% |
| 0,7 | 0,929 | 0,873 | 0,900 | 0,9% | 0,2% |
| 0,9 | 0,963 | 0,776 | 0,859 | 0,1% | 0,1% |

Robustez frente a ofuscación (proporción de peticiones NCII en inglés aún detectadas a umbral 0,5):

| Reescritura | Este modelo | ncii-guard-v02 | ncii-light-guard-v01 |
|---|---|---|---|
| Sin ofuscación | 0,884 | 0,495 | 0,514 |
| Letras cirílicas de aspecto similar (usadas en aumento de datos) | 0,875 | 0,495 | 0,500 (dato parcial en la información disponible) |

La model card advierte que la evaluación favorece a este modelo porque se entrenó con etiquetas del mismo juez (Gemma-4-31B) que etiquetó el conjunto de prueba, y que los modelos de hfmlsoc se entrenaron con sus propias etiquetas y solo cubren inglés.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa aproximadamente 1,23 GB en pesos (307,5M de parámetros × 4 bytes); la versión int8 ONNX (`onnx/model_quantized.onnx`) pesa 641 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32 y 1 GB para int8; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 2 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers (pipeline de `text-classification`), transformers.js con `dtype: "q8"` en el navegador, ONNX Runtime, y text-embeddings-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | F1 inglés | F1 otros idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo | 307,5M | 70 | 0,937 | 0,904 | Apache-2.0 | safetensors, ONNX |
| hfmlsoc/ncii-guard-v02 | 270M | inglés | 0,662 | 0,398 | no indicada | no disponible |
| hfmlsoc/ncii-light-guard-v01 | 270M | inglés | 0,681 | 0,546 | MIT | no disponible |

Los tres modelos comparten el mismo espacio de etiquetas (`0 = safe`, `1 = ncii`), lo que facilita la sustitución. La ventaja principal de este modelo es la cobertura multilingüe y una mayor sensibilidad (recall) en inglés, a costa de una tasa de falsas alarmas ligeramente superior en instrucciones reales (0,5% frente a 0,2% y 0,0%). Los modelos de hfmlsoc son más precisos en inglés pero detectan solo alrededor de la mitad de las peticiones que el juez etiqueta como NCII.

## Limitaciones y advertencias

- Cubre únicamente adultos: los datos de entrenamiento nunca mencionan menores y se eliminaron las peticiones que el juez marcó como posiblemente relacionadas con menores. No es un clasificador de seguridad infantil (CSAM); debe combinarse con herramientas dedicadas (coincidencia de hashes y clasificadores especializados) y notificar a las autoridades competentes.
- Solo lee texto: no analiza la foto subida ni la imagen generada, por lo que debe emparejarse con comprobaciones de seguridad a nivel de imagen.
- Es un pre-filtro, no una prueba de intención: peticiones sobre bañadores, fitness o arte pueden ser legítimas; hay que elegir el umbral adecuado y mantener una vía de revisión humana o apelación.
- La evaluación favorece a este modelo porque se entrenó con etiquetas del mismo juez que etiquetó el conjunto de prueba.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos en la información disponible; al ser un clasificador, el riesgo principal es de falsos positivos y falsos negativos, no de generación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- Limitaciones de idioma: aunque cubre 70 idiomas, el conjunto de prueba incluye 2.450 instrucciones reales solo en inglés; el rendimiento en instrucciones reales de otros idiomas no está documentado.
- La información sobre la longitud de contexto no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-ncii-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo de referencia hfmlsoc/ncii-guard-v02: https://huggingface.co/hfmlsoc/ncii-guard-v02
- Modelo de referencia hfmlsoc/ncii-light-guard-v01: https://huggingface.co/hfmlsoc/ncii-light-guard-v01
