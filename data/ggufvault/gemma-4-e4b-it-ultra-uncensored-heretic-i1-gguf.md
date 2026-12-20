# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF` es una cuantizacion GGUF en formato `IQ4_XS` generada con llama.cpp e iMatrix sobre el modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante "abliterated" (sin censura, con rechazos reducidos) del `google/gemma-4-E4B-it`. El autor de la cuantizacion es ggufvault y el modelo base procede de una linea de trabajo que modifica los pesos del Gemma 4 E4B original para eliminar mecanismos de rechazo, manteniendo supuestamente la calidad del modelo original (KL divergence de 0.0076 y 3/100 rechazos frente a 99/100 del original, segun cifras del autor del modelo base).

El modelo tiene aproximadamente 8.000 millones de parametros segun la model card (7.518.069.290 segun metadatos del Hub), arquitectura `Gemma4ForConditionalGeneration` y capacidades multimodales declaradas en los tags (`image-text-to-text`, `any-to-any`), lo que sugiere soporte de texto, imagen y audio. El repositorio ocupa 5.9 GB y solo contiene la cuantizacion `IQ4_XS`; las cuantizaciones estaticas K-quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) estan en otro repositorio del mismo autor.

Su relevancia practica es limitada pero concreta: ofrece una version sin censura de un modelo Gemma 4 de tamano medio, empaquetada para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con plantilla de chat Jinja incluida y calibracion multi-dominio (chat, tool calling, codigo y chain-of-thought).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 8.00B segun model card; 7.518.069.290 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; los benchmarks del modelo base incluyen MRCR v2 a 128k, lo que sugiere soporte de al menos 128k tokens |
| Tipos de cuantizacion | IQ4_XS (este repo); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | no disponible (metadatos de idioma vacios) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, correspondiente a la familia Gemma 4 de Google, que en esta variante E4B combina un backbone de lenguaje con capacidades multimodales (los tags incluyen `image-text-to-text` y `any-to-any`, y los benchmarks del modelo base reportan resultados de vision y audio). No se dispone de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

La modificacion "heretic/uncensored/abliterated" consiste en una intervencion sobre los pesos (abliteration) para reducir la tasa de rechazos: segun las cifras del autor del modelo base, los rechazos pasan de 99/100 en el Gemma 4 E4B original a 3/100 en esta variante, con una divergencia KL de 0.0076 respecto al original. La cuantizacion IQ4_XS se genero con llama.cpp usando iMatrix y un corpus de calibracion hibrido (`bartowski_v6`: `calibration_datav5.txt` de Bartowski, `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`), con proteccion de tensores de salida y embeddings en `Q8_0` (perfil `sota_protect`).

## Capacidades

- Generacion de texto conversacional con plantilla de chat Gemma 4 Turn Format (soporte `--jinja`).
- Razonamiento y matematicas: el modelo base reporta AIME 2026 sin herramientas del 42.5% y GPQA Diamond del 58.6%.
- Generacion de codigo: LiveCodeBench v6 del 52.0% y Codeforces ELO de 940 en el modelo base.
- Capacidades multimodales: vision (MMMU Pro 52.6%, MATH-Vision 59.5%, OmniDocBench 1.5 con distancia de edicion 0.181) y audio (CoVoST 35.54, FLEURS 0.08) segun los benchmarks del modelo base.
- Tool calling y function calling: la plantilla Jinja incluye macros para formatear parametros de funciones; el modelo base reporta Tau2 del 42.2%.
- Razonamiento multi-paso y agentes: soporte de contexto largo (MRCR v2 8 needle 128k del 25.4% en el modelo base).
- Modo "think": el modelo base se compara con Gemma 3 27B "no think", lo que indica que la familia Gemma 4 incorpora etiquetas think.
- Multilingue: MMMLU del 76.6% en el modelo base; no se detalla la lista de idiomas.
- Comportamiento sin censura: tasa de rechazo reducida (3/100 segun el autor del modelo base).

## Casos de uso

- Asistente local sin filtros en escritorio: ejecutado con Ollama o LM Studio sobre una GPU de consumo, el modelo responde a consultas tecnicas o creativas sin los rechazos tipicos de un modelo alineado, util para entornos de investigacion controlados.
- Generacion de codigo en pipelines locales: con IQ4_XS ocupa unos 4-5 GB, cabe en una RTX 4070 o superior y puede integrarse en flujos de autocompletado o revision de codigo con llama.cpp.
- Chat multimodal de documentos: la variante base soporta imagen-texto (MMMU Pro 52.6%, OmniDocBench 0.181), por lo que puede usarse para extraccion de texto de capturas o escaneos en un flujo local.
- Evaluacion de seguridad y red-teaming: al ser una version abliterated, es un candidato para estudiar comportamiento de modelos sin alineacion y comparar tasas de rechazo frente al Gemma 4 original.
- Prototipado de agentes con tool calling: la plantilla Jinja formatea parametros de funciones, lo que permite probar flujos de function calling en local con Open WebUI o Jan.
- Analisis de contexto largo: los benchmarks del modelo base a 128k (MRCR v2 8 needle 25.4%) permiten resumir o consultar documentos extensos, aunque con calidad limitada en comparacion con modelos mayores.
- Transcripcion o comprension de audio en local: los resultados de CoVoST y FLEURS del modelo base indican soporte de audio, util para prototipos de dictado o analisis de voz sin enviar datos a la nube.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base (`llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, copiados del Gemma 4 E4B), no a la cuantizacion IQ4_XS. No se han publicado resultados especificos de la cuantizacion.

| Metrica | Gemma 4 E4B (base) | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 67.6% |
| AIME 2026 no tools | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 42.2% | 24.5% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 19.3% |
| MMMLU | 76.6% | 67.4% | 70.7% |
| MMMU Pro (vision) | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (menor es mejor) | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 28.7% | 23.5% | no disponible |
| CoVoST (audio) | 35.54 | 33.47 | no disponible |
| FLEURS (menor es mejor) | 0.08 | 0.09 | no disponible |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 13.5% |

| Metrica de la variante uncensored | Valor | Original Gemma 4 E4B |
|---|---|---|
| KL divergence | 0.0076 | 0 (por definicion) |
| Rechazos | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para IQ4_XS: aproximadamente 4,5-5 GB de pesos mas overhead de contexto (KV cache). El repositorio completo ocupa 5.9 GB.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 o superiores para inferencia comoda; A100 o H100 si se necesita contexto muy largo o alto throughput.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 8 GB con contexto moderado).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La plantilla Jinja esta embebida en el GGUF (`--jinja` listo).
- Latencia y throughput: no disponible; depende de la GPU y del contexto utilizado.
- Requiere runtime con soporte multimodal (vision/audio) para aprovechar esas capacidades; llama.cpp y Ollama pueden limitarlas segun la version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU Pro / LiveCodeBench v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-ultra-uncensored-heretic (este, IQ4_XS) | ~8B | 128k (segun benchmarks del base) | 69.4% / 52.0% (base) | apache-2.0 | GGUF en HF |
| google/gemma-4-E4B-it (original) | ~8B | 128k (segun benchmarks) | 69.4% / 52.0% | licencia Gemma | HF |
| Gemma 4 E2B | ~2B | no disponible | 60.0% / 44.0% | licencia Gemma | HF |
| Gemma 3 27B (no think) | 27B | no disponible | 67.6% / 29.1% | licencia Gemma | HF |

Frente al Gemma 4 E4B original, la diferencia principal es la tasa de rechazos (3/100 frente a 99/100) con una divergencia KL baja (0.0076). Frente a modelos mayores como Gemma 4 31B (MMLU Pro 85.2%, LiveCodeBench v6 80.0%), el E4B queda claramente por debajo en razonamiento y codigo, pero es ejecutable en GPU de consumo.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina mecanismos de seguridad: puede generar contenido inapropiado, peligroso o legalmente problematico; no es adecuada para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion IQ4_XS introduce perdida de calidad respecto al modelo en precision completa; no hay benchmarks especificos de esta cuantizacion.
- Riesgo de alucinacion inherente a un modelo de ~8B, especialmente en tareas de conocimiento factual y contexto largo (MRCR v2 128k del 25.4%).
- Los metadatos de idiomas estan vacios; aunque el modelo base reporta MMMLU del 76.6%, no se detalla la cobertura linguistica real.
- La licencia declarada es apache-2.0, pero el modelo deriva de Gemma 4 de Google, cuya licencia original impone condiciones adicionales de uso; conviene verificar la compatibilidad antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- Las capacidades multimodales (vision, audio) dependen del soporte del runtime; llama.cpp y Ollama pueden no exponerlas completamente en todas las versiones.
- El modelo base es una modificacion no oficial de Gemma 4; no cuenta con el respaldo de Google y su comportamiento puede desviarse del original en tareas sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Modelo base (uncensored): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
