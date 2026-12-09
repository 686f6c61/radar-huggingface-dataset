# KawiLM/kawi-20m-ckpt-a0

## Resumen

Kawi 20M es un modelo de lenguaje decoder-only de tipo Llama, con 21,7 millones de parametros, desarrollado por KawiLM (proyecto de Arya Septian) y entrenado integramente desde cero, sin pesos preentrenados ni destilacion. Emplea los componentes clasicos de la familia Llama: RMSNorm, RoPE, SwiGLU, atencion con query grouping (GQA) y embeddings atados. El checkpoint publicado, `kawi-20m-ckpt-a0`, es la linea base de una serie de ablaciones (denominada F2) y constituye un modelo base sin ajuste fino supervisado.

El modelo se entrena sobre el corpus propio KawiLM/kawi-corpus (11.700 millones de tokens en 12 shards) con una mezcla de datos que combina Python, codigo, repositorios Git, contenido tecnico, ingles e indonesio. En esta ejecucion concreta ha visto 3.300 millones de tokens. Su relevancia es fundamentalmente metodologica: documenta de forma reproducible el pipeline completo (tokenizador BPE de 32k desde cero, corpus filtrado, entrenamiento en 2x Tesla T4 de Kaggle con DDP y fp16) y sirve como referencia para estudiar el comportamiento de modelos de escala muy reducida.

Con una ventana de contexto de solo 1024 tokens y un tamano de 20M de parametros, no esta pensado para uso en produccion ni para tareas de razonamiento o codigo funcional: en HumanEval y MBPP el pass@1 es 0,0, tal y como el autor anticipa para esta escala. Su valor esta en la investigacion, la docencia y la reproducibilidad de experimentos de scaling y mezcla de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA 6 cabezas / 2 kv, embeddings atados) |
| Parametros totales | 21,7 M (clase 20M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights_fp16.npz` (numpy plano fp16), `best.pt` / `ckpt.pt` (checkpoints de entrenamiento), `config.json` en formato Llama de HF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica adaptada a escala reducida: 21,7 M de parametros con RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU, atencion con GQA de 6 cabezas de consulta y 2 de clave/valor, y embeddings de entrada y salida atados. El tokenizador es un BPE de 32k vocabulario entrenado desde cero sobre el corpus propio (publicado como KawiLM/kawi-tokenizer), con cero tokens especiales y una fertilidad de 0,2983 en Python.

El entrenamiento se realizo en 2x Tesla T4 (Kaggle) con DDP y autocast fp16, optimizador AdamW, learning rate coseno de 1,0e-3 a 1,0e-4 y 200 pasos de warmup. Esta ejecucion (a0, linea base de la ablacion F2) proceso 786 M de tokens, mientras que el total acumulado del checkpoint asciende a 3.300 M. La mezcla de datos por defecto es: Python 0,18, codigo 0,20, Git 0,07, tecnico 0,15, ingles 0,25 e indonesio 0,15. No se documenta RLHF, DPO ni ninguna fase de ajuste posterior; es un modelo base puro.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruido): completa secuencias, no responde a preguntas.
- Modelado de codigo y repositorios Git: la mezcla de datos incluye Python, codigo generico y contenido de Git, con bpb mas bajo en esas fuentes (code 0,8238, git 1,0064).
- Capacidad multilingue limitada a ingles e indonesio.
- Modelado de lenguaje bilingue en dominios web y enciclopedicos (FineWeb-2, Wikipedia id).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de vision ni audio.
- No hay ajuste por instrucciones ni plantilla de chat documentada.

## Casos de uso

- Investigacion de scaling laws a escala minima: permite medir la relacion entre tokens vistos, perdida de validacion y bpb por fuente con un presupuesto de calculo muy bajo (2x T4), sirviendo de punto de anclaje en curvas de scaling.
- Experimentos de mezcla de datos (data mixing): al ser la linea base a0 de una serie de ablaciones, se usa como referencia contra la que comparar variaciones de la mezcla py/code/git/tech/en/id.
- Evaluacion de tokenizadores: su tokenizador BPE de 32k desde cero y la metrica de fertilidad en Python permiten comparar decisiones de vocabulario frente a tokenizadores estandar.
- Docencia y divulgacion: un modelo de 20M ejecutable en CPU o en una unica GPU pequena permite ilustrar el pipeline completo (corpus, tokenizacion, entrenamiento, evaluacion) sin infraestructura costosa.
- Generacion de texto de continuacion en ingles e indonesio para pruebas de infraestructura (servidores de inferencia, formatos de pesos, integracion con transformers) antes de escalar a modelos mayores.
- Reproduccion de pipelines: el codigo y los artefactos de evaluacion (eval.json, log.jsonl, summary.json) permiten replicar el entrenamiento y verificar la reproducibilidad de resultados.
- Baseline para comparativas de modelos diminutos: util para contrastar arquitecturas alternativas (por ejemplo, variantes de atencion o normalizacion) a un coste de entrenamiento trivial.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Val loss | 2,9755 |
| Overall bpb | 1,1283 |
| bpb indonesio | 1,2767 |
| bpb ingles | 1,3478 |
| bpb codigo | 0,8238 |
| bpb Git | 1,0064 |
| HumanEval pass@1 | 0,0 |
| MBPP pass@1 | 0,0 |

Los resultados de HumanEval y MBPP son 0,0 tal y como el autor anticipa para esta escala y por tratarse de un modelo base sin SFT. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (21,7 M de parametros ocupan aproximadamente 43 MB de pesos; el repo completo pesa 0,5 GB por incluir checkpoints de entrenamiento).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, T4) es sobredimensionada; el modelo cabe holgadamente en CPU.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: transformers (formato Llama de HF), numpy (el autor ejecuta la demo con pesos fp16 en numpy); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un modelo de 20M, la latencia en CPU es del orden de milisegundos por token, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kawi 20M (a0) | 21,7 M | 1024 | Apache 2.0 | Entrenado desde cero, bilingue en/id, modelo base |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Modelo base de Hugging Face, mayor escala, solo ingles |
| Pythia-70M | 70 M | 2048 | Apache 2.0 | Suite de investigacion de EleutherAI, ingles |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Escala muy superior, no comparable en coste de entrenamiento |

La comparativa es orientativa: no se dispone de benchmarks comunes entre Kawi 20M y estas alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia. Kawi 20M es el unico de la lista con soporte documentado de indonesio y con un pipeline de entrenamiento completamente reproducible en hardware de Kaggle.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue instrucciones; solo continua texto.
- Fiabilidad factica muy debil a esta escala; alta probabilidad de alucinacion en cualquier consulta factual.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Rendimiento nulo en generacion de codigo funcional (HumanEval y MBPP pass@1 = 0,0).
- Cobertura linguistica limitada a ingles e indonesio; no hay evidencia de calidad en castellano.
- Sesgos no evaluados: no se documentan analisis de sesgo, toxicidad o seguridad.
- Restricciones de licencia: los pesos son Apache 2.0, pero el corpus incluye datos con condiciones adicionales (FineWeb-2 y FineWeb-Edu bajo ODC-By 1.0 y terminos de CommonCrawl; Wikipedia id bajo CC BY-SA 4.0; codigo derivado de The Stack v2 bajo Data Sharing Agreement con opt-outs de creadores). La salida casi verbatim de Wikipedia deberia llevar atribucion y las copias cercanas de codigo de entrenamiento no estan permitidas sin cumplimiento de licencia.
- No apto para produccion: su uso previsto es investigacion y docencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-20m-ckpt-a0
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Repositorio del pipeline: https://github.com/aryasep-a/Kawi
- Demo en vivo: https://aryaseptian.my.id
- Paper de gobernanza de BigCode (The Stack v2): https://arxiv.org/abs/2312.03872
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Wikipedia (id): https://huggingface.co/datasets/wikimedia/wikipedia
- StarCoderData (The Stack v2): https://huggingface.co/datasets/bigcode/starcoderdata
