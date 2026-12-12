# myalla/myT-LLM-1B-Step275

## Resumen

myT-LLM-1B-Step275 es un checkpoint de investigación de un modelo de lenguaje decoder-only de 1.000 millones de parámetros desarrollado por Mahanth Yalla (myalla), investigador de M.Tech en IA en el Indian Institute of Science (IISc) de Bengaluru. Forma parte de la familia myT-LLM, un proyecto de preentrenamiento "from scratch" cuyo objetivo es documentar de forma abierta el diseño, las ablaciones y el proceso de escalado de modelos fundacionales de pequeño tamaño.

Este checkpoint concreto corresponde al paso 275 de entrenamiento, tras haber procesado aproximadamente 0,59 mil millones de tokens, lo que lo sitúa en una fase muy temprana del escalado. La arquitectura es un transformer decoder-only de 32 capas, dimensión oculta 1536, FFN de 4224 con SwiGLU fusionado, atención GQA con RoPE y una longitud de contexto de 1536 tokens. El vocabulario es de 100.352 entradas con un tokenizador BPE propio (`cl100k_maha`).

Su relevancia es fundamentalmente investigadora: no es un modelo listo para producción, sino un artefacto reproducible que permite estudiar la dinámica de entrenamiento temprano, la estabilidad numérica en bf16 y el comportamiento de la arquitectura antes de que el modelo haya visto suficientes datos. El repositorio ocupa 2,0 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 1,00B |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1536 tokens |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`), no safetensors ni GGUF |

Otros datos técnicos: 32 capas, dimensión oculta 1536, FFN de 4224 (SwiGLU fusionado), 256 cabezas de consulta y 128 de clave/valor (GQA + RoPE), vocabulario de 100.352 tokens (BPE `cl100k_maha`), precisión bfloat16, 0,59B tokens de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con atención de grupos de consulta (GQA), codificación posicional rotatoria (RoPE) y capa feed-forward con activación SwiGLU fusionada. La configuración de cabezas (256 Q / 128 KV) implica una ratio de compartición de 2:1, lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. El tokenizador es propio, derivado de `cl100k`, con un vocabulario de 100.352 entradas.

El entrenamiento se realizó "from scratch" y este checkpoint corresponde al paso 275, con solo 0,59B tokens procesados, lo que equivale a menos de una época sobre un corpus de escala reducida. No se documenta en la información disponible la composición exacta del dataset, si hubo fases de RLHF/DPO ni innovaciones de decodificación especulativa. El proyecto publica un informe técnico que describe el diseño y las ablaciones de la familia, pero los detalles de este checkpoint concreto no se detallan más allá de las especificaciones de arquitectura y del recuento de tokens.

## Capacidades

- Generación de texto autoregresiva en inglés, con muestreo configurable (temperatura, top-k, top-p, penalización por repetición).
- Continuación de prompt y generación de texto corto; al estar en fase temprana de entrenamiento, la coherencia es limitada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- No se documenta modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre dinámica de entrenamiento temprano: el checkpoint permite inspeccionar el estado del modelo en el paso 275 y comparar curvas de pérdida con checkpoints posteriores de la misma familia.
- Reproducibilidad de arquitecturas: sirve como referencia para validar implementaciones propias de un transformer decoder-only con GQA, RoPE y SwiGLU a escala de 1B.
- Estudio de tokenizadores BPE: al incluir un tokenizador propio (`cl100k_maha`), permite analizar el impacto del vocabulario en la eficiencia de codificación y en la pérdida por token.
- Docencia y formación: adecuado para cursos que expliquen el ciclo completo de preentrenamiento, carga de pesos y generación con PyTorch sin depender de infraestructura de gran escala.
- Pruebas de pipelines de inferencia: útil para validar scripts de carga, conversión de pesos y evaluación con `lm-evaluation-harness` en GPUs de consumo.
- Ablaciones controladas: al ser un checkpoint intermedio, permite estudiar el efecto de hiperparámetros (learning rate, warmup, tamaño de lote) sobre el estado temprano del modelo en experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para este checkpoint de 1B en la información disponible. La model card incluye una tabla comparativa de la familia myT-LLM-390M (no de este modelo de 1B), evaluada con `lm-evaluation-harness` v0.4.13 en bf16 sobre una RTX 4060:

| Modelo | Params | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10,3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| myT-LLM-390M-v2 | 392M | 10,3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10,3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11,8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M | 405M | 10,5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5,1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

Estos datos corresponden a otros modelos de la familia y a referencias externas; no deben atribuirse al checkpoint de 1B.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,0 GB de pesos más la caché KV y activaciones; en la práctica, entre 3 y 4 GB para contexto completo de 1536 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). El autor reporta evaluación local en una RTX 4060.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores, siempre que se use bf16 o fp16; en fp32 el requisito sube a unos 4 GB solo de pesos.
- Opciones de despliegue: el modelo se distribuye como código PyTorch propio (`architecture.py`, `tokenizer.py`), por lo que no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa a safetensors/GGUF. La vía documentada es la carga manual con `torch.load` y `snapshot_download`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| myT-LLM-1B-Step275 | 1,00B | 1536 | 0,59B | MIT | Hugging Face (PyTorch) |
| Pythia-1B | 1,01B | 2048 | 300B | Apache 2.0 | Hugging Face (safetensors) |
| OLMo-1B | 1,18B | 2048 | ~2,5T | Apache 2.0 | Hugging Face (safetensors) |
| TinyLlama-1.1B | 1,10B | 2048 | 3T | Apache 2.0 | Hugging Face (safetensors, GGUF) |

La comparación relevante es de escala y fase de entrenamiento: myT-LLM-1B-Step275 ha visto tres órdenes de magnitud menos tokens que sus alternativas y no dispone de pesos en formatos estándar, lo que limita su uso fuera de investigación. No se dispone de benchmarks comparativos directos para este checkpoint.

## Limitaciones y advertencias

- Checkpoint en fase muy temprana (paso 275, 0,59B tokens): la calidad de generación es baja y no es apto para uso en producción.
- Riesgo elevado de alucinación y de texto incoherente por el escaso entrenamiento.
- Solo soporta inglés; no se ha validado comportamiento en otros idiomas.
- Contexto limitado a 1536 tokens, inferior al de modelos comparables de su tamaño.
- Pesos en formato PyTorch (`model.pt`) con código de arquitectura propio: requiere `torch.load` con `weights_only=False`, lo que implica ejecutar código no serializado de forma segura solo si se confía en el origen.
- No hay soporte documentado de tool calling, agentes ni cuantización GGUF.
- Sesgos conocidos: no documentados; al entrenarse con un corpus no especificado, pueden aparecer sesgos del dataset.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace inviable ese escenario en la práctica.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-1B-Step275
- Colección myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Autor: https://mahanthyalla.in
