# BitGeek29/spell-talker-117m-a67m-moe

## Resumen
`spell-talker-117m-a67m-moe` es un transformer causal de tipo Mixture-of-Experts (MoE) disperso desarrollado por BitGeek29 y entrenado desde cero en PyTorch. Con 117,3 M de parametros totales y 67,0 M activos por token, aplica enrutamiento Top-2 sobre 4 expertos SwiGLU por capa, lo que reduce el coste computacional por token al 57,1 % del modelo completo.

El modelo se ha entrenado sobre el dataset `roneneldan/TinyStories`, un corpus de cuentos infantiles sinteticos en ingles, lo que lo orienta a generacion de texto narrativo sencillo y a experimentacion academica con arquitecturas MoE de escala reducida. Su licencia Apache 2.0 y su tamano compacto (0,8 GB de pesos) lo hacen util como banco de pruebas reproducible para investigacion sobre enrutamiento disperso, balanceo de carga y eficiencia de parametros activos.

No obstante, conviene ser claro: no es un modelo de proposito general. Su contexto de 512 tokens, su vocabulario de 32.000 tokens y su entrenamiento exclusivo en TinyStories limitan severamente sus capacidades fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (`CustomMoEGPT`), atencion causal SDPA, SwiGLU y RMSNorm |
| Parametros totales | 117.334.528 (~117,3 M), con embeddings con pesos compartidos (weight-tied) |
| Parametros activos | 66.990.592 (~67,0 M, 57,1 % activos por token) |
| Longitud de contexto | 512 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (pesos en FP32/BF16 segun repo de PyTorch; no se declaran cuantizaciones publicadas) |
| Idiomas soportados | Ingles (segun `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint `.pt`/`.bin`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo es un transformer causal de 8 capas con 8 cabezas de atencion (`head_dim = 64`), dimension oculta `n_embd = 512` y atencion causal con `scaled_dot_product_attention` (SDPA). Cada capa sustituye el bloque MLP denso por un modulo MoE con 4 expertos SwiGLU y enrutamiento Top-2: para cada token se seleccionan los dos expertos con mayor logit del router (calculado en FP32) y se combinan sus salidas. La normalizacion emplea RMSNorm con `eps = 1e-6` y el vocabulario es de 32.000 tokens.

El entrenamiento utiliza una perdida auxiliar de balanceo de carga estilo Switch / ST-MoE, que penaliza la concentracion de tokens en pocos expertos y favorece una distribucion mas uniforme del trafico. El dataset es `roneneldan/TinyStories`, un corpus sintetico de cuentos infantiles en ingles generado con modelos grandes; no se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona `reasoning` como tag, pero no se aporta evidencia tecnica de capacidades de razonamiento mas alla de la generacion de texto narrativo.

## Capacidades
- Generacion de texto en ingles, orientada a narrativa corta y cuentos infantiles.
- Enrutamiento MoE Top-2 con 4 expertos SwiGLU por capa, con balanceo de carga mediante perdida auxiliar.
- Contexto de 512 tokens, adecuado para parrafos y textos breves, no para documentos largos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Investigacion sobre enrutamiento MoE: el modelo sirve como banco de pruebas reproducible para estudiar como se distribuye el trafico entre los 4 expertos y como afecta la perdida auxiliar de balanceo al rendimiento.
- Experimentos de eficiencia de parametros activos: con 67 M activos frente a 117 M totales, permite medir la relacion entre parametros activos, latencia y calidad en un entorno controlado.
- Generacion de cuentos infantiles en ingles: dado su entrenamiento en TinyStories, puede producir historias cortas coherentes dentro de ese dominio con prompts simples.
- Prototipado de pipelines de generacion en PyTorch: al estar implementado desde cero y sin dependencias de frameworks pesados, es util para ensenar o depurar el ciclo completo de entrenamiento e inferencia de un transformer causal.
- Fine-tuning academico de bajo coste: su tamano (0,8 GB) permite ajustarlo en una unica GPU consumer para estudiar tecnicas de adaptacion sobre un modelo MoE pequeno.
- Evaluacion de tecnicas de cuantizacion y despliegue: sirve para comparar el impacto de cuantizar expertos SwiGLU y routers en modelos de escala reducida antes de escalar a modelos mayores.
- Benchmarking de perdida y perplejidad: la model card declara `perplexity` y `loss` como metricas, por lo que puede usarse como referencia para comparar variantes de arquitectura MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card declara `perplexity` y `loss` como metricas, pero no se aportan valores numericos concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB en FP32 (0,8 GB de repo); en BF16/FP16 rondaria 0,25-0,5 GB, aunque no se declaran cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura custom (`CustomMoEGPT`), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin portar la arquitectura. El despliegue natural es mediante el codigo del repositorio de GitHub del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spell-talker-117m-a67m-moe | 117,3 M | 67,0 M (Top-2/4) | 512 | Apache 2.0 | Hugging Face + GitHub |
| TinyStories-33M (roneneldan) | ~33 M | denso | 512 | MIT (segun repo original) | Hugging Face |
| TinyStories-1M / 8M (roneneldan) | 1-8 M | denso | 512 | MIT | Hugging Face |
| GPT-2 small | 124 M | denso | 1024 | MIT | Hugging Face |

La comparativa se basa en modelos de escala y dominio similares (TinyStories y GPT-2 small). El modelo de BitGeek29 se distingue por ser MoE disperso con enrutamiento Top-2, mientras que los alternativos son densos. No se dispone de datos de rendimiento comparativo porque no se han publicado benchmarks.

## Limitaciones y advertencias
- Entrenado exclusivamente en `roneneldan/TinyStories`: el dominio es cuentos infantiles en ingles; fuera de ese dominio la calidad sera baja y el riesgo de alucinacion alto.
- Contexto de solo 512 tokens: no apto para documentos largos, conversaciones multi-turno extensas ni tareas que requieran memoria de contexto amplia.
- Idioma limitado al ingles; no hay soporte multilingue declarado.
- Arquitectura custom (`CustomMoEGPT`): no es compatible con ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI) sin portar el codigo, lo que complica el despliegue en produccion.
- No se documentan datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que limita la reproducibilidad y la evaluacion de sesgos.
- El tag `reasoning` de la model card no esta respaldado por benchmarks ni por descripcion tecnica; no debe asumirse capacidad de razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para aplicaciones de produccion reales dada su escala y dominio.
- Sin descargas ni likes registrados en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/BitGeek29/spell-talker-117m-a67m-moe
- Repositorio de codigo (entrenamiento y arquitectura): https://github.com/BitGeek29/spell-talker/tree/main/spell-talker-117m-a67m-moe-model
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
