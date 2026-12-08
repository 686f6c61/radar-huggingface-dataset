# Enochxyn/Mage-VL-GGUF

## Resumen

Mage-VL-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal microsoft/Mage-VL, un vision-language model de tipo "Codec-Native" desarrollado por Microsoft Research. Esta publicacion concreta la mantiene el usuario independiente Enochxyn y no constituye una version oficial de Microsoft ni de ggml-org. El modelo base combina una torre de vision (Mage-ViT) con un backbone de texto Qwen3-4B, lo que da un total de 4.411.424.256 parametros.

El objetivo de esta publicacion es hacer accesible el modelo original a traves de llama.cpp, permitiendo inferencia local en CPU y GPU sin necesidad de infraestructura de servidor. Incluye tanto el backbone de texto cuantizado como el proyector multimodal (mmproj) necesario para procesar imagenes y video. El modelo base esta disenado para comprension de imagen y video, con un enfasis particular en el procesamiento de video mediante muestreo de fotogramas.

La relevancia actual radica en que permite ejecutar un modelo vision-language de 4.4B parametros en hardware de consumo, algo poco habitual en modelos multimodales. La publicacion es reciente (diciembre de 2026) y aun no acumula descargas ni valoraciones, por lo que debe considerarse una conversion independiente sin validacion comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: torre de vision Mage-ViT + backbone de texto Qwen3 (transformer denso) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de servidor usa -c 8192, pero no se confirma como maximo oficial) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (texto); BF16 y Q8_0 para mmproj |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

Detalles adicionales del backbone de texto (metadatos GGUF): arquitectura `qwen3`, 36 capas, 2560 dimensiones ocultas, 32 cabezas de atencion con 8 cabezas KV, rope base 5e6. Detalles del mmproj: `clip.projector_type = magevl`, imagen 448, patch 16, 24 capas, 16 cabezas, merge espacial 2, pixeles minimos/maximos 3136/4000000.

## Arquitectura y entrenamiento

El modelo base microsoft/Mage-VL es un vision-language model "Codec-Native" que combina una torre de vision denominada Mage-ViT con un backbone de texto Qwen3-4B. La torre de vision procesa imagenes a 448 pixeles con patches de 16, a traves de 24 capas y 16 cabezas, con un merge espacial de factor 2. El proyector multimodal (`magevl`) conecta las representaciones visuales con el espacio de embeddings del backbone de texto. El backbone Qwen3 tiene 36 capas, 2560 dimensiones ocultas y usa atencion con 32 cabezas y 8 cabezas KV (GQA).

La denominacion "Codec-Native" hace referencia a que el modelo original de Microsoft incorpora un codec neuronal (DCVC) y un mecanismo de streaming (`streammind`) para el procesamiento de video. Sin embargo, estas componentes no estan presentes en los archivos GGUF: en llama.cpp el video se decodifica con ffmpeg en fotogramas muestreados que se alimentan a la torre de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La conversion a GGUF se realizo con llama.cpp b12977 y requirio un parche de 10 lineas en el conversor, ya que el conversor upstream solo registraba la arquitectura de la variante Mage-VL-Cowork (`LlavaOnevision2ForConditionalGeneration`) y no la de Mage-VL (`MageVLForConditionalGeneration`). El parche elimina el prefijo `model.` de los tensores visuales y registra la arquitectura en el backbone Qwen3. La validacion reportada incluye fidelidad de tensores bit-exacta en 21 tensores muestreados y paridad de metadatos con el GGUF oficial de la variante Cowork.

## Capacidades

- Generacion de texto y comprension de imagenes: descripcion detallada de fotografias, respuesta a preguntas visuales y analisis de contenido grafico.
- Comprension de video mediante muestreo de fotogramas (extraidos con ffmpeg), con capacidad de resumir y describir el contenido de un clip.
- Procesamiento multimodal image-text-to-text en un unico pipeline.
- Conversacion multi-turno (tag `conversational` en el repo).
- Compatibilidad con endpoints tipo OpenAI a traves de `llama-server` con flag `--jinja`.
- Soporte de chat template preservado desde el modelo original (eos 151645, tokenizer gpt2/qwen2).
- Capacidades de razonamiento y codigo heredadas del backbone Qwen3-4B (no confirmadas explicitamente en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatizada de imagenes en catalogos de producto: el modelo puede generar descripciones detalladas de fotografias a 448 pixeles, adecuado para enriquecer fichas de e-commerce con texto generado a partir de imagenes.
- Resumen de videos cortos en local: mediante muestreo de fotogramas con ffmpeg y el mmproj, se pueden generar resumenes de clips sin enviar datos a servicios en la nube, util para contenido sensible.
- Asistencia a personas con discapacidad visual: el modelo puede describir el contenido de imagenes capturadas por camara en tiempo real, ejecutandose en hardware de consumo gracias a la cuantizacion Q4_K_M de 2.53 GiB.
- Analisis de documentos escaneados y capturas de pantalla: al ser un modelo image-text-to-text, puede extraer y describir informacion de imagenes con texto, integrable en flujos de digitalizacion.
- Prototipado de aplicaciones multimodales en local: desarrolladores que necesiten un VLM pequeno para pruebas sin GPU dedicada pueden usar Q4_K_M en CPU con llama.cpp, con latencia de aproximadamente 5 s por fotograma a 852x480 en un CPU de 6 nucleos.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en un servidor compatible con OpenAI, desplegado con `llama-server` en una maquina con GPU de consumo.
- Investigacion en vision-language: base para experimentos de evaluacion de modelos multimodales pequenos, con pesos abiertos y licencia Apache-2.0 que permite modificacion y redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion de rendimiento reportada es cualitativa: inferencia en CPU con Q4_K_M que describe correctamente una foto de un perro y resume un video musical a traves de 43 fotogramas muestreados. El throughput de video esta dominado por la codificacion por fotograma, aproximadamente 5 s por fotograma en un CPU de escritorio de 6 nucleos para entrada de 852x480.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Q4_K_M ocupa 2.53 GiB y el mmproj BF16 0.62 GiB (total aproximado 3.15 GiB); con Q8_0 el backbone ocupa 4.37 GiB y el mmproj Q8_0 0.33 GiB (total aproximado 4.7 GiB); BF16 completo requiere 8.22 GiB mas 0.62 GiB (aproximadamente 8.84 GiB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para BF16 se recomienda al menos 12 GB (RTX 4070 Ti, RTX 4080, A100, H100).
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 en GPUs con 6-8 GB de VRAM; en BF16 en GPUs de gama alta con 12 GB o mas.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para CLI, llama-server para servidor compatible con OpenAI), con builds a partir de b12192 (PR #31819 con soporte `magevl`). No se menciona compatibilidad con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 5 s por fotograma en CPU de 6 nucleos para video a 852x480; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mage-VL-GGUF (esta ficha) | 4.41B | No disponible | Apache-2.0 | GGUF | VLM con vision y video, cuantizado para llama.cpp |
| microsoft/Mage-VL (base) | 4.41B | No disponible | Apache-2.0 | Safetensors | Modelo original con codec neuronal DCVC y streammind |
| ggml-org/Mage-VL-Cowork-GGUF | No disponible | No disponible | Apache-2.0 | GGUF | Variante oficial para uso de ordenador, misma arquitectura de vision y backbone |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa con modelos como Qwen2.5-VL, InternVL o LLaVA no puede realizarse sin datos verificables.

## Limitaciones y advertencias

- Ausencia del pipeline Codec-Native: el codec neuronal DCVC (`neural_codec/`) y el mecanismo de streaming (`streammind`) del modelo original no estan incluidos en los archivos GGUF; el video se procesa por muestreo de fotogramas con ffmpeg, lo que degrada la comprension temporal fina.
- Coste lineal en video: el throughput de video esta dominado por la codificacion por fotograma (aproximadamente 5 s por fotograma en CPU de 6 nucleos), por lo que videos largos resultan costosos en tiempo.
- Dependencia del mmproj: el backbone solo no puede procesar imagenes ni video; es obligatorio cargar el archivo `mmproj-*` correspondiente.
- Requisito de build especifico: se necesita llama.cpp b12192 o superior (PR #31819); builds anteriores no cargaran el proyector `magevl`.
- Publicacion no oficial: no es una release de Microsoft ni de ggml-org; es una conversion independiente sin validacion comunitaria (0 descargas, 0 likes en el momento de la ficha).
- Idiomas soportados no especificados: no se confirma el soporte multilingue ni el rendimiento en castellano.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el autor de la conversion no ofrece garantias; conviene verificar la licencia del modelo base original.
- Contexto maximo no confirmado: el ejemplo de servidor usa `-c 8192`, pero no se especifica si es el limite oficial del modelo.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/Enochxyn/Mage-VL-GGUF
- Modelo base original: https://huggingface.co/microsoft/Mage-VL
- PR de soporte `magevl` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31819
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
