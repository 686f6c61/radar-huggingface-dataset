# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Archive es un archivo publico de cuantizaciones MLX (4, 6 y 8 bits) de una variante "uncensored" del modelo Qwen4-35B-A3B, un modelo vision-lenguaje de tipo mixture-of-experts desarrollado originalmente por Qwen (Alibaba). El modelo fuente activa aproximadamente 3.000 millones de parametros por token sobre un backbone de lenguaje de 35B, con 40 capas de expertos y embeddings de n-gramas que anaden 20B de parametros adicionales. Su ventana de contexto nativa es de 1.048.576 tokens, y acepta texto, imagenes y video como entrada para producir texto o codigo.

La relevancia de este repositorio es que ofrece copias cuantizadas en formato MLX pensadas para ejecutarse en Macs con Apple Silicon, evitando descargar toda la coleccion (141,4 GB) al permitir bajar una sola variante (4 bits: ~30,41 GiB; 6 bits: ~43,25 GiB; 8 bits: ~56,09 GiB). La variante "uncensored" es un fine-tune sobre el modelo base que elimina o relaja las capas de rechazo del modelo original. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atencion alterna lineal y dispersa; backbone de lenguaje de 35B + embeddings de n-gramas de 20B |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | MLX 4-bit, 6-bit y 8-bit (oQ4e, oQ6e, oQ8e en las fuentes MTP); existe tambien una version GGUF en otro repositorio |
| Idiomas soportados | Ingles (en) y chino (zh) segun los tags; la model card incluye documentacion en ingles, chino simplificado, chino tradicional, japones, coreano, frances y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards MLX); el repo incluye scripts `chat_mlx.py`, `hf_inputs.py` y `requirements-mlx.txt` |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con 40 capas y un backbone de lenguaje de 35B que activa aproximadamente 3B parametros por token. La arquitectura alterna atencion lineal y atencion dispersa (sparse attention) para reducir la memoria de cache necesaria en secuencias largas, lo que permite sostener una ventana de contexto de 1.048.576 tokens. Ademas del backbone, incorpora embeddings de n-gramas que anaden 20B de parametros, una tecnica que amplia la capacidad efectiva del modelo sin incrementar el coste por token de los expertos activos. El modelo es multimodal: acepta texto, imagenes y video, y produce texto o codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card indica que el modelo permite ajustar el "esfuerzo de razonamiento" (reasoning effort) o solicitar una respuesta directa, y que el repositorio no incluye cabeza MTP (multi-token prediction); para acelerar con MTP hay que extraer los tensores `mtp.*` de las fuentes indicadas (mlx-community/Qwen4-35B-A3B-oQ4e-mtp, oQ6e-mtp, oQ8e-mtp). La variante "uncensored" es un fine-tune sobre GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive, a su vez derivado de Qwen/Qwen4-35B-A3B-FP8.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento multimodal: comparacion de capturas de pantalla de interfaz con codigo (por ejemplo, CSS), analisis de imagenes y video.
- Procesamiento de documentos largos gracias a la ventana de 1.048.576 tokens.
- Trabajo multi-paso y de codificacion, segun la descripcion del modelo original.
- Control del esfuerzo de razonamiento: la CLI `chat_mlx.py` acepta `--thinking` con valores `off`, `low`, `high` y `xhigh`, permitiendo respuestas directas o razonamiento extendido.
- Capacidad "uncensored": el fine-tune relaja los mecanismos de rechazo del modelo base.
- No se menciona soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.

## Casos de uso

- Comparacion de capturas de interfaz con codigo: el modelo puede recibir una imagen de pantalla y un fragmento de CSS o HTML y explicar por que un elemento (por ejemplo, un boton de checkout) no se muestra, sugiriendo el arreglo minimo y un test para pantallas estrechas. Es el ejemplo que la propia model card propone.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, puede resumir o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada, sin trocear el contenido.
- Generacion de codigo en proyectos grandes: la combinacion de contexto largo y capacidad de codigo permite trabajar sobre repositorios completos o multiples ficheros relacionados en una misma sesion.
- Revision de video o imagenes tecnicas: al aceptar video e imagen como entrada, sirve para describir capturas de pantalla, diagramas o grabaciones de interfaz y vincularlas a cambios de codigo.
- Despliegue local en Apple Silicon: las cuantizaciones MLX 4/6/8 bits permiten ejecutar el modelo en Macs con memoria unificada suficiente, sin depender de GPUs dedicadas, para prototipado y desarrollo offline.
- Generacion de contenido sin filtros de rechazo: la variante uncensored es adecuada para investigacion sobre seguridad, evaluacion de sesgos o generacion de texto creativo en dominios donde el modelo base rechazaria peticiones; requiere supervision humana por el riesgo asociado.
- Asistente de programacion con razonamiento ajustable: los modos `--thinking` permiten usar respuestas directas para tareas simples y razonamiento extendido para depuracion compleja, optimizando latencia y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una evaluacion FP8 en el repositorio hermano (`README_EN.md` de GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en Apple Silicon (formato MLX): pensado para Macs con Apple Silicon. Tamano de descarga por variante: 4 bits ~30,41 GiB (69 shards), 6 bits ~43,25 GiB (96 shards), 8 bits ~56,09 GiB (166 shards). Hay que presupuestar memoria adicional para los pesos de expertos no activos, los embeddings de n-gramas y la cache de contexto.
- No se indica VRAM para GPUs NVIDIA en la informacion disponible; el formato MLX es especifico de Apple Silicon. Existe una version GGUF en otro repositorio (GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive) para otros runtimes.
- GPU recomendadas: no disponible para CUDA; para Apple Silicon, se requiere un Mac con memoria unificada suficiente para alojar la variante elegida (la de 4 bits ronda 30 GiB de pesos, por lo que se necesita al menos un Mac con 48-64 GiB de memoria unificada para trabajar con comodidad, aunque el dato exacto no se especifica).
- Opciones de despliegue: scripts propios `chat_mlx.py` con MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles. La model card menciona una aceleracion opcional mediante cabeza MTP (multi-token prediction), que no esta incluida y debe extraerse de los repositorios mlx-community indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-Archive (este) | 35B backbone + 20B n-gramas, ~3B activos | 1.048.576 | Apache-2.0 | MLX 4/6/8 bits en HF |
| Qwen/Qwen4-35B-A3B-FP8 (modelo fuente) | 35B backbone + 20B n-gramas, ~3B activos | 1.048.576 | no disponible en la informacion | FP8 en HF |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive | misma base, formato GGUF | 1.048.576 | no disponible en la informacion | GGUF en HF |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (fuente MTP) | misma base, con cabeza MTP | 1.048.576 | no disponible en la informacion | MLX con MTP en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina o relaja los filtros de rechazo del modelo base; en produccion puede generar contenido inapropiado, peligroso o sesgado, por lo que requiere moderacion y supervision humana.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- Idiomas soportados oficialmente: ingles y chino. El rendimiento en castellano no esta garantizado ni documentado.
- La ventana de 1.048.576 tokens es una especificacion del modelo fuente; el contexto utilizable depende de los ficheros, el runtime y la memoria disponible, segun advierte la propia model card.
- El repositorio es un archivo de 141,4 GB; hay que descargar una sola variante (4bit, 6bit u 8bit) para no bajarlo entero.
- La cabeza MTP no esta incluida; la aceleracion por MTP requiere descargar tensores adicionales de terceros.
- Licencia Apache-2.0, que permite uso comercial, pero el fine-tune "uncensored" puede conllevar responsabilidades legales y eticas adicionales segun el uso.
- El modelo es de diciembre de 2026 segun los metadatos; la informacion sobre entrenamiento y evaluacion es escasa.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Variante MLX 4 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base del fine-tune: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Version GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive
- Modelo fuente oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Fuentes MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp , https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp , https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Documentacion de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/main/LICENSE
