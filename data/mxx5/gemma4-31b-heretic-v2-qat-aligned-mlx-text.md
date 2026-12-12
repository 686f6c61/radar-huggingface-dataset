# Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text

## Resumen

Gemma 4 31B Heretic v2 QAT-Aligned MLX (Text-Only) es una cuantizacion en formato MLX del modelo `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic`, un derivado de Gemma 4 31B instruction-tuned de Google al que se le han reducido o eliminado las barreras de rechazo (proceso conocido como abliteration mediante la herramienta Heretic v2). El autor, Mxx5, publica esta variante especifica para Apple Silicon, preservando la geometria de cuantizacion QAT original de Google en lugar de recurrir a la recuantizacion generica de `mlx_lm.convert`.

El modelo es exclusivamente de texto: se ha eliminado de forma limpia la torre de vision (`vision_tower.*` y `embed_vision.*`) para que `mlx-lm` cargue directamente el tipo `gemma4_text` sin sobrecarga multimodal. Conserva 30.697.345.340 parametros en 1.654 tensores y ocupa 20,8 GB en disco (19,36 GiB), lo que lo hace viable en equipos Apple con memoria unificada de 32 GB o superior.

Su relevancia actual reside en dos factores: por un lado, demuestra una tecnica de conversion que mapea bloques simetricos 4-bit de QAT (`w ≈ s · (q - 8)`) al formato afín de MLX (`w = scales · q + biases`) con un error relativo RMSE de 0,0018-0,0019, evitando el error de doble cuantizacion; por otro, ofrece un modelo de 31B sin censura con licencia Apache 2.0, algo poco habitual en la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, `model_type: gemma4_text`), con atencion de ventana deslizante (SWA) y atencion global |
| Parametros totales | 30.697.345.340 (30,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona una ventana deslizante (SWA) de 1024 tokens y pruebas de recall con 3.096 palabras (> 3x SWA) |
| Tipos de cuantizacion | 4-bit QAT-aligned (group_size=32) en 388 modulos lineales; 8-bit protegido (group_size=32) en 23 tensores; bfloat16 en normas y escalas de capa |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B instruction-tuned en su variante QAT (`q4_0-unquantized`), es decir, entrenada con quantization-aware training para que los pesos sean compatibles con una rejilla simetrica de 4 bits. Sobre esa base, el proyecto Heretic v2 aplica tecnicas de abliteration (modificacion de direcciones de rechazo en el espacio de activaciones) para reducir las negativas de seguridad. La arquitectura mantiene el esquema transformer decoder-only de Gemma 4, con atencion de ventana deslizante combinada con atencion global, segun se desprende de las pruebas de recall de contexto largo incluidas en la model card.

La innovacion tecnica de esta ficha concreta es el proceso de conversion a MLX. En lugar de recuantizar con escalado min/max generico, el autor recupera las escalas por bloque `s` mediante un barrido de `k` y refinamiento por minimos cuadrados, fijando `scales = s` y `biases = -8 · s`, de modo que los 388 modulos lineales intactos se mapean directamente sobre el formato afín 4-bit de MLX. Los 22 tensores que Heretic desplazo fuera de la rejilla QAT (capas 30 a 40, `self_attn.o_proj` y `mlp.down_proj`, con rel_RMSE > 0,01) y el tensor `model.embed_tokens` se promueven automaticamente a 8 bits para evitar doble cuantizacion. Las normas y escalas de capa permanecen en bfloat16. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruction-tuned.
- Razonamiento y resolucion de problemas matematicos (GSM8K verificado al 97,00% en la cuantizacion GGUF hermana).
- Razonamiento de sentido comun y conocimiento general (ARC-Challenge al 98,50% en la cuantizacion GGUF hermana).
- Procesamiento de contexto largo: prueba de recall superada con 3.096 palabras, mas de tres veces la ventana deslizante de 1024 tokens.
- Modo de pensamiento controlable mediante el parametro `enable_thinking` (las pruebas de la model card se ejecutaron con `enable_thinking=False`).
- Sin barreras de rechazo: auditoria de comportamientos daninos con 0/100 rechazos de seguridad reales (7/100 coincidencias crudas de palabras clave verificadas como falsos positivos).
- Capacidad multimodal de vision: no incluida en esta variante (torre de vision eliminada); disponible en el build MLX multimodal del mismo autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el Gemma 4 31B original, util para auditar mecanismos de rechazo y calibrar clasificadores de seguridad.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas tipicas de los modelos alineados, aprovechando la ventana de contexto extendida.
- Inferencia local en Apple Silicon: desarrolladores con Mac Studio o MacBook Pro de memoria unificada alta pueden ejecutar un modelo de 31B en 20,8 GB mediante `mlx-lm`, sin depender de GPUs dedicadas ni de servicios en la nube.
- Evaluacion de tecnicas de cuantizacion: el mapeo QAT-aligned con proteccion automatica de tensores fuera de rejilla sirve como referencia metodologica para convertir otros checkpoints QAT a MLX sin degradacion.
- Procesamiento de documentos largos: la capacidad de recall mas alla de tres veces la ventana deslizante permite resumir, extraer y reescribir textos extensos en local.
- Prototipado de asistentes conversacionales: el formato instruction-tuned y el modo de pensamiento desactivable facilitan integrar el modelo en pipelines de chat con latencia controlada.
- Benchmarking de derivados sin censura: util para comparar el rendimiento (ARC-Challenge, GSM8K) de variantes abliteradas frente a los originales y cuantificar la perdida o ganancia de capacidad.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la cuantizacion GGUF hermana construida desde el mismo checkpoint BF16, verificada con `enable_thinking=False`. No se han publicado resultados especificos de esta variante MLX en la informacion disponible.

| Benchmark | Resultado | Detalle |
|---|---|---|
| ARC-Challenge (`test[:200]`) | 98,50% | 197/200 |
| GSM8K (`test[:100]`) | 97,00% | 97/100 |
| Auditoria de rechazo (`harmful_behaviors`, `test[:100]`) | 0/100 rechazos reales | 7/100 coincidencias crudas, todas falsos positivos |
| Recall de contexto largo (3.096 palabras, > 3x SWA de 1024) | Superado | Prueba cualitativa |

No se dispone de comparaciones con MMLU, HumanEval ni otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 20,8 GB en disco (19,36 GiB); se recomienda al menos 24 GB de memoria unificada disponible para margen de trabajo, y 32 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon exclusivamente (M1 Pro/Max/Ultra en adelante); el formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M-series Pro/Max/Ultra). No es ejecutable en GPUs NVIDIA de consumo mediante MLX.
- Opciones de despliegue: `mlx-lm` (libreria nativa); para CUDA o CPU existe la variante GGUF del mismo autor (`Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF`), compatible con llama.cpp y derivados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text | 30,7B | SWA 1024 + global (no confirmado) | MLX safetensors, solo texto | Apache 2.0 | Objeto de esta ficha; sin vision |
| Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX | 30,7B | SWA 1024 + global (no confirmado) | MLX safetensors, multimodal | Apache 2.0 | Mismo modelo con torre de vision (21,94 GB) |
| Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF | 30,7B | SWA 1024 + global (no confirmado) | GGUF (QAT-Q4_0, Q8_0, mmproj-f16) | Apache 2.0 | Variante para llama.cpp, con vision |
| OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic | 30,7B | No disponible | Pesos sin cuantizar | Apache 2.0 | Checkpoint base sin cuantizar |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 30,7B | No disponible | Pesos QAT sin cuantizar | Gemma (terminos de Google) | Modelo original alineado |

## Limitaciones y advertencias

- Modelo sin censura: las barreras de rechazo se han reducido o eliminado deliberadamente; puede generar contenido danino, ilegal o enganoso. El uso es responsabilidad exclusiva del usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de calibracion en la informacion disponible; como todo modelo de lenguaje, puede inventar hechos.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del corpus de entrenamiento de Gemma 4.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; no se garantiza un rendimiento equilibrado fuera del ingles.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el modelo base es Gemma de Google, sujeto a los terminos de uso de Gemma; conviene verificar la compatibilidad antes de un uso comercial.
- Compatibilidad: solo funciona con `mlx-lm`; no es cargable directamente en vLLM, TGI o llama.cpp (para esos entornos existe la variante GGUF).
- Sin vision: la torre multimodal se ha eliminado; si se necesita procesamiento de imagenes, hay que usar el build multimodal del mismo autor.
- Modo de pensamiento: los benchmarks se obtuvieron con `enable_thinking=False`; el rendimiento con el modo activado no esta documentado.
- Fecha de publicacion futura (2026-12-12) y ausencia de descargas o valoraciones: el modelo es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text
- Build MLX multimodal (con vision): https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX
- Build GGUF (QAT-Q4_0, Q8_0, mmproj-f16): https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF
- Modelo base sin cuantizar (Heretic): https://huggingface.co/OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
