# KawiLM/kawi-20m-ckpt-a0

## Resumen

Kawi 20M (checkpoint a0) es un modelo de lenguaje decoder-only de 21,7 millones de parámetros desarrollado por KawiLM, un proyecto independiente que entrena modelos desde cero sin pesos preentrenados, sin destilación y sin APIs de terceros. Se trata de un checkpoint de ablación (etiquetado a0, línea base del experimento F2) de un modelo bilingüe inglés-indonesio con arquitectura estilo Llama, pensado como base para estudiar el efecto de distintas mezclas de datos y configuraciones de entrenamiento a pequeña escala.

El modelo emplea una arquitectura transformer decoder-only con RMSNorm, RoPE, SwiGLU, atención con consultas agrupadas (GQA) y embeddings atados, junto con un tokenizador BPE propio de 32k vocabulario entrenado sobre el corpus del proyecto. Se ha entrenado con 3.300 millones de tokens sobre una mezcla por defecto que combina Python (0,18), código (0,20), git (0,07), texto técnico (0,15), inglés (0,25) e indonesio (0,15).

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para experimentos de ablación y como ejemplo de pipeline completo de entrenamiento desde cero (tokenizador, corpus, checkpoints, evaluación) publicado de forma abierta. No es un modelo apto para tareas de instrucción o producción: al ser un modelo base de escala mínima, continúa texto en lugar de responder preguntas y su fiabilidad factual es muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 21,7 M (21.700.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; checkpoints en formato PyTorch) |
| Idiomas soportados | inglés (en), indonesio (id) |
| Licencia | other (licencia no estándar; consultar términos del autor) |
| Formato de pesos | numpy fp16 (`weights_fp16.npz`), checkpoints PyTorch (`best.pt`, `ckpt.pt`), config en formato Llama de HF |

## Arquitectura y entrenamiento

El modelo sigue el diseño de un transformer decoder-only tipo Llama con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU, atención con consultas agrupadas (GQA) y embeddings de entrada y salida atados. Incorpora un tokenizador BPE propio de 32.000 tokens entrenado sobre el corpus del proyecto (publicado aparte como KawiLM/kawi-tokenizer), con una fertilidad medida de 0,2983 en Python y sin tokens especiales.

El entrenamiento se realizó íntegramente desde cero sobre el corpus KawiLM/kawi-corpus (11.729.405.914 tokens, 12 shards, con filtros de calidad por fuente). Este checkpoint concreto (a0) corresponde a la línea base del experimento de ablación F2: 3.300 millones de tokens vistos con la mezcla por defecto (py 0,18 / code 0,20 / git 0,07 / tech 0,15 / en 0,25 / id 0,15). No se menciona en la información disponible el uso de RLHF, DPO ni SFT; el autor indica explícitamente que es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación: el modelo completa secuencias, no mantiene diálogo ni responde instrucciones.
- Modelado de código y Python: la mezcla de entrenamiento incluye un 20 % de código y un 18 % de Python, lo que se refleja en una perplejidad (bpb) notablemente menor en esas fuentes.
- Modelado de contenido técnico y repositorios git: incluye fuentes específicas de texto técnico (15 %) y git (7 %).
- Bilingüe inglés-indonesio: entrenado con un 25 % de inglés y un 15 % de indonesio.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No dispone de ajuste por instrucciones (no es un modelo instruct).

## Casos de uso

- Referencia de ablación en investigación: sirve como línea base (a0) para comparar el efecto de cambios en la mezcla de datos, el tokenizador o la arquitectura dentro del proyecto Kawi; su valor es la reproducibilidad, no el rendimiento.
- Estudio de tokenizadores BPE de bajo recurso: permite analizar cómo un tokenizador de 32k entrenado sobre un corpus bilingüe y técnico afecta a la fertilidad y a la pérdida por fuente (bpb de código 0,8238 frente a inglés 1,3478).
- Evaluación de pipelines de entrenamiento desde cero: el repositorio incluye checkpoints, logs y artefactos de evaluación (`eval.json`, `log.jsonl`, `summary.json`), útiles para validar infraestructura de entrenamiento a pequeña escala.
- Docencia y divulgación: un modelo de 21,7 M de parámetros cabe en cualquier equipo y permite ilustrar el ciclo completo (corpus, tokenizador, entrenamiento, evaluación) sin coste de GPU significativo.
- Pruebas de despliegue ligero: los pesos en numpy fp16 (`weights_fp16.npz`) permiten ejecutar inferencia sin framework de deep learning, útil para validar servidores de demo minimalistas.
- Investigación sobre contaminación y calidad de datos: las métricas por fuente permiten estudiar cómo afectan los filtros de calidad del corpus a la pérdida en cada dominio.
- Generación de texto exploratoria en inglés e indonesio: únicamente como ejercicio de continuación de texto, sin expectativa de coherencia factual.

## Benchmarks y rendimiento

Resultados medidos publicados por el autor (2026-12-06):

| Metrica | Valor |
|---|---|
| Val loss | 2,9755 |
| BPB global | 1,1283 |
| BPB indonesio | 1,2767 |
| BPB inglés | 1,3478 |
| BPB código | 0,8238 |
| BPB git | 1,0064 |
| HumanEval pass@1 | 0,0 |
| MBPP pass@1 | 0,0 |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, etc.) en la información disponible. Los 0,0 en HumanEval y MBPP son los esperados para un modelo base de este tamaño sin SFT, según indica el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (21,7 M de parámetros ≈ 43 MB de pesos), con overhead mínimo de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: la model card menciona pesos numpy fp16 para un servidor de demo propio; al tener `config.json` en formato Llama de HF, es compatible con `transformers` y potencialmente con llama.cpp/Ollama si se convierte a GGUF (no confirmado en la información disponible). No se menciona soporte verificado de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; a este tamaño se espera latencia de milisegundos en CPU y GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kawi 20M (a0) | 21,7 M | no disponible | en, id | other | Base, desde cero, sin SFT |
| SmolLM-135M | 135 M | 2k-8k (según versión) | en (principalmente) | Apache 2.0 | Base/instruct, más capacidad |
| TinyLlama-1.1B | 1,1 B | 2k-32k (según versión) | en (principalmente) | Apache 2.0 | Base/instruct, mucho mayor |
| Qwen2.5-0.5B | 0,49 B | 32k | multilingüe | Apache 2.0 | Base/instruct, mayor cobertura |

La comparación es desigual por escala: Kawi 20M es entre 6 y 50 veces menor que las alternativas habituales de la categoría "modelos pequeños". Su interés no es competitivo sino metodológico (entrenamiento desde cero, bilingüe en/id, artefactos de ablación publicados). No se dispone de benchmarks comparables publicados para Kawi 20M frente a estos modelos.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde preguntas, solo continúa texto.
- Fiabilidad factual muy baja, con alta propensión a generar contenido incoherente o inventado; el propio autor lo advierte.
- Rendimiento nulo en tareas de código evaluadas (HumanEval y MBPP pass@1 = 0,0).
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Cobertura lingüística limitada a inglés e indonesio; no se ha evaluado en castellano ni en otros idiomas.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Licencia "other": es imprescindible revisar los términos del autor antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- No apto para producción: sin SFT, sin alineación y sin garantías de calidad.
- El repositorio incluye checkpoints de entrenamiento sin procesar (`best.pt`, `ckpt.pt`); su uso requiere conocer el pipeline del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-20m-ckpt-a0
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Corpus de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Repositorio del pipeline: https://github.com/aryasep-a/kawi
- Demo en vivo: https://aryaseptian.my.id
