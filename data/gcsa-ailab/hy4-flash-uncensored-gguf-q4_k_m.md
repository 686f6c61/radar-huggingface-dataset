# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M

## Resumen

Hy4-Flash-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo Hy4-Flash-Uncensored, un derivado del Tencent Hy4 Flash publicado por GCSA-AiLab. El modelo base ha sido modificado mediante tecnicas de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y lleva fusionado un LoRA denominado ARA. El repositorio contiene exclusivamente los pesos cuantizados, repartidos en nueve ficheros GGUF, junto con un proyector multimodal (`mmproj`) para entrada de imagenes.

Los metadatos del Hub indican 218.938.353.741 parametros totales, lo que situa al modelo en la categoria de ~219B. La model card menciona soporte de "Hy4 Flash" y "Engram", lo que sugiere una arquitectura propietaria de Tencent con componentes de memoria o retrieval integrados, aunque la ficha no detalla la arquitectura interna. El modelo declara soporte para ingles y chino, y se distribuye bajo la licencia Tencent Hy License (etiquetada como "other" en el Hub).

La relevancia de esta publicacion es limitada pero concreta: permite ejecutar un modelo de ~219B en cuantizacion de 4 bits (aproximadamente 151 GiB de descarga) en entornos con memoria suficiente, con la particularidad de que el comportamiento de rechazo ha sido debilitado deliberadamente. Esto lo hace interesante para investigacion sobre seguridad de modelos, pero problematico para despliegues de produccion sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Tencent Hy4 Flash; se mencionan componentes "Hy4 Flash" y "Engram") |
| Parametros totales | 218.938.353.741 (~219B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (tabla Engram retenida en Q8_0) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Other (Tencent Hy License) |
| Formato de pesos | GGUF (9 particiones + proyector multimodal `hy4_trial22_mmproj.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo en la documentacion proporcionada. La model card indica que se trata de un derivado de "Tencent Hy4 Flash" con un LoRA fusionado denominado "ARA", y que el runtime debe soportar "Hy4 Flash" y "Engram". El termino "Engram" sugiere un mecanismo de memoria o tabla de recuperacion asociada al modelo, ya que la cuantizacion Q4_K_M mantiene dicha tabla en Q8_0 para preservar precision.

El proceso de modificacion incluye abliteration, una tecnica que identifica y elimina la direccion de activacion asociada al rechazo de peticiones, lo que altera el comportamiento de seguridad del modelo original. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Capacidad multimodal de entrada de imagenes mediante el proyector `hy4_trial22_mmproj.gguf`, aunque la model card advierte que la inferencia de imagen requiere validacion separada.
- Comportamiento de rechazo debilitado mediante abliteration, lo que permite responder a peticiones que el modelo original rechazaria.
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo y a la calidad de las respuestas, comparando con el modelo base original en entornos controlados de laboratorio.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion de contenido, ya que genera respuestas que un modelo alineado rechazaria, permitiendo validar si los filtros externos detectan contenido sensible.
- Generacion de texto creativo sin restricciones editoriales: en entornos de escritura donde se necesita explorar narrativas o dialogos que modelos alineados rechazan por contenido sensible, con revision humana posterior.
- Procesamiento de documentos en ingles y chino: el soporte bilingue permite tareas de resumen o extraccion sobre corpus en ambos idiomas, aunque la ventana de contexto no esta documentada.
- Analisis de imagenes en entornos de investigacion: el proyector multimodal permite experimentar con entrada de imagenes, siempre que se valide la calidad de la inferencia en el backend elegido.
- Despliegue en infraestructura con memoria amplia: al ser un GGUF Q4_K_M de ~151 GiB, puede ejecutarse en servidores con suficiente RAM o VRAM para tareas de generacion de texto en local, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 151 GiB solo para los pesos en Q4_K_M, mas el proyector multimodal y la memoria de runtime (KV cache, activaciones). Se requiere un sistema con al menos ~160-180 GiB de memoria total para una ejecucion viable.
- GPU recomendadas: no es viable en GPUs consumer (RTX 4090 con 24 GB, RTX 3090 con 24 GB). Requiere configuraciones multi-GPU de gama alta (varias A100 80GB, H100 80GB) o ejecucion en CPU con RAM abundante.
- Cabe en consumer GPU: no.
- Opciones de despliegue: la model card menciona oMLX como backend de referencia; tambien es compatible con llama.cpp y otros runtimes que soporten GGUF y la arquitectura Hy4 Flash con Engram. No se confirma soporte de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (~219B, GGUF Q4_K_M, abliterated) en la informacion disponible.

## Limitaciones y advertencias

- La abliteration debilita las salvaguardas del modelo original; la model card advierte explicitamente que "los cambios en el comportamiento de rechazo pueden debilitar las protecciones" y recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no cuantificado en la documentacion; al ser un modelo de ~219B cuantizado a 4 bits, la perdida de precision puede afectar a la fidelidad de las respuestas.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: se distribuye bajo Tencent Hy License (etiquetada como "other"), que impone obligaciones de atribucion y respeto a los terminos upstream; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El modelo requiere un runtime especifico con soporte de Hy4 Flash y Engram; la model card advierte que "una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar este modelo".
- La inferencia de imagen mediante el proyector multimodal requiere validacion separada segun la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El tamano de ~151 GiB hace inviable su despliegue en infraestructura convencional; solo es practico en entornos de investigacion con recursos dedicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
