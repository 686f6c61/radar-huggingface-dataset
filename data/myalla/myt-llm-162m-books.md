# myalla/myT-LLM-162M-Books

## Resumen

myT-LLM-162M-Books es un checkpoint de 162 millones de parametros de la familia myT-LLM-small, desarrollado por Mahanth Yalla (IISc Bengaluru) como parte de un proyecto de preentrenamiento de modelos decoder-only desde cero. El modelo emplea una arquitectura transformer decoder-only de 12 capas con dimension oculta de 768, atencion con GQA (12 cabezas de consulta y 6 de clave/valor) y RoPE, con una ventana de contexto de 1024 tokens.

Se trata de un checkpoint especializado en corpus de libros, entrenado sobre 3.5B tokens, con vocabulario BPE de 100.352 tokens (`cl100k_maha`) y pesos en `bfloat16`. Su relevancia reside en ser un ejemplo reproducible y documentado de entrenamiento desde cero a escala pequena, con informes tecnicos publicos, ablaciones y benchmarks abiertos, util para investigacion educativa y experimentacion con modelos compactos.

La licencia MIT y el formato de pesos PyTorch (`model.pt`) lo hacen accesible para uso academico y comercial, aunque su tamano y contexto lo limitan a tareas ligeras y textos cortos en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, d=768, FFN 2304 con SwiGLU fusionado, GQA 12/6, RoPE) |
| Parametros totales | 162,0M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt` + `model_config.pt`), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimension oculta de 768 y capa feed-forward de 2304 con SwiGLU fusionado. La atencion usa Grouped Query Attention con 12 cabezas de consulta y 6 de clave/valor, mas codificacion posicional rotatoria (RoPE). El vocabulario es un BPE de 100.352 tokens denominado `cl100k_maha`. Los pesos se distribuyen en `bfloat16`.

El entrenamiento se realizo desde cero sobre 3.5B tokens de un corpus de libros en ingles, segun indica el nombre del checkpoint. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El proyecto publica un informe tecnico con ablaciones y curvas de hitos, lo que sugiere un enfoque experimental y reproducible.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts cortos (hasta 1024 tokens de contexto).
- Razonamiento basico y continuacion de texto de estilo literario o expositivo, condicionado por el corpus de libros.
- Generacion de codigo y matematicas: no documentada de forma especifica; el modelo no esta orientado a estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no se documentan modo de razonamiento, vision ni audio.

## Casos de uso

- Experimentacion educativa en preentrenamiento: el modelo sirve como referencia reproducible para estudiar el efecto de hiperparametros, ablaciones de arquitectura y curvas de aprendizaje en modelos de ~160M de parametros.
- Generacion de texto literario corto: puede continuar fragmentos de prosa o parrafos en ingles gracias a su entrenamiento sobre corpus de libros, adecuado para demos y prototipos.
- Investigacion sobre tokenizacion BPE: el vocabulario `cl100k_maha` de 100.352 tokens permite estudiar el impacto del tokenizador en modelos pequenos.
- Benchmarking local en GPU de consumo: con 162M de parametros en bfloat16 cabe en GPUs como RTX 4060, lo que facilita su uso en laboratorios con recursos limitados.
- Docencia y talleres de LLM: su codigo PyTorch autocontenido (`architecture.py`, `tokenizer.py`) y licencia MIT lo hacen apropiado para ensenar el ciclo completo de carga, inferencia y evaluacion.
- Base para fine-tuning ligero: al ser un checkpoint pequeno con licencia permisiva, puede servir como punto de partida para ajustes especificos en dominios acotados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparativa zero-shot de la familia `myT-LLM-390M` evaluada con `lm-evaluation-harness` v0.4.13 en una RTX 4060, pero los valores numericos no aparecen en la informacion proporcionada; se remite a `BENCHMARKS.md` y al informe tecnico del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,33 GB solo para pesos, mas overhead de activaciones y cache KV para contexto de 1024 tokens; en la practica, menos de 2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor evalua en una RTX 4060.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU con PyTorch.
- Opciones de despliegue: el modelo se distribuye como codigo PyTorch propio (`architecture.py`, `tokenizer.py`), no como GGUF ni con integracion nativa en vLLM, llama.cpp, Ollama o TGI. El despliegue documentado es mediante `snapshot_download` y carga manual en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myT-LLM-162M-Books | 162M | 1024 | en | MIT | Hugging Face, PyTorch |
| GPT-2 small | 124M | 1024 | en | MIT | Hugging Face, multiples formatos |
| GPT-2 medium | 355M | 1024 | en | MIT | Hugging Face, multiples formatos |
| SmolLM-135M | 135M | 2048 | en | Apache 2.0 | Hugging Face, GGUF, vLLM |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de resultados de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Entrenado solo en ingles; no se garantiza calidad en otros idiomas.
- Ventana de contexto de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado con 3.5B tokens, muy por debajo de los regimenes de entrenamiento de modelos comparables modernos; se esperan tasas altas de alucinacion y baja fidelidad factual.
- No se documentan procesos de alineacion (RLHF, DPO) ni filtrado de seguridad; el modelo puede generar contenido sesgado o inapropiado.
- No soporta tool calling, agentes ni modos de razonamiento estructurado.
- El despliegue requiere cargar codigo Python propio del repositorio, lo que anade superficie de riesgo y complejidad frente a formatos estandar como GGUF o safetensors.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Books
- Web del proyecto: https://mahanthyalla.in/myt-LLM/
- Coleccion en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Benchmarks: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Perfil del autor: https://mahanthyalla.in
