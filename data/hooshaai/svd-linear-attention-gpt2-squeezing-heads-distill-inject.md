# Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject

## Resumen

SVD Linear Attention: gpt2 with squeezing_heads_distill_inject es un checkpoint experimental de GPT-2 (124 millones de parametros) publicado por Hooshaai dentro del proyecto Attention Surgery Zoo, un banco de pruebas controlado que compara distintas tecnicas de compresion y sustitucion de mecanismos de atencion en modelos transformer. El checkpoint aplica la receta squeezing_heads_distill_inject sobre openai-community/gpt2 y lo evalua en wikitext2, con el objetivo de medir el impacto de factorizar y destilar cabezas de atencion sin degradar la tarea.

El modelo es relevante como referencia metodologica mas que como modelo de produccion: dada su base GPT-2 y su ventana de contexto corta, sirve para validar empiricamente si una transformacion concreta de las cabezas de atencion (SVD, destilacion e inyeccion de pesos) conserva la calidad respecto al original. Se publica con licencia MIT y formato transformers, lo que facilita reproducir el experimento.

Los datos publicados muestran un resultado atipico: el recuento de parametros comprimidos (125.619.456) supera ligeramente al original (124.439.808), con tasa de compresion 1.0x y 0.0% de reduccion de FLOPs y 0 capas factorizadas, lo que sugiere que la transformacion no llego a aplicarse de forma efectiva o que se anadieron modulos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 con modificacion de atencion (SVD linear attention, modulo squeezing_heads_distill_inject) |
| Parametros totales | 125.619.456 (comprimido); 124.439.808 (original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en la configuracion de evaluacion (seq_len); la arquitectura base GPT-2 soporta 1024 |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en fp16) |
| Idiomas soportados | no disponible (tags del repo sin lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch / transformers (repositorio de 0.0 GB, pesos no verificables en la metadata) |

## Arquitectura y entrenamiento

El modelo parte de GPT-2 (12 capas, atencion bidireccional de causalidad clasica y MLP de 4x) y le aplica el modulo squeezing_heads_distill_inject dentro del framework SVD_Project. La receta de evaluacion usa precision fp16, batch size 4, learning rate 2e-4, optimizador AdamW con weight decay 0.01, 200 pasos de finetune en modo head, LoRA con r=16, alpha=32 y dropout 0.05 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, y 50 pasos de recuperacion. La destilacion por KL esta desactivada (kl_distill=false).

El perfil de eficiencia indica que no se produjo compresion efectiva: 0 capas factorizadas, 0 capas de fallback, tasa 1.0x, 0.0% de reduccion de FLOPs y un error de reconstruccion medio no calculado. En otras palabras, la modificacion de atencion no se tradujo en ahorro computacional ni de memoria en este checkpoint; el incremento de parametros (1.179.648 adicionales) podria deberse a los adaptadores LoRA o a pesos auxiliares inyectados.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de GPT-2.
- Razonamiento basico y completado de texto, limitado por el tamano de 124 millones de parametros.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- Capacidades multilingues no documentadas (el checkpoint se evalua en wikitext2, en ingles).
- No hay soporte de vision, audio ni modo thinking.
- El checkpoint esta orientado a evaluacion de arquitecturas de atencion, no a tareas complejas.

## Casos de uso

- Validacion de tecnicas de compresion de atencion: usar este checkpoint como punto de comparacion en un banco de pruebas para medir si la factorizacion SVD de cabezas de atencion mantiene la perplejidad en wikitext2 frente al GPT-2 original.
- Investigacion academica en eficiencia de transformers: reproducir el experimento con el JSON de configuracion publicado (seed 42, 200 pasos de finetune, LoRA r=16) y extenderlo a otros modelos de la familia GPT-2.
- Prototipado rapido de pipelines de generacion de texto en entornos con restricciones de memoria: los 125 millones de parametros permiten inferencia en CPU o GPU de 8 GB con cuantizacion (no documentada, pero aplicable via llama.cpp o similar).
- Fine-tuning ligero sobre tareas especificas en ingles: al incluir adaptadores LoRA y un modo de recuperacion de 50 pasos, sirve como base para experimentos de ajuste en dominios acotados.
- Docencia y divulgacion: ilustrar como se modifica una arquitectura transformer a nivel de cabeza de atencion y como se evalua el impacto con metricas estandar (accuracy, F1, loss).
- Analisis de artefactos de evaluacion: estudiar por que el accuracy reportado (94.97%) no se acompana de F1 (0.0) ni de precision y recall (N/A), lo que sugiere una metrica mal definida o un problema de evaluacion en el pipeline.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy en wikitext2 | 94.97% |
| F1 | 0.0 |
| Precision | no disponible |
| Recall | no disponible |
| Validation loss | no disponible |
| Estado de verificacion | PASS |
| Fecha de evaluacion | 2026-09-24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, perplexity) en la informacion disponible. La accuracy de 94.97% junto con F1=0.0 y precision/recall no disponibles indica una evaluacion incompleta o mal configurada; no debe interpretarse como rendimiento real en generacion de texto.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 250 MB para los pesos (125 millones de parametros), mas el overhead de activaciones para seq_len 128.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, incluso GTX 1650) es suficiente para inferencia; no se requiere A100 ni H100.
- Cabe en GPU consumer y en CPU con cuantizacion (formato GGUF no publicado, pero el modelo base GPT-2 es convertible).
- Opciones de despliegue: transformers (recomendado, ya que el checkpoint esta en ese formato), vLLM, TGI y Ollama son compatibles con GPT-2 estandar, aunque la modificacion de atencion puede requerir codigo especifico del framework SVD_Project.
- Throughput y latencia: no disponibles (el informe indica "N/A tokens/sec").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject | 125.6M | 128 (eval) / 1024 (base) | MIT | Accuracy 94.97% (metrica atipica) | Repo Hugging Face, 187 descargas |
| openai-community/gpt2 | 124.4M | 1024 | MIT | Perplexity en wikitext2 ~29.4 (referencia conocida) | Ampliamente disponible |
| distilgpt2 | 82M | 1024 | MIT | Perplejidad algo superior a gpt2 | Hugging Face, muy usado |
| Hooshaai gpt2 variantes del Attention Zoo | no disponible | no disponible | MIT | Comparables en la leaderboard del proyecto | Leaderboard y dataset neuralops-results |

La comparativa con variantes del propio zoo no es posible con los datos publicados; se remite a la leaderboard enlazada por el autor.

## Limitaciones y advertencias

- El checkpoint no muestra compresion efectiva (0 capas factorizadas, 0.0% de reduccion de FLOPs), por lo que no cumple el objetivo declarado de eficiencia; puede tratarse de un artefacto de evaluacion.
- El numero de parametros comprimido es mayor que el original, lo que contradice la premisa de compresion.
- La metrica de accuracy (94.97%) con F1=0.0 y precision/recall N/A no es consistente; no debe usarse como indicador de calidad.
- Base GPT-2: limitaciones conocidas de sesgo de genero, raza y religion, y riesgo alto de alucinacion en generacion libre.
- Ventana de contexto de 128 tokens en la evaluacion, muy limitada para tareas reales.
- Entrenado principalmente en ingles; soporte multilingue no documentado.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los artefactos de evaluacion.
- Repositorio de 0.0 GB: no se puede verificar que los pesos esten realmente publicados; descargar con precaucion.
- Documentacion de configuracion mezcla rutas de Windows (D:\SVD_Project\...) y dataset_dir de SST-2 con dataset wikitext2, lo que sugiere inconsistencia en el pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject
- Leaderboard del proyecto: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/openai-community/gpt2
