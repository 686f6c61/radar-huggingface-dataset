# meepen/Gilt-30B-v2-MXFP4-Quark

## Resumen

Gilt-30B-v2-MXFP4-Quark es una cuantizacion en formato OCP MXFP4 del modelo multimodal Gilt-30B-v2, desarrollado por el usuario meepen. Se trata de un modelo de tipo image-text-to-text (acepta imagenes y texto como entrada y genera texto) construido sobre una arquitectura denominada "muse_glimmer", con 19.409.880.064 parametros en los pesos completos segun los metadatos del Hub. La cuantizacion se ha realizado con AMD Quark 0.12, orientada a servir el modelo en hardware AMD ROCm (RDNA4 y MI350) mediante vLLM.

El modelo esta afinado para roleplay, escritura creativa y prosa, y se distribuye como version "abliterated" y "uncensored", es decir, sin las capas de rechazo habituales. Su relevancia radica en que permite ejecutar un modelo de aproximadamente 30.000 millones de parametros en GPU AMD de gama profesional y consumidor con RDNA4, reduciendo el peso de los bloques MLP del transformer a 4 bits mientras mantiene en BF16 las proyecciones de atencion, el tower de vision y las capas criticas para la calidad de la prosa.

La ficha se centra en esta variante cuantizada; los benchmarks y la metodologia completos se remiten a la model card del modelo base meepen/Gilt-30B-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tipo image-text-to-text) con torre de vision; arquitectura denominada "muse_glimmer" |
| Parametros totales | 19.409.880.064 (metadatos del Hub); nombre comercial "30B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (fp4 e2m1, group size 32, escalas compartidas e8m0, pack_method reorder); W4A4 en 156 modulos MLP; BF16 en atencion, vision, lm_head, normas y embeddings |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con torre de vision (vision_tower, vision_adapter y vision_projection), orientado a tareas de image-text-to-text. La cuantizacion MXFP4 se aplica exclusivamente a los bloques MLP del modelo de lenguaje: los 52 bloques (gate_proj, up_proj y down_proj, 156 modulos en total) pasan a W4A4 con cuantizacion dinamica de la entrada. Cada tensor cuantizado fue verificado por similitud coseno superior a 0,99 frente a los pesos BF16 originales. Se mantienen en BF16 todas las proyecciones y puertas de atencion (self_attn.*), la torre de vision completa, lm_head, las normas y los embeddings, con el objetivo de preservar matices de prosa, seguimiento de instrucciones y estabilidad en contexto largo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta variante; la model card remite a la del modelo base meepen/Gilt-30B-v2 para la metodologia completa. La cuantizacion se genero con AMD Quark 0.12 y se verifico en ejecucion sobre 2 GPU AMD Radeon AI PRO R9700 (RDNA4) con tensor parallelism 2 en ROCm vLLM.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text).
- Modo de razonamiento nativo Muse-Glimmer ("thinking"), con parser especifico en vLLM (`--reasoning-parser muse_glimmer`).
- Soporte de tool calling y function calling (`--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`).
- Escritura creativa, prosa y roleplay, con ajustes de muestreo recomendados por el autor.
- Capacidades multilingues en ingles, frances, italiano, japones, coreano y ruso.
- Version abliterated y uncensored: el modelo no aplica las capas de rechazo habituales.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado especificamente para prosa y roleplay, con parametros de muestreo recomendados (temperature 0.8, top_p 0.95, min_p 0.05) y penalizacion de repeticion opcional de 1.05 a 1.08 en sesiones muy largas.
- Escritura creativa y generacion de ficcion: la preservacion en BF16 de atencion, embeddings y lm_head busca mantener matices de prosa y coherencia estilistica en textos largos.
- Asistentes conversacionales multilingues: cubre conversacion en seis idiomas (en, fr, it, ja, ko, ru) con soporte de tool calling para integrar funciones externas.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de vision-lenguaje como descripcion de imagenes o preguntas sobre contenido visual.
- Agentes con razonamiento multi-paso: el modo thinking nativo y el parser muse_glimmer en vLLM permiten separar el razonamiento de la respuesta final en flujos de agente.
- Despliegue en infraestructura AMD ROCm: pensado para servir en GPU RDNA4 (Radeon AI PRO R9700) y MI350 con vLLM y tensor parallelism, reduciendo el peso de los MLP a 4 bits.
- Generacion de codigo y llamadas a herramientas: el autor recomienda los mismos ajustes de muestreo para chat general, codigo y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base meepen/Gilt-30B-v2 para los benchmarks completos. El unico dato de rendimiento verificado es la similitud coseno superior a 0,99 de cada tensor cuantizado frente a los pesos BF16 originales, y una prueba de arranque y smoke test en 2 GPU Radeon AI PRO R9700 con TP2 en ROCm vLLM.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 55,5 GB, aunque el peso de los MLP en MXFP4 reduce el footprint efectivo frente a la variante BF16; no se proporciona una cifra exacta de VRAM en inferencia.
- GPU verificadas: 2x AMD Radeon AI PRO R9700 (RDNA4) con tensor parallelism 2 en ROCm vLLM.
- GPU objetivo declaradas: AMD ROCm RDNA4 y MI350.
- Compatibilidad con GPU consumer: no disponible; el modelo esta orientado a ROCm y no se documenta soporte en GPU NVIDIA ni en CUDA.
- Opciones de despliegue: vLLM con `--tensor-parallel-size 2`, `--kv-cache-dtype fp8`, `--reasoning-parser muse_glimmer`, `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de benchmarks ni de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Es una version abliterated y uncensored: no aplica capas de rechazo, por lo que puede generar contenido sensible o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay benchmarks publicados en esta ficha.
- La cuantizacion MXFP4 afecta a los 52 bloques MLP; aunque se verifico similitud coseno superior a 0,99, puede haber degradacion acumulada no medida en tareas complejas.
- Soporte de idiomas limitado a en, fr, it, ja, ko y ru; el espanol no figura entre los idiomas declarados.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Dependencia de ROCm y vLLM: no se documenta soporte en CUDA ni en otros runtimes, lo que restringe el despliegue a hardware AMD compatible.
- Tamano del repositorio de 55,5 GB: requiere almacenamiento y ancho de banda considerables.
- Licencia Apache 2.0: permite uso comercial, pero el caracter uncensored del modelo traslada al operador la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meepen/Gilt-30B-v2-MXFP4-Quark
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
