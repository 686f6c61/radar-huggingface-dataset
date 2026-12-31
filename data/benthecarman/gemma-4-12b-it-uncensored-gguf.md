# benthecarman/gemma-4-12B-it-uncensored-GGUF

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-GGUF` es un repositorio de cuantizaciones GGUF del modelo `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "uncensored" de `google/gemma-4-12B-it` con edición de proyecciones de atención. Lo publica el usuario benthecarman en Hugging Face y está orientado a ejecución local con llama.cpp, Ollama o LM Studio, con pipeline declarado `any-to-any` (texto, visión y audio mediante proyector multimodal).

El interés técnico del repositorio está en su método de cuantización: los quants por debajo de 8 bits se calibraron con una importance matrix en formato de chat y se construyeron con `--protect-edited`, manteniendo las 184 proyecciones de atención editadas en `Q8_0`. Así se preserva la edición de "uncensoring" incluso en cuantizaciones de 3 y 4 bits, algo poco habitual en repositorios GGUF.

El modelo base tiene 12B parámetros y fue revisado el 29 de diciembre de 2026; el repositorio acumula 22.958 descargas y 11 likes, con un tamaño total de 112,9 GB repartido entre cuantizaciones, proyector multimodal, adaptador LoRA y matriz de importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atención (la model card lo describe como "attention-only fine-tune" del base); multimodal con proyector de visión y audio |
| Parametros totales | 12B (según la denominación del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card recomienda `-fit on` para ajustar la ventana máxima a la VRAM disponible) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M; proyector multimodal en BF16; LoRA en F16 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0, sujeta a la Gemma 4 License |
| Formato de pesos | GGUF (llama.cpp); pesos completos BF16, FP8 y NVFP4 en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `google/gemma-4-12B-it` (revisión `43c9d014b231474fa7212dbb48a762566c2b255d`) realizado por spellbreak, descrito en la model card como un "attention-only fine-tune uncensored". La edición se aplica sobre 184 proyecciones de atención, que en las cuantizaciones de menos de 8 bits se fuerzan a `Q8_0` para no degradar la modificación. El adaptador resultante se distribuye como LoRA F16 de 81 MiB para llama.cpp.

Las cuantizaciones sub-8-bit se calibraron con una importance matrix con encuadre de chat (`eaddario/imatrix-calibration`) y se construyeron con `--protect-edited`. El repositorio incluye también el fichero `mmproj-BF16.gguf` (167 MiB) que habilita visión y audio, y la matriz de importancia usada en la calibración (14 MiB). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con modo razonamiento (etiquetas think, según las etiquetas `reasoning` y `conversational`).
- Capacidades multimodales de entrada: visión y audio mediante `mmproj-BF16.gguf` (pipeline `any-to-any`).
- Fine-tune "uncensored" que reduce los rechazos del modelo base en temas sensibles.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el formato de chat de llama.cpp.
- Multilingüe limitado: la model card solo declara inglés.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátil o estación de trabajo: con Q4_K_M (7,96 GiB) o IQ3_M (6,61 GiB) cabe en GPUs de consumo de 8-12 GB y permite ejecutar el modelo sin conexión mediante llama.cpp, Ollama o LM Studio.
- Asistentes conversacionales sin filtros corporativos: el fine-tune reduce los rechazos, útil en entornos de investigación sobre seguridad, red teaming y evaluación de sesgos.
- Análisis de imágenes y audio en local: el proyector BF16 habilita entrada multimodal (descripción de imágenes, transcripción o interpretación de audio) dentro del mismo flujo llama.cpp.
- Experimentos de interpretabilidad: las 184 proyecciones de atención editadas y la disponibilidad del LoRA aislado permiten estudiar qué cambios producen el comportamiento "uncensored".
- Despliegue con vLLM en GPU profesional: los repositorios hermanos en FP8 (Ada/Hopper/Blackwell) y NVFP4 (Blackwell) cubren escenarios de servidor con mayor throughput.
- Prototipado de agentes multimodales: el pipeline `any-to-any` y el formato de chat permiten integrarlo como backend en aplicaciones que reciben texto, imagen y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el repositorio de pesos BF16 (`spellbreak/gemma-4-12B-it-uncensored`) incluye "full benchmarks", pero no se reproducen cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: ~6,6 GB (IQ3_M), ~6,9 GB (Q3_K_M), ~7,4 GB (IQ4_XS), ~8,0 GB (Q4_K_M), ~8,8 GB (Q5_K_M), ~9,7 GB (Q6_K) y ~11,8 GB (Q8_0), más ~167 MiB del proyector multimodal y el espacio de contexto KV cache.
- GPU de consumo: Q4_K_M y cuantizaciones inferiores caben en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB); Q8_0 requiere 16 GB o más.
- GPU profesionales: A100, H100, L40S y Blackwell para las variantes FP8 y NVFP4 en vLLM.
- Despliegue: llama.cpp (`llama-server -hf ... --mmproj mmproj-BF16.gguf -fit on --temp 1.0 --top-p 0.95 --top-k 64`), Ollama, LM Studio y vLLM (con las variantes FP8/NVFP4).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored (GGUF) | 12B | No disponible | Sí (visión/audio) | Apache 2.0 + Gemma 4 License | GGUF, BF16, FP8, NVFP4 |
| google/gemma-4-12B-it | 12B | No disponible | Sí | Gemma 4 License | BF16 y quants oficiales |
| spellbreak/gemma-4-12B-it-uncensored | 12B | No disponible | Sí | Apache 2.0 + Gemma 4 License | BF16 con LoRA PEFT |

El elemento diferenciador frente al base es la eliminación de la censura; frente al repositorio de spellbreak, la disponibilidad de cuantizaciones con protección de las proyecciones editadas para uso local.

## Limitaciones y advertencias

- Al ser un fine-tune "uncensored", puede generar contenido dañino, ofensivo o no verificado; no se recomienda su uso directo en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay datos de benchmarks en la información disponible.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia: Apache 2.0 con la Gemma 4 License, que impone restricciones de uso adicionales (prohibiciones de uso, obligaciones de atribución y política de uso aceptable).
- La cuantización protege solo las 184 proyecciones editadas; el resto de pesos sí se degrada en cuantizaciones bajas, lo que puede afectar capacidades generales.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- El repositorio ocupa 112,9 GB por la cantidad de variantes; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Repositorio del fine-tune: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Matriz de calibración: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
