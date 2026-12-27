# hypermnesic/Qwen3-8B-TS2

## Resumen

Qwen3-8B-TS2 es un checkpoint derivado de Qwen/Qwen3-8B (8.000 millones de parametros nominales) publicado por hypermnesic, en el que se ha aplicado Toposynthesis (TS2), un metodo de poda estructurada por anchura de las capas MLP con compactacion fisica de los tensores. El resultado conserva 8.602 de las 12.288 unidades MLP por capa en las 36 capas del modelo original (una reduccion del 30 %), eliminando de forma permanente esas unidades en lugar de mantener una mascara dispersa en tiempo de inferencia.

El checkpoint resultante ocupa 12.523,5 MB en disco en safetensors, con un pico de VRAM asignada de 12,51 GB en BF16 sobre una ventana de 512 tokens de prompt y 128 generados, y puede combinarse con cuantizacion posterior (INT8, INT4, GGUF). Su relevancia practica reside en reducir la huella de memoria de un modelo de 8B sin retirada de neuronas en caliente, pensado para despliegue local y combinable con RAG o QLoRA.

La ficha se basa en la informacion publicada en el Hub; no hay articulo tecnico ni paper asociado disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-8B, con poda estructurada por anchura en capas MLP (30 % de unidades eliminadas, 8.602/12.288 por capa, 36 capas) |
| Parametros totales | 6.560.166.912 segun metadatos del Hub (el modelo base Qwen/Qwen3-8B se anuncia como 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con cuantizacion posterior INT8, INT4 y GGUF segun la model card; no se especifican artefactos publicados |
| Idiomas soportados | Frances e ingles (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 13,1 GB) |

## Arquitectura y entrenamiento

Qwen3-8B-TS2 parte de Qwen/Qwen3-8B y aplica Toposynthesis, un metodo de poda estructurada guiada por uso con compactacion fisica directa de los tensores MLP. El proceso elimina 3.686 de las 12.288 unidades MLP por capa (30 %) en las 36 capas, dejando 8.602 unidades activas por capa, y reescribe los tensores resultantes en un checkpoint safetensors independiente sin mascara dispersa. El checkpoint exportado pesa 12.523,5 MB y alcanza un pico de VRAM asignada de 12,51 GB en BF16 con 512 tokens de prompt y 128 generados.

La validacion publicada se hizo en BF16 sobre un conjunto retenido. El NLL de referencia del modelo completo es 3,0035; TS2 obtiene 3,3264; una poda por magnitud de igual presupuesto llega a 12,8565. No se indica el volumen de tokens de calibracion ni de entrenamiento adicional; la model card habla de pesos modificados derivados del modelo base, sin mencion de RLHF, DPO ni SFT posteriores a la poda (las evaluaciones zero-shot se presentan explicitamente "no post-tuning"). Tampoco se detalla el esquema de attention ni el contexto nativo del base mas alla de lo que corresponde a Qwen3-8B.

## Capacidades

- Generacion de texto conversacional y reproduccion del comportamiento distribucional del modelo base tras la poda.
- Razonamiento zero-shot evaluado en tareas de eleccion multiple: arc_challenge, hellaswag y winogrande.
- Multilingue limitado a frances e ingles segun las etiquetas del modelo; no hay evaluacion publicada de cobertura multilingual.
- Compatible con pipelines de text-generation-inference y endpoints_compatible segun los tags del Hub.
- Combinable con cuantizacion posterior (INT8, INT4, GGUF) para reducir aun mas la huella.
- No hay informacion sobre soporte de tool calling, function calling, comportamiento agentico, modo thinking, vision o audio; la model card no documenta estas capacidades.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint pesa 12,52 GB y cabe en tarjetas de 16 GB o mas en BF16 para ventanas cortas, lo que encaja con el enfasis "local-first" declarado en la model card.
- Evaluacion de tecnicas de compresion: sirve como pivot para comparar metodologias de poda estructurada (TS2 frente a FLAP, SliceGPT o poda por magnitud) sobre un mismo base y mismo presupuesto de unidades.
- Base para cuantizacion posterior: el checkpoint compacto puede cuantizarse a INT8/INT4/GGUF y distribuirse en entornos con menos VRAM que el Qwen3-8B original.
- RAG en jugadores con memoria limitada: la model card lo plantea junto a RAG y QLoRA como herramienta de reduccion de huella en un stack local, util cuando la ventana de memoria y la latencia de carga son la restriccion.
- Fine-tuning eficiente sobre el modelo compacto: al tener menos unidades MLP que el base, el presupuesto de adaptadores QLoRA puede concentrarse en un modelo menor en memoria para tareas de dominio en fr/en.
- Experimentos academicos sobre degradacion por poda: la tabla de zero-shot (arc_challenge, hellaswag, winogrande con limit=200) permite reproducir curvas de perdida frente al base en un entorno controlado.
- Servir via text-generation-inference: los tags y la salida en safetensors permiten exponerlo como endpoint de generacion de texto compatible con clientes de la infraestructura del Hub.

## Benchmarks y rendimiento

Validacion de perdida (NLL, BF16, conjunto retenido, mismo presupuesto de poda al 30 % de unidades MLP):

| Variante | NLL de referencia (modelo completo) | NLL poda por magnitud | NLL TS2 | Tamano export | VRAM asignada pico |
|---|---:|---:|---:|---:|---:|
| Qwen3-8B-TS2 | 3,0035 | 12,8565 | 3,3264 | 12.523,5 MB | 12,51 GB |

Razonamiento zero-shot (`lm-eval`, BF16, `limit=200` por tarea, sin post-ajuste):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen3-8B | Qwen3-8B-TS2 |
|---|---|---:|---:|
| arc_challenge | acc_norm | 0,535 (±0,0354) | 0,385 (±0,0345) |
| hellaswag | acc_norm | 0,630 (±0,0342) | 0,530 (±0,0354) |
| winogrande | acc | 0,705 (±0,0323) | 0,660 (±0,0336) |

Comparacion de poda estructurada con igual presupuesto (Qwen3-8B, -30 % MLP, K=8.602, split 72 de calibracion / 48 de validacion, BF16, RTX 5080):

| Metodo | NLL de validacion | KL |
|---|---:|---:|
| Modelo completo (referencia) | 3,0035 | — |
| FLAP simplificado por dominio, con sesgo | 3,0863 | 0,2273 |
| FLAP simplificado global, con sesgo | 3,0957 | 0,2172 |
| TS2 multi-dominio, con sesgo | 3,2621 | 0,5594 |
| Poda por magnitud | 12,8565 | — |

Segun la propia model card, el baseline FLAP simplificado obtiene menor perdida de validacion que TS2; SliceGPT no se ejecuto por ausencia del paquete. No hay resultados de MMLU, HumanEval, GSM8K ni de tareas de codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: pico de 12,51 GB asignados con 512 tokens de prompt y 128 generados, segun la model card. En la practica, un modelo de 13,1 GB en disco exige al menos una GPU de 16 GB para carga completa en BF16.
- GPU recomendadas por tamano: RTX 5080 (referencia usada por el autor para la comparacion de poda), RTX 4090/5090, y tarjetas de 16 GB como RTX 5070 Ti o A4000 para ventanas cortas en BF16. Con cuantizacion INT8 o INT4 el modelo entra en tarjetas de 8-12 GB.
- Cabe en consumer GPU: si, con matiz. En BF16 conviene 16 GB o superior; en INT8/INT4 si es viable en 8-12 GB (la model card declara compatibilidad con INT8, INT4 y GGUF sin publicar medidas de VRAM de esas variantes).
- Opciones de despliegue: transformers, text-generation-inference y entornos compatibles con endpoints del Hub; llama.cpp/Ollama/vLLM son opciones habituales a partir de la cuantizacion GGUF/INT, aunque la model card no las lista explicitamente.
- Latencia y throughput: no disponibles. El autor solo reporta que la evaluacion usó batch 1 con device_map=auto (modelo completo) y batch 8 en cuda:0 (checkpoint compactado), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|
| Qwen/Qwen3-8B | 8B (nominales) | No disponible en la informacion proporcionada | Apache 2.0 | Referencia: NLL 3,0035; arc_challenge 0,535; hellaswag 0,630; winogrande 0,705 |
| Qwen3-8B-TS2 | 6.560.166.912 (metadatos del Hub) | No disponible | Apache 2.0 | NLL 3,3264; arc_challenge 0,385; hellaswag 0,530; winogrande 0,660; export 12,52 GB |
| Poda por magnitud (-30 % MLP) | No disponible | No disponible | No disponible | NLL 12,8565 (mucho peor que TS2) |
| FLAP simplificado (-30 % MLP, con sesgo) | No disponible | No disponible | No disponible | NLL 3,0863 (global 3,0957); mejor que TS2 en este split |
| SliceGPT | No evaluado | No disponible | No disponible | Paquete ausente en la comparacion del autor |

## Limitaciones y advertencias

- Degradacion medible frente al base: TS2 pierde entre 0,015 y 0,15 puntos de exactitud en las tres tareas zero-shot reportadas (arc_challenge cae de 0,535 a 0,385, el mayor descenso).
- La model card reconoce que el baseline FLAP simplificado obtuvo menor perdida de validacion que TS2 con el mismo presupuesto, es decir, TS2 no es la opcion mas eficiente en ese split.
- Evaluaciones con `limit=200` por tarea y `seed=0`, sin intervencion de kernels (`use_kernels=False`): los intervalos de confianza son amplios (±0,03-0,035) y las cifras exactas no son robustas para decisiones de despliegue.
- No hay informacion sobre sesgos, alucinacion, comportamiento en contexto largo ni sobre ventana nativa; solo se testeo con 512 tokens de prompt y 128 generados en la medicion de VRAM.
- Idiomas declarados solo frances e ingles: no hay evidencia de cobertura en castellano u otros idiomas.
- No se documenta soporte de tool calling ni funcionamiento agentico; el modelo no debe asumirse como herramienta para pipelines con llamadas a funciones sin validar antes.
- Licencia Apache 2.0: permite uso comercial y modificacion, con atribucion y conservacion del aviso. Al ser un derivado de Qwen/Qwen3-8B, aplican tambien las condiciones del modelo base.
- Uso experimental: 54 descargas y 1 like en el momento de la ficha, version creada el 24 de diciembre de 2026 y actualizada el 27 de diciembre de 2026; no es un artefacto con trayectoria de produccion.
- La model card indica que extender el metodo a otras arquitecturas es trabajo interno pendiente, por lo que las cifras de TS2 son especificas de Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Qwen3-8B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://hypermnesic.ai
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
