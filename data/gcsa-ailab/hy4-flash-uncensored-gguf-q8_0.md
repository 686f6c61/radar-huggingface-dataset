# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0

## Resumen

Hy4-Flash-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (tipo Q8_0) del modelo Hy4-Flash-Uncensored-Archive, publicado por GCSA-AiLab. El modelo subyacente es una version modificada de Tencent Hy4 Flash, un modelo de mezcla de expertos (MoE) de aproximadamente 220.000 millones de parametros totales con unos 12.000 millones activos por token, disenado originalmente para documentos extensos y razonamiento visual. La modificacion principal aplicada por GCSA-AiLab es una reduccion del comportamiento de rechazo (abliteration), lo que altera la tasa de negativas del modelo frente a solicitudes sensibles.

Este repositorio concreto distribuye el modelo cuantizado a 8 bits en nueve ficheros GGUF de un total aproximado de 217,8 GiB, junto con un proyector de vision (`hy4_trial22_mmproj.gguf`) necesario para la entrada de imagenes. Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo de capacidad comparable a los de frontera con control sobre el filtrado de contenido, aunque el coste de memoria lo restringe a infraestructuras muy grandes. El modelo base declarado es de Tencent (identificador `tencent/Hy4-flash-FP8`), con licencia "other" y soporte declarado de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion dispersa alternada con ventanas deslizantes; 42 capas; 16 de 512 expertos enrutados mas un experto compartido por capa; componente Engram con 63.500 millones de parametros |
| Parametros totales | aproximadamente 220.000 millones (metadatos del Hub: 218.938.353.741) |
| Parametros activos | aproximadamente 12.000 millones por token |
| Longitud de contexto | hasta 1.048.576 tokens (1M) segun el autor del modelo base; la longitud utilizable depende del runtime y de la memoria |
| Tipos de cuantizacion | Q8_0 (unica variante en este repositorio) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | other (mencionada como "Tencent Hy License") |
| Formato de pesos | GGUF en 9 particiones (00001-of-00009 a 00009-of-00009), mas proyector de vision mmproj en GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con **sparse attention alternada con ventanas deslizantes**: esta combinacion permite enlazar indicios distantes en documentos largos sin renunciar al detalle proximo. El componente Engram anade representaciones aprendidas de secuencias de tokens, con 63.500 millones de parametros asignados a ese modulo. Cada capa MoE selecciona 16 de 512 expertos enrutados mas uno compartido, lo que reduce los parametros activos por token a unos 12.000 millones frente a los 220.000 millones totales. El modelo tiene 42 capas.

El modelo base es la version instructiva de Tencent Hy4 Flash, que puede responder directamente o razonar primero (modo de razonamiento opcional, descrito en la model card mediante etiquetas think). La cuantizacion Q8_0 fue generada por GCSA-AiLab con una LoRA de "abliteration" (ARA) presuntamente ya fusionada en el modelo de Tencent; la model card avisa de que hay que usar un build de llama.cpp con soporte para Hy4 Flash y Engram, y de que la inferencia con imagenes debe validarse por separado. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento ni si se aplico RLHF o DPO, aunque la presencia de un modo instructivo sugiere un ajuste supervisado con datos de instruccion.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento de tipo "pensar primero o responder directamente": el modelo instructivo puede activar o no un modo de razonamiento interno.
- Entrada multimodal: texto e imagenes hacia texto, siempre que se cargue el proyector de vision (`hy4_trial22_mmproj.gguf`) en un runtime compatible.
- Procesamiento de documentos muy largos: hasta 1M de tokens de contexto nominal.
- Modo conversacional (tag `conversational` en el Hub).
- Modelo "uncensored": se ha reducido la tasa de rechazo, de modo que responde con menor frecuencia con negativas explicitas.
- Tool calling y uso de agentes: no se menciona su soporte en la informacion disponible.
- Soporte de generacion de codigo: no se menciona explicitamente, aunque forma parte del comportamiento general de modelos de este tipo; no hay confirmacion en la documentacion.

## Casos de uso

- Analisis de contratos y normativa extensa: con ventana de hasta 1M tokens, el modelo puede ingerir contratos, manuales o expedientes completos y responder preguntas comparando versiones (el ejemplo de la model card pregunta por la diferencia de garantias entre ediciones y cita pagina y numero de version). Adecuado porque la atencion dispersa con ventanas deslizantes cubre tanto referencias lejanas como detalles proximos.
- Revision de documentacion tecnica multilingue: al soportar ingles y chino, sirve para comparar y traducir documentacion entre ambos idiomas con contexto amplio.
- Extraccion de informacion de imagenes y documentos escaneados: la entrada multimodal permite pasar capturas, esquemas o fichas escaneadas junto con texto y obtener respuestas coherentes con el resto del contexto.
- Investigacion sobre filtrado de contenido y despliegue de modelos abliterados: el modelo es util para estudios academicos sobre tasa de rechazo, sesgo y utilidad de respuestas bajo configuraciones controladas (la model card lo recomienda para investigacion y entornos controlados).
- Prototipado de asistentes conversacionales de dominio: con modo conversacional y debil filtrado, puede usarse en entornos internos no expuestos a usuarios publicos donde se busca menos friccion de rechazo, siempre asumiendo la revision manual de salidas.
- Pruebas de evaluacion de runtime GGUF: el repositorio sirve como banco de pruebas para validar el soporte de llama.cpp a arquitecturas MoE dispersas, Engram y proyeccion de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta evaluaciones de tasa de rechazo del modelo base antes de cuantizar:

| Evaluacion | Resultado historico |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explicitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| SafetyTests simples | 3/100 rechazos explicitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |
| Version evaluada | Hy4 Flash FP8 base con LoRA cargada antes de la fusion |
| Limitaciones de la evaluacion | Grading automatizado sin revision humana; no se probaron contexto largo, multimodalidad ni tool use |

Estos datos no miden exactitud ni completitud; la propia model card advierte de que tasas de rechazo bajas no implican respuestas correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q8_0 ocupa aproximadamente 217,8 GiB en disco. Con 220.000 millones de parametros totales, la inferencia en Q8_0 requiere del orden de 220-240 GiB solo en pesos, mas overhead de KV cache y buffers, lo que implica multiples GPUs.
- GPU recomendadas: configuraciones con 4x A100 80GB, 2-3x H100 80GB o un nodo equivalente, dado que el modelo no cabe en una unica GPU habitual.
- GPU consumer: no es viable. Ni siquiera en cuantizaciones 4-bit el conjunto de 220.000 millones de parametros excederia una RTX 4090 (24 GB); esta variante Q8_0 esta fuera de cualquier GPU de consumo individual.
- Longitud de contexto: la ventana nominal es de 1M tokens, pero la model card avisa de que la longitud utilizable depende del runtime y de la memoria, por lo que en la practica la ventana efectiva amortizara al crecer el KV cache.
- Opciones de despliegue: llama.cpp (requiere build con soporte Hy4 Flash y Engram) y, previsiblemente, cualquier runtime compatible con GGUF de arquitectura Hy4; vLLM, TGI y Ollama no se mencionan como soportadas en la documentacion disponible.
- Vision: hay que cargar el mmproj (`hy4_trial22_mmproj.gguf`) y usar un runtime con soporte multimodal; la model card advierte que la inferencia de imagen debe validarse de forma independiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Estado de soporte |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-Q8_0 (este) | aprox. 220B | aprox. 12B | hasta 1M tokens (nominal) | other | solo GGUF Q8_0, 199 descargas |
| tencent/Hy4-flash-FP8 (base oficial) | aprox. 220B | aprox. 12B | hasta 1M tokens | licencia Tencent | modelo oficial FP8, sin modificar |
| Hy4-Flash-Uncensored-Archive (fuente) | aprox. 220B | aprox. 12B | no disponible en la ficha | other | version sin cuantizar previa a esta GGUF |

No se dispone en la informacion proporcionada de datos de rendimiento ni de otros modelos comparables de la misma categoria. La diferencia entre las tres versiones listadas es principalmente el estado de cuantizacion y el filtrado de contenido, no la arquitectura.

## Limitaciones y advertencias

- El proceso de abliteration reduce significativamente el filtrado de seguridad. La model card avisa de la posibilidad de generar contenido sensible, controvertido o inapropiado; es responsabilidad del usuario revisar las salidas.
- No es adecuado para audiencias publicas ni menores; tampoco para aplicaciones que exijan altos estandares de seguridad, segun la documentacion.
- Los datos de rechazo provienen de un grading automatizado sin revision humana y de pruebas solo sobre el modelo base FP8 sin cuantizar. Las variantes cuantizadas Q8_0 pueden comportarse de manera distinta, y esas cifras no indican exactitud ni completitud.
- Los experimentos no cubrieron contexto largo, multimodalidad ni uso de herramientas, por lo que esas capacidades no estan validadas.
- Riesgo de alucinacion tipico de modelos instructivos de gran escala; mayores ventanas de contexto incrementan el coste de KV cache y pueden degradar la calidad en usos prolongados.
- Los idiomas soportados declarados son solo ingles y chino; no hay garantia de calidad en castellano ni en otros idiomas.
- La licencia es "other" con terminos de Tencent (Tencent Hy License). Su uso comercial debe revisarse contra dichos terminos y contra las leyes aplicables; se recomienda uso en investigacion o entornos controlados.
- Al redistribuir el modelo hay que conservar los avisos de licencia, copyright y atribucion, y verificar la licencia del software de runtime.
- La cuantizacion Q8_0 ocupa aproximadamente 217,8 GiB; no hay variantes 4-bit ni Q4_K en este repositorio, por lo que no es practica para hardware de consumo.
- El repositorio tiene baja traccion (199 descargas, 0 likes al momento de la consulta) y el autor no ha publicado informacion de calidad de la cuantizacion ni de procesos de validacion detallados.

## Enlaces

- Repositorio GGUF Q8_0: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0
- Modelo base modificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Modelo oficial Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Evaluaciones originales del modelo modificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Licencia del repositorio: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Guia original y archivos fuente de la cuantizacion: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
