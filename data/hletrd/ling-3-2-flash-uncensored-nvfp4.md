# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) de Ling-3.2-flash, un modelo de tipo mezcla de expertos (MoE) multimodal desarrollado por inclusionAI y publicado originalmente en Hugging Face. Esta version concreta la mantiene el usuario hletrd y aplica tecnicas de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para retirar las capas de censura del modelo base, de modo que responda sin negativas preprogramadas.

El modelo resuelve la necesidad de ejecutar un MoE multimodal grande (image-text-to-text) en infraestructura NVIDIA Blackwell, donde NVFP4 permite reducir la huella de memoria aproximadamente a la mitad respecto a FP8 y a una cuarta parte respecto a BF16. La relevancia actual radica en que NVFP4 esta emergiendo como el formato nativo de las GPUs B200/GB200, y este repositorio ofrece una implementacion compatible con `compressed-tensors` y vLLM para servirlo en produccion.

El repositorio ocupa 346,5 GB, tiene 263 descargas, 0 likes y acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La fecha de creacion es el 12 de diciembre de 2026 y la ultima actualizacion el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal transformadora (clase `bailing_moe_v3_vl`, con codigo personalizado) |
| Parametros totales | no disponible (el recuento en el repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits), tecnicas de compresion de `compressed-tensors`, etiquetado como 8-bit |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Biblioteca | transformers |
| Modelo base | inclusionAI/Ling-3.2-flash |
| Tamano del repositorio | 346,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `bailing_moe_v3_vl`, una variante de mezcla de expertos con soporte de vision e ingestion de texto e imagen (pipeline `image-text-to-text`). El sufijo `vl` indica capacidades de vision-lenguaje, por lo que el modelo procesa imagenes junto con texto en la misma secuencia de entrada. El uso de `custom_code` implica que las clases de atencion y enrutamiento de expertos no estan en la biblioteca estandar de transformers y requieren cargar codigo remoto con `trust_remote_code=True`.

Esta version no ha sido entrenada por el autor del repositorio: es una conversion cuantizada de inclusionAI/Ling-3.2-flash a NVFP4 mediante `compressed-tensors`, complementada con abliteration (identificacion y supresion de direcciones en el espacio de activaciones o pesos asociadas a respuestas de rechazo). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, las etapas de RLHF/DPO ni otras innovaciones tecnicas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (vision-lenguaje) en tareas image-text-to-text.
- Razonamiento y respuesta a instrucciones sin capas de rechazo, gracias a la abliteration aplicada.
- Enrutamiento de mezcla de expertos con activacion dispersa (al ser MoE, cabe esperar menor coste de computo por token que un modelo denso equivalente; no disponibles las cifras exactas).
- Soporte de cuantizacion NVFP4 compatible con `compressed-tensors` y vLLM.
- No se confirma en la informacion disponible soporte especifico de tool calling, function calling, agentes, razonamiento multi-paso, ni modo thinking con etiquetas think.

## Casos de uso

- Despliegue de inferencia multimodal en GPUs NVIDIA Blackwell (B200/GB200): NVFP4 es el formato nativo de esta generacion, y el repositorio trae la configuracion de `compressed-tensors` lista para vLLM, lo que simplifica la puesta en produccion con un modelo de cientos de gigabytes.
- Automatic captioning y alt-text a escala: el pipeline image-text-to-text permite procesar lotes de imagenes y generar descripciones en castellano o ingles para catalogos y accesibilidad, aprovechando la naturaleza MoE para reducir latencia por token.
- Analisis de imagenes tecnicas en soporte interno: extraccion de texto de capturas, diagnostico de errores a partir de screenshots y transcripcion de diagramas, integrable detras de una API Conversacional.
- Generacion y revision de codigo asistida: con 346,5 GB de pesos es probable que el modelo tenga una base de codigo significativa, pero este extremo no se ha verificado; se recomienda validar antes de usarlo en pipelines de CI/CD.
- Investigacion en seguridad de modelos: la variante abliterated sirve para estudiar el efecto de la eliminacion de direcciones de rechazo sobre la utilidad y el comportamiento del modelo, comparandola con Ling-3.2-flash original.
- Evaluacion de cuantizacion NVFP4 frente a FP8/BF16: util como referencia para medir perdida de calidad de esta cuantizacion en tareas de vision-lenguaje.
- Base para fine-tuning con LoRA/QLoRA adaptado a NVFP4: el repositorio esta en safetensors, aunque el autor no documenta compatibilidad; seria necesario validar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 346,5 GB en FP4, lo que exige al menos ~350 GB de memoria de GPU para cargar los pesos completos (mas margen para KV cache y activaciones).
- GPUs recomendadas: NVIDIA B200/GB200 (soporte nativo NVFP4), H100/H200 solo si el runtime de cuantizacion tiene un kernel de dequant a FP8/FP4 compatible.
- No cabe en GPUs de consumo (RTX 4090/5090 con 24-32 GB) salvo en escenarios de ejecucion parcial por capas con swap, no documentados aqui.
- Despliegue: vLLM es la opcion mas plausible dado que el repositorio declara `compressed-tensors` y la etiqueta `vllm`; llama.cpp/Ollama no estan confirmados con NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables del mismo autor o de inclusionAI con la misma variante NVFP4.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.2-flash-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 | MIT | gated en HF |
| inclusionAI/Ling-3.2-flash (base) | no disponible | no disponible | BF16/FP16 (original) | no disponible | publico en HF |
| Modelos comparables de la misma categoria | no disponibles en la informacion proporcionada | | | | |

## Limitaciones y advertencias

- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Es una variante abliterated: la eliminacion de capas de rechazo aumenta la probabilidad de producir contenido sensible, ofensivo o ilegal; el uso en produccion exige filtros y politicas de seguridad propias.
- Riesgo de alucinacion: elevado para un modelo de este tamano sin documentacion de entrenamiento; se recomienda evaluacion propia en el dominio objetivo.
- La cuantizacion NVFP4 degrada la calidad frente a BF16; no se han publicado metricas de la perdida de calidad respecto al modelo base.
- El modelo requiere codigo personalizado (`custom_code`) y `trust_remote_code=True`, lo que implica ejecutar codigo no auditado de terceros.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo; esto limita la evaluacion previa a produccion.
- Licencia MIT, pero el modelo base puede tener condiciones adicionales que deben verificarse antes de redistribuir.
- El recuento de parametros en el repositorio no esta verificado: no se puede inferir tamano real ni presupuesto de VRAM a partir de el.
- Tamano de 346,5 GB: coste de almacenamiento y de transferencia considerable; descarga lenta y no apta para entornos sin GPUs de alta capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash (identificador referenciado en los metadatos; no se ha verificado el enlace en la busqueda web)
- Sin papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
