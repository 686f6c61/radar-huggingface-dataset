# EllaPriest45/SenseNova-U1.5-8B-MoT

## Resumen

SenseNova-U1.5-8B-MoT es un modelo de generacion de imagenes basado en flow matching, publicado originalmente por el equipo SenseNova y distribuido en este repositorio por el usuario EllaPriest45 en formato GGUF cuantizado para su uso en ComfyUI. El repositorio no contiene el modelo original, sino una serie de conversiones a distintos niveles de cuantizacion (de Q8_0 a Q2_K) pensadas para reducir el consumo de VRAM y permitir la inferencia en GPUs de consumo, incluidas tarjetas de 8 GB.

La relevancia de esta publicacion es practica: el modelo base tiene 17.532.854.464 parametros en safetensors (aproximadamente 17,5 mil millones, pese a la denominacion "8B" del nombre comercial), lo que en precision completa resulta inabordable para hardware de consumo. Las cuantizaciones aqui incluidas rebajan el peso en disco desde unos 21,6 GB (Q8_0) hasta unos 9,4 GB (Q2_K), y el autor indica que mantiene en F16 las capas sensibles (`patch_embedding`, `dense_embedding` y `fm_head`) para preservar la calidad de generacion.

El modelo soporta text-to-image e image-to-image mediante un esquema de flow matching, se distribuye bajo licencia Apache 2.0 y requiere un fork especifico de nodos de ComfyUI para funcionar sin errores de estructura o de formas de tensor. El repositorio tiene un volumen de descargas muy bajo (81 en el momento de la consulta) y no incluye documentacion sobre datos de entrenamiento, idiomas o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flow matching (MoT); detalles internos no disponibles |
| Parametros totales | 17.532.854.464 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea flow matching como paradigma de generacion, integrado en un diseno denominado MoT (el nombre del checkpoint), y que se utiliza tanto para text-to-image como para image-to-image. No se especifican en la documentacion proporcionada el numero de capas, la dimension oculta, el tipo de encoder de texto, el VAE o el scheduler empleado, ni si existe algun componente de atencion lineal o híbrida.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco habitual en modelos de difusion) ni sobre etapas de ajuste fino. La unica innovacion tecnica documentada en este repositorio es la estrategia de cuantizacion: se mantienen en F16 las capas `patch_embedding`, `dense_embedding` y `fm_head`, consideradas sensibles, mientras el resto se comprime en formatos K-quant, con el objetivo de conservar la fidelidad de la generacion a bajo coste de memoria.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Transformacion de imagenes existentes guiada por prompt (image-to-image).
- Ejecucion en ComfyUI mediante los nodos `SenseNova_SM_Model` (carga) y `SenseNova_SM_Sampler` (muestreo).
- Inferencia con requisitos de VRAM reducidos gracias a las cuantizaciones GGUF, con un perfil recomendado para GPUs de 8 GB.
- Compatibilidad con el modelo base `sensenova/SenseNova-U1.5-8B-MoT` como referencia de pesos completos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision comprensiva, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado rapido en estaciones de trabajo con GPU de 8 GB: la cuantizacion Q3_K_M (~10,5 GB) se presenta como el perfil recomendado para tarjetas de 8 GB, lo que permite iterar sobre prompts y estilos sin acceso a hardware de datacenter.
- Generacion de ilustraciones para blogs y documentacion tecnica: el flujo text-to-image en ComfyUI permite producir imagenes de acompanamiento de forma local, sin depender de APIs externas ni de cuotas de servicio.
- Edicion de imagenes existentes en image-to-image: util para retocar o reestilizar material grafico propio manteniendo la composicion original, con el prompt como guia del cambio.
- Creacion de variaciones de diseno grafico: a partir de una referencia, generar alternativas de color, iluminacion o composicion para exploracion creativa en estudios pequenos.
- Integracion en pipelines de automatizacion grafica dentro de ComfyUI: los nodos dedicados permiten encadenar el modelo con otros nodos del ecosistema (upscalers, segmentadores, postproceso) para flujos repetibles por lotes.
- Experimentacion e investigacion en cuantizacion de modelos de difusion: las distintas variantes (Q8_0 a Q2_K) permiten medir la degradacion de calidad frente a memoria, comparando resultados sobre el mismo prompt y semilla.
- Despliegue en entornos con presupuesto limitado: al ser Apache 2.0, puede incorporarse a productos o servicios internos sin coste de licencia, siempre que se valide la calidad de la cuantizacion elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, etc.) ni comparaciones cuantitativas entre niveles de cuantizacion; solo describe cualitativamente la calidad esperada de cada variante ("near-lossless" para Q8_0, "high fidelity" para Q6_K, etc.).

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo como referencia, mas overhead de activaciones y del encoder de texto): Q8_0 ~21,6 GB, Q6_K ~17,5 GB, Q5_K_M ~15,5 GB, Q4_K_M ~13,5 GB, Q3_K_M ~10,5 GB, Q2_K ~9,4 GB.
- El autor indica explicitamente que el perfil Q3_K_M esta pensado para GPUs de 8 GB; el resto de variantes requiere tarjetas de mayor capacidad.
- GPUs recomendadas: no especificadas por el autor. Por capacidad de memoria, Q8_0 y Q6_K encajan en A100 40/80 GB, H100 o RTX 6000 Ada; Q4_K_M y Q3_K_M en RTX 4090 (24 GB) y RTX 4080 (16 GB); Q2_K en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion (series RTX 30/40 con 12 GB o mas; el perfil Q3_K_M se orienta a 8 GB).
- Opciones de despliegue: ComfyUI con el fork de nodos `ComfyUI_SenseNova_U1_REBEL` (requisito explicito del autor). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que ademas no son adecuados para un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otros modelos de difusion de gran tamano cuantizados en GGUF para ComfyUI, pero no se dispone de cifras verificables en esta ficha.

## Limitaciones y advertencias

- Repositorio de terceros: no es la publicacion oficial de SenseNova, sino una conversion realizada por el usuario EllaPriest45; la calidad de la cuantizacion no esta validada por el autor original.
- Requiere un fork especifico de nodos de ComfyUI; sin el, la model card advierte de fallos por `AttributeError` y desajustes de forma de tensor.
- Las cuantizaciones agresivas (Q3_K_M, Q2_K) degradan la fidelidad de generacion; el propio autor recomienda Q3_K_M por VRAM, no por calidad.
- Riesgo de sesgos y de contenido inapropiado inherente al dataset de entrenamiento del modelo base, no documentado en esta ficha.
- No hay informacion sobre idiomas soportados en los prompts; el comportamiento multilingue no esta verificado.
- Ausencia total de datos de entrenamiento, evaluacion y limitaciones declaradas por el autor original en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion conviene verificar las condiciones del modelo base y citar correctamente la procedencia.
- Volumen de descargas y ausencia de likes sugieren poca validacion comunitaria; conviene probar exhaustivamente antes de usar en produccion.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/EllaPriest45/SenseNova-U1.5-8B-MoT
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.5-8B-MoT
- Fork de nodos ComfyUI requerido: https://github.com/RealRebelAI/ComfyUI_SenseNova_U1_REBEL
