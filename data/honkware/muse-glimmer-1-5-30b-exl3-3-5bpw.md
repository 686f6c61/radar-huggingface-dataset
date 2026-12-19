# Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Honkware. El modelo original es un transformer denso de 30.000 millones de parametros y 52 capas, con capacidad de vision y pipeline image-text-to-text. Esta version comprime los pesos a 3,5 bits por peso, reduciendo el tamano del repositorio a aproximadamente 14,6 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B en hardware de consumo con VRAM limitada, algo inviable con los pesos en precision completa (que ocuparian del orden de 60 GB en bf16). La cuantizacion EXL3 esta disenada especificamente para GPUs NVIDIA mediante kernels optimizados de ExLlamaV3, con un codebook `mul1`, cabezas cuantizadas a 6 bits y la torre de vision tambien a 6 bits, lo que preserva mejor las capacidades visuales que una cuantizacion uniforme agresiva.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, sin restricciones adicionales anadidas por la cuantizacion. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas |
| Parametros totales | 30B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,5 bpw (variantes hermanas en 2,5, 3,0, 4,0, 4,5, 5,0 y 6,0 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun modelo base) |
| Formato de pesos | EXL3 (exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros distribuidos en 52 capas, con soporte multimodal de entrada imagen-texto. La cuantizacion EXL3 aplicada por Honkware utiliza 3,5 bits por peso con cabezas a 6 bits, columnas de calibracion de 2048, 128 filas de calibracion y un codebook `mul1`, con modo paralelo habilitado. La torre de vision se cuantiza a 6 bits, un detalle relevante porque las capas visuales suelen ser mas sensibles a la cuantizacion que las capas de lenguaje.

El conjunto de calibracion es el mix incluido en exllamav3 (`c4`, `code`, `multilingual`, `technical`, `tiny`, `wiki`), lo que cubre texto general, codigo y contenido multilingue. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. La herramienta de cuantizacion empleada es BlockQuant, del propio autor.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Procesamiento multimodal: entrada de imagen combinada con texto.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 30B, aunque no verificadas con benchmarks en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el mix de calibracion incluye datos multilingues, pero no se especifican los idiomas soportados.
- Modo thinking o capacidades especiales: no disponible.

## Casos de uso

- Asistente visual local en estacion de trabajo: con 14,6 GB de pesos, el modelo cabe en una GPU de 24 GB (RTX 4090, RTX 3090) y permite responder preguntas sobre capturas de pantalla, diagramas o documentos escaneados sin enviar datos a la nube.
- Analisis de documentacion tecnica con imagenes: el modelo puede procesar manuales con figuras, esquemas de arquitectura o tablas renderizadas como imagen y generar resumenes o explicaciones en texto.
- Servidor compatible con OpenAI en local: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, lo que permite sustituir llamadas a APIs externas en prototipos y entornos con requisitos de privacidad.
- Automatizacion de extraccion de informacion de imagenes: descripcion de imagenes, generacion de alt-text accesible o clasificacion de contenido visual combinado con instrucciones textuales.
- Chat multimodal integrado en aplicaciones de escritorio: con text-generation-webui o la API Python de ExLlamaV3 se puede embeker el modelo en herramientas internas de soporte o analisis.
- Evaluacion e investigacion de cuantizacion: esta ficha y sus variantes hermanas (2,5 a 6,0 bpw) permiten estudiar el impacto de la cuantizacion EXL3 en tareas de vision y lenguaje sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,6 GB solo para los pesos; con overhead de contexto y activaciones, se recomienda un minimo de 16-18 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o superiores; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con margen para contexto; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) es ajustado y dependera de la longitud de contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM por el formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-3.5bpw | 30B (denso) | no disponible | EXL3 3,5 bpw | Apache 2.0 | Esta ficha; ~14,6 GB |
| Muse-Glimmer-1.5-30B (base) | 30B (denso) | no disponible | safetensors | Apache 2.0 | Pesos originales, sin cuantizar |
| Muse-Glimmer-1.5-30B-exl3-4.5bpw | 30B (denso) | no disponible | EXL3 4,5 bpw | Apache 2.0 | Variante hermana, ~18 GB |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 30B (denso) | no disponible | EXL3 6,0 bpw | Apache 2.0 | Variante hermana, ~24 GB, mayor fidelidad |

No se dispone de datos de rendimiento comparativo entre variantes ni frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce perdida de precision respecto al modelo base; en tareas sensibles (matematicas, codigo complejo, razonamiento visual fino) puede degradar la calidad. Las variantes de 4,5 y 6,0 bpw son alternativas si la VRAM lo permite.
- La torre de vision esta cuantizada a 6 bits, lo que mitiga pero no elimina el riesgo de degradacion en tareas visuales.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El formato EXL3 solo funciona con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama, vLLM ni TGI.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero se recomienda revisar la documentacion de seguridad y terminos del repositorio upstream.
- La longitud de contexto no esta documentada en esta ficha; el consumo de VRAM crecera con el contexto y puede exceder los 24 GB en ventanas muy largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantizacion): https://github.com/Honkware/blockquant
