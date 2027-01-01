# glossia/Rambley-V4-150M

## Resumen
Rambley-V4-150M es un modelo de lenguaje de 145 millones de parametros desarrollado por glossia, un autor independiente que publica en Hugging Face. Se trata de un transformer decoder-only de 150M parametros entrenado con aproximadamente 55.000 millones de tokens, lo que supone una relacion de más de 350 tokens por parametro, propia de un regimen de sobreentrenamiento orientado a maximizar la calidad de un modelo pequeno.

El modelo destaca por incorporar tecnicas de arquitectura poco habituales en esta escala: MLPs con activacion ReLU al cuadrado, normalizacion QK, atencion con compuerta sigmoide por cabeza, un patron de atencion SWA:SWA:GQA con ventana deslizante de 128 tokens, RoPE en las capas de ventana deslizante y NoPE en las capas globales, e hiperconexiones de identidad de 4 flujos. Se entreno integramente en BF16, presuntamente sobre hardware Ascend de Huawei segun la insignia de la model card.

Su relevancia radica en ser un modelo abierto con licencia CC-BY-SA 4.0, publicacion de codigo de preentrenamiento y resultados de benchmarks transparentes, lo que lo convierte en un banco de pruebas interesante para investigar arquitecturas alternativas y estrategias de optimizacion en modelos de menos de 200M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida SWA:SWA:GQA, MLP ReLU^2, normalizacion QK, atencion con compuerta sigmoide por cabeza, RoPE en capas SWA y NoPE en capas globales, hiperconexiones de identidad de 4 flujos |
| Parametros totales | 145.043.532 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (nativa); ventana deslizante de 128 tokens en las capas SWA |
| Tipos de cuantizacion | no especificados por el autor; el formato safetensors admitiria cuantizacion fuera de linea, pero no se documenta |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors (con codigo personalizado, `rambley_v2`, `custom_code`) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only con 145 millones de parametros. Las innovaciones documentadas en la model card incluyen MLPs con activacion ReLU^2 (cuadrado de ReLU en lugar de SwiGLU o GELU), normalizacion QK para estabilizar la atencion, atencion con compuerta sigmoide por cabeza y una combinacion de atencion: dos capas con ventana deslizante (SWA) y una global con atencion query compartida por grupo de cabezas (GQA), forzando la ultima capa a ser GQA. La ventana deslizante es de 128 tokens, basada en el trabajo citado de Qiao et al. (2026). Ademas incorpora RoPE en las capas SWA y NoPE en las globales, e hiperconexiones de identidad de 4 flujos.

El entrenamiento se realizo en BF16 con un total aproximado de 55.000 millones de tokens, por debajo del horizonte original de ~66.000 millones, ya que se detuvo antes por una mala seleccion del scheduler de learning rate que provoco que la segunda mitad del entrenamiento contribuyera muy poco. Se usaron dos optimizadores: FOAM (LR 0.001, weight decay 0.1) para la mayoria de matrices y AdamW (LR 0.001, weight decay 0.1) para embeddings, vectores y normas, con betas (0.95, 0.95) en ambos y un scheduler de decaimiento lineal con un 10% de pasos de warmup.

El dataset de preentrenamiento combina dclm-edu, TxT360-v2, ClimbMix (solo los clusters 2, 3, 6, 12 y 15, excluyendo la mayoria de los clusters STEM), UltraData-Math, UltraData-Code, youtube_filtered, the_pile_books3, wikiteam_filtered, libretexts_filtered y public_domain_review_filtered. No se documentan fases de RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva con contexto nativo de 2048 tokens.
- Razonamiento y conocimiento general de nivel bajo: los resultados en ARC, HellaSwag y PIQA son propios de un modelo de 150M con entrenamiento parcial (ver seccion de benchmarks).
- Capacidad matematica limitada: 35,80% de exactitud normalizada por longitud en Arithmark 3.0.
- Capacidad de codigo: el dataset incluye UltraData-Code, pero no se publican benchmarks especificos de generacion de codigo.
- Tool calling y function calling: no disponible; no se documenta soporte.
- Uso como agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no se documentan los idiomas; el dataset es predominantemente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible. Las etiquetas think no aparecen en la model card.

## Casos de uso
- Experimentacion academica con arquitecturas híbridas SWA/GQA: el modelo incluye RoPE/NoPE selectivos, normalizacion QK, ReLU^2 e hiperconexiones de identidad, lo que permite reproducir y comparar variantes arquitectonicas con un coste de entrenamiento bajo (55B tokens).
- Ajuste fino en tareas de dominio especifico en ingles: por su tamano (145M) y su contexto de 2048 tokens, es viable hacer fine-tuning completo en una sola GPU para clasificacion de texto, resumen corto o extraccion de entidades en corpus especializados.
- Investigacion sobre optimizadores: el modelo documenta el uso de FOAM frente a AdamW, por lo que puede servir como referencia para estudios comparativos de optimizacion en modelos pequenos.
- Docencia y divulgacion de preentrenamiento: el codigo de preentrenamiento esta publicado (repositorio lobotomy) y la configuracion esta documentada, lo que permite usarlo como caso de estudio completo de un pipeline de preentrenamiento LLM.
- Inferencia en entornos de recursos muy limitados: 145M parametros pesan ~0,29 GB en BF16, lo que permite desplegarlo en CPU, portatil o dispositivos edge para pruebas de concepto de generacion de texto.
- Base para estudios de cuantizacion en modelos pequenos: al ser un modelo de <200M, es un caso util para evaluar el impacto de cuantizaciones agresivas (int8, int4) en calidad de continuacion.
- Pruebas de seguridad y evaluacion de riesgos: su licencia abierta y tamano pequeno lo hacen adecuado para estudios de sesgos y seguridad en modelos de bajo coste.

## Benchmarks y rendimiento
Resultados publicados en la model card:

| Tarea | Version | Filter | n-shot | Metrica | Valor | Stderr |
|---|---:|---|---:|---|---:|---:|
| arc_challenge | 1 | none | 0 | acc | 0.2116 | ±0.0119 |
| arc_challenge | 1 | none | 0 | acc_norm | 0.2645 | ±0.0129 |
| arc_easy | 1 | none | 0 | acc | 0.5303 | ±0.0102 |
| arc_easy | 1 | none | 0 | acc_norm | 0.4718 | ±0.0102 |
| hellaswag | 1 | none | 0 | acc | 0.3241 | ±0.0047 |
| hellaswag | 1 | none | 0 | acc_norm | 0.3726 | ±0.0048 |
| piqa | 1 | none | 0 | acc | 0.6632 | ±0.0110 |
| piqa | 1 | none | 0 | acc_norm | 0.6757 | ±0.0109 |

Arithmark 3.0 (modelo de 145.043.532 parametros):

| Metrica | Valor |
|---|---:|
| Raw continuation accuracy | 35,90% |
| Length-normalized accuracy | 35,80% |
| Primary (acc_norm) | 35,80% |

No se han publicado resultados comparativos frente a modelos similares de 150M en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 0,29 GB para pesos, mas el coste del KV cache para contexto de 2048 tokens (pequeno, del orden de decenas de MB segun la configuracion de cabezas y numero de capas, no detallada en la model card).
- VRAM estimada en cuantizacion int8: ~0,15 GB; en int4: ~0,08 GB (estimacion a partir del numero de parametros, no verificada con el modelo real).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas consumer como GTX 1050, RTX 2060, RTX 3050, RTX 3060, RTX 4090. Tambien es viable en CPU.
- Cabe en GPUs consumer sin problema y en la mayoria de portatiles modernos y dispositivos edge.
- Opciones de despliegue: al usar codigo personalizado (`rambley_v2`) y `custom_code`, es necesario cargar el modelo con los scripts de confianza en Hugging Face `transformers` (con `trust_remote_code=True`). La exportacion a GGUF para llama.cpp, Ollama o LM Studio requiere adaptar la implementacion de la arquitectura; no se documenta soporte directo para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no se han publicado mediciones.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la informacion disponible. Modelos de referencia del mismo rango de tamano (150M) incluyen alternativas tipicas como Hugging Face SmolLM-135M, Qwen2.5-0.5B o GPT-2 (124M), pero la model card no proporciona comparaciones ni se dispone de datos de evaluacion propios en el mismo conjunto de benchmarks para una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Rambley-V4-150M | 145M | 2048 | CC-BY-SA 4.0 | Arquitectura hibrida SWA/GQA, FOAM, 55B tokens |
| Alternativas de ~150M | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenamiento detenido de forma prematura (55B tokens frente al objetivo de 66B) por una seleccion inadecuada del scheduler de learning rate que desperdicio la segunda mitad del entrenamiento. La propia model card indica que el reentrenamiento esta en curso, de modo que estos pesos deben considerarse provisionales.
- Los benchmarks muestran un rendimiento bajo para un modelo de 150M: HellaSwag acc_norm 37,26%, ARC-easy acc_norm 47,18% y ARC-challenge acc_norm 26,45%, coherente con un preentrenamiento truncado.
- El dataset excluye la mayoria de los clusters STEM de ClimbMix (solo se usan los clusters 2, 3, 6, 12 y 15), lo que puede reducir rendimiento en tareas de ciencia, tecnologia e ingenieria.
- Riesgo de alucinacion: no se ha evaluado ni documentado; como modelo base sin ajuste por RLHF/DPO, cabe esperar alucinaciones frecuentes.
- No se documentan idiomas soportados; el dataset es predominantemente ingles y el comportamiento en castellano no esta garantizado.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero impone atribucion y share-alike: las obras derivadas deben publicarse con la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Requiere `trust_remote_code` y la libreria `rambley_v2` para cargar los pesos, y no hay soporte documentado en motores de inferencia de alto rendimiento como vLLM o TGI.
- Sin datos publicados de cuantizacion, latencia, throughput ni evaluaciones de seguridad, por lo que no se recomienda su uso directo en produccion sin evaluacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V4-150M
- Modelo Preview en Hugging Face: https://huggingface.co/glossia/Rambley-V4-150M-Preview
- Codigo de preentrenamiento: https://cgit.allura.moe/fizz/lobotomy
- Codigo de preentrenamiento (espejo para China continental): https://gitcode.com/fizzarolli/lobotomy
- Articulo citado sobre ventana deslizante: https://arxiv.org/abs/2606.15378 (referencia arXiv 2606.15378)
- Articulo citado sobre hiperconexiones: https://zhuanlan.zhihu.com/p/2010852389670908320
- Discord del proyecto: https://discord.gg/6acXmq3yx2
