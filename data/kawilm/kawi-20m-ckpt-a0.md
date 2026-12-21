# KawiLM/kawi-20m-ckpt-a0

## Resumen

Kawi 20M (checkpoint `a0`) es un modelo de lenguaje decoder-only de 21,7 millones de parámetros desarrollado por KawiLM, entrenado íntegramente desde cero (sin pesos preentrenados, sin destilación y sin APIs de terceros). Emplea una arquitectura estilo Llama con RMSNorm, RoPE, SwiGLU, GQA y embeddings atados, junto con un tokenizador BPE propio de 32k entrenado sobre el corpus del proyecto. Su ventana de contexto es de 1024 tokens y soporta inglés e indonesio.

El checkpoint `a0` es la línea base de una serie de ablaciones (F2) y se entrenó con 3,3B tokens según una mezcla de datos definida (py 0,18 / code 0,20 / git 0,07 / tech 0,15 / en 0,25 / id 0,15). Es relevante como referencia reproducible de entrenamiento desde cero a escala reducida, con artefactos de evaluación medidos y publicados, y como punto de partida para estudiar el efecto de cambios en la mezcla de datos y en el pipeline de entrenamiento.

Se trata de un modelo base sin ajuste por instrucciones: continúa texto en lugar de responder preguntas, y su fiabilidad factual es débil a esta escala. El autor indica que la demo pública ya no usa este checkpoint, sino Kawi-100M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama: RMSNorm, RoPE, SwiGLU, GQA (6 cabezas / 2 kv), embeddings atados |
| Parametros totales | 21,7M (clase 20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; no se documentan formatos cuantizados) |
| Idiomas soportados | en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights_fp16.npz` (numpy plano fp16), `best.pt` / `ckpt.pt` (checkpoints de entrenamiento), `config.json` en formato HF Llama |

## Arquitectura y entrenamiento

Modelo decoder-only de 21,7M de parámetros con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU, atención con query grouping (GQA, 6 cabezas de query y 2 de key/value) y embeddings de entrada/salida atados. El tokenizador es un BPE de 32k entrenado desde cero sobre el corpus propio (`KawiLM/kawi-tokenizer`), con fertilidad de 0,2983 en Python y sin tokens especiales.

El entrenamiento se realizó íntegramente desde cero con 3,3B tokens vistos en total (786M en esta ejecución concreta, al ser la línea base de la serie de ablaciones). Se usó AdamW con LR coseno de 1,0e-3 a 1,0e-4 y warmup de 200 pasos, en 2× Tesla T4 (Kaggle) con DDP y autocast fp16. El corpus (`KawiLM/kawi-corpus`) tiene 11.729.405.914 tokens en 12 shards con compuertas de calidad por fuente. No se documenta RLHF, DPO ni SFT para este checkpoint.

## Capacidades

- Generación de texto autoregresiva en inglés e indonesio (modelo base, sin ajuste por instrucciones).
- Continuación de código y texto técnico: la mezcla de entrenamiento incluye Python, código, Git y contenido técnico.
- Razonamiento y matemáticas: no hay evidencia de capacidades específicas a esta escala; el autor reporta pass@1 de 0,0 en HumanEval/MBPP.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés e indonesio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de ablaciones de mezcla de datos: el checkpoint `a0` sirve como línea base para comparar el efecto de variaciones en la proporción de fuentes (código, Git, web, Wikipedia) sobre la pérdida de validación y el bpb por fuente.
- Investigación sobre entrenamiento desde cero a pequeña escala: permite reproducir el pipeline completo (tokenizador, corpus, entrenamiento en 2× T4) con coste muy bajo y artefactos de evaluación publicados.
- Prototipado de tokenizadores BPE: el tokenizador de 32k y las métricas de fertilidad por fuente permiten evaluar decisiones de tokenización antes de escalar a modelos mayores.
- Generación de texto de continuación en entornos de recursos muy limitados: con 21,7M de parámetros en fp16 (≈43 MB de pesos) puede ejecutarse en CPU o en GPUs de gama baja para tareas de continuación de texto en inglés o indonesio.
- Evaluación de pipelines de inferencia y servidores de demo: el repositorio incluye `demo_config.json` y pesos en numpy plano pensados para un servidor de demo, útiles para probar integraciones de serving sin dependencias pesadas.
- Docencia y formación: ejemplo completo y documentado de un transformer decoder-only moderno (RMSNorm, RoPE, SwiGLU, GQA) entrenado desde cero, con licencia Apache 2.0 y corpus con atribuciones detalladas.
- Filtrado y análisis de corpus: el modelo puede usarse como modelo de lenguaje pequeño para puntuar perplejidad de fragmentos de texto en inglés e indonesio, aunque con fiabilidad limitada.

## Benchmarks y rendimiento

Resultados medidos publicados por el autor (2026-12-06):

| Metrica | Valor |
|---|---|
| Val loss | 2,9755 |
| bpb global | 1,1283 |
| bpb por fuente: id | 1,2767 |
| bpb por fuente: en | 1,3478 |
| bpb por fuente: code | 0,8238 |
| bpb por fuente: git | 1,0064 |
| HumanEval / MBPP pass@1 | 0,0 |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. El propio autor señala que el 0,0 en HumanEval/MBPP es esperable a esta escala y por tratarse de un modelo base sin SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: ≈43 MB de pesos en fp16 (21,7M × 2 bytes), más overhead de activaciones para contexto de 1024 tokens; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es más que suficiente; el entrenamiento se realizó en 2× Tesla T4.
- Cabe en GPU consumer: sí, en todas las actuales.
- Opciones de despliegue: el repositorio incluye pesos en `weights_fp16.npz` para el servidor de demo del autor y `config.json` en formato HF Llama; no se documenta compatibilidad verificada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de categoría, el autor menciona Kawi-100M-Instruct como modelo activo en su demo, pero no se proporcionan datos de parámetros, contexto ni rendimiento de ese modelo en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kawi 20M (a0) | 21,7M | 1024 | Apache 2.0 | Hugging Face (KawiLM/kawi-20m-ckpt-a0) |
| Kawi-100M-Instruct | no disponible | no disponible | no disponible | mencionado como modelo de la demo, sin ficha en la informacion disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin SFT: continúa texto en lugar de responder preguntas; no debe usarse como asistente conversacional sin ajuste posterior.
- Fiabilidad factual débil a esta escala; riesgo alto de alucinación en contenido factual.
- Contexto limitado a 1024 tokens, insuficiente para tareas de contexto largo.
- Solo inglés e indonesio; sin soporte multilingüe general.
- Pass@1 de 0,0 en HumanEval y MBPP: no apto para generación de código funcional en producción.
- Licencia Apache 2.0 para los pesos, pero el corpus tiene atribuciones y restricciones adicionales: FineWeb-2 y FineWeb-Edu (ODC-By 1.0 y términos de CommonCrawl), Wikipedia en indonesio (CC BY-SA 4.0, con implicaciones de share-alike no resueltas legalmente para los pesos), y Python-Edu/Stack-Edu derivados de StarCoderData (The Stack v2, con acuerdo de compartición de datos y respeto de opt-outs). Las salidas casi literales de Wikipedia deben llevar atribución y no se permiten copias casi idénticas de código de entrenamiento sin cumplir la licencia.
- El checkpoint `a0` es una línea base de ablación con solo 786M tokens en esta ejecución; no es el modelo final de la serie.
- No hay garantía de compatibilidad documentada con runtimes de inferencia estándar más allá de transformers y del servidor de demo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-20m-ckpt-a0
- Dataset de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Repositorio del pipeline: https://github.com/aryasep-a/Kawi
- Issues, opt-out y takedown: https://github.com/aryasep-a/Kawi/issues
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Wikipedia (indonesio): https://huggingface.co/datasets/wikimedia/wikipedia
- StarCoderData (The Stack v2): https://huggingface.co/datasets/bigcode/starcoderdata
- Paper de gobernanza de BigCode (opt-out y atribución): https://arxiv.org/abs/2312.03872
- Demo del autor: http://aryaseptian.my.id (ejecuta Kawi-100M-Instruct, no este checkpoint)
