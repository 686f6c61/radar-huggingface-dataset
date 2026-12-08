# alignment-decision-lab/robustness-model-bank

## Resumen

Robustness model bank es una coleccion de puntos de control (checkpoints) de GPT-2 medium entrenados con KL-DRO (KL divergence distributionally robust optimisation) sobre dominios especificos de The Pile. Lo desarrolla alignment-decision-lab y no es un modelo generativo de proposito general, sino un banco de modelos disenado para experimentos de seleccion e interpolacion de modelos conscientes del cambio de distribucion (shift-aware), consumido por los scripts `diagnostic_experiment/algorithm_2.py` y `diagnostic_experiment/hierarchical_routing.py`.

Cada checkpoint se entrena sobre un unico dominio (FreeLaw, PubMed Central o ArXiv) con un coeficiente de robustez lambda distinto, que va de 0 a 1. El banco completo previsto son 27 combinaciones para gpt2-medium, de las cuales 23 estan entrenadas; los directorios para gpt2Tiny, gpt2Small, gpt2Large y gpt2Xlarge existen como marcadores de posicion sin checkpoints.

La relevancia practica es acotada: sirve como material de investigacion reproducible para estudiar robustez frente a desplazamientos de dominio y para construir mezclas o enrutados jerarquicos entre modelos. El repositorio ocupa 1364,3 GB, lo que refleja que contiene decenas de checkpoints completos, no un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium), entrenamiento con KL-DRO |
| Parametros totales | 355 millones por checkpoint (arquitectura gpt2-medium) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (heredada de la configuracion de gpt2-medium) |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye tags tflite y onnx, sin detalle de variantes |
| Idiomas soportados | no disponible (los dominios de entrenamiento son mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (tag), ademas de tflite y onnx segun los tags del repo |
| Modelo base | openai-community/gpt2-medium |
| Tamano del repositorio | 1364,3 GB |
| Checkpoints entrenados | 23 de 27 para gpt2-medium; resto de tamanos sin entrenar |
| Coeficientes lambda | 0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1 |
| Dominios | FreeLaw, PubMed Central, ArXiv |

## Arquitectura y entrenamiento

La arquitectura subyacente es GPT-2 medium, un transformer decoder-only denso de 355 millones de parametros con atencion causal completa y contexto de 1024 tokens. Sobre esa base, el proyecto aplica KL-DRO: en lugar de minimizar el riesgo empirico sobre la distribucion de entrenamiento, se optimiza un objetivo robusto que penaliza la divergencia KL entre la distribucion nominal y una distribucion adversaria dentro de un radio controlado por el coeficiente lambda. Un lambda de 0 corresponde al entrenamiento nominal; valores crecientes (hasta 1) endurecen la robustez frente a desplazamientos de dominio.

Cada checkpoint se entrena de forma aislada sobre un unico componente de The Pile. Para FreeLaw y PubMed Central se cubren los valores 0, 0.05, 0.1, 0.2, 0.5, 0.7 y 1 (quedan pendientes 0.3 y 0.4); para ArXiv estan entrenados los nueve valores. La model card documenta con detalle la procedencia de los datos: de los 22 componentes oficiales de The Pile, 18 tienen fuente localizable, 8 mediante espejos exactos (`timaeus/pile-*`) y 10 mediante fuentes proxy o alternativas verificadas. Books3, OpenSubtitles, PhilPapers y NIH ExPorter no tienen fuente disponible. Los tres dominios usados en el banco (FreeLaw, PubMed Central, ArXiv) son Tier 1 o una alternativa cercana verificada. No se documentan fases de RLHF ni DPO, ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva limitada al dominio de entrenamiento de cada checkpoint (texto legal, biomedicina o preprints cientificos).
- Modelado de lenguaje condicionado a dominio con un parametro de robustez ajustable en inferencia mediante seleccion del checkpoint.
- Interpolacion y enrutado jerarquico entre checkpoints: el banco esta pensado para que `hierarchical_routing.py` seleccione o mezcle pesos segun el dominio observado.
- Evaluacion de robustez frente a cambios de distribucion: permite medir la degradacion de perplejidad al pasar de un dominio a otro en funcion de lambda.
- Carga directa con `transformers` mediante `AutoModelForCausalLM.from_pretrained` y el parametro `subfolder`.
- Exportacion a tflite y onnx segun los tags del repositorio.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision ni audio.
- No se documentan capacidades multilingues; los dominios de The Pile empleados son predominantemente en ingles.

## Casos de uso

- Investigacion en robustez distributionally robust: comparar la perplejidad out-of-domain de los checkpoints lambda 0 frente a lambda 0.5 o 1 sobre un dominio no visto, para cuantificar la ganancia real de KL-DRO en modelos de 355 millones de parametros.
- Seleccion de modelo consciente del cambio: usar los checkpoints como banco de candidatos que `algorithm_2.py` evalua y elige en funcion de la distribucion del lote de entrada, replicando el flujo experimental del proyecto.
- Enrutado jerarquico por dominio: alimentar `hierarchical_routing.py` con los checkpoints de FreeLaw, PubMed Central y ArXiv para construir un enrutador que derive consultas legales, biomedicas o cientificas al submodelo correspondiente.
- Analisis de sensibilidad al hiperparametro lambda: barrer los nueve valores disponibles en ArXiv y medir el compromiso entre rendimiento in-domain y robustez out-of-domain, con una curva completa y reproducible.
- Generacion de texto especializado en derecho: el checkpoint FreeLaw puede usarse para completar o resumir texto legal en un entorno controlado, asumiendo la calidad propia de un GPT-2 medium.
- Reproduccion de experimentos academicos: el repositorio incluye la configuracion (`configs/diagnostic/models_bank.yaml`) y los scripts de generacion (`diagnostic_experiment/models_bank.py`), lo que permite regenerar el banco y verificar resultados.
- Punto de partida para fine-tuning: los checkpoints robustos pueden servir como inicializacion para tareas posteriores donde se espere deriva de dominio, en lugar de partir del GPT-2 medium original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 1,4 GB de pesos por checkpoint, mas activaciones y cache KV; en la practica cabe holgadamente en 4-6 GB.
- VRAM en fp16/bf16: alrededor de 0,7 GB de pesos, con un consumo total tipico por debajo de 3 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para un checkpoint individual; A100 o H100 solo tienen sentido para evaluar varios checkpoints en paralelo.
- Cabe en GPU consumer: si, sin problema, al tratarse de un modelo de 355 millones de parametros.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, llama.cpp u Ollama si se convierten los pesos a GGUF, vLLM o TGI para servir un checkpoint concreto con throughput alto.
- Almacenamiento: el repositorio completo ocupa 1364,3 GB; conviene descargar solo el subdirectorio necesario mediante `subfolder` en lugar de clonar el repo entero.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robustness-model-bank (este) | 355 M por checkpoint | 1024 | Banco KL-DRO multi-dominio sobre GPT-2 medium | MIT | Hugging Face, 23/27 checkpoints |
| openai-community/gpt2-medium | 355 M | 1024 | Modelo base generativo generalista | MIT | Hugging Face |
| GPT-2 large | 774 M | 1024 | Modelo base generativo generalista | MIT | Hugging Face |
| Modelos DRO de proposito general | no disponible | no disponible | Optimizacion robusta a distribucion | no disponible | no disponible |

La comparacion directa con alternativas de investigacion en robustez no esta disponible en la informacion proporcionada; el unico contraste fiable es frente al GPT-2 medium original, del que este banco hereda arquitectura y tokenizador.

## Limitaciones y advertencias

- No es un modelo de proposito general: cada checkpoint esta entrenado sobre un unico dominio y su rendimiento fuera de ese dominio no esta caracterizado en la model card.
- El banco esta incompleto: faltan los checkpoints lambda 0.3 y 0.4 de FreeLaw y PubMed Central, y los tamanos gpt2Tiny, gpt2Small, gpt2Large y gpt2Xlarge no tienen ningun checkpoint entrenado.
- La calidad base es la de GPT-2 medium, con conocimiento desactualizado y sin alineacion instructiva; no debe usarse como asistente conversacional.
- Riesgo de alucinacion alto en generacion libre, especialmente en dominios tecnicos como derecho o biomedicina, donde el modelo puede producir afirmaciones verosimiles pero falsas.
- Sesgos inheritos del corpus The Pile y de GPT-2, sin mitigacion documentada; no se describe ninguna fase de RLHF o DPO.
- Idioma: no se documentan capacidades multilingues y los dominios empleados son mayoritariamente en ingles; el rendimiento en castellano no esta evaluado.
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (The Pile y sus espejos proxy) puede plantear dudas sobre derechos de los corpus originales, en particular en componentes con sustituciones aproximadas como BookCorpus2.
- El tamano del repositorio (1364,3 GB) hace inviable una descarga completa en la mayoria de entornos; hay que seleccionar subdirectorios.
- Los tags tflite y onnx no van acompanados de documentacion sobre que checkpoints estan exportados ni con que fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/alignment-decision-lab/robustness-model-bank
- Paper de The Pile: https://arxiv.org/abs/2101.00027
- Modelo base GPT-2 medium: https://huggingface.co/openai-community/gpt2-medium
- Espejo Pile-CC: https://huggingface.co/datasets/timaeus/pile-pile-cc
- Espejo Github: https://huggingface.co/datasets/timaeus/pile-github
- Espejo PubMed Abstracts: https://huggingface.co/datasets/timaeus/pile-pubmed_abstracts
- Espejo DM Mathematics: https://huggingface.co/datasets/timaeus/pile-dm_mathematics
- Espejo FreeLaw: https://huggingface.co/datasets/timaeus/pile-freelaw
- Espejo ArXiv: https://huggingface.co/datasets/timaeus/pile-arxiv
- Espejo HackerNews: https://huggingface.co/datasets/timaeus/pile-hackernews
- Espejo Enron Emails: https://huggingface.co/datasets/timaeus/pile-enron_emails
- PubMed Central refinado: https://huggingface.co/datasets/datajuicer/the-pile-pubmed-central-refined-by-data-juicer
- OpenWebText2: https://huggingface.co/datasets/suolyer/pile_openwebtext2
- Stack Exchange: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_body_jsonl
- USPTO filtrado: https://huggingface.co/datasets/common-pile/uspto_filtered
- PG-19: https://huggingface.co/datasets/emozilla/pg19
- Wikipedia en ingles: https://huggingface.co/datasets/wikimedia/wikipedia
- Ubuntu IRC: https://huggingface.co/datasets/common-pile/ubuntu_irc
- BookCorpus: https://huggingface.co/datasets/Yuti/bookcorpus
- EuroParl: https://huggingface.co/datasets/Helsinki-NLP/europarl
- YoutubeSubtitles: https://huggingface.co/datasets/suolyer/pile_youtubesubtitles
