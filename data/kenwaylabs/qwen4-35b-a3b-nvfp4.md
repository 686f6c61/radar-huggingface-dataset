# kenwaylabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización comunitaria en formato NVFP4 (4 bits en bloque con escalas FP8) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kenwaylabs y no afiliada a Qwen. El modelo base es un MoE multimodal (pipeline image-text-to-text) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con router, embeddings, `lm_head`, capa MTP y codificador de visión en BF16, y el resto (expertos, atención, atención lineal y experto compartido) en NVFP4. No es un modelo nuevo, sino un artefacto de despliegue optimizado para vLLM que reduce la lectura de pesos por token de 6,7 GB (BF16) a 3,2 GB.

Su relevancia práctica es el rendimiento en hardware de gama alta y de consumo: el autor reporta 92,2 tok/s con un usuario y 588,3 tok/s agregados con 32 usuarios en su máquina de referencia, y 240 tok/s (un usuario) o 1.495 tok/s (32 usuarios) en dos RTX 3090 con tensor parallel 2. La calidad se mantiene cerca del BF16 en pruebas de 1.206 preguntas (977 aciertos frente a 995 del BF16), con una pérdida concentrada en GPQA. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 46,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención lineal, experto compartido y capa MTP; base qwen4_moe |
| Parametros totales | 35B (denominación del modelo base; recuento no verificado) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 (expertos, atención, atención lineal y experto compartido); BF16 para router, embeddings, `lm_head`, capa MTP y codificador de visión. Variante alternativa NVFP4-FP8-Attn con atención en FP8. Opcional: `lm_head` en FP8 per-channel |
| Idiomas soportados | No disponible (la evaluación del autor cubre inglés y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato compressed-tensors (llm-compressor), etiquetado como 8-bit en Hugging Face |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un entrenamiento nuevo. El modelo base Qwen4-35B-A3B utiliza una arquitectura MoE con atención lineal, un experto compartido y una capa MTP (multi-token prediction) que se emplea como borrador para decodificación especulativa. La cuantización NVFP4 se aplica a los expertos, la atención, la atención lineal y el experto compartido, mientras que router, embeddings, `lm_head`, la capa MTP y el codificador de visión permanecen en BF16. El repositorio incluye desde el 12 de diciembre una versión actualizada de la capa MTP de Qwen (publicada el 7 de diciembre; los pesos principales no cambiaron), que mejora el segundo y tercer borrador.

El despliegue recomendado usa vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 aún no está en una release de vLLM), caché KV en FP8, decodificación especulativa MTP con 2 tokens borrador y un `lm_head` FP8 para el borrador. El modelo incorpora además una tabla de n-gramas ("engram") de 20,5 GB que puede mantenerse en memoria GPU (42,6 GiB totales entre pesos, tabla y borrador) o descargarse a disco (21,3 GiB de pesos, con una penalización del 7–12% en velocidad). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y alemán (idiomas verificados en las pruebas del autor); el resto de idiomas no está documentado.
- Razonamiento con modo "thinking" activable, con hasta 30.000 tokens por respuesta en las evaluaciones del autor.
- Capacidades multimodales de entrada: el pipeline es image-text-to-text y el codificador de visión se mantiene en BF16.
- Razonamiento matemático (MGSM en alemán, MATH-500 citado en las pruebas de cuantización).
- Soporte de tool calling y function calling mediante los parsers `qwen4` de vLLM (`--tool-call-parser qwen4 --enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Decodificación especulativa nativa con la capa MTP del propio modelo (1 a 3 borradores).
- Generación de código (incluido en las pruebas de velocidad con respuestas de código Python).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y modo thinking, y el despliegue con 32 usuarios reporta 588,3 tok/s agregados y 5,4 s de espera al primer token, adecuado para cargas concurrentes moderadas.
- Generación de código en producción: soporta tool calling con el parser `qwen4` de vLLM y puede integrarse en pipelines de CI/CD para revisión, generación de tests o parcheo, con 92,2 tok/s por usuario en texto real que incluye código Python.
- Razonamiento matemático y analítico: el modo thinking con hasta 30.000 tokens permite resolver problemas de matemáticas y ciencia; en MGSM alemán obtiene 90,0 aciertos frente a 92,4 del BF16.
- Despliegue en hardware de consumo: en dos RTX 3090 con tensor parallel 2 y la tabla de n-gramas en RAM de CPU alcanza 240 tok/s con un usuario y 1.495 tok/s con 32 usuarios, lo que permite servir el modelo en estaciones de trabajo con 48 GB de VRAM.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text con codificador de visión en BF16, puede usarse para extracción de información de capturas, formularios o diagramas combinada con generación de texto.
- Asistentes multilingües en inglés y alemán: las evaluaciones del autor cubren GPQA, MMLU-Pro y MGSM en ambos idiomas, con 977 aciertos de 1.206 preguntas, lo que respalda su uso en atención y soporte en esos idiomas.
- Servicio de alto rendimiento con vLLM: la configuración recomendada con `--max-num-seqs 128`, MTP y caché KV FP8 está pensada para servir muchas secuencias en paralelo; con 128 usuarios y prompts cortos, sin MTP, se reportan unos 3.100 tok/s totales en dos RTX 3090.

## Benchmarks y rendimiento

Evaluación de calidad del autor: 1.206 preguntas por modelo, mismas preguntas para todos, thinking activado, ajustes de muestreo de Qwen, una respuesta por pregunta y límite de 30.000 tokens (respuesta cortada cuenta como incorrecta).

| Metrica | BF16 | NVFP4 (este) | NVFP4-FP8-Attn | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, inglés (198) | 79,8 | 77,8 | 83,8 | 81,8 |
| GPQA Diamond, alemán (198) | 84,3 | 77,8 | 81,3 | 83,3 |
| MMLU-Pro (280) | 80,4 | 82,9 | 82,9 | 83,9 |
| MMLU-ProX, alemán (280) | 76,4 | 75,7 | 79,3 | 75,4 |
| MGSM, alemán (250) | 92,4 | 90,0 | 92,4 | 92,4 |
| Aciertos totales de 1.206 | 995 | 977 | 1.012 | 1.004 |
| GPQA thinking, tokens mediana (inglés / alemán) | 695 / 828 | 941 / 1.142 | 776 / 783 | 764 / 756 |
| KLD medio frente a BF16, Wikitext-2 / chats inglés / alemán | – | 0,108 / 0,119 / 0,155 | 0,053 / 0,064 / 0,084 | 0,046 / 0,056 / 0,077 |
| Mismo siguiente token que BF16, inglés / alemán | – | 87,9% / 85,4% | 91,8% / 89,2% | 92,3% / 89,7% |

Rendimiento de velocidad (misma máquina y flags para todas las builds; MTP 2 salvo indicación):

| Escenario | NVFP4 (este) | NVFP4-FP8-Attn | RadixArk NVFP4 (solo expertos) |
|---|---|---|---|
| 1 usuario, texto real (inglés / alemán / código), MTP 2, tok/s | 92,2 | 83,9 | – |
| 32 usuarios, MTP 2, tok/s total | 588,3 | 568,3 | – |
| 1 usuario, texto real, MTP 1, tok/s | 88,4 | 77,3 | 63,9 |
| 1 usuario, MTP 1, tok/s | 81,4 | 72,3 | 59,4 |
| 32 usuarios, MTP 1, tok/s total | 546,7 | 546,7 | 521,1 |
| Espera al primer token, 1 / 32 usuarios, MTP 1 | 0,26 s / 5,4 s | 0,26 s / 4,6 s | 0,27 s / 6,2 s |
| 1 usuario sin MTP, texto real, tok/s | 58,0 | 51,8 | 41,0 |

En dos RTX 3090 con tensor parallel 2, MTP 2, `lm_head` FP8, caché KV BF16, tabla de n-gramas en RAM de CPU y hasta 64 secuencias: 240 tok/s con un usuario en texto real (0,14 s de espera al primer token), 209 tok/s con prompts aleatorios de 1.024 tokens, 1.495 tok/s totales con 32 usuarios (47 por usuario, 2,3 s de espera) y unos 3.100 tok/s totales con 128 usuarios y prompts cortos sin MTP. A partir de 64 usuarios, MTP desactivado ofrece más rendimiento total que MTP 2.

## Requisitos de hardware

- VRAM estimada: pesos, tabla de n-gramas y borrador ocupan 42,6 GiB con la tabla en GPU; con la tabla en disco, los pesos son 21,3 GiB (7–12% más lento). El `lm_head` en FP8 ahorra 1,0 GB adicional.
- Lectura de pesos por token: 3,2 GB en NVFP4 frente a 6,7 GB en BF16.
- GPU recomendadas: el autor reporta pruebas en una máquina con GPU de datacenter (modelo no especificado) y en 2× RTX 3090 (48 GB de VRAM en total). No se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en dos RTX 3090 con tensor parallel 2; no se documenta el rendimiento en una sola GPU de consumo.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 no está aún en una release de vLLM). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s de espera al primer token con 1 usuario y 5,4 s con 32 usuarios (configuración MTP 1); 92,2 tok/s con 1 usuario y 588,3 tok/s totales con 32 usuarios (MTP 2). Las filas con MTP 2 usan la capa MTP actualizada y tienen una variación de ±3% entre ejecuciones.
- Nota: el recuento de parámetros de Hugging Face no está verificado; no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Aciertos de 1.206 | KLD frente a BF16 (Wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 35B totales / 3B activos | BF16 | 995 | – | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos | NVFP4 + BF16 parcial | 977 | 0,108 | Apache 2.0 | Hugging Face (kenwaylabs) |
| Qwen4-35B-A3B-NVFP4-FP8-Attn | 35B totales / 3B activos | NVFP4 + atención FP8 | 1.012 | 0,053 | Apache 2.0 | Hugging Face (kenwaylabs) |
| RadixArk NVFP4 (solo expertos) | 35B totales / 3B activos | NVFP4 solo en expertos | 1.004 | 0,046 | No disponible | Repositorio no enlazado |

La variante NVFP4-FP8-Attn es un 12% más lenta con un usuario que este build, pero iguala o supera al BF16 en las pruebas del autor y es la recomendada para razonamiento largo y difícil. El build de RadixArk cuantiza solo los expertos, es más lento (63,9 tok/s con 1 usuario y MTP 1 frente a 88,4) y mantiene mejor la fidelidad al BF16.

## Limitaciones y advertencias

- Cuantización comunitaria no afiliada a Qwen; no es un modelo oficial.
- Pérdida de calidad medible: 977 aciertos frente a 995 del BF16, casi toda en GPQA (77,8 frente a 79,8 en inglés y 84,3 en alemán), con un tercio más de tokens de pensamiento y 44 de 396 respuestas cortadas por el límite de 30.000 tokens (28 en BF16).
- KLD medio de 0,108 en Wikitext-2 y del 0,155 en chats en alemán; solo el 87,9% de los siguientes tokens en inglés y el 85,4% en alemán coinciden con el BF16.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking con respuestas muy largas puede agotar el límite de tokens.
- Idiomas: solo se documentan inglés y alemán; no hay datos de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización derivada conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Dependencia de una imagen de vLLM concreta (`vllm/vllm-openai:qwen4`) porque Qwen4 no está en una release estable; la opción de `lm_head` en FP8 requiere el PR #70214 de vLLM y la imagen `qwen4` la ignora para este modelo.
- La tabla de n-gramas de 20,5 GB consume memoria GPU o disco y penaliza la velocidad entre un 7% y un 12% si se descarga.
- Con 64 usuarios o más, MTP 2 rinde menos en total que MTP desactivado.
- No se han publicado datos de sesgos, ni de contexto máximo, ni de rendimiento en una sola GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-FP8-Attn: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM para `lm_head` en FP8: https://github.com/vllm-project/vllm/pull/70214
- Imagen de vLLM: `vllm/vllm-openai:qwen4`
