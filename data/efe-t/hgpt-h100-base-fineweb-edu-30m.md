# efe-T/hgpt-h100-base-fineweb-edu-30m

## Resumen

hgpt-h100-base-fineweb-edu-30m es un modelo de lenguaje hibrido de 423,2 millones de parametros (281,5 millones sin contar embeddings) desarrollado por el usuario efe-T y publicado en Hugging Face bajo licencia MIT. Combina capas de memoria con regla delta con compuerta (gated delta-rule) y capas de atencion GQA con ventana deslizante, en una proporcion 2:1, con una ventana de atencion W=2048 y un contexto de entrenamiento de hasta 32.768 tokens. Esta orientado a experimentacion con arquitecturas hibridas de contexto largo sobre el corpus FineWeb-Edu.

El modelo se entreno desde cero sobre el dataset karpathy/fineweb-edu-100B-gpt2-token-shards con un vocabulario de 50.304 tokens (BPE de 50K), alcanzando un loss de validacion de 2,9810 (perplejidad 19,71) a T=32.768 tras 4.568 pasos y 1.347.158.016 tokens procesados, en 150 minutos de entrenamiento. Es relevante como referencia reproducible de arquitectura hibrida (delta-rule + sliding-window attention) a escala pequena, con checkpoints totalmente reanudables que incluyen estados de optimizador y cursores del dataset.

Nota importante: el identificador del repositorio indica "30m" y su tamano es de 63,3 GB, mientras que la model card describe un modelo de 423M de parametros. Esta discrepancia entre el nombre del repo y el contenido de la model card debe tenerse en cuenta antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: capas de memoria gated delta-rule + capas de atencion GQA con sliding window (layout DDADDADDADDADDADDADDADDA) |
| Parametros totales | 423,2M (281,5M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado); ventana de atencion W=2048 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt) con model_state_dict y estados de optimizador; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo usa 24 capas con dimension d=1024, 8 cabezas de atencion y 2 cabezas KV (GQA), ventana deslizante W=2048 y contexto T=32768. El layout alterna capas delta-rule (D) y de atencion (A) en patron 2:1. Las capas delta-rule actuan como memoria recurrente con compuerta, mientras que las capas de atencion con ventana deslizante capturan dependencias locales. Los kernels empleados son varlen para atencion y qla para delta.

El entrenamiento se realizo sobre FineWeb-Edu (shards tokenizados con GPT-2, vocab_size=50304) hasta 4.568 pasos y 1.347 millones de tokens, con un tiempo total de 150 minutos. El optimizador es NorMuon (con estados separados para embed, head, NorMuon, scalar y timescale). No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base preentrenado. Los checkpoints son reanudables de forma independiente e incluyen estados de RNG de Python, NumPy, PyTorch y CUDA, ademas del cursor exacto del shard de FineWeb-Edu.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado por instrucciones).
- Modelado de lenguaje de contexto largo hasta 32.768 tokens gracias a la combinacion de memoria delta-rule y atencion con ventana deslizante.
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el corpus FineWeb-Edu es mayoritariamente en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en arquitecturas hibridas: servir de base reproducible para comparar capas delta-rule frente a atencion pura en tareas de modelado de lenguaje, gracias a los checkpoints reanudables y al registro detallado del run.
- Experimentos de contexto largo: evaluar el comportamiento del modelo con secuencias de hasta 32.768 tokens en tareas de recuperacion de informacion dentro del contexto, aprovechando la ventana deslizante de 2048 y la memoria recurrente.
- Fine-tuning supervisado sobre dominios concretos: al ser un modelo base de 423M con licencia MIT, puede ajustarse para clasificacion, resumen o generacion en dominios especificos con recursos moderados.
- Generacion de texto asistida tras ajuste: uso como punto de partida para tareas de continuacion de texto o generacion condicionada en ingles, previo fine-tuning.
- Reproduccion de entrenamiento a escala: el codigo de reanudacion y los estados de optimizador permiten replicar o extender el entrenamiento en entornos de investigacion.
- Docencia y prototipado: modelo pequeno y de licencia permisiva adecuado para practicas de entrenamiento de LLM y pruebas de infraestructura (kernels varlen, qla) sin grandes presupuestos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el loss de validacion de 2,9810 (perplejidad 19,71) a T=32768 sobre FineWeb-Edu.

| Metrica | Valor |
|---|---|
| Loss de validacion (T=32768) | 2,9810 |
| Perplejidad (T=32768) | 19,71 |
| Tokens entrenados | 1.347.158.016 |
| Pasos | 4.568 |
| Tiempo de entrenamiento | 150,0 min |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 423M en bf16 ocupa aproximadamente 0,85 GB de pesos; con overhead de activaciones y cache KV puede requerir entre 2 y 4 GB segun la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; A100/H100 no son necesarias para inferencia, aunque el nombre del repo sugiere entrenamiento en H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se implementen los kernels delta-rule y varlen.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como checkpoints PyTorch con codigo propio (HGpt, checkpoint_io), por lo que la inferencia requiere el codigo del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgpt-h100-base-fineweb-edu-30m | 423,2M | 32.768 | Hibrida delta-rule + sliding-window GQA | MIT | Hugging Face (checkpoints .pt) |
| Modelos base tipo GPT-2 small/medium | 124M-355M | 1.024 | Transformer denso | MIT/Apache | Amplia (safetensors, GGUF) |
| Modelos hibridos tipo Mamba/Jamba a escala pequena | no disponible | variable | SSM/hibrida | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Discrepancia entre el identificador del repo ("30m") y la model card (423M): verificar el contenido real de los checkpoints antes de usarlos.
- Es un modelo base sin ajuste por instrucciones; no responde de forma fiable a prompts conversacionales sin fine-tuning.
- Riesgo de alucinacion inherente a modelos de lenguaje pequenos entrenados sobre un unico corpus web filtrado.
- Idiomas: no se documenta soporte multilingue; FineWeb-Edu esta dominado por ingles.
- Sesgos: al entrenarse sobre datos web, puede reproducir sesgos presentes en FineWeb-Edu; no se documentan evaluaciones de sesgo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de seguridad.
- El repo ocupa 63,3 GB, lo que sugiere que incluye multiples checkpoints completos con estados de optimizador; la descarga es pesada.
- No hay soporte documentado para cuantizacion ni para runtimes estandar (llama.cpp, vLLM), lo que limita el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/efe-T/hgpt-h100-base-fineweb-edu-30m
- Dataset: https://huggingface.co/datasets/karpathy/fineweb-edu-100B-gpt2-token-shards
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
