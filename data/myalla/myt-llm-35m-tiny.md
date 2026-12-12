# myalla/myT-LLM-35M-Tiny

## Resumen

myT-LLM-35M-Tiny es un modelo de lenguaje decoder-only de 35,1 millones de parametros entrenado desde cero por Mahanth Yalla (IISc Bengaluru) bajo el proyecto myT-LLM. Se presenta como un modelo ultra-ligero orientado a experimentacion, ablaciones y validacion de pipelines de pre-entrenamiento en hardware de una sola GPU (en concreto, una AMD MI300X), alcanzando un throughput declarado de 474K tokens por segundo durante el entrenamiento. Forma parte de una familia mayor (myT-LLM) que incluye variantes de 390M.

La arquitectura es un transformer decoder-only con 12 capas, dimension oculta de 256, FFN de 768 con SwiGLU fusionado, atencion con GQA (8 cabezas de query, 4 de key/value) y RoPE. La longitud de contexto es de 512 tokens y el vocabulario es de 100.352 entradas mediante un tokenizador BPE propio denominado `cl100k_maha`. Se entrena en bfloat16 sobre 6.5B tokens.

Su relevancia es fundamentalmente educativa y de investigacion: permite reproducir y auditar el ciclo completo de pre-entrenamiento de un LLM con coste minimo, sirve como banco de pruebas para tecnicas de tokenizacion, GQA o SwiGLU, y puede ejecutarse en cualquier GPU consumer. No esta pensado para tareas de produccion ni para razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA + RoPE, SwiGLU fusionado) |
| Parametros totales | 35,1M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`); no se publican safetensors ni GGUF |
| Capas | 12 |
| Dimension oculta | 256 |
| Dimension FFN | 768 |
| Cabezas de atencion (Q/KV) | 8 / 4 |
| Vocabulario | 100.352 (`cl100k_maha` BPE) |
| Precision de entrenamiento | bfloat16 |
| Tokens de entrenamiento | 6.5B |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 12 capas con dimension oculta 256 y FFN de 768 con SwiGLU fusionado. La atencion usa Grouped-Query Attention con 8 cabezas de query y 4 de key/value, junto con embeddings rotatorios (RoPE). El vocabulario de 100.352 entradas corresponde a un tokenizador BPE propio (`cl100k_maha`), presumiblemente derivado de la familia cl100k.

El pre-entrenamiento se realizo desde cero sobre 6.5B tokens en bfloat16, con un throughput declarado de 474K tokens/s en una unica AMD MI300X. La model card no detalla la composicion del dataset, la mezcla de datos, ni si hubo fases de RLHF, DPO o SFT posteriores; tampoco documenta innovaciones como decodificacion especulativa o atencion lineal. El proyecto incluye un informe tecnico con ablaciones de la familia myT-LLM, pero los resultados publicados corresponden a la variante de 390M, no a este modelo de 35M.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts cortos (contexto maximo de 512 tokens).
- Razonamiento basico y continuacion de texto; el modelo es demasiado pequeno para razonamiento multi-paso fiable.
- Generacion de codigo muy limitada; no se documenta calidad en tareas de programacion.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni planificacion multi-paso.
- Multilingue: solo ingles declarado; no se garantiza comportamiento en castellano ni otros idiomas.
- Sin modo de razonamiento explicito (no se mencionan etiquetas think), sin vision ni audio.
- Parametros de muestreo expuestos en `generate` (temperatura, top-k, top-p, repetition penalty).

## Casos de uso

- Docencia y formacion en LLMs: permite recorrer el ciclo completo de pre-entrenamiento, tokenizacion y evaluacion con un coste de computo minimo, ideal para cursos y talleres.
- Ablaciones de arquitectura: sirve como base para comparar variantes de GQA, SwiGLU, RoPE o tokenizadores sin incurrir en costes de GPU significativos.
- Pruebas de pipelines de inferencia: util para validar integraciones con `lm-evaluation-harness`, scripts de generacion o frameworks propios antes de escalar a modelos mayores.
- Generacion de texto creativo corto y prototipos: continuaciones de frases, slogans o textos breves en ingles donde la coherencia a 512 tokens sea suficiente.
- Benchmarking de hardware y cuantizacion: al caber en cualquier GPU consumer, permite medir latencia y throughput de distintas tecnicas de optimizacion.
- Investigacion sobre tokenizadores: el vocabulario `cl100k_maha` de 100.352 entradas permite estudiar el impacto del tokenizador en modelos pequenos.
- Reproducibilidad cientifica: el codigo y los pesos estan publicados con licencia MIT, lo que facilita replicar experimentos y auditar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para myT-LLM-35M-Tiny en la informacion disponible. La model card incluye una tabla comparativa de la familia myT-LLM-390M (no de este modelo), que se reproduce a continuacion como referencia del ecosistema del proyecto:

| Modelo | Parametros | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10.3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| myT-LLM-390M-v2 | 392M | 10.3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10.3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11.8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M | 405M | 10.5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5.1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 MB en bfloat16 (35,1M parametros x 2 bytes) mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia puntual; el autor reporta entrenamiento en una AMD MI300X.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU con PyTorch.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`model.pt`) con codigo de arquitectura y tokenizador incluidos en el repositorio; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no se publican cifras de inferencia; el dato de 474K tokens/s corresponde al entrenamiento en MI300X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Formato | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| myT-LLM-35M-Tiny | 35,1M | 512 | 6.5B | MIT | PyTorch | Hugging Face |
| GPT-2 (small) | 124M | 1024 | ~40GB | MIT | PyTorch, TF, GGUF | Hugging Face, muy extendido |
| Cerebras-GPT-111M | 111M | 2048 | 3B | Apache 2.0 | PyTorch | Hugging Face |
| Pythia-70M | 70M | 2048 | 300B (v0) | Apache 2.0 | PyTorch, safetensors | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad, ya que no hay benchmarks publicados para myT-LLM-35M-Tiny. Frente a GPT-2 small, Cerebras-GPT-111M y Pythia-70M, el modelo de myalla ofrece menor contexto (512 frente a 1024-2048) y un ecosistema mucho mas reducido, pero una licencia MIT permisiva y un coste computacional minimo.

## Limitaciones y advertencias

- Modelo muy pequeno (35M) con capacidad de razonamiento limitada; propenso a incoherencias y a perder el hilo en conversaciones multi-turno.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos o dialogos extensos.
- Entrenado unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto; no debe usarse como fuente de verdad.
- No se documentan sesgos especificos, pero al ser un modelo pre-entrenado en datos web (presumiblemente) hereda sesgos de esos corpus.
- No hay informacion sobre la composicion del dataset de entrenamiento ni sobre filtros de seguridad.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- No se publican pesos en safetensors ni GGUF; la integracion requiere cargar el checkpoint PyTorch con el codigo del repositorio.
- La licencia MIT permite uso comercial, pero el modelo no esta validado para produccion; cualquier despliegue real exige evaluacion adicional y filtros de seguridad.
- El modelo fue creado en diciembre de 2026 segun los metadatos del repositorio; verificar la coherencia temporal de los enlaces y del informe tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-35M-Tiny
- Coleccion myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Web del autor: https://mahanthyalla.in
