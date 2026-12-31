# benthecarman/gemma-4-12B-it-uncensored-FP8

## Resumen

`gemma-4-12B-it-uncensored-FP8`, publicado por benthecarman (con permisos de redistribución derivados del trabajo de spellbreak), es una versión cuantizada en FP8 de un ajuste fino «uncensored» del modelo multimodal `google/gemma-4-12B-it` de Google. El objetivo es ofrecer un modelo instructivo de 12B parámetros (11.959.730.224 pesos en el Hub) con menos restricciones de rechazo en las respuestas, conservando las capacidades multimodales (imagen, audio y texto) y el modo de razonamiento del modelo original.

La relevancia inmediata de esta publicación es que combina tres piezas: el ajuste fino sin censura (etiquetado como *spellbreaker*, basado en una modificación de solo atención), la cuantización a FP8 (`float8_e4m3fn` con escalas por canal y activaciones dinámicas por token) mediante NVIDIA Model Optimizer 0.47.0, y la verificación de carga en vLLM 0.34.0 a contexto nativo completo de 262.144 tokens. Para desarrolladores que despliegan en GPUs Ada, Hopper o Blackwell, esto supone ejecutar un modelo multimodal de 12B en menos memoria que en BF16 sin romper el pipeline de `transformers`/vLLM.

Es una publicación de nicho (170 descargas y 1 «like» en el Hub en el momento de la consulta), sin benchmarks publicados y con documentación centrada en el procedimiento de cuantización y en la receta de despliegue con vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`), con módulos de visión y audio; en el ajuste fino se describe como *attention-only* (solo se modifican proyecciones de atención) |
| Parámetros totales | 11.959.730.224 (metadatos del Hub) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo completo, verificado en vLLM) |
| Tipos de cuantización | FP8 (`float8_e4m3fn`, esquema `FP8_PER_CHANNEL_PER_TOKEN`): 328 proyecciones lineales de `self_attn` y `mlp`; `lm_head`, embeddings, normas y módulos multimodales se mantienen en BF16 |
| Idiomas soportados | Inglés (declarado en la model card); el resto, no disponible |
| Licencia | Apache 2.0, sujeta a la Gemma 4 License de Google |
| Formato de pesos | safetensors (pipeline `transformers`, `any-to-any`); distribuciones alternativas en el ecosistema spellbreak: BF16, NVFP4 y GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer multimodal de 12B parámetros con codificadores de visión y audio (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`), capaz de procesar texto, imagen y audio en una única interfaz `any-to-any`. Sobre esa base, spellbreak realiza un ajuste fino orientado a reducir los rechazos («uncensored»), descrito en la tarjeta como un ajuste *attention-only* revisión `43c9d014b231474fa7212dbb48a762566c2b255d` del checkpoint original. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La contribución propia de este repositorio es la cuantización post-entrenamiento: NVIDIA Model Optimizer 0.47.0 aplica el esquema `FP8_PER_CHANNEL_PER_TOKEN_CFG` con 512 ventanas de calibración de 512 tokens. Se cuantizan 328 proyecciones lineales (atención y MLP) a FP8 con escalas de peso en FP32 por canal y escalas de activación dinámicas por token; la cabeza de salida, los embeddings, las normas y todo el bloque multimodal permanecen en BF16 para preservar la calidad de la entrada/salida. La carga se valida en vLLM v0.34.0 sin avisos, y se ha probado el razonamiento con el modo think activado y la entrada de imágenes.

## Capacidades

- Generación de texto, razonamiento (modo think activable mediante `enable_thinking=True`), código y matemáticas, heredados del modelo instructivo base.
- Multimodalidad de entrada: imagen y audio junto a texto, con salida textual (pipeline `any-to-any`).
- Soporte de *tool calling* / *function calling* con el parser `gemma4` de vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Soporte de razonamiento multi-paso mediante el *reasoning parser* `gemma4` de vLLM.
- Ajuste fino «uncensored» orientado a reducir la tasa de rechazos en temas sensibles.
- Capacidades multilingües declaradas únicamente para inglés.
- Contexto efectivo de hasta 262.144 tokens, con caché KV medido de 1.294.358 tokens y concurrencia 4,94x en una RTX PRO 6000 Blackwell Max-Q de 96 GB con `--limit-mm-per-prompt '{"image": 1}'`.

## Casos de uso

- **Investigación en seguridad y alineación**: el ajuste «uncensored» permite estudiar el comportamiento del modelo ante prompts sensibles y comparar tasas de rechazo contra `gemma-4-12B-it` original; útil para trabajos de *red-teaming* en entornos aislados.
- **Asistente multimodal en servidor con vLLM**: la combinación FP8 + contexto de 262.144 tokens permite servir conversaciones muy largas con imágenes activadas por prompt, con la receta oficial de vLLM (`TRITON_ATTN`, parsers `gemma4`), en GPUs Ada, Hopper o Blackwell.
- **Generación de código con tool calling en pipelines CI/CD**: el parser `gemma4` de vLLM y `--enable-auto-tool-choice` permiten que el modelo invoque herramientas externas (linters, ejecutores de tests, APIs de repositorios) dentro de un agente automatizado.
- **Análisis de documentos largos con imágenes**: informes, patentes o expedientes de cientos de miles de tokens con figuras incluidas, aprovechando el contexto de 262.144 tokens y la entrada de imagen limitada a una por prompt en la configuración de referencia.
- **Evaluación cuantizada frente a BF16**: este repositorio sirve como referencia FP8 para comparar calidad de salida frente a `spellbreak/gemma-4-12B-it-uncensored` (BF16) y `...-NVFP4` en Blackwell, con el mismo checkpoint base.
- **Prototipado de asistentes de voz**: los módulos `embed_audio*` en BF16 permiten experimentar con entrada de audio seguida de respuesta textual y razonamiento en un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales; únicamente cita «full benchmarks» al referirse al repositorio BF16 de spellbreak, sin cifras en este repositorio.

## Requisitos de hardware

- Tamaño del repositorio en el Hub: 26,1 GB. Con 328 proyecciones en FP8 y el resto en BF16, la VRAM realista para inferencia se sitúa en torno a 15–20 GB para pesos más espacio de caché KV y buffers, aunque el autor no publica una cifra exacta.
- Configuración de referencia verificada: una sola NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB ejecutando 262.144 tokens de contexto, 1.294.358 tokens de caché KV y 4,94x de concurrencia con una imagen por prompt.
- GPU recomendadas: familia Ada (RTX 4090 / L40S), Hopper (H100 / H200) y Blackwell (B200, RTX PRO 6000), que soportan FP8 de forma nativa en vLLM.
- Cabe en GPU de consumo con FP8 en GPUs Blackwell de gama alta (RTX 5090) o Ada (RTX 4090) si se reduce el contexto; para contextos largos se requiere VRAM muy superior.
- Despliegue: vLLM v0.34.0 (backend `TRITON_ATTN`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`); para llama.cpp, Ollama o LM Studio existen las variantes GGUF del proyecto spellbreak (no este repo).
- Latencia y throughput: no se publican cifras de tokens por segundo; el único dato de concurrencia es el 4,94x medido en RTX PRO 6000 a contexto completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| benthecarman/gemma-4-12B-it-uncensored-FP8 | ~12B | 262.144 | FP8 (lineales de atención y MLP), BF16 en resto | Apache 2.0 + Gemma 4 License | Hub, vLLM | Sin benchmarks publicados |
| spellbreak/gemma-4-12B-it-uncensored | ~12B | 262.144 (heredado) | BF16 | Apache 2.0 + Gemma 4 License | Hub, transformers + PEFT LoRA | El autor indica «full benchmarks» sin cifras |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | ~12B | 262.144 (heredado) | NVFP4 (atención editada en BF16) | Apache 2.0 + Gemma 4 License | Hub, vLLM en Blackwell | No disponible |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | ~12B | 262.144 (heredado) | GGUF con imatrix y `mmproj-BF16` | Apache 2.0 + Gemma 4 License | llama.cpp, Ollama, LM Studio | No disponible |
| google/gemma-4-12B-it | ~12B | 262.144 | BF16 (oficial) | Gemma 4 License | Hub, Google | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo en la model card; el ajuste «uncensored» reduce los rechazos, lo que puede aumentar la generación de contenido sensible, incorrecto o peligroso.
- Riesgo de alucinación: sin benchmarks ni evaluación de fidelidad publicados; la cuantización FP8 de las proyecciones de atención y MLP puede introducir degradaciones adicionales no medidas.
- Idioma: solo inglés declarado; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 sujeta a la Gemma 4 License de Google; conviene revisar las restricciones de uso de esa licencia antes de un despliegue comercial, aunque el repositorio declare `apache-2.0`.
- Cuantización mixta: los módulos multimodales permanecen en BF16, por lo que la memoria total no se reduce de forma uniforme.
- Capacidades multimodales: la medición de referencia usó `--limit-mm-per-prompt '{"image": 1}'`, es decir, una imagen por prompt; el comportamiento con múltiples imágenes no está verificado.
- vLLM: la model card solo verifica vLLM v0.34.0 con backend `TRITON_ATTN`; versiones distintas o flipped backends no están garantizadas.
- Madurez del repositorio: 170 descargas y 1 «like»; sin contribuciones ni revisiones comunitarias relevantes.
- Producción: el modelo base es instructivo y su ajuste reduce salvaguardas; se recomienda moderación de salida y registro de trazas si se expone a usuarios finales.

## Enlaces

- Repositorio FP8 en Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Ajuste fino original (BF16): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
