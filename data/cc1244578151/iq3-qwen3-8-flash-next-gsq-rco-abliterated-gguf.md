# cc1244578151/IQ3-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF "abliterated" del modelo Qwen3.8-Flash-Next, una variante de la familia Qwen con arquitectura de mezcla de expertos (MoE) y capacidades multimodales de imagen a texto. El trabajo parte de las cuantizaciones oficiales GSQ-RCO publicadas por ISTA-DASLab y sustituye 144 tensores de proyeccion en las 48 capas del modelo por los equivalentes de una version abliterated ya existente, eliminando la direccion de rechazo sin recalcular ninguno de los tensores cuantizados aprendidos por GSQ. El autor del repositorio es el usuario de Hugging Face cc1244578151, no el equipo original de Qwen.

El modelo base cuenta con aproximadamente 176.900 millones de parametros totales, contexto declarado de 262.144 tokens y licencia Apache 2.0. La relevancia de esta ficha es doble: por un lado documenta una tecnica de "tensor transplant" sobre pesos ya cuantizados, que preserva las escalas y valores aprendidos por el cuantizador; por otro, ofrece una variante sin censura orientada a red-teaming y evaluacion de seguridad. Conviene subrayar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que el modelo base citado es a su vez una cuantizacion, no el modelo original en precision completa.

La ficha se limita a los datos disponibles en la informacion proporcionada. Varios apartados tecnicos (composicion del dataset, resultados de benchmarks, detalles de entrenamiento) no estan documentados en la model card y se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 176.943.899.520 (aprox. 176,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 (con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama-cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos, segun indican las etiquetas `moe` y `mixture-of-experts` del repositorio, y soporta entrada multimodal de imagen y texto (`pipeline_tag: image-text-to-text`). El modelo base es una cuantizacion GSQ-RCO de ISTA-DASLab, que aplica una cuantizacion aprendida (GSQ) junto con una asignacion de tipos por tensor sujeta a restricciones de presupuesto (RCO). El repositorio actual no reentrena ni recalcula esos tensores: conserva intactos los valores y escalas aprendidos por GSQ y restaura exactamente la asignacion de tipos por tensor del modelo upstream.

La innovacion tecnica documentada es el transplante de tensores: se sustituyen 144 tensores de proyeccion "write-to-residual-stream" en las 48 capas por los correspondientes de una release abliterated ya preparada. La build IQ3_S se verifica tensor a tensor mediante hash blake2b, de modo que solo cambian los tensores previstos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detalla el mecanismo concreto de abliteration mas alla de la eliminacion de la direccion de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Razonamiento de multiples pasos, segun la etiqueta `reasoning`.
- Manejo de contexto largo de hasta 262.144 tokens.
- Variante sin censura (abliterated) orientada a red-teaming y evaluacion de seguridad.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: la variante abliterated permite probar la robustez de filtros y salvaguardas en pipelines propios, ya que el modelo no aplica la direccion de rechazo original; es adecuado para auditorias internas controladas.
- Procesamiento de documentos largos: con 262K tokens de contexto puede ingerir informes extensos, expedientes o bases de codigo completas en una sola pasada, manteniendo coherencia entre secciones distantes.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados y generar resumenes en ingles o chino.
- Despliegue en hardware modesto mediante cuantizacion agresiva: las variantes Q2_0 (38,0 GB) e IQ2_XS permiten ejecutar un modelo de casi 177.000 millones de parametros en entornos con VRAM limitada usando llama.cpp.
- Investigacion sobre cuantizacion: el repositorio documenta el efecto de un transplante de tensores sobre pesos ya cuantizados, util para estudiar la preservacion de escalas y la verificacion por hash en pipelines de cuantizacion.
- Generacion de contenido multilingue ingles-chino: adecuado para tareas de traduccion o redaccion bidireccional entre ambos idiomas, los unicos declarados.
- Experimentacion con modelos MoE multimodales en local: permite evaluar el comportamiento de una arquitectura MoE grande en formato GGUF sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 217,9 GB en total; la build IQ3_S pesa 55,1 GB y la Q2_0 38,0 GB, por lo que la VRAM necesaria parte de esos tamanos mas el overhead de contexto y cache KV.
- GPU recomendadas: para IQ3_S se requiere al menos una GPU con 80 GB (A100, H100) o varias en paralelo; para Q2_0 cabria en configuraciones de 48 GB (A6000, L40S) o en dos GPU de 24 GB.
- GPU de consumo: las variantes Q2_0 e IQ2_XS podrian caber en una RTX 4090 (24 GB) solo con offloading parcial a RAM o en configuraciones multi-GPU; IQ3_S no cabe en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de endpoints. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-Flash-Next GSQ-RCO abliterated) | 176,9 mil millones | 262K | Apache 2.0 | GGUF | Variante sin censura, verificada por tensor |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 176,9 mil millones | 262K | Apache 2.0 | GGUF | Version oficial sin abliteration |
| Modelo Qwen3.8-Flash-Next original | no disponible | no disponible | no disponible | no disponible | Referenciado indirectamente; sin datos en la informacion |

No se dispone de datos de rendimiento comparado ni de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino, ofensivo o ilegal; no es apta para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Solo soporta ingles y chino; el castellano no esta declarado entre los idiomas del modelo.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso ni validacion comunitaria.
- El modelo base es una cuantizacion, no el modelo original en precision completa; los errores de cuantizacion se acumulan con la abliteration.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- No se documentan los parametros activos del MoE ni el numero de expertos, lo que dificulta estimar el coste real de inferencia.
- El contexto de 262K puede degradar la calidad en los extremos de la ventana; no se aportan pruebas de aguja en pajar.
- Los enlaces a papers (arxiv:2604.18556 y arxiv:2605.00649) figuran como etiquetas, pero no se ha verificado su contenido en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cc1244578151/IQ3-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF/blob/main/README.zh-CN.md
- Paper referenciado (etiqueta): arxiv:2604.18556
- Paper referenciado (etiqueta): arxiv:2605.00649
