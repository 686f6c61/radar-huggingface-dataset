# hypermnesic/Qwen3-8B-TS2

## Resumen

Qwen3-8B-TS2 es un checkpoint derivado de Qwen/Qwen3-8B mediante una tecnica de poda estructurada por anchura denominada Toposynthesis (TS²), desarrollada por hypermnesic. El metodo elimina fisicamente el 30 % de las unidades MLP en las 72 capas del modelo base (8.602 de 12.288 unidades conservadas por capa en 36 capas), de modo que el resultado es un checkpoint denso independiente en safetensors, sin mascaras dispersas en inferencia y combinable con cuantizacion posterior (INT8, INT4, GGUF).

El modelo pesa 6.560.166.912 parametros totales (13,1 GB de repositorio en BF16) y conserva el tokenizador y el pipeline de text-generation de Qwen3-8B. Su interes practico reside en la reduccion de huella fisica: el autor reporta 12,51 GB de VRAM pico asignada en BF16 con 512 tokens de prompt y 128 generados sobre una RTX 5080 de 16 GB, lo que permite ejecutar un modelo de clase 8B en GPU de gama de consumo.

La model card documenta ademas el coste de la poda: el NLL en conjunto de validacion igualado en presupuesto empeora de 3,0035 (modelo completo) a 3,3264 (TS²), y en evaluacion zero-shot con lm-eval sobre subconjuntos de 200 ejemplos por tarea se observa una perdida de rendimiento sustancial (arc_challenge de 0,535 a 0,385; hellaswag de 0,630 a 0,530; winogrande de 0,705 a 0,660). Es, por tanto, una herramienta de adaptacion local orientada a reducir huella antes de una cuantizacion opcional, no un modelo que preserve la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-8B con poda estructurada de unidades MLP (metodo Toposynthesis TS²); 36 capas, 8.602/12.288 unidades MLP retenidas por capa |
| Parametros totales | 6.560.166.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B, no especificada en la model card) |
| Tipos de cuantizacion | BF16 nativo; la model card indica compatibilidad con cuantizacion post-hoc INT8, INT4 y GGUF |
| Idiomas soportados | Frances (fr), ingles (en) segun la metainformacion del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13,1 GB de repo; 12.523,5 MB en disco del checkpoint) |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3-8B, un transformer causal denso de 36 capas. La innovacion de este checkpoint es la poda estructurada de anchura guiada por uso: en lugar de recortar pesos de forma dispersa, Toposynthesis elimina fisicamente 3.686 de las 12.288 unidades MLP por capa, reduciendo la anchura de las matrices de las capas MLP y produciendo un tenso denso de menor dimension. El autor describe el metodo como "structured width pruning with direct physical compaction of the MLP tensors", sin mascara dispersa en inferencia y combinable con cuantizacion post-hoc.

No se realizo un reentrenamiento completo: el procedimiento se situa en el mismo plano que RAG o el fine-tuning eficiente en parametros (QLoRA) dentro del stack local, aplicado antes de la cuantizacion opcional. Para la poda se uso un conjunto de calibracion de 72 ejemplos y 48 de validacion en BF16 sobre RTX 5080. La model card reporta una comparacion con una linea base simplificada de FLAP (solo MLP): FLAP agregado por dominio alcanza NLL 3,0863 (con sesgo) y global 3,0957, frente a TS² multi-dominio 3,2621 (con sesgo), y ambos muy por encima del modelo completo (3,0035). SliceGPT no se ejecuto. No se mencionan datos de pretraining propio ni de RLHF/DPO en la informacion disponible; la innovacion tecnica documentada es el metodo de compactacion fisica.

## Capacidades

- Generacion de texto causal mediante `transformers` (pipeline `text-generation`), con soporte de text-generation-inference y endpoints compatibles.
- Razonamiento en contexto zero-shot sobre tareas de evaluacion tipo `arc_challenge`, `hellaswag` y `winogrande`, con rendimiento inferior al de Qwen3-8B segun la tabla del autor.
- Conversacion multi-turno segun la etiqueta `conversational` declarada en la model card.
- Idiomas: frances e ingles segun la metainformacion; el soporte de otros idiomas heredados de Qwen3-8B no esta verificado en la model card.
- Inferencia con cuantizacion post-hoc declarada como opcion (INT8, INT4, GGUF), a aplicar sobre los tensores compactados.
- No se declara soporte explicito de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido con etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con 12,51 GB de VRAM pico en BF16 sobre una RTX 5080 de 16 GB (512 tokens de prompt y 128 generados), el modelo permite ejecutar un transformer de clase 8B en hardware domestico sin depender de la nube; aplicando cuantizacion post-hoc INT8/INT4 o GGUF se reduce aun mas la huella.
- Prototipado de investigacion sobre poda estructurada: el checkpoint sirve como referencia reproducible de Toposynthesis frente a FLAP y a poda por magnitud (NLL 3,3264 frente a 12,8565 en magnitud pruning), util para validar pipelines de compresion.
- Investigacion en adaptacion local combinada: segun el autor, TS2 encaja junto a RAG y QLoRA como etapa previa a la cuantizacion opcional, por lo que puede integrarse en pipelines experimentales de reduccion de huella antes del fine-tuning.
- Generacion de texto en frances e ingles en entornos sin acceso a API: las etiquetas de idioma cubren fr y en, por lo que es adecuado para tareas de generacion y conversacion en esos dos idiomas en despliegue on-premise.
- Evaluacion comparativa de metodos de compresion: la model card aporta tablas con NLL y lm-eval sobre subconjuntos de 200 ejemplos por tarea, reutilizables como protocolo inicial de medicion con seed=0 y use_kernels=False.
- Serving con text-generation-inference o endpoints compatibles: el modelo declara compatibilidad con TGI y endpoints compatible con el pipeline de Hugging Face, lo que simplifica su integracion en infraestructura existente.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-eval, BF16, `seed=0`, `use_kernels=False`, `limit=200` por tarea y sin post-tuning:

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen3-8B | Qwen3-8B-TS2 |
|---|---:|---:|---:|
| arc_challenge | acc_norm | 0,535 (±0,0354) | 0,385 (±0,0345) |
| hellaswag | acc_norm | 0,630 (±0,0342) | 0,530 (±0,0354) |
| winogrande | acc | 0,705 (±0,0323) | 0,660 (±0,0336) |

Perdida de validacion con igual presupuesto (30 % de unidades MLP eliminadas, conjunto held-out):

| Variante | NLL referencia completa | NLL poda por magnitud | NLL TS² | Tamano de exportacion | VRAM pico asignada |
|---|---:|---:|---:|---:|---:|
| Qwen3-8B-TS2 | 3,0035 | 12,8565 | 3,3264 | 12.523,5 MB | 12,51 GB |

Comparacion de poda estructurada con igual presupuesto (Qwen3-8B, -30 % MLP, K=8.602), mismo split 72 calibracion / 48 validacion en BF16 sobre RTX 5080:

| Metodo | NLL validacion | KL |
|---|---:|---:|
| FLAP simplificado agregado por dominio, con sesgo | 3,0863 | 0,2273 |
| FLAP simplificado global, con sesgo | 3,0957 | 0,2172 |
| TS² multi-dominio, con sesgo | 3,2621 | 0,5594 |
| Poda por magnitud | 12,8565 | no disponible |
| Referencia completa | 3,0035 | no disponible |

Throughput extremo a extremo en NVIDIA GeForce RTX 5080 (16 GB, transformers 5.27.1, `use_kernels=False`, prompt de 512 tokens, 128 generados, greedy `do_sample=False`, mediana de 3 pasadas tras warmup):

| Prefill (tok/s) | Decode (tok/s) | VRAM pico (GiB) |
|---:|---:|---:|
| 5.375,20 | 28,92 | 12,57 |

SliceGPT no fue ejecutado (paquete ausente en el entorno del autor). La model card indica que la evaluacion se realizo como referencia inicial con subconjuntos de 200 elementos y que la extension del metodo a arquitecturas distintas es trabajo interno en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,51 GB picos asignados en BF16 con 512 tokens de prompt y 128 generados (12,57 GiB medidos); el checkpoint ocupa 12.523,5 MB en disco. Con cuantizacion post-hoc INT8/INT4 o GGUF la huella se reduce de forma aproximadamente proporcional, aunque no se aportan cifras medidas.
- GPU recomendadas: RTX 5080 de 16 GB es la plataforma validada por el autor; cualquier GPU con 16 GB o mas (RTX 4090, A100 40/80 GB, H100) es apta en BF16. No se proporcionan mediciones en A100 ni H100.
- Cabe en GPU de consumo: si, en RTX 5080 (16 GB) segun la medicion reportada; con cuantizacion aparece margen para GPUs de 12 GB o 8 GB, sin datos medidos en la informacion disponible.
- Opciones de despliegue: `transformers` (probado con 5.27.1), text-generation-inference y endpoints compatibles; cuantizacion post-hoc a INT8/INT4 y exportacion a GGUF declaradas como viables.
- Latencia y throughput estimados: en RTX 5080, BF16, `use_kernels=False`: 5.375,20 tok/s en prefill y 28,92 tok/s en decode, con 12,57 GiB de VRAM pico.
- Nota: en la evaluacion del modelo completo se uso `device_map=auto` con batch 1; en el checkpoint compactado se uso batch 8 sobre `cuda:0`.

## Comparativa con modelos similares

| Modelo | Parametros | Poda / formato | NLL validacion (mismo presupuesto) | Benchmark zero-shot (n=200) | Licencia |
|---|---:|---|---:|---|---|
| Qwen3-8B-TS2 | 6,56 B | Poda estructurada TS², -30 % MLP, safetensors | 3,3264 | arc_challenge 0,385; hellaswag 0,530; winogrande 0,660 | Apache 2.0 |
| Qwen/Qwen3-8B (referencia) | 8B nominal | Sin poda | 3,0035 | arc_challenge 0,535; hellaswag 0,630; winogrande 0,705 | Apache 2.0 |
| FLAP simplificado (solo MLP, misma configuracion) | 6,56 B efectivos | Poda con sesgo, agregado por dominio | 3,0863 | no disponible | no disponible |
| Poda por magnitud (misma configuracion) | 6,56 B efectivos | Poda no guiada | 12,8565 | no disponible | no disponible |

La comparativa muestra que TS² supera ampliamente a la poda por magnitud en NLL, pero queda por detras de la linea base FLAP simplificada en el mismo presupuesto (3,3264 frente a 3,0863) y por detras del modelo completo. No hay comparacion disponible con otros modelos de 8B podados equivalentes.

## Limitaciones y advertencias

- Perdida de calidad documentada: frente a Qwen3-8B, arc_challenge baja 15 puntos (0,535 a 0,385), hellaswag 10 puntos y winogrande 4,5 puntos en subconjuntos de 200 ejemplos, con un NLL de validacion que empeora de 3,0035 a 3,3264.
- La propia model card reconoce que un baseline FLAP simplificado obtiene menor NLL que TS2 en el mismo presupuesto; el modelo no debe presentarse como estado del arte en compresion.
- Evaluacion limitada: subconjuntos de 200 elementos por tarea, `use_kernels=False`, sin post-tuning y sin SliceGPT ejecutado; los intervalos de confianza son amplios (del orden de ±0,03) y las conclusiones son preliminares.
- Riesgo de alucinacion: no se aportan tasas de factualidad ni evaluaciones de seguridad; la poda de un 30 % de la anchura MLP puede degradar el seguimiento de instrucciones y la coherencia en contextos largos.
- Idiomas: solo frances e ingles declarados en la metainformacion; el soporte multilingue heredado de Qwen3-8B no esta verificado tras la poda.
- Restricciones de licencia: Apache 2.0 con pesos modificados derivados de Qwen/Qwen3-8B; el autor lo destaca como checkpoint derivado para evaluacion tecnica, por lo que conviene revisar las condiciones de uso del modelo base antes de desplegarlo en produccion.
- Contexto: la longitud de contexto no se especifica en la model card; aunque el modelo base tiene una ventana mayor, la configuracion efectiva del checkpoint no esta documentada.
- Capacidades no verificadas: no hay soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento extendido; no asumir estas funciones sin evaluacion propia.
- Cifras de hardware muy especificas: VRAM y throughput se midieron en una RTX 5080 con transformers 5.27.1; no se garantiza que se reproduzcan en otras GPUs o versiones.
- Estado del modelo: creado el 24 de diciembre de 2026, con 276 descargas y 1 like en el momento de redactar esta ficha; la adopcion y el soporte son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-8B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://hypermnesic.ai
