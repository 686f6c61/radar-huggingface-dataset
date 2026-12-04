# NaturalScale/LoopTitan-MoE12-FineExperts-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-MoE12-FineExperts-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale dentro del proyecto de investigación LoopTitan, cuyo objetivo es estudiar qué aporta la revisita de parámetros en arquitecturas MoE. El modelo se entrena desde cero sobre 5.000 millones de tokens del dataset DCLM y se publica como modelo base, sin ajuste por instrucciones. Su interés es fundamentalmente de investigación: forma parte de una comparativa controlada de ocho diseños arquitectónicos, cada uno entrenado con dos optimizadores distintos (AdamW y Muon), para aislar el efecto de decisiones de diseño concretas sobre la calidad del modelado del lenguaje.

La arquitectura emplea 12 capas con anchura 1280, 72 expertos por capa, tamaño oculto de experto 384 y enrutamiento top-9. Almacena 1.320 millones de parámetros sin contar los embeddings, 1.710 millones incluyendo el embedding de entrada y la cabeza de salida (la cifra que muestra Hugging Face), y activa aproximadamente 200 millones de parámetros por token. La variante que nos ocupa es la de "expertos más finos" (finer experts), entrenada con el optimizador AdamW.

El modelo resulta relevante ahora porque acompaña a un artículo académico que mide el rendimiento en bits por byte (BPB) frente a una MoE estándar, y porque publica pesos abiertos bajo licencia MIT, lo que permite reproducir y extender los experimentos. No obstante, es un modelo pequeño, solo en inglés y sin ajuste conversacional, por lo que su valor práctico en producción es limitado y su uso principal es la investigación sobre arquitecturas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 12 capas, anchura 1280, 72 expertos por capa, top-9, tamaño oculto de experto 384 |
| Parametros totales | 1.706.684.160 (con embeddings); 1.320 millones sin embeddings |
| Parametros activos | Aproximadamente 0,20B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de mezcla de expertos. Cada una de las 12 capas contiene 72 expertos de tamaño oculto 384, con un enrutamiento top-9 que activa nueve expertos por token, lo que da lugar a los aproximadamente 200 millones de parámetros activos por token. La variante "finer experts" se distingue por usar expertos más pequeños y numerosos que la MoE estándar de referencia. El modelo requiere código personalizado (`custom_code`) para cargarse con transformers, lo que indica que la implementación de las capas MoE no es la estándar de la librería.

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), usando el optimizador AdamW. No se menciona ajuste por instrucciones, RLHF ni DPO: es un modelo base. La innovación técnica que se evalúa es la "revisita de parámetros" (parameter revisit) en MoE, es decir, reutilizar parámetros en pasadas sucesivas, y el modelo forma parte de un conjunto de ocho diseños comparados bajo dos optimizadores para medir el efecto sobre el BPB.

## Capacidades

- Generacion de texto y modelado del lenguaje en ingles, en modo base (sin ajuste por instrucciones).
- Razonamiento y codigo: no se declaran capacidades especificas ni evaluaciones en estas areas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion sobre arquitecturas MoE: sirve como punto de comparacion controlado frente a la MoE estandar y a los otros siete disenos del release, permitiendo reproducir las diferencias de BPB reportadas.
- Estudio del efecto del optimizador: al existir una variante gemela entrenada con Muon, permite analizar como AdamW frente a Muon afecta al rendimiento de un mismo diseno de expertos.
- Experimentos de eficiencia de parametros activos: con 0,2B activos por token, es util para medir el equilibrio entre capacidad total y coste de inferencia en entornos de investigacion.
- Base para ajuste fino posterior: al ser un modelo base con licencia MIT, puede servir como punto de partida para tareas de ajuste supervisado en ingles, aunque su tamano limita el rendimiento esperado.
- Evaluacion de tecnicas de cuantizacion en MoE: su estructura de 72 expertos por capa lo hace interesante para estudiar como la cuantizacion afecta al enrutamiento y a la calidad.
- Docencia y prototipado de MoE: su tamano moderado (repo de 6,8 GB) permite desplegarlo en hardware modesto para estudiar el comportamiento interno de un MoE.
- Reproduccion de resultados academicos: permite verificar los valores de BPB publicados en el articulo LoopTitan sobre los splits held-out de DCLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de DCLM:

| Metrica | Valor |
|---|---|
| Test BPB | 0,995309 |
| Validation BPB | 0,997202 |
| Delta test frente a MoE estandar (AdamW) | -4,22 mBPB |

Comparativa de disenos del release (delta en test mBPB frente a la MoE estandar, por optimizador):

| Diseno | AdamW | Muon |
|---|---:|---:|
| MoE estandar | +0,0 | +0,0 |
| Finer experts (este modelo) | -4,2 | -0,9 |
| Deeper, narrower | -6,9 | -4,2 |
| Expert layout | -5,9 | -3,4 |
| Unrolled | -8,9 | -3,3 |
| The loop | -9,0 | -3,7 |
| One more visit | -14,8 | -12,2 |
| Twice the experts | -14,3 | -9,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 6,8 GB en el repositorio; en fp16 el modelo completo ronda los 3,4 GB de pesos, mas overhead de activaciones y cache.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para fp16; las GPU de datacenter (A100, H100) no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090, siempre que se use la implementacion personalizada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE12-FineExperts-1.3B-A0.2B-AdamW | 1,71B | 0,20B | no disponible | MIT | Modelo base de investigacion, solo ingles |
| MoE estandar del release LoopTitan | no disponible | no disponible | no disponible | MIT | Referencia de comparacion del mismo paper |
| Variante Muon del mismo diseno | 1,71B | 0,20B | no disponible | MIT | Mismo diseno, optimizador distinto |

No se dispone de datos de otros modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no esta disenado para conversacion ni para seguir instrucciones de forma fiable.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion alto, como en cualquier modelo base de este tamano entrenado con solo 5.000 millones de tokens.
- Sesgos desconocidos: no se documenta analisis de sesgos ni composicion detallada del dataset mas alla de DCLM.
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del autor.
- La longitud de contexto no esta especificada, lo que limita su uso en tareas de contexto largo.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para produccion por su calidad limitada y su falta de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE12-FineExperts-1.3B-A0.2B-AdamW
- Pagina del proyecto LoopTitan: https://datamllab.github.io/LoopTitan/
- Repositorio de codigo: https://github.com/datamllab/LoopTitan
- Documentacion: https://datamllab.github.io/LoopTitan/docs/
- Coleccion de modelos LoopTitan Phase 1: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Articulo: https://arxiv.org/abs/2611.34821
- Resultados Phase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Dataset DCLM: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
