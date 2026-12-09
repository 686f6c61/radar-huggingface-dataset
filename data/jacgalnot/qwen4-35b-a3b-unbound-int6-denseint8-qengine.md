# jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B en su variante Unbound, publicada por nokeepai. El modelo original es un transformer de tipo MoE (mixture of experts) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token. Esta version concreta ha sido reempaquetada por jacgalnot para el motor de inferencia QEngine, un runtime C++/CUDA, aplicando cuantizacion INT6 a los expertos enrutados y almacenando las capas densas y de atencion en BF16 que el motor convierte a INT8 en carga.

La particularidad de la variante Unbound es que nokeepai aplico AlphaEdit con ajuste en el espacio nulo para eliminar rechazos, sermonizacion y filtraciones de caracteres chinos simplificados o ingleses en lenguas europeas, manteniendo supuestamente intactas las capacidades de codigo, JSON y razonamiento. El checkpoint conserva el encoder de vision, por lo que el pipeline declarado es image-text-to-text, y anade decodificacion especulativa mediante un drafter DFlash2 y cabezas MTP actualizadas.

El interes practico del modelo reside en su empaquetado: ofrece una ventana de contexto declarada de 327.680 tokens con un consumo de aproximadamente 22,7 GB de VRAM por tarjeta en configuraciones de 2×24 GB, lo que lo situa en el terreno de despliegues multi-GPU de gama consumer o profesional media. La licencia es Apache-2.0, heredada de los modelos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de vision (qwen4_moe) |
| Parametros totales | 25.051.048.339 (pesos safetensors reales); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B) |
| Longitud de contexto | 327.680 tokens (declarada en la configuracion de QEngine) |
| Tipos de cuantizacion | INT6 en expertos enrutados (group_size=128), INT8 en capas densas y de atencion (group_size=128), tabla n-gram en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout QEngine: experts-00..39, layer-00..39, base, ngram_int8, mtp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 shards de expertos enrutados (experts-00 a experts-39) y 40 capas densas y de atencion (layer-00 a layer-39). El checkpoint empaquetado para QEngine distribuye los expertos en INT6 con group_size de 128 y mantiene las capas densas y de atencion en BF16, que el motor cuantiza a INT8 en el momento de la carga. Incluye ademas una tabla de embeddings por capa y n-gram precomprimida en INT8 de aproximadamente 20,8 GB, que se fija en RAM del host.

Sobre el entrenamiento original no se aportan datos en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion documentada de la variante Unbound es el uso de AlphaEdit con ajuste en el espacio nulo para suprimir comportamientos de rechazo y sermonizacion, ademas de corregir filtraciones de caracteres entre idiomas. El empaquetado anade decodificacion especulativa mediante un drafter DFlash2 (credito de RadixArk) y cabezas MTP actualizadas, integradas en el directorio dflash2/ y el fichero mtp.safetensors.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 327.680 tokens declarados).
- Razonamiento y resolucion de problemas, segun la model card preservado tras el ajuste AlphaEdit.
- Generacion de codigo y salida estructurada en JSON, explicitamente mencionadas como capacidades conservadas.
- Procesamiento multimodal image-text-to-text: el encoder de vision se conserva en base.safetensors y se activa con el flag `--vision 1`.
- Decodificacion especulativa con drafter DFlash2 y cabezas MTP para acelerar la generacion.
- Comportamiento "uncensored": la variante Unbound elimina rechazos y sermonizacion del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo menciona la correccion de filtraciones de caracteres en lenguas europeas.

## Casos de uso

- Analisis de documentos extensos: con 327.680 tokens de contexto declarados, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada sin troceado, lo que simplifica pipelines de extraccion y resumen.
- Procesamiento de imagenes con texto asociado: al conservar el encoder de vision, sirve para tareas de descripcion de imagenes, extraccion de datos de capturas o documentos escaneados y respuesta a preguntas sobre figuras.
- Generacion de codigo en entornos de desarrollo: la model card afirma que las capacidades de codigo y JSON se mantienen intactas tras el ajuste, lo que permite integrarlo en asistentes de IDE o generadores de parches.
- Salida estructurada para automatizacion: la preservacion de JSON lo hace apto para pipelines que necesitan respuestas parseables, como extraccion de entidades o rellenado de formularios.
- Despliegue en hardware de gama consumer o profesional media: con aproximadamente 22,7 GB de VRAM por tarjeta en 2×24 GB, encaja en estaciones con dos RTX 3090 o RTX 4090, lo que abarata el autoalojamiento frente a clusters de A100.
- Servicio compatible con OpenAI y Anthropic: QEngine expone un servidor con API compatible, de modo que el modelo puede sustituir a endpoints comerciales en aplicaciones existentes sin reescribir el cliente.
- Experimentacion con decodificacion especulativa: el drafter DFlash2 y las cabezas MTP permiten medir ganancias de throughput (300-375 tok/s de decode declarados) en entornos de investigacion sobre inferencia eficiente.
- Aplicaciones que requieren respuestas sin rechazos: la variante Unbound esta pensada para escenarios donde la sermonizacion del modelo base resulta indeseable, siempre que el despliegue cumpla las directrices de seguridad upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada es de inferencia: aproximadamente 300-375 tok/s en decodificacion y mas de 2.200 tok/s en prefill sobre 2× RTX 3090 con TP2 sin P2P.

## Requisitos de hardware

- VRAM: aproximadamente 22,7 GB por tarjeta en configuracion de 2×24 GB con ventana de 327.680 tokens.
- GPUs recomendadas: 2× RTX 3090 o 2× RTX 4090 (probado); no se documenta soporte en A100 o H100.
- RAM del sistema: 64 GB o mas recomendados, con aproximadamente 20,8 GB fijados para ngram_int8.safetensors y el archivo KV.
- Cabe en GPU consumer: si, en configuracion de dos tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente el motor QEngine 1.7.4 o superior, mediante `python server/app.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 300-375 tok/s de decodificacion y mas de 2.200 tok/s de prefill en 2× RTX 3090 con TP2 sin P2P.
- Variables de entorno necesarias: `FLASH_ROPE_ACC=0` y `FLASH_NGRAM=int8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine | 25.051.048.339 (nominal 35B-A3B) | 327.680 | Apache-2.0 | Hugging Face, solo motor QEngine |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B-A3B (nominal) | no disponible | Apache-2.0 | Hugging Face |
| bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine | 35B-A3B (nominal) | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El checkpoint esta formateado exclusivamente para QEngine; no es cargable en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El ajuste "uncensored" de la variante Unbound elimina rechazos y sermonizacion, lo que incrementa el riesgo de generar contenido inapropiado en endpoints publicos; la propia model card recomienda seguir las directrices de seguridad upstream.
- Riesgo de alucinacion no cuantificado: no se aportan evaluaciones de fidelidad ni benchmarks de veracidad.
- Idiomas soportados no documentados; solo se menciona la correccion de filtraciones de caracteres en lenguas europeas, sin lista concreta.
- La longitud de contexto de 327.680 tokens es una configuracion del motor, no una validacion de calidad de atencion a esa distancia.
- El modelo depende de 64 GB o mas de RAM del sistema por la tabla n-gram fijada, lo que encarece el nodo de despliegue.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas de esta variante.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a las condiciones de los modelos upstream.

## Enlaces

- Hugging Face: https://huggingface.co/jacgalnot/Qwen4-35B-A3B-Unbound-INT6-DenseINT8-QEngine
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Layout QEngine original: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Repositorio de QEngine: no disponible (la model card enlaza a GitHub sin URL concreta)
- Drafter DFlash2 (RadixArk): no disponible (la model card enlaza a Hugging Face sin URL concreta)
