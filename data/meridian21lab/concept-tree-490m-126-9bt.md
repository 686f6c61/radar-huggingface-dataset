# Meridian21Lab/concept-tree-490m-126.9bt

## Resumen

concept-tree-490m-126.9bt es un modelo base de lenguaje en ingles de 489,8 millones de parametros, desarrollado por Meridian21Lab dentro del proyecto MrCogito. Se ha entrenado desde cero sobre 126,9B tokens de datos publicos y su principal innovacion es el uso de un "arbol de conceptos" (concept tree): cada bloque de 512 tokens se agrupa en 64 grupos semanticos, que se resumen jerarquicamente a niveles de 4k, 32k y 256k tokens, de modo que el modelo puede recuperar informacion muy lejana en el documento sin anadir pesos adicionales.

El modelo emplea una arquitectura `perceiver_ar` con codigo propio (`custom_code`), un bucle de "pensamiento" (thinking loop) en el que las 8 capas superiores se ejecutan T veces con pesos compartidos (T entre 1 y 3 en entrenamiento, 2 por defecto) y una "carry" que permite a cada pasada posterior leer las posiciones abiertas por las anteriores. Destaca su capacidad de recuperar numeros plantados en textos de hasta 10M de tokens, muy por encima de modelos de tamano similar.

Es relevante ahora porque propone una via alternativa de contexto largo en modelos pequenos: con solo 126,9B tokens de entrenamiento compite con modelos como Qwen3-0.6B-Base (36T tokens) o SmolLM2-360M (4T) en tareas de matemáticas y busqueda de informacion en textos largos. Se trata de un lanzamiento de investigacion, sin ajuste de instrucciones y con una sola semilla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | per Aireceiver AR con arbol de conceptos y bucle de pensamiento (transformers, `custom_code`) |
| Parametros totales | 489.783.296 (~490M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con filas de hasta 256k tokens; evaluado con decodificacion a 10M tokens mediante un cambio de escala de longitud en test |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`, PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo variante `perceiver_ar` con una estructura propia de "arbol de conceptos": los bloques de 512 tokens se agrupan en 64 grupos por similitud semantica, que se resumen en los niveles superiores (4k, 32k y 256k tokens). En cada prediccion, el modelo recorre el arbol desde la cima, sigue las ramas relevantes, lee cada rama restante como un resumen y abre palabra por palabra las posiciones previas que mejor coinciden. Esto no anade parametros al modelo. Ademas, las 8 capas superiores forman un bucle compartido ("thinking loop") que se ejecuta T veces (T entre 1 y 3 durante entrenamiento, 2 por defecto), y la "carry" permite que las pasadas posteriores lean las posiciones abiertas por las anteriores.

El entrenamiento se ha realizado desde cero sobre 126,9B tokens con un conjunto amplio de datasets publicos: Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1 y v1.1, dclm-edu, fineweb-edu, stackv2_edu_filtered, OpenMathReasoning, OpenThoughts3-1.2M, datasets de post-entrenamiento Nemotron, dolmino-mix-1124, dolma3.5_pool, PleIAs/SYNTH, OpenMathInstruct-2, OpenCodeInstruct, CodeIO-PyEdu-Reasoning, datasets agente (Nemotron-SFT-Agentic-v4/v2, Nemotron-Agentic-v1, Agent-Ark/Toucan-1.5M, When2Call, Open-SWE-Traces, Nemotron-SWE-v1, SWE-Hero/OpenHands trajectories), dolma3_longmino_pool y datasets de dominio publico (Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard). La model card no detalla si hubo RLHF o DPO, ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles como modelo base autoregresivo (no ajustado a instrucciones).
- Razonamiento matematico escolar: 42,2 % de exact match en GSM8K 8-shot y 19,4 % en MATH-500.
- Recuperacion de informacion en contextos muy largos: RULER a 32k con 5 tareas "needle" (90,2 %), y deteccion de numeros plantados hasta 10M de tokens con un cambio de escala de longitud en test.
- Razonamiento de varios pasos con bucles de pensamiento (thinking loop, T por defecto 2).
- Capacidad de busqueda sobre arbol de conceptos (sin pesos extra) para seguir ramas relevantes y abrir tokens literales.
- Conocimiento cientifico con pasaje: SciQ 93,1 % por precision normalizada.
- Soporte de tool calling y uso de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Recuperacion de informacion en documentos largos: el modelo puede localizar hechos y numeros repartidos en textos de decenas de miles de tokens gracias al arbol de conceptos y a su evaluacion en RULER; es adecuado para analisis de contratos, informes o expedientes largos.
- Razonamiento matematico basico en flujos de trabajo: con un 42,2 % en GSM8K 8-shot, sirve como base sobre la que hacer fine-tuning para tutoria o resolucion de problemas escolares.
- Investigacion academica sobre contexto largo: el diseno del arbol de conceptos y el bucle de pensamiento son reproducibles y comparables con respecto a arquitecturas standard, útil para validar hipotesis en laboratorio.
- Monitorizacion de documentos legales o regulatorios (Hansard, USGPO, DOAB estan en el dataset): el modelo puede extraer referencias y seguir dependencias entre secciones muy distantes.
- Preentrenamiento/fine-tuning de dominio: al ser un modelo base Apache 2.0 de 490M, se puede continuar su entrenamiento para tareas especificas con VRAM modesto.
- Generacion de resumenes jerarquicos: el propio mecanismo de arbol resume bloques a varios niveles, reutilizable para construir indices o resumenes multi-escala de documentacion tecnica.
- Pruebas de evaluacion de contextos ultralargos: como benchmark open source para medir recuperacion a 512k–10M tokens con un modelo de bolsillo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (8-shot) | exact match | 42.2 % |
| RULER (5 needle tasks, 32k tokens) | accuracy | 90.2 % |
| WikiText-2 | byte perplexity (menor es mejor) | 1.789 |

Segun la model card, ademas: MATH-500 19,4 % (15,7 % en los 382 problemas no presentes en sus fuentes de datos), SciQ 93,1 % por precision normalizada. Comparaciones facilitadas por el autor: GSM8K de Qwen3-0.6B-Base 55,3 %, Olmicro-810M 40,8 %, Qwen2.5-0.5B 36,8 %, Qwen3.5-0.8B-Base 36,4 %, SmolLM2-360M 4,2 %; RULER 32k de Qwen3-0.6B-Base 0,856 y Qwen3.5-0.8B-Base 0,956. En deteccion de numeros plantados a 2M–10M, el autor reporta digitos completos a 512k, 1M y 2M, 50 de 56 a 4M y 24 de 28 a 10M, frente a 6/56 de Qwen3.5-0.8B-Base a 2M y 5 de Olmicro-810M.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 2 GB de pesos (el repo ocupa 2,0 GB), mas KV cache; para contextos de 32k o mayores, la memoria adicional depende del arbol de conceptos y del bucle de pensamiento.
- Cabe en GPU de consumo: cualquier GPU con 6-8 GB VRAM o mas (RTX 3060, 4090) deberia poder cargarlo; no se han publicado medidas exactas.
- GPU de datacenter para evaluaciones de contexto extremo (256k–10M tokens): A100/H100 con 40-80 GB o sistemas multi-GPU.
- Despliegue: libreria `transformers` con `custom_code` habilitado; no se documentan integraciones con vLLM, llama.cpp u Ollama y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | GSM8K | RULER 32k | Licencia |
|---|---|---|---|---|---|---|
| concept-tree-490m-126.9bt | 490M | 126,9B | 256k entrenamiento, 10M en test | 42,2 % | 0,902 | Apache 2.0 |
| Qwen3-0.6B-Base | 600M | 36T | 32k | 55,3 % | 0,856 | Apache 2.0 (segun la model card) |
| Qwen3.5-0.8B-Base | 800M | no disponible | 262k | 36,4 % | 0,956 | no disponible |
| Olmicro-810M | 810M | 1,6T | no disponible | 40,8 % | no disponible | no disponible |
| Qwen2.5-0.5B | 500M | 18T | 32k | 36,8 % | no disponible | no disponible |
| SmolLM2-360M | 360M | 4T | 8k | 4,2 % | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni esta optimizado para conversacion, aunque el tag de pipeline indique text-generation.
- Un solo idioma: ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- Una sola semilla de entrenamiento y datos distintos a los del modelo de 140M, por lo que las comparaciones con el no son controladas.
- Las capacidades por encima de 256k tokens (hasta 10M) requieren un cambio de configuracion de escala de longitud en inferencia; sin ese ajuste, el rendimiento decae.
- Riesgo de alucinacion estandar de un modelo base de 490M; los benchmarks no garantizan fiabilidad en produccion.
- No hay evidencia de pruebas de seguridad, sesgos ni evaluaciones de robustez.
- Requiere `custom_code` y `trust_remote_code` en transformers; conviene auditar el codigo antes de ejecutarlo en entornos gestionados.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo es un lanzamiento de investigacion sin garantias de soporte.
- No se han publicado datos de cuantizacion, ni pesos GGUF, ni integracion con motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-490m-126.9bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/dcb0d9be
- Evaluacion: EVALUATION.md (referenciado en la model card)
- Modelo hermano de 140M: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
