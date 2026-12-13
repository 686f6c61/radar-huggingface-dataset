# credible-ai/olmo2-30M-24domains-dirichlet

## Resumen

`olmo2-30M-24domains-dirichlet` es una coleccion de 512 modelos de lenguaje preentrenados de 29,2 millones de parametros publicada por credible-ai como material reproducible del articulo LinMix (Data Mixing as Linear Domain Attribution). Cada uno de los 512 modelos corresponde a una mezcla de datos distinta generada mediante un diseno Dirichlet sobre los 24 topicos de WebOrganizer, y sirve como modelo proxy para estudiar como la composicion del corpus de entrenamiento afecta al comportamiento del modelo final.

No se trata de un modelo pensado para produccion ni para tareas generativas reales: es infraestructura de investigacion para experimentos de data mixing, atribucion de dominios y optimizacion de mezclas de datos a bajo coste computacional. La idea es entrenar muchos modelos pequenos (30M de parametros, 1B de tokens cada uno) sobre mezclas controladas y extrapolar las conclusiones a modelos de mayor escala.

La arquitectura es OLMo 2 (`Olmo2ForCausalLM`) en su variante minima: 4 capas, hidden size 256, tokenizador GPT-NeoX-20B con vocabulario de 50.432 tokens. Los pesos se distribuyen en bfloat16 (29,9 GB en total) bajo licencia MIT, y cada carpeta `mix_<i>` incluye un `mix.json` con la mezcla exacta usada. Es relevante ahora porque ofrece a la comunidad un banco de 512 puntos de calibracion para metodos de mezcla de datos sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 (`Olmo2ForCausalLM`), transformer decoder-only |
| Parametros totales | 29,2M por modelo (512 modelos en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16), tokenizador en la raiz del repo |

## Arquitectura y entrenamiento

Cada uno de los 512 modelos es un transformer decoder-only de la familia OLMo 2 con 4 capas y hidden size 256, lo que resulta en 29,2M de parametros. El tokenizador es el de GPT-NeoX-20B, con un vocabulario de 50.432 tokens, compartido a nivel de repositorio (carpeta raiz). Los pesos se almacenan en bfloat16 y el conjunto completo ocupa aproximadamente 29,9 GB.

El entrenamiento se realizo con OLMo-core sobre 1B de tokens por modelo, extraidos de `WebOrganizer/Corpus-200B`, un corpus derivado del pool DCLM 1b-1x (CC-BY-4.0) y sujeto a los terminos de uso de Common Crawl. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: cada modelo se entrena con una mezcla distinta de los 24 topicos de WebOrganizer, muestreada con un diseno Dirichlet, de modo que el conjunto de 512 modelos cubre el simplex de mezclas de forma sistematica. Cada carpeta `mix_<i>` incluye un fichero `mix.json` con la mezcla exacta empleada, y las secuencias tokenizadas estan disponibles en `credible-ai/weborganizer-corpus-200b-tokenized`. No se menciona RLHF, DPO ni tecnicas de alineamiento; son modelos exclusivamente preentrenados.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (29,2M de parametros) y por el entrenamiento sobre solo 1B de tokens.
- Modelado de lenguaje y estimacion de perplejidad sobre texto en ingles, util como senal para comparar mezclas de datos.
- Servir como modelo proxy para estudiar la relacion entre la composicion del corpus y el rendimiento downstream.
- Reproducibilidad experimental: cada modelo va acompanado de su `mix.json`, lo que permite reconstruir el diseno Dirichlet completo.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue practicamente nula: solo se declara ingles y el entrenamiento se limita al corpus WebOrganizer en ingles.
- No se documentan capacidades especiales adicionales (thinking mode, decodificacion especulativa, atencion lineal, etc.).

## Casos de uso

- Investigacion en data mixing: entrenar o evaluar metodos de prediccion del rendimiento a partir de la mezcla de dominios usando los 512 modelos como banco de puntos de calibracion, sin necesidad de entrenar modelos grandes.
- Atribucion lineal de dominios: ajustar modelos lineales que relacionen la proporcion de cada uno de los 24 topicos con una metrica downstream (perplejidad, accuracy en una tarea) y validar la prediccion con las mezclas Dirichlet disponibles.
- Seleccion de subconjuntos de datos: usar los proxies para estimar que mezclas maximizan una metrica concreta antes de aplicar esa mezcla a un modelo de mayor escala.
- Reproduccion de resultados del articulo LinMix: cargar cualquiera de las carpetas `mix_<i>` con `AutoModelForCausalLM.from_pretrained(path, subfolder="mix_17")` y replicar las curvas publicadas.
- Estudio de leyes de escala con modelos pequenos: comparar el comportamiento de proxies de 29,2M con modelos mayores entrenados sobre las mismas mezclas para validar la transferibilidad de las conclusiones.
- Docencia y experimentacion de bajo coste: al ser modelos de 30M de parametros en bfloat16, se pueden cargar y evaluar en CPU o en GPUs consumer, lo que facilita practicas sobre mezcla de datos y evaluacion de corpora.
- Analisis de sensibilidad al corpus: medir como varian las metricas al cambiar la proporcion de un unico topico manteniendo el resto fijo, gracias a la cobertura del diseno Dirichlet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 29,2M de parametros en bfloat16 ocupa aproximadamente 58 MB de pesos, mas el coste de activaciones y cache KV, que es minimo con contextos cortos.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutar un proxy individual.
- Cabe holgadamente en GPU consumer (e incluso en CPU) para un solo modelo; cargar los 512 simultaneamente requeriria del orden de 30 GB en bfloat16, viable en una A100 de 40 GB o en varias GPUs.
- Opciones de despliegue: transformers es la via oficial documentada en la model card. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de investigacion, la carga via `snapshot_download` con `allow_patterns` para descargar solo la carpeta deseada es el flujo recomendado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, la inferencia de un unico modelo es del orden de milisegundos por token en GPU consumer, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmo2-30M-24domains-dirichlet | 29,2M por modelo (512 modelos) | no disponible | Proxies para data mixing | MIT | Hugging Face |
| OLMo 2 (variantes oficiales de AllenAI) | 7B, 13B, 32B | 4.096 tokens (variantes publicadas) | Modelos de proposito general | Apache 2.0 (variantes publicadas) | Hugging Face |
| Pythia (EleutherAI) | 70M a 12B | 2.048 tokens | Suite de investigacion sobre escalado | Apache 2.0 | Hugging Face |
| SmolLM2 (Hugging Face) | 135M, 360M, 1,7B | 8.192 tokens | Modelos pequenos para edge | Apache 2.0 | Hugging Face |

La comparacion es orientativa: los proxies de este repositorio no compiten en calidad generativa con OLMo 2, Pythia o SmolLM2, sino que cubren un nicho distinto (experimentacion controlada sobre mezclas de datos). Frente a Pythia, que ofrece una suite de tamanos para estudiar escalado, este repositorio ofrece 512 variantes del mismo tamano variando solo la mezcla de dominios.

## Limitaciones y advertencias

- Modelos de 29,2M de parametros entrenados con 1B de tokens: la calidad generativa es muy baja y no son aptos para produccion, atencion al cliente ni generacion de codigo.
- Entrenados exclusivamente en ingles y sobre un corpus web (DCLM/WebOrganizer), por lo que heredan sesgos y ruido del texto de Common Crawl.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de distribuciones simples.
- No hay informacion sobre la longitud de contexto soportada; conviene asumir contextos cortos y validar experimentalmente.
- La licencia de los pesos es MIT, pero los datos de entrenamiento estan sujetos a los terminos de uso de Common Crawl y a la licencia CC-BY-4.0 del pool DCLM; el uso comercial de los derivados debe revisarse con atencion.
- No se documentan procesos de alineamiento (RLHF, DPO) ni filtros de seguridad; no deben desplegarse en entornos de cara al usuario.
- El repo ocupa 29,9 GB; descargar el conjunto completo sin `allow_patterns` consume mucho ancho de banda y disco.
- Al ser material de investigacion, no hay garantia de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/credible-ai/olmo2-30M-24domains-dirichlet
- Articulo LinMix: https://arxiv.org/abs/2610.37390
- Codigo: https://github.com/credibleai/linmix
- Dataset de diseno y resultados: https://huggingface.co/datasets/credible-ai/linmix-proxy-swarms
- Secuencias tokenizadas: https://huggingface.co/datasets/credible-ai/weborganizer-corpus-200b-tokenized
- Corpus de origen: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Pool DCLM 1b-1x: https://huggingface.co/datasets/mlfoundations/dclm-pool-1b-1x
- Tokenizador GPT-NeoX-20B: https://huggingface.co/EleutherAI/gpt-neox-20b
- Documentacion de OLMo 2 en transformers: https://huggingface.co/docs/transformers/model_doc/olmo2
- Repositorio OLMo-core: https://github.com/allenai/OLMo-core
- Terminos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
