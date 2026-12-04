# medalion-tech/pl-drug-linker

## Resumen

pl-drug-linker es un modelo de enlazado de entidades (entity linking) especializado en normalización de medicamentos en polaco. Lo desarrolla medalion-tech y su función es convertir menciones coloquiales, abreviadas o dictadas de fármacos (por ejemplo, "brał Metformaxu 850" o "acard 75 1x1") en entradas estructuradas del Registro de Productos Farmacéuticos polaco, devolviendo nombre comercial, dosis, forma farmacéutica, principio activo, código ATC, números de autorización y códigos GTIN de envase.

Técnicamente es un bi-encoder basado en la familia XLM-RoBERTa/ModernBERT (el autor declara como modelos base intfloat/multilingual-e5-base y OPI-PIB/pl-ModernBERT-base), con 278 millones de parámetros y empaquetado en formato ONNX y safetensors. Se complementa con un etiquetador (tagger) y un motor de reglas que validan la coherencia entre la mención y el registro oficial, de modo que el modelo solo devuelve un producto concreto cuando la dosis y la forma son inequívocas.

Su relevancia radica en el ámbito de aplicación: conciliación de medicación hospitalaria, transcripción de informes de alta y autocompletado de formularios clínicos. Sobre 11 531 menciones fuera de entrenamiento alcanza un 98,1% de acierto en principio activo, un 97,3% en marca y un 96,0% en producto exacto, con una latencia de unos 45 ms por llamada en CPU con ONNX int8 y dos hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder transformer (familia XLM-RoBERTa/ModernBERT) con tagger y motor de reglas |
| Parametros totales | 278 043 648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (backend onnx-int8); pesos torch sin cuantizar (backend torch) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. La primera es un bi-encoder que proyecta la mención del fármaco y las entradas del diccionario del registro a un espacio vectorial común para recuperar los candidatos más próximos. El diccionario contiene 16 253 productos, 9230 marcas y 2586 principios activos (estado a 29 de noviembre de 2026). La segunda capa es un tagger que etiqueta en el texto la marca, el principio activo, la dosis, la dosis unitaria, la dosis diaria total, el número de unidades, la frecuencia, la forma farmacéutica, la vía de administración y las frases de dosis desconocida. La tercera capa aplica reglas que verifican la coherencia entre la mención y el registro: dosis y unidad, composición de fármacos combinados, forma, vía y similitud con nombres de otras marcas.

El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO. Los conjuntos de evaluación son sintéticos e incluyen fármacos ausentes en entrenamiento: un modelo Qwen3.8-27B generó 4940 menciones difíciles y las etiquetas fueron confirmadas de forma independiente por otros dos modelos de lenguaje. El conjunto se divide en 2354 menciones inequívocas y 2586 incompletas o contradictorias con el registro. La innovación destacable es la combinación de recuperación densa con validación determinista por reglas, que permite abstenerse de forma controlada (status `niepewne` o `brak`) en lugar de forzar una predicción.

## Capacidades

- Normalización de menciones de fármacos a entradas del registro farmacéutico polaco (producto, marca o principio activo).
- Extracción de nombre comercial, dosis, forma farmacéutica, principio activo, código ATC, números de autorización y códigos GTIN.
- Etiquetado de componentes de la mención: marca, principio activo, dosis, dosis diaria, número de unidades, frecuencia, forma y vía de administración.
- Gestión de listas simples separadas por comas o conjunciones mediante `link_list`.
- Detección de nombres similares (LASA) y emisión de advertencias cuando dos marcas difieren en una letra.
- Abstención controlada: devuelve `niepewne` cuando hay candidato pero la mención es parcialmente contradictoria, y `brak` cuando no hay coincidencia.
- Ampliación del diccionario sin reentrenamiento mediante el comando `python linker.py add`.
- Inferencia en CPU con backend ONNX int8 y en GPU/CPU con backend torch.
- No interpreta pautas de dosificación ni procesa descripciones completas de visita; trabaja sobre menciones individuales.

## Casos de uso

- Conciliación de medicación en hospital: el sistema recibe las menciones manuscritas o dictadas de la lista de fármacos del paciente y las enlaza con el registro para generar una lista estructurada con códigos ATC, que el farmacéutico revisa y aprueba.
- Transcripción de informes de alta: a partir de un informe con menciones coloquiales ("euthyrox n 50 na czczo"), el modelo devuelve la marca y los códigos de producto para poblar el campo de medicación del informe.
- Autocompletado de formularios clínicos: integrado en un campo de texto libre, sugiere la entrada del registro mientras el profesional escribe, con latencia de 45 ms en CPU que permite respuestas interactivas.
- Codificación ATC previa a la comprobación de interacciones: el modelo resuelve el principio activo y el código ATC antes de consultar bases de interacciones farmacológicas.
- Normalización de datos para investigación farmacoepidemiológica: convierte registros heterogéneos de prescripción en identificadores consistentes del registro para su explotación estadística.
- Detección de errores de prescripción: cuando la mención incluye una forma o vía inexistente en el registro ("bisocard 5 mg syrop"), el modelo devuelve `niepewne` y señala la incoherencia para revisión humana.
- Enriquecimiento de sistemas de historia clínica electrónica: añade códigos GTIN y números de autorización a las menciones existentes para trazabilidad de envases.

## Benchmarks y rendimiento

| Medida | PyTorch | ONNX int8 |
|---|---:|---:|
| Producto correcto en menciones inequívocas | 2094/2354 (89,0%) | 2094/2354 (89,0%) |
| Producto erróneo en menciones incompletas o contradictorias | 17/2586 (0,7%) | 17/2586 (0,7%) |
| Omisión de advertencia LASA | 1/138 grupos | 1/138 grupos |
| Tiempo de llamada en CPU, 2 hilos | no disponible | ~45 ms |

Además, sobre 11 531 menciones fuera de entrenamiento, el bi-encoder acierta el principio activo en el 98,1% de los casos, la marca en el 97,3% y el producto exacto en el 96,0%. En el conjunto de 2354 menciones inequívocas, el pipeline completo acierta el producto en el 89,0%; en el conjunto de 2586 menciones incompletas o contradictorias, se abstiene de elegir producto en el 99,3% de los casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 278 millones de parámetros, el backend torch en fp32 requiere aproximadamente 1,1 GB de pesos, y en fp16 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el backend torch en fp16; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también funciona íntegramente en CPU.
- Opciones de despliegue: ONNX Runtime (backend onnx-int8), PyTorch con sentence-transformers (backend torch), y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: aproximadamente 45 ms por llamada en CPU con ONNX int8 y dos hilos; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medalion-tech/pl-drug-linker | 278 M | no disponible | Entity linking de fármacos en polaco | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Embeddings multilingües genéricos | MIT | Hugging Face |
| OPI-PIB/pl-ModernBERT-base | no disponible | no disponible | Modelo base en polaco | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros sistemas de normalización de fármacos en polaco en la información proporcionada. Los dos modelos base citados son componentes del pipeline, no alternativas directas de la misma tarea.

## Limitaciones y advertencias

- Solo soporta polaco; no está entrenado ni evaluado para otros idiomas.
- No es un producto sanitario y no debe usarse para prescribir, dispensar ni documentar medicación sin confirmación de un profesional.
- No interpreta pautas de dosificación ni procesa descripciones completas de visita; solo menciones individuales o listas simples.
- El diccionario está congelado a 29 de noviembre de 2026 y requiere actualización manual para nuevos fármacos.
- Riesgo de alucinación mitigado por el motor de reglas, pero persisten errores: 0,7% de producto erróneo en menciones contradictorias y 1 de 138 grupos LASA sin advertencia.
- Los conjuntos de evaluación son sintéticos y generados por un modelo de lenguaje, con etiquetas verificadas por otros dos modelos; no se reportan evaluaciones con datos clínicos reales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud clínica.
- No se documentan sesgos específicos ni análisis de subgrupos de población.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-drug-linker
- Modelo base intfloat/multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base OPI-PIB/pl-ModernBERT-base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
