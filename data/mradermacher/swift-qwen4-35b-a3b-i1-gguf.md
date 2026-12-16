# mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo imatrix (i1) por mradermacher, del modelo Swift-Qwen4-35B-A3B publicado por ukisai. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, orientado a razonamiento eficiente en tokens ("efficient-thinking", "token-efficient") y a tareas agenticas, con enfasis en entornos de terminal (etiqueta "terminal-bench"). El nombre indica 35B de parametros totales y 3B activos por token, aunque los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos.

Este repositorio no contiene los pesos originales, sino un conjunto extenso de cuantizaciones GGUF con distintos niveles de compresion (desde IQ1_S de ~20 GB hasta Q6_K de ~51,8 GB), pensadas para ejecucion local con llama.cpp y derivados. La relevancia practica es alta: al ser un MoE con solo 3B parametros activos, el modelo combina una huella de memoria moderada con una velocidad de inferencia propia de modelos mucho mas pequenos, lo que lo hace apto para equipos de consumo con suficiente VRAM.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, y el repo esta marcado como compatible con endpoints estandar (endpoints_compatible) y con la libreria transformers. El idioma declarado en la model card es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 |
| Parametros totales | 35B (segun nombre); 56.376.690.560 segun metadatos del Hub |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion imatrix i1); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token generado en comparacion con un modelo denso de tamano equivalente. La model card lo etiqueta como "qwen4", "moe", "reasoning", "efficient-thinking", "token-efficient", "post-training", "agentic" y "terminal-bench", lo que sugiere un post-entrenamiento orientado a razonamiento con bajo consumo de tokens y a tareas de agente en terminal.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones especificas de atencion o decodificacion especulativa en la informacion disponible. La cuantizacion i1 (imatrix) de mradermacher emplea una matriz de importancia generada a partir de datos de calibracion para mejorar la calidad de los cuantizados de baja precision, especialmente en rangos IQ1 a IQ4.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso (etiquetas think, segun las etiquetas "reasoning" y "efficient-thinking").
- Modo de razonamiento eficiente en tokens ("token-efficient"), pensado para reducir el numero de tokens de pensamiento en produccion.
- Capacidades agenticas y de uso de herramientas (etiquetas "agentic" y "terminal-bench", orientado a tareas de terminal).
- Soporte de tool calling / function calling inferido de la etiqueta "agentic" y "endpoints_compatible" (no confirmado explicitamente en la model card).
- Capacidades de vision: la model card indica "This is a vision model", aunque los ficheros mmproj, si existen, estan en el repositorio estatico (Swift-Qwen4-35B-A3B-GGUF).
- Conversacional (etiqueta "conversational").
- Capacidades multilingues limitadas al ingles segun la model card (no se declaran otros idiomas).

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo esta etiquetado como "terminal-bench" y "agentic", lo que lo hace adecuado para ejecutar comandos, interpretar salidas y encadenar pasos en entornos de linea de comandos con razonamiento eficiente en tokens.
- Asistente de programacion en local: con cuantizaciones Q4_K_M (~36,7 GB) o IQ4_XS (~31,6 GB) puede ejecutarse en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, ofreciendo generacion de codigo y razonamiento sin depender de la nube.
- Razonamiento con presupuesto de tokens reducido: la etiqueta "efficient-thinking" indica que el modelo puede configurarse para pensar con menos tokens, util en pipelines de produccion donde la latencia y el coste por consulta son criticos.
- Atencion al cliente automatizada en ingles: el modelo es conversacional y soporta contexto multi-turno, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Analisis de imagenes y documentos con componente visual: al ser un modelo de vision (con mmproj en el repo estatico), puede emplearse para extraccion de informacion de capturas o documentos en flujos locales.
- Evaluacion e investigacion de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion con fichero imatrix, util para estudiar el compromiso calidad/tamano en modelos MoE y para seleccionar el nivel optimo segun el hardware.
- Despliegue en entornos con GPU de consumo: las cuantizaciones IQ2/IQ3 (~22-31 GB) permiten ejecutar el modelo en GPUs de 24 GB con offloading parcial, adecuado para prototipado y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la etiqueta "terminal-bench" sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, tamano del fichero GGUF): IQ1_S ~20,1 GB; IQ2_M ~24,4 GB; IQ3_M ~28,2 GB; IQ4_XS ~31,6 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB. A estos tamanos hay que sumar el overhead de contexto KV y buffers.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para cuantizaciones Q4/Q5 completas en GPU; A100 40 GB o RTX 4090 24 GB con offloading parcial para IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones IQ2_M (~24,4 GB, al limite) o IQ1/IQ2_XXS con offloading parcial a RAM; en GPUs de 32-48 GB (RTX A6000, RTX 6000 Ada) caben IQ3/IQ4 completos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base admite transformers y vLLM/TGI si se usa el repo original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con 3B activos, el throughput esperado es superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-i1-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix, etiqueta agentic/terminal-bench |
| Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original de ukisai |
| Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas de mradermacher, incluye mmproj |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Riesgo de alucinacion: inherente a modelos de razonamiento; el modo "efficient-thinking" puede reducir tokens de pensamiento a costa de precision en tareas complejas.
- Cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "for the desperate" en IQ1_S e IQ1_M.
- El repositorio pesa 687,6 GB en total; descargar todas las variantes no es practico, conviene seleccionar una unica cuantizacion.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el repositorio estatico Swift-Qwen4-35B-A3B-GGUF.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el LICENSE del modelo base (ukisai/Swift-Qwen4-35B-A3B) por si anade condiciones adicionales.
- No hay resultados de benchmarks publicados, por lo que las decisiones de produccion deben basarse en evaluaciones propias.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (56,37B parametros de pesos completos) debe verificarse antes de dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
