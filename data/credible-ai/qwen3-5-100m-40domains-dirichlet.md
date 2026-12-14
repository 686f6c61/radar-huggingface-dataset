# credible-ai/qwen3.5-100M-40domains-dirichlet

## Resumen

El repositorio `credible-ai/qwen3.5-100M-40domains-dirichlet` no contiene un unico modelo, sino un conjunto de 512 modelos proxy de lenguaje de aproximadamente 104 millones de parametros cada uno, entrenados desde cero con una arquitectura de tipo Qwen3.5 (`Qwen3_5ForCausalLM`). Cada uno de los 512 modelos corresponde a una mezcla de datos distinta generada mediante un diseno Dirichlet sobre 40 dominios: los 24 topicos de WebOrganizer, los 15 lenguajes de programacion de Stack-Edu y el corpus Nemotron-CC-Math. El objetivo no es servir como modelo de produccion, sino como infraestructura de investigacion para estudiar como afecta la composicion del dataset de preentrenamiento al rendimiento final.

El trabajo se enmarca en el paper LinMix (Baniecki, Biecek y Pawelczyk, 2026), que aborda el problema del data mixing: determinar que proporcion de cada dominio conviene usar al preentrenar un modelo grande. La estrategia consiste en entrenar muchos modelos pequenos (proxies) sobre mezclas controladas y extrapolar las conclusiones a modelos de mayor escala. Este repositorio publica el enjambre completo de proxies con sus ficheros de mezcla (`mix.json`) para que otros equipos puedan reproducir el diseno, reutilizar las curvas de escalado o entrenar sus propios proxies.

Es relevante ahora porque el ajuste de mezclas de datos es una de las palancas de coste mas importantes en el preentrenamiento a gran escala, y disponer de 512 puntos de medida con pesos abiertos bajo licencia MIT (107 GB en total) reduce drasticamente la barrera para replicar este tipo de estudios. El modelo esta pensado exclusivamente para generacion de texto en ingles y su tokenizador es el de GPT-NeoX-20B con un vocabulario de 50.432 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo Qwen3.5 (`Qwen3_5ForCausalLM`), 12 capas, hidden size 576 |
| Parametros totales | 104M por modelo (512 modelos en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (pesos); datos de entrenamiento sujetos a las licencias de cada corpus |
| Formato de pesos | safetensors, bfloat16 |
| Tokenizador | GPT-NeoX-20B, vocabulario de 50.432 tokens |
| Tokens de entrenamiento | 3.200 millones por modelo |
| Framework de entrenamiento | OLMo-core |
| Requisito de transformers | >= 5.2 |
| Tamano del repo | 107 GB (512 carpetas `mix_0` a `mix_511`) |

## Arquitectura y entrenamiento

Cada proxy es un transformer decoder-only de 12 capas con dimension oculta 576 y 104M de parametros, entrenado desde cero siguiendo la implementacion `Qwen3_5ForCausalLM` de transformers (version 5.2 o superior). No se trata de un modelo preentrenado reutilizado ni de un ajuste fino: los 512 modelos parten de inicializacion aleatoria y se entrenan de forma independiente con 3.200 millones de tokens cada uno usando OLMo-core. El tokenizador compartido, ubicado en la raiz del repositorio, es el de GPT-NeoX-20B.

La innovacion metodologica esta en el diseno experimental. Cada modelo se entrena sobre una mezcla de datos muestreada de una distribucion de Dirichlet sobre 40 dominios, lo que produce combinaciones muy diversas de contenido web, codigo y matematicas. El fichero `mix_<i>/mix.json` documenta la mezcla exacta de cada proxy, lo que permite correlacionar proporciones de dominio con metricas de validacion y ajustar un modelo lineal de atribucion (LinMix) que estime la contribucion marginal de cada dominio. Los datos provienen de WebOrganizer/Corpus-200B (derivado del pool DCLM 1b-1x), los 15 subconjuntos de lenguajes de HuggingFaceTB/stack-edu y el subconjunto `4plus` de nvidia/Nemotron-CC-Math-v1. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autorregresiva basica en ingles, propia de un modelo de 104M de parametros entrenado con 3.2B tokens.
- Modelado de lenguaje sobre dominios web, codigo en 15 lenguajes y matematicas, al haber sido expuesto a esas tres fuentes durante el preentrenamiento.
- Generacion de codigo limitada: puede completar fragmentos sencillos en los lenguajes de Stack-Edu, pero sin garantias de correccion en tareas complejas.
- Razonamiento aritmetico basico derivado del subconjunto Nemotron-CC-Math, sin capacidad demostrada de razonamiento multi-paso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Multilingue limitado: solo ingles declarado; el codigo cubre varios lenguajes de programacion, pero no idiomas naturales adicionales.
- No dispone de modo thinking, vision ni audio.
- Capacidad instrumental: servir como proxy para estudios de mezcla de datos y curvas de escalado.

## Casos de uso

- Investigacion de data mixing: entrenar o reutilizar los 512 proxies para ajustar un modelo de atribucion lineal que estime la contribucion de cada dominio a una metrica objetivo, y extrapolar la mezcla optima a un modelo de mayor escala.
- Estudios de escalado de leyes: usar los 512 puntos de medida (misma arquitectura, mismo numero de tokens, solo varia la mezcla) para aislar el efecto de la composicion del dataset frente al del tamano del modelo.
- Reproduccion de resultados del paper LinMix: descargar un subconjunto de carpetas `mix_<i>` con `allow_patterns` y verificar las conclusiones publicadas sobre atribucion de dominios.
- Seleccion de subconjuntos de datos para preentrenamiento: identificar que topicos de WebOrganizer o que lenguajes de Stack-Edu aportan mas a tareas de validacion concretas antes de comprometer presupuesto de computo en un modelo grande.
- Benchmarking de infraestructura de entrenamiento: al ser modelos pequenos y homogeneos, sirven para validar pipelines de OLMo-core, tokenizacion y evaluacion a bajo coste.
- Educacion y divulgacion: demostrar de forma practica como la composicion del corpus afecta al comportamiento de un modelo de lenguaje, con pesos abiertos y ficheros de mezcla auditables.
- Analisis de sensibilidad a licencias de datos: comparar proxies entrenados con distintas proporciones de corpus web, codigo y matematicas para evaluar el impacto de restricciones de licencia en el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 0,21 GB de pesos por modelo (104M parametros), mas overhead de activaciones y cache KV; un unico modelo cabe con holgura en cualquier GPU consumer.
- VRAM para el repositorio completo: 107 GB en disco; cargar los 512 modelos simultaneamente en bfloat16 requiere del orden de 107 GB de VRAM, inviable en una sola GPU consumer y posible en nodos multi-GPU (por ejemplo, 8 x A100 80 GB o 8 x H100 80 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para un solo proxy (RTX 3060, RTX 4090, A100, H100); para barridos de los 512 modelos conviene un nodo con varias A100/H100 o ejecucion secuencial.
- Cabe en GPU consumer: si, un solo modelo en RTX 3060 o superior; el enjambre completo no.
- Opciones de despliegue: transformers >= 5.2 con `AutoModelForCausalLM`; al ser safetensors bfloat16, tambien es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por token en GPU moderna, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-100M-40domains-dirichlet | 104M por proxy (512 modelos) | no disponible | Proxies para data mixing | MIT | Hugging Face |
| Qwen3.5 base (modelo oficial) | no disponible en la informacion | no disponible | Modelo de produccion | no disponible | Hugging Face |
| GPT-NeoX-20B (tokenizador de referencia) | 20B | 2.048 tokens | Modelo de produccion | Apache 2.0 | Hugging Face |
| Pythia (suite de proxies de EleutherAI) | 70M-12B | 2.048 tokens | Estudio de escalado | Apache 2.0 | Hugging Face |

La comparacion directa con modelos de produccion no es adecuada: este repositorio no compite en calidad de generacion, sino que ofrece un diseno experimental replicable con 512 puntos de medida. Frente a suites como Pythia, la diferencia clave es que aqui la variable controlada es la mezcla de dominios, no el tamano ni el orden de los datos.

## Limitaciones y advertencias

- No es un modelo de produccion: 104M de parametros y 3.2B tokens de entrenamiento producen una calidad de generacion muy inferior a la de modelos actuales; no debe usarse en aplicaciones de cara al usuario.
- Riesgo alto de alucinacion y de texto incoherente en generaciones largas, dado el reducido tamano y la ausencia de ajuste por instrucciones.
- Solo ingles declarado; no se garantiza comportamiento en castellano ni en otros idiomas naturales.
- Longitud de contexto no documentada; no se debe asumir una ventana larga.
- Sesgos heredados de los corpus de origen: Common Crawl (via DCLM), Stack-Edu y Nemotron-CC-Math pueden contener sesgos sociales, codigo con licencias restrictivas y contenido web no filtrado.
- Restricciones de licencia de datos: aunque los pesos son MIT, los datos de entrenamiento estan sujetos a los terminos de Common Crawl, The Stack v2 y el NVIDIA Data Agreement for Model Training; el uso comercial de los pesos puede requerir revision legal adicional.
- Las secuencias tokenizadas de Stack-Edu y Nemotron-CC-Math no se redistribuyen, lo que limita la reproducibilidad completa del entrenamiento.
- Requiere transformers >= 5.2; versiones anteriores no cargaran la arquitectura `Qwen3_5ForCausalLM`.
- El repositorio pesa 107 GB; descargarlo completo sin `allow_patterns` puede ser inviable en entornos con almacenamiento limitado.
- Sin datos publicados de benchmarks, no es posible comparar su rendimiento de forma objetiva con otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/credible-ai/qwen3.5-100M-40domains-dirichlet
- Paper LinMix: https://arxiv.org/abs/2610.37390
- Dataset de diseno y resultados: https://huggingface.co/datasets/credible-ai/linmix-proxy-swarms
- Codigo: https://github.com/credibleai/linmix
- Dataset tokenizado: https://huggingface.co/datasets/credible-ai/weborganizer-corpus-200b-tokenized
- WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- DCLM 1b-1x pool: https://huggingface.co/datasets/mlfoundations/dclm-pool-1b-1x
- HuggingFaceTB/stack-edu: https://huggingface.co/datasets/HuggingFaceTB/stack-edu
- The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2
- nvidia/Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Terminos de Common Crawl: https://commoncrawl.org/terms-of-use
- Tokenizador GPT-NeoX-20B: https://huggingface.co/EleutherAI/gpt-neox-20b
- Documentacion de Qwen3.5 en transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
- OLMo-core: https://github.com/allenai/OLMo-core
