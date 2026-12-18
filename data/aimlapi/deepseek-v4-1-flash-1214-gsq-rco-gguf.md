# aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es una recopilación de cuantizaciones GGUF del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el agregador AI/ML API (aimlapi) a partir de los pesos originales de DeepSeek y de los layouts de cuantización de ISTA-DASLab. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de entrada image-text-to-text, es decir, acepta texto e imágenes y genera texto. Los pesos completos declarados en los metadatos del Hub suman 748.494.643.824 parámetros, lo que lo sitúa en la categoría de modelos de varios cientos de miles de millones de parámetros.

El repositorio ofrece cuatro builds GGUF de siete shards cada uno, con tamaños que van de 222,88 GB a 303,70 GB, pensados para ejecución local con llama.cpp en configuraciones multi-GPU. Cada build combina un nivel de cuantización para los pesos principales con un nivel distinto para el módulo "Engram", y el autor publica métricas de fidelidad (top-1 de texto y de código frente a la referencia en precisión completa). La relevancia actual radica en que permite desplegar un MoE multimodal de gran escala en hardware propio sin depender de una API, manteniendo entre el 85 % y el 89,6 % de coincidencia top-1 en texto y entre el 90 % y el 93,4 % en código según el build elegido.

La ficha se centra en el artefacto GGUF distribuido por aimlapi, no en el modelo base original de DeepSeek, cuyos detalles de entrenamiento y arquitectura interna no se documentan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens en el endpoint de API de AI/ML API; en local, el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | IQ2_XXS (pesos) + Engram Q3_K; IQ2_XS + Engram Q2_K; IQ2_XS + Engram IQ4_NL; Q2_K-Fast + Engram IQ4_NL; proyector de visión BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), siete shards por build; proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal de DeepSeek, con más de 748.000 millones de parámetros totales según los metadatos del Hub. La información disponible no detalla el número de parámetros activos por token, el número de expertos, la dimensión de las capas ni la ventana de atención nativa. El pipeline declarado es image-text-to-text, y la inferencia de imágenes requiere un proyector de visión separado en BF16 (`mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`), lo que confirma una arquitectura con torre de visión acoplada al modelo de lenguaje.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. El autor indica que estos builds contienen "los pesos originales con los rechazos habituales" (refusals), lo que sugiere que el modelo conserva el comportamiento de rechazo del modelo base.

La innovación técnica destacable en este repositorio es el esquema de cuantización GSQ-RCO con un módulo "Engram" cuantizado de forma independiente. El autor publica métricas de fidelidad top-1 frente a la referencia en precisión completa: el build más pequeño (IQ2_XXS + Engram Q3_K, 222,88 GB) logra 85,153 % en texto y 90,063 % en código; el de 246,09 GB sube a 88,536 % y 91,300 %; el de 292,17 GB alcanza 88,980 % y 93,372 %; y el Q2_K-Fast de 303,70 GB obtiene 89,611 % y 93,344 %. El salto de mayor rendimiento por gigabyte se produce en el primer escalón (+23 GB), y el autor recomienda el build de 292,17 GB para uso intensivo en código.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas think implícitas en el modelo base según la nomenclatura habitual de la familia DeepSeek (no confirmado en la información disponible).
- Entrada multimodal image-text-to-text: acepta imágenes junto con texto mediante el proyector BF16 y genera respuestas de texto.
- Razonamiento y generación de código: las métricas top-1 de código (90,06 % a 93,37 %) son sistemáticamente superiores a las de texto en todos los builds, lo que indica un buen comportamiento en tareas de programación.
- Capacidad MoE de gran escala: 748.494.643.824 parámetros totales, lo que habilita conocimiento amplio y razonamiento complejo.
- Contexto largo en el endpoint de API: 1.000.000 de tokens según la documentación de AI/ML API; en local, el contexto depende de la memoria disponible y del parámetro `-c`.
- Compatibilidad con endpoints OpenAI: la familia se sirve en AI/ML API con una interfaz compatible con `/v1/chat/completions`.
- Soporte de llama.cpp con `--jinja` para plantillas de chat y `-fa on` para atención flash.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o audio.

## Casos de uso

- Asistente de código en local: el build de 292,17 GB (IQ2_XS + Engram IQ4_NL) mantiene un 93,372 % de coincidencia top-1 en código frente a la referencia en precisión completa, lo que lo hace adecuado para autocompletado, revisión de parches y generación de tests en un entorno aislado sin salida a internet. Se serviría con `llama-server` y se consumiría mediante la API compatible con OpenAI.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text con el proyector BF16, el modelo puede extraer información de capturas de pantalla, diagramas o documentos escaneados y resumirlos en texto, integrándose en un pipeline de extracción de datos.
- Procesamiento de repositorios completos: con el contexto de 1M tokens disponible en el endpoint de AI/ML API, es posible pasar ficheros o conjuntos de ficheros extensos para tareas de resumen, búsqueda semántica o detección de vulnerabilidades en una sola llamada, sin trocear el contexto.
- Investigación sobre cuantización extrema: los cuatro builds con métricas top-1 publicadas permiten estudiar el compromiso entre tamaño en disco (222,88 GB a 303,70 GB) y fidelidad de generación, útil para trabajos académicos sobre cuantización de MoE y para validar el esquema GSQ-RCO.
- Generación aumentada por recuperación (RAG) multilingüe limitada al inglés: el modelo está etiquetado solo en inglés, por lo que es adecuado para bases de conocimiento en ese idioma; se combinaría con un recuperador y el endpoint compatible con OpenAI para respuestas con citas.
- Despliegue on-premise en clústeres de 8 × A100 80 GB: el autor ha probado los builds en esa configuración con llama.cpp, lo que permite ofrecer un servicio interno de chat y análisis de imágenes sin enviar datos a terceros.
- Evaluación comparativa de modelos abiertos: con licencia MIT y pesos GGUF descargables, sirve como referencia en benchmarks internos de razonamiento y código frente a otros MoE de escala similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad top-1 frente a la referencia en precisión completa para cada build:

| Build | Engram | Tamano | Text top-1 | Code top-1 |
|---|---|---:|---:|---:|
| IQ2_XXS | Q3_K | 222,88 GB | 85,153 % | 90,063 % |
| IQ2_XS | Q2_K | 246,09 GB | 88,536 % | 91,300 % |
| IQ2_XS | IQ4_NL | 292,17 GB | 88,980 % | 93,372 % |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 89,611 % | 93,344 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 222,88 GB y 303,70 GB solo para los pesos GGUF, más el proyector de visión BF16 y la caché KV. Con contexto de 8192 tokens y `-np 1`, la memoria adicional es moderada, pero el total sigue por encima de los 220 GB.
- GPU recomendadas: el autor ha probado los builds en 8 × A100 80 GB (640 GB de VRAM agregada) con llama.cpp a1029209. Configuraciones equivalentes con 4 × H100 80 GB o 8 × H100 80 GB son razonables por capacidad de memoria, aunque no están verificadas en la información disponible.
- No cabe en GPU de consumo: ni siquiera el build más pequeño (222,88 GB) entra en una RTX 4090 (24 GB) ni en una RTX 5090. Requiere un servidor multi-GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con `-ngl 99` para descargar todas las capas a GPU, `-fa on` para atención flash y `--jinja` para plantillas de chat. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible. También está disponible como API gestionada en AI/ML API con endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia cruzada es el propio modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (en precisión completa, sin cuantizar) y los layouts de cuantización de `ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF`, que sirven como punto de partida de estos builds. No se han encontrado en la información disponible alternativas de la misma categoría (MoE multimodal de ~750.000 millones de parámetros en GGUF) con las que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de un modelo entrenado principalmente en inglés, es previsible un sesgo hacia contenidos y contextos anglófonos.
- Riesgo de alucinación: no cuantificado en la información disponible. Las métricas top-1 publicadas miden fidelidad frente a la referencia en precisión completa, no corrección factual; un 85 % de coincidencia top-1 en el build más pequeño implica divergencias apreciables respecto al modelo original.
- Limitaciones de idioma: el modelo está etiquetado únicamente en inglés (`en`). No hay evidencia de soporte multilingüe en la información disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación habitual de conservar el aviso de copyright. El autor menciona una versión "Uncensored" separada en AI/ML API; esta ficha se refiere solo al artefacto GGUF con los rechazos originales.
- Caveat de producción: los builds requieren más de 220 GB de VRAM, lo que excluye hardware de consumo y obliga a clústeres multi-GPU. El contexto local de ejemplo es de 8192 tokens; el contexto de 1M tokens solo está confirmado en el endpoint de API, no en la ejecución local con llama.cpp.
- El repositorio ocupa 772,7 GB en total al incluir los cuatro builds y el proyector; la descarga selectiva por carpeta es necesaria para no superar el espacio disponible.
- No se documenta soporte de tool calling ni de agentes; si se necesita, debe verificarse empíricamente antes de diseñar flujos de producción basados en llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Layouts de cuantización de referencia: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Página del modelo en AI/ML API: https://aimlapi.com/models/deepseek-deepseek-v4-1-flash-1214
- Versión uncensored en AI/ML API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Documentación de AI/ML API: https://docs.aimlapi.com
- Repositorio llama.cpp (commit probado a1029209): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Proyector de visión BF16: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf
- Métricas detalladas: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Comunidad Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- Perfil en X de AI/ML API: https://x.com/aimlapi
