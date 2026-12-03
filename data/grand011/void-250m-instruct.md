# Grand011/Void-250M-Instruct

## Resumen

Void-250M-Instruct es un modelo de lenguaje causal de 253,27 millones de parametros entrenado desde cero por el desarrollador independiente Grand011 sobre la arquitectura nativa Qwen3 (`Qwen3ForCausalLM`). Se trata de la variante insignia de la familia Void, hermana mayor del Voidling-67M-Instruct, y esta disenada para inferencia local rapida, experimentacion en el borde e investigacion sobre modelos pequenos. Al emplear la arquitectura Qwen3 sin modificaciones, es compatible de forma nativa con `transformers`, `llama.cpp` y LM Studio, y se distribuye tambien en formato GGUF.

El modelo fue preentrenado con 23,82 mil millones de tokens en TPU v5e mediante el optimizador Moonlight-Muon con schedule WSD (warmup-stable-decay) en varias etapas, seguido de una fase de recuperacion AR pura y un post-entrenamiento basado en destilacion ChatML con Skew-JSD desde SmolLM2-1.7B-Instruct. La ventana de contexto entrenada es de 1024 tokens (2048 en `max_position_embeddings`), lo que lo situa en el segmento de modelos ultracompactos orientados a tareas de formato corto.

Su relevancia actual radica en que demuestra que un modelo de apenas 250M de parametros, entrenado con un pipeline cuidadosamente escalonado y destilacion, puede superar en perdida combinada a modelos mas grandes como SmolLM2-135M (entrenado con 2 billones de tokens) en validacion held-out, manteniendo un tamano de archivo de 270 MB en cuantizacion Q8_0 que cabe en cualquier dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (Pre-RMSNorm + QK-Norm, SwiGLU, RoPE) |
| Parametros totales | 253.273.600 (202,94M tronco / 50,33M embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens entrenados; 2048 en `max_position_embeddings` |
| Tipos de cuantizacion | F16 (GGUF), Q8_0 (GGUF); pesos nativos en BF16 safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo), GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 estandar: transformer decoder-only con 18 capas, `d_model` de 1024, FFN SwiGLU con tamano intermedio de 2816 (factor 2,75x), 8 cabezas de consulta y 2 de clave/valor (GQA 4:1, `head_dim` de 128), vocabulario de 49.152 tokens con BPE de GPT-2 y embeddings atados. Emplea Pre-RMSNorm, QK-Norm y RoPE con theta de 50.000. La plantilla de chat es ChatML (`<|im_start|>role\ncontent<|im_end|>`).

El entrenamiento se realizo en JAX BF16 con pesos maestros en f32 sobre TPU v5e, usando el optimizador Moonlight-Muon (`wd=0.05`, `z_loss=1e-4`), en cuatro etapas: (1) preentrenamiento WSD sobre 20,64B tokens crudos de FineWeb-Edu, Cosmopedia-v2, Python, FineMath-4plus y OpenWebMath; (2) recuperacion AR pura y annealing coseno sobre 2,95B tokens (60% web / 20% codigo / 20% matematicas), alcanzando una perdida combinada de 2,5951; (3) cooldown de mid-training de alta calidad sobre 225M tokens; y (4) SFT nativo ChatML con replay pesado sobre 62,9M tokens, combinando 0,50 de cross-entropy dura y 0,50 de Skew-JSD (`β=0.2`, `τ=1.5`) destilada desde SmolLM2-1.7B-Instruct. El drift respecto a la base enfriada fue de +0,0267 en FineWeb y +0,0084 en Code+Math, mientras que la perdida en ChatML SFT mejoro en -0,2498.

## Capacidades

- Generacion de texto conversacional en formato ChatML multi-turno.
- Respuestas de formato corto: Q&A breve, explicaciones de Python y escritura creativa, segun la model card.
- Razonamiento basico y matematicas sencillas (entrenado con FineMath-4plus y OpenWebMath).
- Generacion de codigo Python elemental (20% del dataset de entrenamiento).
- Capacidad multilingue limitada al ingles; no se reporta soporte de otros idiomas.
- Compatibilidad nativa con `transformers`, `llama.cpp` y LM Studio gracias a la arquitectura Qwen3 y a la plantilla ChatML embebida en los metadatos GGUF.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Asistente local de Q&A de formato corto: el modelo responde a preguntas concisas en ingles con contexto de 1024 tokens, adecuado para integrarse en aplicaciones de escritorio o moviles con LM Studio y el GGUF Q8_0 de 270 MB.
- Explicaciones de Python para principiantes: entrenado con un 20% de codigo y evaluado con preguntas tipo "diferencia entre list y tuple", puede generar explicaciones breves y didacticas en entornos educativos offline.
- Prototipado rapido de pipelines de generacion de texto: su compatibilidad directa con `transformers` y `text-generation-inference` permite usarlo como modelo de pruebas en CI antes de escalar a modelos mayores con la misma API.
- Investigacion sobre entrenamiento de modelos pequenos: al publicarse pesos, pipeline de entrenamiento por etapas y curvas de validacion, sirve como referencia reproducible para estudiar Muon, WSD y destilacion JSD en modelos de menos de 300M de parametros.
- Generacion de texto creativo breve: cuentos, descripciones y textos de relleno en ingles para demos, prototipos de UI o generacion de contenido sintetico de bajo coste.
- Inferencia en el borde y dispositivos con recursos limitados: con 253M de parametros y cuantizacion Q8_0, cabe en CPU, Raspberry Pi o moviles via `llama.cpp`, permitiendo asistentes embebidos sin conexion.
- Clasificacion y etiquetado ligero por prompting: tareas de extraccion o reformateo de texto corto en ingles que no requieran contexto largo.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta perdidas de validacion held-out (cross-entropy, menor es mejor):

| Etapa | FineWeb | Code+Math | ChatML SFT |
|---|---:|---:|---:|
| Base enfriada (23,82B tokens) | 3,5133 | 1,8535 | 1,6647 (0-shot) |
| Void-250M-Instruct (+62,9M ChatML KD) | 3,5400 (+0,0267) | 1,8619 (+0,0084) | 1,4149 (-0,2498) |

El autor indica que la perdida combinada de la etapa 2 (2,5951) supera a la de SmolLM2-135M (2,6117), entrenado con 2 billones de tokens. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en BF16/F16 y unos 0,27 GB en Q8_0 (pesos); con overhead de runtime, menos de 1 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas; incluso en iGPU y dispositivos ARM.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp`, LM Studio (GGUF Q8_0 o F16), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia interactiva en CPU y muy alta en GPU, pero no hay cifras publicadas.
- Parametros de muestreo recomendados por el autor: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Void-250M-Instruct | 253M | 1024 (2048 max) | Apache 2.0 | HF, GGUF, LM Studio | Perdida combinada 2,5951 en etapa base |
| SmolLM2-135M-Instruct | 135M | 8192 | Apache 2.0 | HF, GGUF | Referencia de la destilacion; perdida combinada 2,6117 (base) |
| Qwen3 (familia) | desde 0,6B | hasta 32k+ | Apache 2.0 | HF, GGUF | Arquitectura base reutilizada; el miembro mas pequeno supera en tamano a Void-250M |
| Voidling-67M-Instruct | 67M | no disponible | Apache 2.0 | HF | Hermano menor del mismo autor |

No se dispone de comparativas de benchmarks estandar entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (253M) y solo ~24B tokens de entrenamiento: errores frecuentes en aritmetica multi-paso, depuracion compleja y recuerdo de hechos oscuros, segun reconoce el autor.
- Ventana de contexto de 1024 tokens entrenados: no apto para documentos largos ni conversaciones extensas; el limite de 2048 en `max_position_embeddings` no implica calidad equivalente fuera de distribucion.
- Solo ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion elevado en conocimiento factual, inherente a modelos de este tamano.
- No se documentan evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de calidad para produccion en tareas criticas.
- Sin soporte documentado de tool calling, agentes ni vision: no debe asumirse en integraciones.
- La model card no publica benchmarks estandar, por lo que las afirmaciones de rendimiento se limitan a perdidas de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Grand011/Void-250M-Instruct
- Modelo hermano Voidling-67M-Instruct: https://huggingface.co/Grand011/Voidling-67M-Instruct
- Dataset de SFT referenciado (smol-smoltalk): https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Modelo profesor de destilacion (SmolLM2-1.7B-Instruct): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
