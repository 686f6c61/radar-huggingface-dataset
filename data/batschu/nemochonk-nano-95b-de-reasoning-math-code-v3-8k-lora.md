# batschu/NemoChonk-Nano-95B-DE-Reasoning-Math-Code-v3-8k-LoRA

## Resumen

NemoChonk Nano 95B DE v3 8K LoRA es un adaptador LoRA de texto desarrollado por el usuario batschu sobre el checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview. Su objetivo es combinar el seguimiento de instrucciones y el razonamiento en aleman con la resolucion de problemas de matematicas, programacion, logica y STEM en ingles. El adaptador no incluye los pesos base: el repositorio contiene unicamente el LoRA (0,4 GB) en formato nativo de NeMo AutoModel.

Tecnicamente es un LoRA de rango 64 y alpha 128 con 111.738.880 parametros en FP32 distribuidos en 216 modulos, entrenado con el backbone congelado sobre secuencias de hasta 8.192 tokens. El modelo base es un MoE con expertos enrutados en MXFP4 y 95B de parametros totales con 7B activos (segun la nomenclatura A7B). El adaptador es relevante porque demuestra un flujo de ajuste fino eficiente en una sola GPU profesional (RTX PRO 6000 Blackwell) para un modelo MoE grande, con validacion cuantitativa de perplexidad por dominio.

La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone condiciones especificas para uso comercial y alojado. El adaptador usa un cargador personalizado y no el formato estandar de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (base: NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 111.738.880 parametros del adaptador (FP32, 216 modulos); base: 95B |
| Parametros activos | 7B (nomenclatura A7B del base) |
| Longitud de contexto | 8.192 tokens (secuencia maxima de entrenamiento) |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados del base (segun el cargador de referencia) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `lora_adapter.safetensors` y `lora_config.json` (formato nativo NeMo AutoModel, no PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura MoE con expertos enrutados cuantizados en MXFP4, con 95B de parametros totales y 7B activos. El LoRA tiene rango 64 y alpha 128, con 111.738.880 parametros en FP32 repartidos en 216 modulos. El backbone permanecio congelado durante el entrenamiento.

El entrenamiento se realizo en una unica NVIDIA RTX PRO 6000 Blackwell Server Edition con AdamW, tasa de aprendizaje maxima de 5e-5, ocho ejemplos por paso de optimizador y una sola pasada programada. La cache de entrenamiento contiene 22.091 ejemplos, de los cuales el plan usa 22.088 en grupos completos de ocho; la mezcla alemana incluye 7.724 ejemplos de fuentes germanas. Se alcanzo el paso final 2.761 de 2.761. Las fuentes de datos incluyen 18 datasets publicos de razonamiento, matematicas, codigo, logica y STEM (entre ellos nvidia/Nemotron-Math-v2, open-r1/codeforces-cots, open-r1/verifiable-coding-problems-python_decontaminated-tested, ianncity/GLM-5.2-Logic-Puzzles y varios conjuntos multilingues traducidos). Las revisiones individuales de los datasets no estan fijadas.

La validacion compara el base y el LoRA final sobre las mismas secuencias, midiendo perplexidad sobre tokens de respuesta supervisada. El LoRA incluye etiquetas think para razonamiento y no dispone de dataset dedicado de Godot.

## Capacidades

- Generacion de texto en aleman e ingles con seguimiento de instrucciones.
- Razonamiento de multiples pasos mediante etiquetas think.
- Resolucion de problemas matematicos (mezcla con Nemotron-Math-v2 y razonamiento gym multilingue).
- Programacion y depuracion de codigo (traces de codigo, problemas competitivos de Python, Codeforces CoT).
- Razonamiento logico y rompecabezas (GLM-5.2-Logic-Puzzles).
- Problemas STEM y de razonamiento cientifico (KrynexAI-Science-Reasoning-32k).
- Capacidad multilingue limitada a aleman e ingles.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Asistencia tecnica en aleman: el modelo puede responder consultas tecnicas y de programacion en aleman con razonamiento explicito, aprovechando la mezcla alemana de 7.724 ejemplos y la ventana de 8.192 tokens para contexto de conversacion.
- Tutoria de matematicas en ingles: resolucion paso a paso de problemas matematicos con etiquetas think, adecuado para explicar derivaciones a estudiantes.
- Generacion y depuracion de codigo Python: entrenado con traces de depuracion y problemas competitivos, puede proponer correcciones y explicar errores en pipelines de desarrollo.
- Resolucion de problemas de logica y rompecabezas: util para generar soluciones razonadas en entornos educativos o de evaluacion.
- Apoyo a investigacion STEM: asistencia en problemas cientificos y de razonamiento cuantitativo en ingles.
- Evaluacion de modelos MoE con adaptadores ligeros: el repositorio sirve como referencia reproducible para investigar ajuste fino LoRA sobre modelos MoE de 95B con expertos MXFP4 en una sola GPU.
- Procesamiento de documentacion bilingue de/ en: traduccion asistida y resumen de textos tecnicos entre aleman e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es de perplexidad (PPL) sobre tokens de respuesta supervisada:

| Dominio | Muestras | Tokens | PPL base | PPL LoRA | Cambio |
|---|---:|---:|---:|---:|---:|
| Global | 228 | 434.899 | 2,341 | 1,969 | -15,89% |
| Codigo | 56 | 103.745 | 2,131 | 1,930 | -9,43% |
| Matematicas | 53 | 141.391 | 2,289 | 1,856 | -18,92% |
| Logica | 20 | 10.482 | 1,610 | 1,354 | -15,90% |
| STEM y razonamiento | 43 | 79.470 | 2,318 | 2,055 | -11,35% |
| Aleman | 56 | 99.811 | 2,792 | 2,197 | -21,31% |

Estas cifras no miden precision de resolucion de problemas ni exito de ejecucion de codigo. Los conjuntos de validacion de aleman e ingles difieren, por lo que las comparaciones deben hacerse por pares dentro de la misma fila.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base ocupa aproximadamente 59 GiB en disco; la VRAM necesaria depende de la cuantizacion del base (expertos en MXFP4) y de la longitud de contexto, no disponible de forma exacta.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para el entrenamiento); para inferencia se requiere una GPU con suficiente memoria para el base de 95B, tipicamente A100/H100 de 80 GB o superiores.
- No cabe en GPU de consumo convencional (RTX 4090 de 24 GB) con el base completo en precision nativa; requeriria cuantizacion adicional no documentada.
- Opciones de despliegue: cargador personalizado `load_adapter.py` con NeMo AutoModel, Flash Linear Attention, mistral-common, Transformers, Triton y huggingface_hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de referencia usa decodificacion greedy sin cache KV y un limite total de 2.048 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, el adaptador se aplica sobre mistralai/NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos, MoE, licencia Mistral 5 Ecosystem). No se han documentado en la ficha alternativas comparables con datos verificables de rendimiento.

## Limitaciones y advertencias

- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones para uso comercial y alojado; es necesario revisar LICENSE.md antes de desplegar.
- El adaptador no incluye los pesos base: requiere descargar por separado el checkpoint de aproximadamente 59 GiB.
- Usa un formato nativo de NeMo AutoModel y un cargador personalizado; no es compatible con el flujo estandar de PEFT.
- Solo soporta aleman e ingles; no hay capacidades multilingues adicionales documentadas.
- La evaluacion se limita a perplexidad y no mide precision real en tareas; existe riesgo de alucinacion no cuantificado.
- Ventana de contexto maxima de entrenamiento de 8.192 tokens; no se documenta extension de contexto.
- No dispone de dataset dedicado de Godot, por lo que el rendimiento en ese dominio concreto no esta respaldado.
- Las revisiones de los datasets de entrenamiento no estan fijadas, lo que afecta a la reproducibilidad exacta.
- No se documenta soporte de tool calling, vision ni agentes; su uso en pipelines que requieran esas capacidades no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Reasoning-Math-Code-v3-8k-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime de referencia (NemoChonk): https://huggingface.co/batschu/NemoChonk-Nano-95B-DE-Godot4-Reasoning-LoRA/tree/ea7c5b11239db431ef78a6094cd88947b7b3b4f7/scripts
- Licencia: LICENSE.md (en el repositorio del modelo)
- Evaluacion: evaluation.json (en el repositorio del modelo)
- Fuentes de datos: data_sources.json (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
