# credible-ai/qwen3.5-100M-40domains-vertex

## Resumen

qwen3.5-100M-40domains-vertex es un repositorio de 512 modelos de lenguaje proxy de 100M de parametros cada uno, publicados por credible-ai como material experimental del articulo LinMix: Data Mixing as Linear Domain Attribution (arXiv:2610.37390). No es un modelo pensado para produccion: es un banco de modelos pequenos entrenados desde cero sobre 512 mezclas de datos distintas, una por cada vertice del diseno experimental del paper, para estudiar como afecta la composicion del corpus de entrenamiento al rendimiento final.

Cada proxy sigue una arquitectura tipo Qwen3.5 (`Qwen3_5ForCausalLM`, 104M de parametros, 12 capas, hidden size 576) y se entrena con 3,2B tokens usando OLMo-core. El dominio de mezcla abarca 40 dominios: los 24 topicos de WebOrganizer, los 15 lenguajes de programacion de Stack-Edu y el subconjunto 4plus de Nemotron-CC-Math.

La relevancia es metodologica: LinMix propone tratar el data mixing como una atribucion lineal de dominios, y estos 512 proxies permiten medir el efecto de cada mezcla con un coste computacional bajo antes de escalar decisiones a modelos grandes. El repo ocupa 107 GB en bfloat16 y los pesos se distribuyen bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3.5 (`Qwen3_5ForCausalLM`) |
| Parametros totales | 104M por proxy (512 proxies) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | MIT (pesos); datos de entrenamiento sujetos a sus propias licencias |
| Formato de pesos | safetensors, bfloat16, carpetas `mix_0` a `mix_511` |
| Capas | 12 |
| Hidden size | 576 |
| Tokenizer | GPT-NeoX-20B, vocabulario de 50.432 tokens |
| Tokens de entrenamiento | 3,2B por proxy |
| Framework de entrenamiento | OLMo-core |
| Version de transformers | >= 5.2 |
| Tamano del repo | 107 GB |

## Arquitectura y entrenamiento

Cada uno de los 512 proxies es un transformer decoder-only de 12 capas y 576 dimensiones ocultas, con 104M de parametros, entrenado desde cero con OLMo-core sobre 3,2B tokens. La implementacion sigue la clase `Qwen3_5ForCausalLM` de transformers (version 5.2 o superior) y reutiliza el tokenizer de GPT-NeoX-20B con un vocabulario de 50.432 entradas.

El corpus combina tres fuentes: WebOrganizer/Corpus-200B, derivado del pool DCLM 1b-1x y sujeto a los terminos de Common Crawl; los 15 subconjuntos de lenguaje de HuggingFaceTB/stack-edu, bajo los terminos de The Stack v2; y el subconjunto 4plus de nvidia/Nemotron-CC-Math-v1, bajo el acuerdo de datos de NVIDIA para entrenamiento de modelos. La innovacion no esta en la arquitectura sino en el diseno experimental: 512 mezclas distintas sobre 40 dominios que permiten ajustar un modelo de atribucion lineal del rendimiento respecto a la proporcion de cada dominio. Cada carpeta `mix_<i>` incluye un `mix.json` con la mezcla exacta usada para ese proxy.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 104M de parametros.
- Modelado de lenguaje sobre dominios web, codigo en 15 lenguajes y matematicas, segun la mezcla de entrenamiento de cada proxy.
- Evaluacion controlada del efecto de mezclas de datos: cada proxy sirve como punto de medida de una combinacion concreta de dominios.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre data mixing: entrenar o evaluar los 512 proxies para ajustar el modelo de atribucion lineal de LinMix y decidir mezclas optimas antes de gastar computo en modelos grandes.
- Seleccion de recetas de datos a bajo coste: usar los proxies de 104M como senal temprana del efecto de subir o bajar la proporcion de un dominio concreto (por ejemplo, un lenguaje de Stack-Edu) en el corpus final.
- Reproducibilidad de experimentos: descargar el repo completo y replicar las curvas del paper con las mezclas documentadas en cada `mix.json`.
- Estudio de transferencia entre dominios: comparar proxies entrenados con mezclas que difieren en un solo dominio para aislar su contribucion al rendimiento en tareas de codigo o matematicas.
- Benchmarking de infraestructura de entrenamiento: los proxies son un banco ligero para validar pipelines de OLMo-core, tokenizacion y carga de datasets a escala media.
- Docencia y divulgacion: modelos de 104M que caben en una GPU consumer permiten ilustrar en clase como la composicion del corpus afecta al comportamiento del modelo.
- Analisis de sesgos de corpus web: comparar proxies con distinta ponderacion de WebOrganizer para observar como cambia la salida ante variaciones del contenido web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al dataset credible-ai/linmix-proxy-swarms para diseno, resultados y secuencias de entrenamiento, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: un proxy de 104M en bfloat16 ocupa aproximadamente 0,21 GB de pesos; con cache KV y overhead de runtime, menos de 1 GB por instancia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para un proxy individual; para cargar varios en paralelo conviene una A100, H100 o L40S.
- GPU consumer: si, cabe holgadamente en GTX 1660, RTX 3060, RTX 4090 y similares, incluso varios proxies a la vez.
- Almacenamiento: el repo completo son 107 GB; conviene descargar solo las carpetas `mix_<i>` necesarias con `allow_patterns`.
- Opciones de despliegue: transformers >= 5.2 con `AutoModelForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-100M-40domains-vertex | 104M por proxy (512 proxies) | no disponible | Investigacion de data mixing | MIT | Hugging Face |
| Qwen3.5 base (referencia arquitectonica) | no disponible en la informacion | no disponible | Modelo generalista | no disponible | no disponible |
| GPT-NeoX-20B (tokenizer de referencia) | 20B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Proxy models de OLMo-core | no disponible | no disponible | Entrenamiento experimental | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo para produccion: 104M de parametros y 3,2B tokens de entrenamiento implican una calidad muy inferior a la de modelos generalistas.
- Solo ingles declarado; el rendimiento en castellano no esta evaluado y probablemente sea pobre.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Riesgo alto de alucinacion y de generar texto incoherente en tareas abiertas.
- Sesgos heredados de Common Crawl, The Stack v2 y Nemotron-CC-Math; no se documentan mitigaciones.
- Licencia MIT para los pesos, pero los datos de entrenamiento tienen terminos propios (Common Crawl, The Stack v2, acuerdo de NVIDIA) que pueden condicionar usos derivados.
- Las secuencias tokenizadas de Stack-Edu y Nemotron-CC-Math no se redistribuyen, lo que limita la reproduccion completa del entrenamiento.
- Requiere transformers >= 5.2; versiones anteriores no cargan la clase `Qwen3_5ForCausalLM`.
- El repo de 107 GB obliga a descargar selectivamente las carpetas `mix_<i>` para no consumir almacenamiento innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/credible-ai/qwen3.5-100M-40domains-vertex
- Paper LinMix: https://arxiv.org/abs/2610.37390
- Dataset de diseno y resultados: https://huggingface.co/datasets/credible-ai/linmix-proxy-swarms
- Corpus web tokenizado: https://huggingface.co/datasets/credible-ai/weborganizer-corpus-200b-tokenized
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Pool DCLM 1b-1x: https://huggingface.co/datasets/mlfoundations/dclm-pool-1b-1x
- Dataset HuggingFaceTB/stack-edu: https://huggingface.co/datasets/HuggingFaceTB/stack-edu
- Terminos de The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2
- Dataset nvidia/Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Terminos de Common Crawl: https://commoncrawl.org/terms-of-use
- Codigo LinMix: https://github.com/credibleai/linmix
- OLMo-core: https://github.com/allenai/OLMo-core
- Tokenizer GPT-NeoX-20B: https://huggingface.co/EleutherAI/gpt-neox-20b
- Documentacion de Qwen3.5 en transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
