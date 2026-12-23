# ahrazzle/siligemma4-31b-v2

## Resumen

Siligemma4-31b-v2 es una versión cuantizada de forma agresiva del modelo instructivo google/gemma-4-31B-it, publicada por el usuario ahrazzle. El objetivo declarado es ejecutar un modelo de clase 31B en una GPU de 8 GiB de VRAM con 31 GiB de RAM de sistema, mediante un archivo binario propietario en formato .slqw v5 de 7,2410 GiB. Se trata de un empaquetado denso y solo de texto: se han eliminado 356 tensores de visión y del proyector multimodal del modelo original.

La compresión se basa en códecs de retícula D4 aplicados a las proyecciones lineales (1,5625 bits por peso en las capas MLP y 2,125 bits por peso en las de atención), embeddings y LM head atados en MXFP8_G32 (8,25 bits por peso) y 421 tensores sensibles mantenidos en FP32 sin cuantizar. El autor reconoce explícitamente que la pérdida de precisión es el principal compromiso: el SQNR mínimo medido en descompresión zero-shot es de 7,1843 dB.

Su relevancia es experimental más que práctica: demuestra una técnica de cuantización extrema (por debajo de 2 bits por peso en la mayoría de las matrices) para modelos grandes, pero la propia model card indica que el rendimiento real en 8 GiB, la perplejidad, la precisión end-to-end y la velocidad no han sido verificados. Requiere un runtime CUDA personalizado que entienda el formato .slqw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-31B-it); 60 capas, dimensión oculta 5376, vocabulario 262144 |
| Parametros totales | 31B (según el modelo base; no se detalla el recuento exacto tras el empaquetado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens (no verificado en la etapa 2) |
| Tipos de cuantizacion | D4_4D4STAR_H64 (1,5625 bpw), D4_SHIFT256_H64 (2,125 bpw), MXFP8_G32 (8,25 bpw), E8_H64 / E8_PLE_OFFLINE (4,125 bpw), FP32_RAW (sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base; enlace a la licencia de Gemma 4) |
| Formato de pesos | Archivo binario .slqw v5 (7.774.921.920 B, 7,2410 GiB); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 60 capas con dimensión oculta de 5376 y vocabulario de 262144 tokens, heredado de google/gemma-4-31B-it (commit fijado 842da3794eaa0b77d5f08bae87a17459d91ff475). No hay detalles en la información disponible sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO); el trabajo publicado aquí es exclusivamente de cuantización y empaquetado.

Las innovaciones técnicas del empaquetado son: códecs de retícula D4 que redondean grupos de pesos a puntos de la retícula D4 y almacenan el índice más un byte de escala, con tasas efectivas de 1,5625 bpw en las proyecciones MLP (25 B por cada 128 pesos) y 2,125 bpw en las de atención (17 B por cada 64 pesos); embeddings de entrada y LM head atados en un único tensor MXFP8_G32 (escala compartida por cada 32 valores); y KV global compartido con k_eq_v en las capas de atención global, que reduce aproximadamente a la mitad la memoria KV por token. Se eliminaron 356 tensores de visión y del proyector multimodal, por lo que el resultado es un modelo solo de texto. 832 tensores quedaron empaquetados y 421 tensores pequeños o sensibles (como las normas) se conservaron en FP32.

## Capacidades

- Generación de texto instructiva, heredada de gemma-4-31B-it (razonamiento, código, matemáticas y conocimiento general según el modelo base).
- Solo texto: las capacidades de visión, imagen, vídeo y audio del modelo base están eliminadas.
- No se documenta soporte de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto objetivo de 16384 tokens (no verificado).
- No se menciona modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Experimentación con cuantización extrema: investigar el límite práctico de compresión por debajo de 2 bits por peso en un modelo de 31B, midiendo perplejidad y precisión frente al modelo original.
- Evaluación de formatos propietarios de pesos: probar el formato .slqw v5 y el runtime CUDA asociado en entornos de laboratorio antes de adoptar técnicas similares en producción.
- Prototipado en hardware limitado: ejecutar un modelo de clase 31B en una GPU de 8 GiB (por ejemplo, portátiles o estaciones con RTX 4060/4070 de 8 GiB) para pruebas de concepto donde la calidad no sea crítica.
- Investigación sobre códecs de retícula D4: analizar el impacto del SQNR (mínimo 7,1843 dB, media 16,4715 dB solo en tensores cuantizados) en la calidad de generación.
- Generación de texto offline en entornos con RAM de sistema abundante (31 GiB) y GPU pequeña, siempre que se disponga del runtime .slqw.
- Base para comparativas de cuantización: contrastar la degradación de este empaquetado con cuantizaciones estándar (GGUF Q4, AWQ, GPTQ) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el SQNR de descompresión zero-shot: mínimo 7,1843 dB (suelo calibrado >= 6,0 dB) y media de 16,4715 dB considerando solo tensores cuantizados, medido sobre 4 tensores no escalares que cubren todos los códecs activos. La perplejidad, la precisión end-to-end, la velocidad y el comportamiento real en 8 GiB de VRAM quedan sin verificar.

## Requisitos de hardware

- VRAM objetivo: 8 GiB de GPU; RAM de sistema: 31 GiB.
- El archivo de pesos ocupa 7,2410 GiB, por lo que el margen en una GPU de 8 GiB es muy ajustado una vez añadida la caché KV (modo nvfp4, no verificado).
- GPU recomendadas: el autor menciona hardware Ampere de 8 GiB como objetivo de evaluación pendiente (etapa 3); no se especifican modelos concretos.
- Cabe en GPU de consumo de 8 GiB (por ejemplo, RTX 4060, RTX 3070) según el diseño, aunque no está verificado en ejecución real.
- Opciones de despliegue: solo el runtime CUDA personalizado que entienda el formato .slqw v5, junto con todo el repositorio (config.json, LICENSE, receipts, SHA256SUMS) junto al binario. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no registrados. La telemetría de energía y potencia GPU (NVML) tampoco está registrada; el perfil energético se marca como no reclamado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siligemma4-31b-v2 (este) | 31B denso | 16384 (no verificado) | .slqw v5, 7,24 GiB | apache-2.0 | Hugging Face, 169 descargas |
| google/gemma-4-31B-it | 31B denso | No disponible en la información | Safetensors (original) | Licencia Gemma 4 | Hugging Face (oficial) |
| Cuantizaciones GGUF estándar de modelos 31B (p. ej. Q4_K_M) | ~31B | Según runtime | GGUF, ~18-19 GiB | Según base | Amplia, soporte en llama.cpp/Ollama |

La comparativa con alternativas concretas no está disponible en la información proporcionada; la diferencia clave frente a cuantizaciones convencionales es el tamaño del archivo (7,24 GiB frente a ~18 GiB en Q4) a costa de una pérdida de precisión mucho mayor y de un formato propietario sin ecosistema de runtimes.

## Limitaciones y advertencias

- Pérdida de precisión severa: SQNR mínimo de 7,1843 dB en descompresión zero-shot; el autor admite que la calidad no está verificada y que la compresión es el compromiso principal.
- Sin verificación de extremo a extremo: perplejidad, precisión, velocidad, comportamiento de la caché KV y ajuste real en 8 GiB de VRAM están pendientes de evaluación en etapa 3.
- Solo texto: se eliminaron 356 tensores de visión y proyector multimodal; no admite imágenes, vídeo ni audio.
- Formato propietario .slqw v5 sin soporte en runtimes estándar (vLLM, llama.cpp, Ollama, TGI); requiere el runtime CUDA del autor y el repositorio completo junto al binario.
- Licencia: apache-2.0 según la model card, pero el enlace de licencia apunta a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo en producción.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización agresiva puede incrementarlo.
- Idiomas soportados no documentados.
- Contexto de 16384 tokens no verificado; el KV compartido k_eq_v podría afectar a la calidad en contextos largos.
- Repositorio con 0 likes y 169 descargas: sin validación de la comunidad.
- El propio autor etiqueta la telemetría energética como no controlada y no reclamada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/siligemma4-31b-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
