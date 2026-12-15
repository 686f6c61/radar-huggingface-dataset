# myalla/myT-LLM-390M-v3-web

## Resumen

myT-LLM-390M-v3-web es un modelo de lenguaje decoder-only de 392,2 millones de parametros entrenado desde cero por Mahanth Yalla (IISc Bengaluru) dentro del proyecto myT-LLM. Se trata de un transformer denso con 24 capas, dimension oculta de 1024, atencion con GQA (16 cabezas de consulta y 4 de clave/valor) y RoPE, entrenado sobre 10,3 mil millones de tokens de una mezcla web en ingles.

El modelo se presenta como una base preentrenada de escala pequena orientada a investigacion y experimentacion con arquitecturas y recetas de entrenamiento propias. Su relevancia radica en que documenta de forma abierta el diseno, las ablaciones y el proceso de preentrenamiento completo, con una licencia MIT permisiva y artefactos publicados (codigo de arquitectura, tokenizador y pesos en `bfloat16`).

La version v3-web reporta metricas zero-shot de 40,9% en el promedio de cinco tareas (Avg5), 63,7% en PIQA y 1,034 BPB en WikiText-2, evaluadas con `lm-evaluation-harness` v0.4.13 sobre una RTX 4060. El contexto maximo es de 2048 tokens y el vocabulario de 100.352 entradas (`cl100k_maha` BPE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA + RoPE, FFN SwiGLU fusionada) |
| Parametros totales | 392,2 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, state dict) y `model_config.pt`; no se publican safetensors ni GGUF |

Datos adicionales de arquitectura: 24 capas, dimension oculta 1024, dimension FFN 3072, 16 cabezas de consulta y 4 de clave/valor, vocabulario de 100.352 tokens con tokenizador BPE `cl100k_maha`, precision `bfloat16`, 10,3 B tokens de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 24 capas con normalizacion previa, atencion multi-cabeza con GQA (16 cabezas Q y 4 KV, lo que reduce el coste de memoria del KV cache) y embeddings rotatorios (RoPE). La capa feed-forward usa SwiGLU con dimension intermedia de 3072 y proyecciones fusionadas. El vocabulario es de 100.352 tokens mediante un tokenizador BPE propio derivado de `cl100k`.

El preentrenamiento se realizo desde cero sobre 10,3 mil millones de tokens de una mezcla web en ingles, segun indica el autor en la model card y en el informe tecnico. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF, DPO u otras fases de alineamiento posteriores, ni innovaciones como decodificacion especulativa o atencion lineal. La model card menciona "smooth monotonic scaling" como caracteristica del diseno experimental, referida a la curva de escalado observada durante el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 2048 tokens.
- Modelo base preentrenado: no se documenta ajuste por instrucciones ni modo conversacional.
- Razonamiento y conocimiento general de nivel basico, coherente con 392 M de parametros y 10,3 B tokens.
- Generacion de codigo y matematicas: no se reportan benchmarks especificos (HumanEval, GSM8K) en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo "thinking": no disponibles.

## Casos de uso

- Investigacion en escalado y recetas de preentrenamiento: el modelo sirve como punto de partida reproducible para estudiar curvas de escalado, ablaciones de arquitectura (GQA, SwiGLU, RoPE) y efectos de la mezcla de datos, dado que el proyecto publica codigo, configuracion y resultados por checkpoint.
- Prototipado rapido de pipelines de generacion de texto en local: con 392 M de parametros en `bfloat16` cabe en GPUs de consumo y permite iterar sobre prompts y parametros de muestreo (temperatura, top-k, top-p, repetition penalty) sin coste de API.
- Fine-tuning ligero como base para tareas especificas en ingles: al ser un modelo denso pequeno con licencia MIT, es adecuado para ajuste supervisado en clasificacion, resumen o generacion de texto de dominio acotado.
- Educacion y docencia: el codigo de arquitectura (`architecture.py`) y el tokenizador se distribuyen junto a los pesos, lo que permite usarlo como ejemplo practico de implementacion de un transformer decoder-only completo.
- Evaluacion comparativa de tecnicas de inferencia: su tamano permite medir latencia y throughput en GPUs modestas y comparar estrategias de cuantizacion o batching.
- Generacion de texto auxiliar de bajo coste: completado de frases, generacion de descripciones cortas o borradores en ingles donde no se requiere alta calidad ni razonamiento complejo.

## Benchmarks y rendimiento

Resultados zero-shot reportados por el autor, evaluados con `lm-evaluation-harness` v0.4.13 en `bfloat16` sobre una RTX 4060:

| Metrica | Valor |
|---|---|
| Avg5 (promedio de cinco tareas) | 40,9% |
| PIQA | 63,7% |
| WikiText-2 BPB | 1,034 |

No se han publicado en la informacion disponible resultados detallados de MMLU, HellaSwag, ARC, GSM8K o HumanEval, ni comparativas numericas con otros modelos en la model card. El autor remite a `BENCHMARKS.md` y al informe tecnico para metricas por checkpoint y curvas de escalado.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 0,8 GB para pesos (392 M x 2 bytes), mas el KV cache y activaciones; en la practica, menos de 2 GB para contextos de 2048 tokens con batch pequeno.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor evaluo en una RTX 4060.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida; tambien es viable en CPU para inferencia de baja latencia.
- Opciones de despliegue: el quickstart oficial usa PyTorch puro con `snapshot_download` y el codigo de arquitectura incluido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| myT-LLM-390M-v3-web | 392,2 M | 2048 | MIT | Hugging Face, PyTorch | Base preentrenada en ingles, 10,3 B tokens |
| GPT-2 (355M / medium) | 355 M | 1024 | MIT | Hugging Face, multiples formatos | Referencia clasica de escala similar; ampliamente soportado en herramientas |
| Pythia-410M | 410 M | 2048 | Apache 2.0 | Hugging Face, multiples formatos | Suite de investigacion con checkpoints intermedios y datos de entrenamiento publicos |
| SmolLM-360M | 360 M | 2048 | Apache 2.0 | Hugging Face, GGUF, ONNX | Entrenado sobre datos curados; soporte amplio de despliegue |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no se dispone de resultados de benchmarks homogeneos para comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no ha pasado por RLHF ni DPO segun la informacion disponible, por lo que puede generar contenido sesgado, repetitivo o incoherente y no sigue instrucciones de forma fiable.
- Riesgo de alucinacion alto: con 392 M de parametros y 10,3 B tokens de entrenamiento, el conocimiento factual es limitado y las afirmaciones pueden ser incorrectas.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Contexto corto (2048 tokens): no apto para tareas que requieran ventanas largas.
- Licencia MIT: permisiva para uso comercial, pero sin garantias del autor; el modelo se distribuye "tal cual".
- Formato de pesos no estandar: los pesos se publican como `model.pt` de PyTorch y requieren cargar el codigo de arquitectura del repositorio, lo que complica su integracion en servidores de inferencia habituales (vLLM, llama.cpp, TGI).
- Sin datos de cuantizacion ni versiones GGUF: el despliegue en CPU o GPUs con poca memoria exige convertir y cuantizar manualmente.
- Evaluacion limitada: las metricas publicadas (Avg5, PIQA, WikiText-2 BPB) no cubren razonamiento, codigo ni matematicas, por lo que no se puede extrapolar su rendimiento en esas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v3-web
- Coleccion myT-LLM en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Web del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Resultados de benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Web del autor: https://mahanthyalla.in
