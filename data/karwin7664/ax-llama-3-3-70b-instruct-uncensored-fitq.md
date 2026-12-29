# karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ

## Resumen
AX-Llama-3.3-70B-Instruct-Uncensored-FITQ es una conversión a formato GGUF cuantizado del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una versión sin censura ("abliterated") de Llama-3.3-70B-Instruct-abliterated de Meta Llama 3.3. Lo publica el usuario karwin7664 dentro de su ecosistema AmpereXceed-Dense / CUDAXceed, herramientas de motor de inferencia orientadas a GPUs NVIDIA para ejecutar modelos densos con decodificación especulativa nativa.

El modelo está pensado para usuarios que despliegan inferencia local de un modelo de 70B parámetros con contextos largos y necesidad de decodificación especulativa, pero sin la política de censura de Llama 3.3 Instruct. Su formato FITQ (trellis quantization, con niveles T3, T3.5 y T4) produce archivos GGUF de 26,63 GiB y 30,61 GiB, lo que permite cargarlo en GPUs de 24 GB (híbrido a 3 vías) o de 32/48/80 GB en VRAM completa.

Es relevante ahora porque combina tres tendencias: cuantización de precisión mixta orientada a aceleración de tensor cores en NVIDIA Ampere y superiores, decodificación especulativa con un drafter Llama-3.2-1B-Instruct empaquetado, y un enfoque "uncensored" demandado por usuarios de modelos locales y open weights.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.3-70B-Instruct, con abliteración aplicada sobre el modelo base) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no es un modelo MoE; toda la red se activa por token |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (Attention) + FITQ_T4 (Head); FITQ_T3P5 (FFN) + FITQ_T4 (Attention/Head); drafter en FITQ_T4 |
| Idiomas soportados | no disponibles en la model card (la verificación menciona generación coherente en inglés y coreano) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantización FITQ, orientada a ejecución nativa en CUDA) |

## Arquitectura y entrenamiento
El modelo es una cuantización de huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva de Llama-3.3-70B-Instruct. Se trata de un transformer denso clásico (no MoE) con 70B parámetros totales, aunque el autor no publica el desglose de capas ni el número exacto de parámetros dentro de la ficha. La "abliteración" es una técnica de edición de pesos que elimina la dirección de rechazo para reducir sesgos de censura en las respuestas; no es un reentrenamiento desde cero.

Sobre la cuantización, el autor emplea FITQ (Faster Inference Trellis Quantization), con asignación mixta por bloques: niveles T3 y T3.5 en las proyecciones FFN y de atención, y T4 en la cabeza LM. El repo incluye un drafter Llama-3.2-1B-Instruct en FITQ_T4 (615 MiB) que se usa como modelo borrador para decodificación especulativa con verificación sin pérdida; la ficha reporta E[τ]=4,40 (longitud media de aceptación de tokens) en pruebas best-of-3 sobre una suite de código en inglés. No se detallan tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO, porque el modelo no se ha entrenado en este repo: solo se ha cuantizado.

## Capacidades
- Generación de texto en inglés (verificada) y coreano (verificada en la model card), sin informes de benchmarks multilingües.
- Generación de código (la suite de verificación sparkDash EN Code reporta throughput de 28,33 tok/s en V100 32 GB).
- Decodificación especulativa con drafter Llama-3.2-1B-Instruct empaquetado, con verificación sin pérdida (lossless).
- Respuestas sin la política de rechazo habitual de Llama 3.3 Instruct (comportamiento "abliterated" / uncensored).
- Compatibilidad con endpoints HTTP estándar (tag `endpoints_compatible`) y motores CUDAXceed / AmpereXceed-Dense.
- No hay evidencia en la info de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think). No disponible.

## Casos de uso
- Inferencia local de un modelo 70B en una workstation con GPU de 24 GB: la variante T3 (26,63 GiB) puede cargarse en modo híbrido a 3 vías con una RTX 3090 24 GB, lo que permite ejecutar un 70B sin alquilar GPUs en la nube.
- Despliegue en un servidor con A100 80 GB o A6000 48 GB: la variante T3P5/T4 (30,61 GiB) entra en VRAM completa y permite cargar el drafter Llama-3.2-1B en paralelo para decodificación especulativa, mejorando el throughput en generación larga.
- Investigación sobre alineamiento y seguridad: usar la versión abliterated como línea base para comparar tasas de rechazo frente a Llama-3.3-70B-Instruct original en tests de red teaming.
- Evaluación de cuantizaciones FITQ: medir pérdida de calidad respecto al modelo en BF16 en benchmarks propios antes de adoptar el formato en producción.
- Generación de código asistida en pipelines internos: la suite de verificación del autor es de código, y el modelo hereda las capacidades de programación de Llama 3.3.
- Fine-tuning ligero posterior: cargar los GGUF con un motor compatible para LoRA/QLoRA sobre las capas de atención y FFN, aunque el formato trellis puede complicar la integración con frameworks estándar como PEFT.
- Aplicaciones creativas o de escritura sin restricciones de política de contenido: escenarios donde las respuestas de Llama-3.3-70B-Instruct son bloqueadas y se necesita una alternativa local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente se reporta throughput de decodificación especulativa sobre una suite propia de código.

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 32 GB · FITQ_T3 + Llama-3.2-1B Companion | sparkDash EN Code | 0,0 | 28,33 | E[τ] = 4,40, verificación sin pérdida |
| Resto de configuraciones | sparkDash / sparkDash-KO | no detallado | no detallado | Benchmark best-of-3, resultados parciales |

## Requisitos de hardware
- VRAM estimada: la variante FITQ_T3 ocupa 26,63 GiB de pesos; con KV cache y overhead de activaciones se recomienda al menos 32 GiB de VRAM total (o modo híbrido a 3 vías en 24 GB).
- La variante FITQ_T3P5_T4 ocupa 30,61 GiB; se recomienda 48 GiB (A6000) o 80 GiB (A100) para VRAM completa y cargar el drafter en paralelo.
- Drafter Llama-3.2-1B: 615 MiB adicionales, se puede alojar en la misma GPU o en una segunda.
- GPUs recomendadas: A100 80 GB, H100, A6000 48 GB para VRAM completa; RTX 3090 24 GB con configuración híbrida; V100 32 GB está verificada (throughput medido).
- No cabe en GPUs consumer de 16 GB (RTX 4080/4090 en 24 GB solo con configuración híbrida); no se sobre CUDA con offloading masivo a CPU.
- Motores de despliegue: CUDAXceed (hub), AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, y variantes para Ada, Hopper y Blackwell; no hay integración declarada con vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia/throughput: 28,33 tok/s en V100 32 GB con decodificación especulativa (temp 0,0) sobre la suite de código del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Motor | Notas |
|---|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-Uncensored-FITQ | 70B denso (no verificado) | no disponible | llama3.3 | FITQ (GGUF) | CUDAXceed / AmpereXceed-Dense | Base abliterated, decodificación especulativa incluida |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | 128k (según Llama 3.3 original) | llama3.3 | BF16 / safetensors | transformers, vLLM | Modelo base sin cuantizar |
| Llama-3.3-70B-Instruct | 70B | 128k | llama3.3 | BF16, FP8, GGUF | amplio soporte | Versión oficial con censura y guardrails |
| Llama-3.1-70B-Instruct (referencia) | 70B | 128k | llama3.1 | BF16, GGUF | amplio soporte | Generación anterior, menor calidad |

La ventaja de esta variante es el formato FITQ orientado a tensor cores y el drafter incluido; la desventaja es la dependencia exclusiva del ecosistema CUDAXceed y la falta de soporte documentado en motores estándar como vLLM o llama.cpp.

## Limitaciones y advertencias
- Modelo "abliterated": puede generar contenido que Llama 3.3 original rechaza. En producción conviene filtrar por políticas propias y revisar casos de uso sensibles.
- No se han publicado evaluaciones de calidad tras la abliteración ni comparativas contra el Llama 3.3 Instruct original; es esperable cierta degradación en coherencia y seguridad.
- La cuantización FITQ es un formato propietario del autor; podría no ser compatible con herramientas estándar de GGUF (llama.cpp), lo que limita la portabilidad.
- Licencia llama3.3: hereda los términos de la Llama 3.3 Community License, con restricciones para empresas con >700M usuarios mensuales y obligaciones de atribución. Revisar el texto completo antes de uso comercial.
- Riesgo de alucinación típico de modelos de 70B sin verificaciones en tareas factuales; no hay benchmark publicado que lo cuantifique.
- Idiomas no documentados oficialmente: solo se haya verificado inglés y coreano en la model card; para castellano o español no hay prueba publicada.
- Dependencia de hardware NVIDIA con sm_70..sm_121a (Volta en adelante según las tablas del ecosistema); no apto para ROCm, Metal ni CPU.
- La ficha del modelo no documenta contexto máximo, tokenizer ni plantilla de prompt; asumir el formato de Llama 3.3 Instruct.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-Uncensored-FITQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- fitq-Volta (herramienta de cuantización): https://github.com/wjsghk7664/fitq-Volta
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsorship: https://github.com/sponsors/wjsghk7664
