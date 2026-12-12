# myalla/myT-LLM-162M-Wiki

## Resumen

myT-LLM-162M-Wiki es un modelo de lenguaje de tipo decoder-only de 162 millones de parametros desarrollado por Mahanth Yalla (myalla) en el marco del proyecto myT-LLM, orientado al diseno, ablacion y preentrenamiento de modelos fundacionales desde cero. Se trata de un checkpoint de escalado sobre un unico corpus (Wikipedia) dentro de la familia myT-LLM-small, con 12 capas, dimension oculta de 768 y atencion GQA con RoPE. El modelo se entrena con 6.200 millones de tokens y una ventana de contexto de 1024 tokens.

El modelo resuelve el problema de disponer de una linea base reproducible y de bajo coste para estudiar el escalado de corpus y arquitectura en modelos pequenos, con codigo de arquitectura y tokenizador incluidos en el propio repositorio. Es relevante para investigadores que quieran replicar experimentos de preentrenamiento sin depender de pesos propietarios, ya que toda la implementacion es PyTorch pura y la licencia es MIT.

El checkpoint forma parte de una coleccion mas amplia (myT-LLM) que incluye variantes de mayor tamano (390M) con resultados de benchmarks publicados. Este checkpoint concreto de 162M se presenta como un paso intermedio de escalado sobre Wikipedia, en ingles, con enfasis en la reproducibilidad y en la documentacion tecnica (informe PDF y repositorio GitHub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y RoPE |
| Parametros totales | 162,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`), bfloat16 |
| Capas | 12 |
| Dimension oculta | 768 |
| Dimension FFN | 2304 (SwiGLU fusionado) |
| Cabezas de atencion (Q/KV) | 12 / 6 (GQA) |
| Vocabulario | 100352 (`cl100k_maha` BPE) |
| Tokens de entrenamiento | 6,2 B |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con 12 capas, dimension oculta de 768 y FFN de 2304 con SwiGLU fusionado. Usa atencion multi-cabeza con query/key-value de 12/6 (GQA) y codificacion posicional rotatoria (RoPE). El tokenizador es un BPE propio denominado `cl100k_maha` con un vocabulario de 100352 entradas, lo que sugiere una adaptacion del esquema cl100k. El modelo se entrena en bfloat16 sobre 6.200 millones de tokens, lo que supone una ratio de aproximadamente 38 tokens por parametro, alineado con practicas de escalado tipo Chinchilla para modelos pequenos.

El entrenamiento se realiza desde cero (`from-scratch`) sobre un unico corpus (Wikipedia en ingles, segun el sufijo `-Wiki` del checkpoint). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores; se trata de un checkpoint de preentrenamiento. Tampoco se detalla la composicion exacta del dataset mas alla de la referencia a Wikipedia. La innovacion principal es la reproducibilidad: el repositorio incluye `architecture.py` y `tokenizer.py` para cargar el modelo sin dependencias de frameworks de terceros, y el proyecto publica un informe tecnico con ablaciones de la familia completa.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (temperatura, top-k, top-p y penalizacion por repeticion configurables).
- Modelado de lenguaje y continuacion de texto sobre dominio enciclopedico (Wikipedia).
- Razonamiento basico y respuesta a preguntas de sentido comun a nivel de modelo pequeno (ver benchmarks de la familia 390M como referencia orientativa).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- El modelo expone una funcion `generate` propia con parametros de muestreo, integrada en el codigo de arquitectura del repositorio.

## Casos de uso

- Investigacion en escalado de corpus: sirve como punto de comparacion reproducible para estudiar el efecto del volumen y composicion de datos en modelos de 162M, cargando el checkpoint con el codigo incluido en el repo y evaluando con `lm-evaluation-harness`.
- Educacion y docencia: al incluir arquitectura y tokenizador en PyTorch puro, es adecuado para explicar el funcionamiento interno de un transformer decoder-only y experimentar con modificaciones sin dependencias externas.
- Generacion de texto enciclopedico de bajo coste: continuacion de articulos o resumenes sobre temas de Wikipedia en ingles, aprovechando que el corpus de entrenamiento es de ese dominio.
- Prototipado rapido en GPU de consumo: con 162M de parametros en bfloat16 (aproximadamente 0,3 GB de pesos), cabe en cualquier GPU consumer moderna y permite iterar en local.
- Baseline para ablaciones de arquitectura: sirve como referencia para comparar variantes de atencion (GQA vs MHA), posicional (RoPE vs alternativas) o activacion (SwiGLU) en la misma escala.
- Fine-tuning ligero sobre dominio especifico: al ser un modelo pequeno con licencia MIT, se puede ajustar para tareas de clasificacion o generacion acotadas en ingles con recursos limitados.
- Evaluacion de tecnicas de tokenizacion: el vocabulario `cl100k_maha` de 100352 entradas permite estudiar el impacto del tokenizador en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para el checkpoint myT-LLM-162M-Wiki en la informacion disponible. La model card incluye una tabla comparativa de la familia myT-LLM-390M (no de este checkpoint), que se reproduce a continuacion como referencia orientativa del ecosistema del proyecto:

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

Los datos corresponden a evaluacion local en una RTX 4060 en bf16 con `lm-evaluation-harness` v0.4.13, segun la model card. No deben interpretarse como resultados del checkpoint de 162M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos en bfloat16, mas overhead de activaciones y cache KV para contexto de 1024 tokens; en la practica cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o superior, p. ej. RTX 3060/4060/4090, A100, H100). Tambien puede ejecutarse en fp16 o fp32 en GPUs mas antiguas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: el repositorio proporciona carga directa en PyTorch con `architecture.py` y `tokenizer.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad | Notas |
|---|---:|---:|---:|---|---|---|
| myT-LLM-162M-Wiki | 162M | 1024 | 6,2B | MIT | Hugging Face (repo propio) | Checkpoint de investigacion, codigo incluido |
| GPT-2 | 124M | 1024 | ~40GB | MIT | Hugging Face | Referencia historica, ampliamente soportado |
| Cerebras-GPT-256M | 256M | 2048 | 5,1B | Apache 2.0 | Hugging Face | Entrenado con receta Chinchilla |
| Pythia-410M | 405M | 2048 | 10,5B | Apache 2.0 | Hugging Face | Suite de investigacion con checkpoints intermedios |

La comparativa se limita a modelos de escala similar; no se dispone de resultados de benchmarks del checkpoint de 162M para contrastar rendimiento directamente. La principal ventaja diferencial de myT-LLM-162M-Wiki es la inclusion del codigo de arquitectura y tokenizador en el repositorio, junto con una licencia MIT permisiva.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Corpus de entrenamiento limitado a Wikipedia, lo que sesga el estilo y el conocimiento hacia el dominio enciclopedico y reduce el rendimiento en otros registros.
- Ventana de contexto de solo 1024 tokens, insuficiente para tareas de contexto largo.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, propio de un modelo de 162M sin alineacion posterior.
- No se documenta alineacion (RLHF/DPO), por lo que puede producir contenido sesgado o inapropiado sin filtros adicionales.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento.
- El checkpoint esta pensado para investigacion y experimentacion; no se recomienda su uso en produccion orientada a usuario final sin evaluacion adicional.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Wiki
- Coleccion myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe tecnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Perfil del autor: https://mahanthyalla.in
