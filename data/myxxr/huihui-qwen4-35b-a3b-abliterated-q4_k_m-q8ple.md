# myxxr/Huihui-Qwen4-35B-A3B-abliterated-Q4_K_M-Q8PLE

## Resumen

Este repositorio distribuye un GGUF de un solo archivo del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante sin censura ("abliterated") del Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. El autor, myxxr, no entrena ni afina el modelo: realiza un ensamblaje a nivel de tensor combinando los pesos Q4_K_M del cuerpo principal con la tabla de embeddings por capa (PLE, *per-layer token embedding*) en precisión Q8_0, extraída del mismo repositorio de origen.

La relevancia de esta variante radica en el compromiso entre tamaño y calidad: el Qwen4-35B-A3B incluye una tabla PLE de aproximadamente 20,5B de parámetros que, aunque grande en disco, solo se lee parcialmente por token. Mantener el cuerpo en Q4_K_M reduce el peso y acelera la inferencia, mientras que conservar la PLE en Q8_0 evita la pérdida de calidad asociada a cuantizar una tabla de embeddings tan masiva. El resultado es un archivo de 41,22 GiB (44.262.810.560 bytes) con licencia Apache-2.0.

El modelo está pensado para ejecutarse con llama.cpp en versiones recientes que soporten la arquitectura `qwen4_moe`, con soporte de mmap y carga perezosa de la PLE desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con PLE (per-layer token embedding); arquitectura GGUF `qwen4exp` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B de cuerpo principal + ~20,5B de tabla PLE |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama-server emplea `-c 65536` |
| Tipos de cuantizacion | Cuerpo principal en Q4_K_M; tabla PLE en Q8_0 |
| Idiomas soportados | zh, en (segun tags y metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (912 tensores, 75 elementos de metadatos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, en su variante de 35B de cuerpo principal con aproximadamente 3B de parámetros activos (según la nomenclatura "A3B"). Una característica distintiva es la tabla PLE (`per_layer_token_embd.weight`), de dimensiones `[128, 160003584]` y 21.760.487.424 bytes, que aporta unos 20,5B de parámetros adicionales. Esta tabla almacena embeddings por capa indexados por token y solo se consultan unas pocas filas por token en cada paso de inferencia, lo que permite tratarla como un almacén de gran tamaño pero de acceso disperso.

El repositorio no incluye entrenamiento ni ajuste: realiza una sustitución a nivel de tensor del tensor PLE del archivo Q4_K_M por el tensor Q8_0 del mismo repositorio de origen, desplazando 7.680.172.032 bytes los 907 tensores posteriores y aumentando el tamaño total en 7,15 GiB. El autor verificó la integridad con 10 comprobaciones de bytes en las secciones de cabecera, PLE y cola, y con el SHA256 completo del intervalo PLE (`3d2a20b504be4f7fe9369e7b22da6a1634496acac504553609aeea327a0d9fa7`), coincidente con el archivo Q8_0 de origen. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La variante "abliterated" procede de huihui-ai, que aplica una técnica de ablación de direcciones de rechazo para eliminar la censura del modelo original.

## Capacidades

- Generación de texto conversacional en chino e inglés, según los idiomas declarados.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Modo conversacional (`conversational` en los tags).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a zh y en según los metadatos.
- Capacidad de visión: el archivo GGUF no incluye `mmproj`; el autor indica que, para entrada de imagen o vídeo, debe descargarse `mmproj-Q8_0.gguf` del repositorio de origen y pasarse con `--mmproj`.
- Variante sin censura ("abliterated/uncensored"): el modelo ha sido modificado para reducir los rechazos ante solicitudes que el modelo original declinaría.

## Casos de uso

- Generación de texto en chino e inglés con despliegue local: el GGUF de un solo archivo se carga directamente en llama.cpp con `llama-server`, lo que facilita servir un modelo MoE de gran tamaño en hardware propio sin necesidad de infraestructura de entrenamiento.
- Investigación sobre alineación y censura: al ser una variante abliterated, resulta útil para estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con el Qwen4-35B-A3B original.
- Evaluación de cuantizaciones híbridas: el ensamblaje Q4_K_M + Q8_0 PLE sirve como caso de estudio para medir el impacto de mantener la tabla de embeddings en mayor precisión mientras el cuerpo se cuantiza agresivamente.
- Despliegue en estaciones de trabajo con GPU de consumo: con mmap y carga perezosa de la PLE desde disco (`--lazy-mode auto`, `-ot per_layer_token_embd=CPU`), el modelo puede ejecutarse en equipos con VRAM limitada, descargando a CPU o disco las partes no residentes.
- Servicio conversacional multi-turno: el ejemplo de la model card usa `-c 65536`, lo que permite ventanas de contexto amplias para diálogos largos o procesamiento de documentos extensos.
- Pipelines de generación de código y texto sin restricciones de contenido: para entornos donde se requiere que el modelo no aplique rechazos, aunque con las advertencias legales y de seguridad correspondientes.
- Prototipado de asistentes con entrada multimodal: descargando el `mmproj-Q8_0.gguf` del repositorio de origen, el modelo puede procesar imágenes o vídeo junto con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 44.262.810.560 bytes (41,22 GiB) para el archivo GGUF completo.
- VRAM estimada: no disponible de forma explícita; el cuerpo en Q4_K_M ocupa aproximadamente 34 GiB y la PLE en Q8_0 unos 20,3 GiB. Con mmap y carga perezosa de la PLE en CPU o disco, la VRAM necesaria para el cuerpo puede reducirse, pero no se proporcionan cifras exactas.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del cuerpo cuantizado, se requerirían GPUs con al menos 24-48 GB de VRAM si se mantiene todo en GPU; el autor sugiere `-ngl 999` (todas las capas en GPU) junto con `-ot per_layer_token_embd=CPU` para descargar la PLE.
- GPU de consumo: no se confirma compatibilidad; el tamaño del archivo supera la VRAM de la mayoría de GPUs de consumo, por lo que sería necesario el modo lazy o el uso de memoria del sistema.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de la arquitectura `qwen4_moe` en versiones recientes. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| myxxr/Huihui-Qwen4-35B-A3B-abliterated-Q4_K_M-Q8PLE | 56,4B totales (~35B cuerpo + ~20,5B PLE) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF | Mismo modelo base, cuantizaciones estándar | No disponible | Apache-2.0 | GGUF en Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | Mismo modelo base en pesos originales | No disponible | Apache-2.0 | Hugging Face |

La diferencia principal frente a las alternativas es el ensamblaje híbrido Q4_K_M + Q8_0 PLE y la inclusión de la PLE dentro del mismo archivo, sin necesidad de un archivo lateral `--ple`.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": reduce los rechazos ante contenido sensible; el autor advierte de respetar la legislación vigente del lugar de uso.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; el modelo base es un MoE de gran tamaño y la cuantización Q4_K_M del cuerpo puede introducir degradaciones adicionales.
- Idiomas limitados a chino e inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- La tabla PLE ocupa unos 20 GiB y, si no se usa carga perezosa, puede consumir memoria del sistema o VRAM de forma significativa.
- Requiere una versión reciente de llama.cpp con soporte de `qwen4_moe`; versiones antiguas no cargarán el archivo.
- No incluye `mmproj` ni archivos laterales MTP; para multimodalidad hay que descargar el `mmproj-Q8_0.gguf` del repositorio de origen.
- Licencia Apache-2.0 heredada del modelo base; conviene verificar las condiciones de uso del modelo original de Qwen y de la variante abliterated de huihui-ai.
- El repositorio solo contiene el GGUF ensamblado; no se ofrecen garantías de reproducibilidad más allá de las comprobaciones de bytes y SHA256 documentadas por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/myxxr/Huihui-Qwen4-35B-A3B-abliterated-Q4_K_M-Q8PLE
- Modelo base GGUF (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original abliterated (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
