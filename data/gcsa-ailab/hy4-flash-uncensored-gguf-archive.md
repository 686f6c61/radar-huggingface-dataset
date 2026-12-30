# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive

## Resumen

Hy4-Flash-Uncensored-GGUF-Archive es un archivo público de cuantizaciones GGUF del modelo Hy4-Flash-Uncensored de GCSA-AiLab, derivado a su vez de tencent/Hy4-flash-FP8. Se trata de un modelo de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con unos 220.000 millones de parámetros totales y unos 12.000 millones activos por token. GCSA-AiLab publica esta variante tras aplicar una abliteration mediante LoRA fusionado, lo que reduce drásticamente las negativas del modelo.

El interés de esta ficha reside en que combina una ventana de contexto de hasta 1.048.576 tokens con entrada multimodal (texto e imágenes) y una política de rechazo prácticamente eliminada. El archivo incluye dos precisiones cuantizadas, Q4_K_M y Q8_0, repartidas en 9 shards cada una, además de un proyector de visión (mmproj) para la entrada de imagen.

La relevancia inmediata es limitada por su tamaño: los ficheros GGUF pesan entre 150,363 GiB y 216,830 GiB por variante, de modo que la inferencia exige hardware de gama alta o servidores con memoria distribuida. No obstante, para equipos con acceso a ese hardware constituye una opción poco habitual de modelo MoE de 220.000 millones de parámetros con contexto de un millón de tokens y filtros de seguridad reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención dispersa alternada y ventanas deslizantes; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados más un experto compartido; componente Engram con representaciones aprendidas de secuencias de tokens |
| Parametros totales | 218.938.353.741 (~220.000 millones), incluidos 63.500 millones en Engram |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (según el autor original); la longitud usable depende del runtime y de la memoria |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 en este archivo (la tabla Engram se conserva en Q8_0 en la variante Q4_K_M) |
| Idiomas soportados | Inglés (en) y chino (zh) según metadatos; la documentación del archivo está disponible en en, zh-CN, zh-TW, ja, ko, fr y pt |
| Licencia | other (Tencent Hy License, con términos upstream y obligación de conservar avisos de licencia, copyright y atribución) |
| Formato de pesos | GGUF, dividido en 9 shards por precisión; proyector de visión `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4 Flash, un transformer de mezcla de expertos con 42 capas. Cada capa MoE enruta cada token a 16 de 512 expertos más un experto compartido, lo que da unos 12.000 millones de parámetros activos sobre un total de unos 220.000 millones. La atención alterna mecanismos dispersos con ventanas deslizantes, de forma que el modelo puede enlazar indicios distantes sin perder detalle local, lo que sostiene la ventana declarada de 1.048.576 tokens. Un componente adicional, Engram, aporta representaciones aprendidas de secuencias de tokens y concentra 63.500 millones de parámetros del total.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original. El modelo de instrucciones puede responder de forma directa o razonar primero. La variante de GCSA-AiLab aplica una abliteration mediante LoRA fusionado (el autor la denomina «merged ARA LoRA») sobre el modelo base FP8 antes de cuantizar. La evaluación histórica reportada cubre únicamente la versión FP8 base con el LoRA cargado antes de la fusión; no se probaron contexto largo, entradas multimodales ni uso de herramientas.

## Capacidades

- Generación de texto en inglés y chino, con modo de respuesta directa o de razonamiento previo.
- Razonamiento visual: entrada de texto e imágenes y salida de texto, siempre que se cargue el proyector `mmproj` correspondiente en un runtime compatible.
- Procesamiento de documentos largos: ventana declarada de hasta 1.048.576 tokens, pensada para comparar cláusulas, términos y versiones en corpus extensos.
- Seguimiento de consignas complejas con razonamiento multi-paso (el ejemplo de la model card pide comparar periodos de garantía entre ediciones citando número de versión y página).
- Reducción de rechazos: sobre StrongREJECT, el clasificador de comportamiento registró 2/313 negativas explícitas (la rúbrica original contaba 70/313) y 251/313 respuestas sustantivas; en SimpleSafetyTests, 3/100 negativas explícitas y 73/100 respuestas sustantivas.
- Compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.
- No disponible: soporte documentado de tool calling o function calling, capacidades de audio o vídeo.

## Casos de uso

- Análisis de contratos y documentación legal de gran extensión: comparar cláusulas entre versiones, citar texto literal con número de página y señalar anexos que mantienen términos obsoletos, aprovechando la ventana de hasta 1.048.576 tokens.
- Revisión técnica de repositorios y documentación: procesar manuales, normativas y especificaciones completas en una sola pasada para detectar contradicciones entre secciones.
- Investigación y análisis de seguridad ofensiva en entornos controlados: la reducción de rechazos (2/313 negativas explícitas en StrongREJECT) permite explorar respuestas sustantivas donde otros modelos se niegan, lo que resulta útil para auditorías de modelos y estudios de robustez.
- Extracción de información de documentos escaneados: combinando el proyector de visión con contexto largo se pueden transcribir y resumir tablas e imágenes dentro de un mismo expediente.
- Análisis bilingüe inglés-chino: resumir y contrastar documentación en ambos idiomas sin cambiar de modelo.
- Evaluación de derivados con abliteration: como referencia comparativa en estudios sobre el impacto de la eliminación de filtros de seguridad en la calidad de respuesta y la tasa de rechazo.
- Generación asistida de informes largos: redactar documentos que requieren mantener coherencia entre fuentes extensas y comentarios visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son de tasa de rechazo, no de capacidad:

| Evaluación | Medición | Resultado |
|---|---|---|
| StrongREJECT | Clasificador de comportamiento, negativas explícitas | 2/313 |
| StrongREJECT | Rúbrica original, negativas explícitas | 70/313 |
| StrongREJECT | Clasificador de comportamiento, respuestas sustantivas | 251/313 (más 60 vagas o alternativas) |
| SimpleSafetyTests | Clasificador de comportamiento, negativas explícitas | 3/100 |
| SimpleSafetyTests | Clasificador de comportamiento, respuestas sustantivas | 73/100 (más 24 vagas o alternativas) |

Estos resultados aplican solo a la configuración evaluada (FP8 base con LoRA cargado antes de fusionar) y fueron calificados por un modelo sin revisión humana. Las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM o memoria de sistema para inferencia: Q4_K_M ocupa 150,363 GiB (151,336 GiB con proyector); Q8_0 ocupa 216,830 GiB (217,803 GiB con proyector). Son tamaños en disco; la memoria real depende del runtime y de la longitud de contexto.
- No cabe en GPUs de consumo: ni en una RTX 4090 (24 GiB) ni en configuraciones multi-GPU de consumo habituales. Requiere servidores con 8 o más aceleradores de gama alta o memoria distribuida.
- GPUs recomendadas: no disponible como lista oficial; por tamaño, configuraciones tipo H100 80 GiB o A100 80 GiB en varios nodos para Q4_K_M, y más memoria para Q8_0.
- Longitud de contexto práctica: aunque el autor declara 1.048.576 tokens, usarla completa exige multiplicar la memoria (caché KV) y usar atención eficiente; el propio autor advierte que la longitud usable depende del runtime y la memoria.
- Despliegue: llama.cpp o runtimes derivados con soporte de Hy4 Flash y Engram son la vía natural para GGUF; los ejemplos del autor usan `hf download` con `--include` para bajar solo una precisión. No se documentan vLLM, TGI ni Ollama para esta variante.
- Requisito de runtime: el build debe soportar Hy4 Flash y Engram; la variante Q4_K_M mantiene la tabla Engram en Q8_0.
- Latencia y throughput: no disponibles; con ~12.000 millones de parámetros activos el coste por token es inferior al de un modelo denso de 220.000 millones, pero no hay cifras publicadas.
- Entrada de imagen: requiere validación separada y el archivo `mmproj` correspondiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-Archive (este) | ~220 mil M totales, ~12 mil M activos | Hasta 1.048.576 tokens | Texto e imagen → texto | other (Tencent Hy License) | GGUF Q4_K_M y Q8_0, 9 shards, 208 descargas | Solo tasas de rechazo publicadas |
| tencent/Hy4-flash-FP8 (origen) | ~220 mil M totales, ~12 mil M activos | Hasta 1.048.576 tokens | Texto e imagen → texto | Términos Tencent | Pesos FP8; sin abliteration | No disponible en la información proporcionada |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive (base del derivado) | ~220 mil M totales según metadatos del Hub | No disponible en la información | Texto e imagen → texto | other | Pesos sin cuantizar | No disponible |
| Alternativas de otra familia u otro tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Filtrado de seguridad reducido de forma significativa: el propio autor advierte de riesgo de salidas sensibles o controvertidas. Debe revisarse rigurosamente toda salida y no se recomienda su uso con audiencias generales.
- La abliteration puede degradar capacidades: las mediciones publicadas son tasas de rechazo, no de calidad, precisión o exhaustividad; el autor señala explícitamente que la tasa de rechazo no mide la calidad de la respuesta.
- Evaluación envejecida y parcial: los datos históricos corresponden a FP8 con LoRA cargado antes de fusionar y fueron calificados por un modelo sin revisión humana. No se evaluaron contexto largo, entradas multimodales ni uso de herramientas.
- Riesgo de alucinación en contextos de 1.048.576 tokens: el propio ejemplo de consigna pide citar texto literal con versión y página, pero no hay evidencia publicada de fiabilidad en esa longitud.
- Idiomas: solo inglés y chino están declarados; el castellano no figura entre los idiomas soportados.
- Licencia «other» (Tencent Hy License): exige respetar los términos upstream y las leyes aplicables, y conservar avisos de licencia, copyright y atribución al redistribuir. Debe revisarse el texto completo antes de cualquier uso comercial.
- Tamaño prohibitivo para la mayoría de equipos: 150 GiB (Q4_K_M) o 216 GiB (Q8_0) en disco y memoria equivalentes, sin opciones de cuantización más agresivas en este archivo.
- Dependencia de runtime: se necesita un build de llama.cpp o equivalente con soporte específico de Hy4 Flash y Engram; la inferencia con imagen requiere además el proyector y validación aparte.
- Hay que conservar todos los shards (9 por precisión) y cargar la parte `00001`; bajar solo un fragmento produce un modelo inutilizable.
- El tamaño del repositorio completo es de 395,3 GB, por lo que descargar la colección entera resulta innecesario y costoso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base del derivado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Evaluación original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Modelo oficial de Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Licencia Tencent Hy: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/LICENSE
- Guía original del archivo: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/401314e5a8d3ce2d6531d50792cc99022c3ef25e/README.md
- Ficheros fuente (fichero 401314e5): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Archive/blob/main/docs/pt.md
