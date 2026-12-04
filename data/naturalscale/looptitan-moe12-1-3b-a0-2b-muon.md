# NaturalScale/LoopTitan-MoE12-1.3B-A0.2B-Muon

## Resumen

LoopTitan-MoE12-1.3B-A0.2B-Muon es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NaturalScale dentro del proyecto LoopTitan, una iniciativa de investigacion sobre arquitecturas MoE con capas recurrentes ("looped"). Se trata de un modelo base entrenado desde cero sobre 5.000 millones de tokens del dataset DCLM, y forma parte de una familia de ocho disenos experimentales, cada uno entrenado con dos optimizadores distintos (AdamW y Muon). Esta variante concreta corresponde al diseno "standard MoE" de 12 capas optimizado con Muon, y sirve como linea base de referencia frente al resto de disenos del paper.

El modelo almacena 1.320 millones de parametros sin contar embeddings y 1.706 millones incluyendo el embedding de entrada y la cabeza de salida (la cifra que muestra Hugging Face), con 200 millones de parametros activos por token. La arquitectura es un transformer MoE convencional de 12 capas, anchura 1280, 64 expertos por capa, tamano oculto de experto 432 y enrutamiento top-8.

Su relevancia es fundamentalmente investigadora: no es un modelo para produccion ni esta ajustado por instrucciones, sino una pieza de un estudio comparativo que mide que aporta la revision de parametros (looping) en modelos MoE y como interactua con el optimizador empleado. El paper asociado es "LoopTitan: What Does Parameter Revisit Buy a Mixture-of-Experts?" (arXiv:2611.34821).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 12 capas, anchura 1280, 64 expertos por capa, top-8, tamano oculto de experto 432 |
| Parametros totales | 1.706.561.280 (con embeddings); 1.320 millones sin embeddings |
| Parametros activos | 200 millones por token (0,2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere `custom_code` / `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo transformer con 12 capas, dimension de modelo 1280, 64 expertos por capa con tamano oculto de 432 y enrutamiento top-8 (se activan 8 expertos por token). Esta es la configuracion etiquetada como "MoE-12" en el paper y actua como linea base estandar frente a las otras siete variantes del estudio (expertos mas finos, mas profundo y estrecho, distinta disposicion de expertos, version "unrolled", con bucle, con una visita adicional y con el doble de expertos).

El entrenamiento se realizo desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet). Esta variante usa el optimizador Muon en lugar de AdamW; el paper compara ambas elecciones de optimizador para cada diseno. No se menciona en la informacion disponible ninguna fase de RLHF, DPO ni ajuste por instrucciones: es un modelo base. Tampoco se detalla la composicion exacta del dataset mas alla de su origen DCLM.

La innovacion central del proyecto LoopTitan es el estudio sistematico del "looping" (revisitar parametros, es decir, reutilizar bloques en pasadas sucesivas) en arquitecturas MoE y su interaccion con el optimizador. Esta variante concreta representa el punto de partida sin bucle ni modificaciones estructurales, util como referencia de comparacion.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje en ingles.
- Modelo base: no esta ajustado por instrucciones, por lo que no sigue ordenes de forma fiable sin tecnicas adicionales (few-shot, prompting estructurado o fine-tuning).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso nativo.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking mode).
- Requiere cargar codigo personalizado (`custom_code`) para su uso con transformers.

## Casos de uso

- Investigacion sobre arquitecturas MoE: sirve como linea base estandar (MoE-12) para comparar contra variantes con bucle, mayor profundidad o distinta disposicion de expertos, midiendo BPB sobre DCLM en condiciones controladas.
- Estudio de optimizadores: permite comparar directamente el efecto de Muon frente a AdamW en un mismo diseno MoE, aislando la variable del optimizador.
- Experimentos de eficiencia computacional: con 200 millones de parametros activos por token, es adecuado para estudiar el equilibrio entre coste de inferencia y calidad en entornos de investigacion con recursos limitados.
- Fine-tuning para tareas concretas de dominio: al ser un modelo base pequeno y con licencia MIT, puede ajustarse para clasificacion, resumen o generacion en ingles dentro de pipelines de investigacion.
- Reproduccion de resultados academicos: facilita replicar las cifras de BPB del paper (test 0,974376; validacion 0,976141) sobre los splits held-out de DCLM.
- Pruebas de infraestructura de despliegue MoE: util para validar integraciones con frameworks que soportan enrutamiento top-8 y codigo personalizado, antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de mlfoundations/dclm-baseline-1.0-parquet:

| Metrica | Valor |
|---|---:|
| Test BPB | 0,974376 |
| Validation BPB | 0,976141 |
| Delta test frente a MoE estandar (Muon) | +0,00 mBPB |

Comparativa interna del paper (delta de test mBPB frente al MoE estandar, por optimizador):

| Diseno | AdamW | Muon |
|---|---:|---:|
| MoE estandar | +0,0 | +0,0 |
| Expertos mas finos | -4,2 | -0,9 |
| Mas profundo y estrecho | -6,9 | -4,2 |
| Disposicion de expertos | -5,9 | -3,4 |
| Unrolled | -8,9 | -3,3 |
| El bucle | -9,0 | -3,7 |
| Una visita adicional | -14,8 | -12,2 |
| El doble de expertos | -14,3 | -9,9 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,8 GB solo para pesos; en bf16/fp16, unos 3,4 GB.
- En cuantizacion de 8 bits: alrededor de 1,7 GB; en 4 bits: en torno a 0,9 GB (estimaciones a partir del tamano de parametros, no confirmadas por el autor).
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o incluso una RTX 3090/4080 lo ejecutan con holgura en bf16; tarjetas de 8 GB pueden bastar en cuantizacion de 4 bits.
- GPU de datacenter (A100, H100) recomendadas para entrenamiento o fine-tuning y para lotes grandes.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado). No se documenta soporte confirmado en vLLM, llama.cpp, Ollama o TGI; la presencia de `custom_code` puede limitar la compatibilidad con estos frameworks.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LoopTitan-MoE12-1.3B-A0.2B-Muon | 1,71B / 0,2B | no disponible | MIT | Modelo base de investigacion, solo ingles |
| Variantes LoopTitan (otros 7 disenos) | ~1,3-2,6B segun diseno | no disponible | MIT | Mismo paper, comparables directamente en BPB |
| MoE de referencia de ~1-2B (p. ej. familias abiertas tipo OLMoE o similares) | variable | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks comunes (MMLU, HumanEval, GSM8K) que permitan una comparacion directa con modelos de la misma categoria; la unica comparacion disponible es interna al paper (delta de BPB entre disenos).

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable; requiere prompting adecuado o fine-tuning.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Entrenado con solo 5.000 millones de tokens: cobertura de conocimiento y calidad de generacion limitadas en comparacion con modelos entrenados a mayor escala.
- Riesgo elevado de alucinacion y de generar contenido incoherente en tareas abiertas.
- Sesgos potenciales heredados del dataset DCLM (datos web filtrados), no evaluados en la informacion disponible.
- Longitud de contexto no documentada: no debe asumirse una ventana larga.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- No verificado: las metricas de BPB las declara el autor y no estan verificadas de forma independiente.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigacion sin garantias de calidad, su uso en produccion requiere evaluacion previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-1.3B-A0.2B-Muon
- Paper: https://arxiv.org/abs/2611.34821
- Pagina del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Resultados de la fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Coleccion de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
