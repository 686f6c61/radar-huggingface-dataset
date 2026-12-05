# agiws/gemma4-llama-cpp

## Resumen

`agiws/gemma4-llama-cpp` es un repositorio de Hugging Face publicado por el usuario agiws que no contiene pesos de un modelo en el sentido habitual, sino una instantánea del código fuente de un fork privado de llama.cpp empleado por los workers de inferencia de AGIWS. El repositorio empaqueta el árbol de fuentes completo (sin `.git` ni artefactos de compilación), bibliotecas CUDA precompiladas y el binario `llama-server` para GPU NVIDIA T4 (sm_75), junto con un fichero `BUILD_INFO.txt` que documenta compilador, versión de CUDA y hashes SHA-256 de cada artefacto.

El fork añade soporte para los modelos de texto `gemma4` y `gemma4-assistant`, así como para codificadores de audio mediante los grafos `clip_graph_gemma4a` / `clip_graph_gemma4ua` y los preprocesadores `gemma4a` / `gemma4ua` en la herramienta mtmd (multimodal). El servidor incluido es compatible con la API de OpenAI y acepta partes de contenido `input_audio`, lo que permite transcripción y comprensión de audio de extremo a extremo dentro del ecosistema llama.cpp.

El dato de parámetros totales declarado en safetensors (11 907 350 576, aproximadamente 11,9 mil millones) corresponde al modelo Gemma 4 de 12B referenciado en las instrucciones de ejecución (`gemma-4-12b-it-Q4_K_M.gguf`), no a un modelo entrenado por agiws. El repositorio ocupa 7,4 GB y acumula 293 descargas, sin likes, en el momento de la consulta. Es relevante porque expone públicamente una implementación funcional de inferencia multimodal (texto y audio) para la familia Gemma 4 sobre llama.cpp, algo que las versiones upstream no cubren todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo referenciado es Gemma 4 12B IT; el repo contiene el fork de llama.cpp, no la arquitectura del modelo) |
| Parametros totales | 11 907 350 576 (dato de safetensors, correspondiente al modelo Gemma 4 12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecución (`-c 4096`); el máximo real del modelo no se especifica |
| Tipos de cuantizacion | GGUF; en el ejemplo se usa Q4_K_M y mmproj en F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (modelo) y `.tar.gz` de fuentes + `.so` precompilados (repositorio) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo Gemma 4, sino la implementación de inferencia. El código añade a llama.cpp dos rutas de texto (`gemma4.cpp` y `gemma4-assistant.cpp`) y dos grafos de codificador de audio (`clip_graph_gemma4a` y `clip_graph_gemma4ua`) dentro de `tools/mtmd/clip.cpp`, con preprocesadores de audio, filtros mel y soporte de streaming en `tools/mtmd/mtmd-audio.cpp`. La API expuesta incluye `mtmd_support_audio` y `mtmd_bitmap_init_from_audio`, que habilitan la entrada de audio como parte multimodal.

El conversor `conversion/gemma.py` define `Gemma4Model` para transformar `Gemma4ForConditionalGeneration` a GGUF. La compilación documentada usa CMake en modo Release con `GGML_CUDA=ON`, `CMAKE_CUDA_ARCHITECTURES=75` (T4), bibliotecas compartidas y sin tests ni ejemplos. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO, por lo que esa información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional con los modelos `gemma4` y `gemma4-assistant`.
- Comprensión de audio: entrada `input_audio` en el servidor compatible con OpenAI, con preprocesado mel y streaming.
- Servidor HTTP compatible con la API de OpenAI (`tools/server`), lo que facilita la integración con clientes existentes.
- Soporte multimodal a través de mtmd (texto + audio; visión no se menciona explícitamente en la model card).
- Conversión de pesos `Gemma4ForConditionalGeneration` a GGUF mediante `conversion/gemma.py`.
- Inferencia acelerada por CUDA en GPU T4 (sm_75) con `-ngl 99`.
- No se documentan tool calling, function calling, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Transcripción y comprensión de audio en producción: el servidor acepta `input_audio` y procesa mel spectrogramas con streaming, adecuado para asistentes de voz o análisis de llamadas.
- Despliegue de Gemma 4 12B en GPUs T4: los binarios precompilados para sm_75 permiten arrancar `llama-server` sin recompilar, útil en entornos cloud con T4 (Colab, instancias G4dn).
- Integración con clientes OpenAI: al exponer una API compatible, se puede conectar a SDKs y frameworks existentes sin adaptadores.
- Prototipado de asistentes conversacionales multimodales: combinación de texto y audio en una sola petición para agentes de atención al cliente.
- Conversión y cuantización de modelos Gemma 4: el conversor incluido permite generar GGUF propios y ajustar la cuantización (Q4_K_M, F16, etc.).
- Investigación en inferencia multimodal sobre llama.cpp: el código fuente sirve como referencia para implementar codificadores de audio en el ecosistema ggml.
- Reproducibilidad de builds: `BUILD_INFO.txt` con hashes SHA-256 permite verificar artefactos en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo de 12B en Q4_K_M ocupa aproximadamente 7 GB de pesos; con contexto de 4096 y overhead de CUDA, se estiman 9-11 GB de VRAM. El mmproj F16 añade alrededor de 1 GB adicional.
- GPU recomendadas: NVIDIA T4 (sm_75) es el objetivo de los binarios precompilados; también funcionaría en A100, H100 o RTX 4090 si se recompila con la arquitectura adecuada.
- En consumer GPU: cabe en RTX 3090/4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con cuantizaciones Q4 o inferiores; en GPUs de 8 GB requeriría cuantizaciones más agresivas y contexto reducido.
- Opciones de despliegue: `llama-server` del fork (API OpenAI), con `--mmproj` para audio; llama.cpp upstream no soporta estos grafos según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| agiws/gemma4-llama-cpp (fork) | 11,9B (modelo referenciado) | 4096 (ejemplo) | No disponible | Hugging Face, 293 descargas |
| llama.cpp upstream | N/A (runtime) | Configurable | MIT | GitHub, ampliamente adoptado |
| Gemma 4 12B IT (modelo base) | 11,9B | No disponible | No disponible | Referenciado en la model card |

La comparación con alternativas de la misma categoría (runtimes de inferencia con soporte de audio) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, solo código fuente y binarios; requiere descargar `gemma-4-12b-it-Q4_K_M.gguf` y `mmproj-F16.gguf` por separado.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución de los binarios o del fork.
- Los binarios están compilados exclusivamente para T4 (sm_75); en otras GPUs es necesario recompilar desde el `.tar.gz`.
- El contexto documentado en el ejemplo es de 4096 tokens; no se confirma el máximo real del modelo.
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad del modelo subyacente.
- El fork es una instantánea privada sin historial git; la trazabilidad de cambios y la seguridad del código no son verificables más allá de los hashes incluidos.
- El repositorio tiene 0 likes y 293 descargas, lo que sugiere adopción limitada y poca validación comunitaria.
- Al ser un fork no upstream, puede quedar desincronizado con mejoras de llama.cpp y carecer de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agiws/gemma4-llama-cpp
- llama.cpp (upstream): https://github.com/ggerganov/llama.cpp
- Documentación de mtmd en llama.cpp: https://github.com/ggerganov/llama.cpp/tree/master/tools/mtmd
