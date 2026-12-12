# myalla/myT-LLM-390M-v3-web

## Resumen

myT-LLM-390M-v3-web es un modelo de lenguaje decoder-only de 392,2 millones de parametros entrenado desde cero (from-scratch) por Mahanth Yalla (M.Tech en IA, IISc Bengaluru) bajo el identificador de autor `myalla`. Forma parte de la familia myT-LLM, una serie de modelos pequenos orientados a experimentacion controlada y ablaciones arquitectonicas, no a competicion por rendimiento absoluto. Esta version concreta (v3-web) se entrena sobre una mezcla de datos web y se presenta como un ejemplo de escalado monotonico suave dentro de la familia.

El modelo emplea una arquitectura transformer decoder-only con 24 capas, dimension oculta de 1024, FFN fusionada SwiGLU de 3072 y atencion con GQA (16 cabezas de query, 4 de key/value) mas RoPE. El vocabulario es de 100.352 tokens (`cl100k_maha` BPE) y la longitud de contexto es de 2048 tokens. Se entrena durante 10,3 mil millones de tokens en precision bfloat16.

Su relevancia es principalmente educativa y de investigacion: ofrece un punto de referencia reproducible y de bajo coste para estudiar el efecto de cambios de mezcla de datos y arquitectura en modelos de menos de 500M de parametros, con licencia MIT y pesos en PyTorch que se pueden cargar en una GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA + RoPE, FFN SwiGLU fusionada) |
| Parametros totales | 392,2M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`), bfloat16; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con dimension oculta de 1024 y dimension FFN de 3072 mediante SwiGLU fusionada. La atencion usa 16 cabezas de query y 4 de key/value (GQA), con RoPE para codificacion posicional. El vocabulario de 100.352 tokens se construye con un tokenizador BPE propio denominado `cl100k_maha`. El checkpoint se distribuye como un `state_dict` de PyTorch en bfloat16 junto con un fichero de configuracion (`model_config.pt`) y codigo de arquitectura y tokenizador incluidos en el repositorio, de modo que la carga se hace con `torch.load` y `DecoderOnlyTransformer(**cfg)`.

El entrenamiento cubre 10,3 mil millones de tokens sobre una mezcla de datos web (de ahi el sufijo `v3-web`). La model card no detalla la composicion exacta del dataset, el numero de pasos, el hardware de entrenamiento ni si se aplicaron fases de RLHF, DPO o SFT posteriores; esa informacion no esta disponible en la documentacion publicada. La innovacion declarada por el autor es el "escalado monotonico suave" dentro de la familia v1/v2/v3, es decir, la caracterizacion del comportamiento de las metricas al variar la mezcla de datos, no una tecnica de atencion o decodificacion novedosa.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (temperatura, top-k, top-p) y penalizacion por repeticion.
- Razonamiento basico de sentido comun y comprension lectora a nivel de modelo pequeno (ver benchmarks).
- Completado de texto y continuacion de prompts cortos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Experimentacion academica y ablaciones: sirve como linea base reproducible de menos de 400M de parametros para estudiar el efecto de cambios en la mezcla de datos (v1 frente a v2 frente a v3-web) manteniendo arquitectura y presupuesto de tokens constantes.
- Prototipado rapido en local: al caber en una GPU consumer y cargarse en bfloat16, permite validar pipelines de generacion de texto en una RTX 4060 o similar antes de escalar a modelos mayores.
- Generacion de texto de relleno y aumentacion de datos: util para producir continuaciones sinteticas de prompts en ingles en tareas de preprocesamiento o pruebas de sistemas.
- Educacion y docencia: el repositorio incluye arquitectura y tokenizador, lo que facilita explicar el funcionamiento interno de un transformer decoder-only desde el codigo.
- Evaluacion de harness: sirve como sujeto de prueba para configurar `lm-evaluation-harness` y comparar metricas zero-shot en modelos pequenos.
- Investigacion sobre eficiencia: punto de partida para estudiar tecnicas de cuantizacion o destilacion sobre un modelo de 392M con licencia permisiva MIT.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card, evaluados localmente en una RTX 4060 en bfloat16 con `lm-evaluation-harness` v0.4.13:

| Modelo | Parametros | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10,3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| myT-LLM-390M-v2 | 392M | 10,3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10,3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11,8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M (step5000) | 405M | 10,5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5,1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 392,2M de parametros ocupan aproximadamente 0,8 GB de pesos; con activaciones y cache KV para contexto de 2048 tokens, el uso real se situa en torno a 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El autor reporta evaluacion en una RTX 4060.
- Cabe en GPU consumer: si, en RTX 3060/4060, RTX 4090, Apple Silicon con suficiente memoria unificada y GPUs de datacenter (A100, H100) sin problema.
- Opciones de despliegue: el repositorio publica codigo PyTorch propio (`architecture.py`, `tokenizer.py`) y no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. El despliegue previsto es mediante `torch.load` y `model.generate`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg5 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| myT-LLM-390M-v3-web | 392M | 2048 | 40,9 | MIT | Hugging Face (repo propio) |
| Pythia-410M | 405M | 2048 | 40,4 | Apache 2.0 | Hugging Face, EleutherAI |
| Cerebras-GPT-590M | 590M | 2048 | 42,0 | Apache 2.0 | Hugging Face, Cerebras |
| GPT-2 | 124M | 1024 | 41,6 | MIT | Hugging Face, OpenAI |

## Limitaciones y advertencias

- Modelo de 392M de parametros: el rendimiento en tareas de razonamiento, matematicas y codigo es muy limitado y no comparable con modelos de varios miles de millones de parametros.
- Riesgo elevado de alucinacion y de generar texto incoherente en prompts largos o complejos, especialmente mas alla de la ventana de 2048 tokens.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Sesgos: al entrenarse sobre mezcla web, puede reproducir sesgos presentes en esos datos; la model card no documenta analisis de sesgo ni filtrado.
- Licencia MIT permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; la calidad del modelo no esta validada para produccion.
- No se publican pesos en safetensors ni GGUF, lo que dificulta el despliegue con herramientas estandar; la carga requiere el codigo propio del repositorio.
- Sin datos sobre fases de alineacion (RLHF/DPO), por lo que el modelo no esta optimizado para seguir instrucciones ni para conversacion.
- Fecha de creacion del repositorio en 2026; verificar la vigencia del checkpoint y de los enlaces antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v3-web
- Coleccion myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Sitio del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Autor: https://mahanthyalla.in
