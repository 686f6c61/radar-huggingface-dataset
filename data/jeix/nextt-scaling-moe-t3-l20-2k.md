# jeix/nextt-scaling-moe-t3-l20-2k

## Resumen

NextTransformer moe-T3-L20 es un checkpoint final de preentrenamiento perteneciente al estudio de escalado NextTransformer 2K, concretamente a la celda `moe-T3-L20` de la familia Vanilla MoE. Lo desarrolla el usuario jeix dentro del proyecto Interactive-Active-AI/NextTransformer, un marco de investigacion centrado en leyes de escalado para arquitecturas transformer con mezcla de expertos. El modelo resuelve el problema de disponer de un punto de referencia reproducible y verificable (pesos FP32 sin perdida) para estudiar como escala el rendimiento de un MoE con un presupuesto fijo de FLOPs.

Se entrena bajo el protocolo congelado `nextt-scale-2k-v1` con un presupuesto de 1e20 FLOPs en el termino principal, semilla 42, dataset ClimbMix y tokenizador de 32.768 entradas. La arquitectura consta de 20 capas, anchura 1.280, 10 cabezas de atencion causal completa (MHA), capa 0 densa y 256 expertos enrutados con top-8 mas 1 experto compartido, todos con activacion ReLU al cuadrado. Suma 4.234.444.866 parametros totales con 290.488.320 parametros activos por bloque.

Su relevancia es fundamentalmente cientifica: publica curvas de validacion, puntuaciones CORE-22 por tarea y pesos sin perdida para replicar evaluaciones completas, algo poco habitual en checkpoints de investigacion. No es un modelo orientado a produccion ni a uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts (Vanilla MoE, MHA causal completa, sin VE) |
| Parametros totales | 4.234.444.866 |
| Parametros activos | 290.488.320 (capa densa + top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32 sin perdida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (4 shards, FP32, 9.874 tensores, 16.937.779.464 bytes) |

Otros datos tecnicos: 20 capas, anchura 1.280, 10 cabezas, anchura de experto 320, vocabulario 32.768, 36.348 actualizaciones de 1.048.576 tokens cada una, 38.113.640.448 tokens de entrada, FLOPs de entrenamiento del termino principal 1.000001e20.

## Arquitectura y entrenamiento

El modelo es un transformer causal con atencion multi-cabeza completa (MHA) y sin capas de valor-experto (VE). La primera capa es densa y las restantes incorporan un bloque MoE con 256 expertos enrutados, seleccion top-8 y un experto compartido adicional, todos con activacion ReLU al cuadrado. La anchura de cada experto es 320 frente a la anchura del modelo de 1.280, lo que mantiene el coste computacional activo muy por debajo del total de parametros.

El entrenamiento sigue el protocolo `nextt-scale-2k-v1` con semilla 42, dataset ClimbMix fijado y tokenizador de 32.768 entradas. Se realizaron 36.348 actualizaciones de 1.048.576 tokens, totalizando 38.113.640.448 tokens de entrada, con un presupuesto de 1e20 FLOPs en el termino principal. La model card no menciona fases de RLHF ni DPO, por lo que se trata de un preentrenamiento puro. La innovacion destacable es la publicacion de pesos FP32 sin perdida con verificacion bit a bit (comprobacion `uint8` de 32 bits por parametro) y la documentacion de truncamiento CORE-22 con truncamiento por la izquierda a 2.048 tokens.

## Capacidades

- Generacion de texto autoregresiva basica sobre vocabulario de 32.768 tokens.
- Razonamiento de siguiente token dentro de la ventana de 2.048 tokens.
- Capacidad multilingue: no disponible (no se especifican idiomas en la model card).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Evaluacion estandarizada CORE-22 con truncamiento documentado.

## Casos de uso

- Investigacion en leyes de escalado: sirve como punto de referencia reproducible para estudiar como varia el rendimiento (BPB, CORE-22) al escalar capas, anchura y numero de expertos dentro de la misma familia.
- Replicacion de experimentos: los pesos FP32 sin perdida y la configuracion byte-identica permiten reproducir exactamente las evaluaciones publicadas y verificar resultados de terceros.
- Estudio de enrutamiento MoE: al exponer 256 expertos con top-8, permite analizar distribucion de carga, colapso de expertos y especializacion por dominio.
- Evaluacion de truncamiento de contexto: util para medir el impacto de recortar prompts a 2.048 tokens en tareas CORE-22 que exceden esa longitud (squad, boolq, bigbench_language_identification).
- Base para fine-tuning controlado: el checkpoint puede servir de inicializacion en estudios que comparen estrategias de ajuste sobre arquitecturas MoE pequenas.
- Verificacion de pipelines de carga: el ejemplo de carga por streaming y comprobacion bit a bit es un caso practico para validar integraciones con Megatron-Core y safetensors.
- Docencia y divulgacion: modelo de tamano manejable (aproximadamente 18 GB en RAM en FP32) para explicar arquitecturas MoE con presupuestos de computo acotados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB de validacion final (20,97M tokens) | 0,677464 |
| BPB de entrenamiento final (20,97M tokens) | 0,679570 |
| CORE-22 (truncamiento izquierdo, limite 2.048 tokens) | 0,280727 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras anteriores son las unicas reportadas por el autor y corresponden al checkpoint final del protocolo `nextt-scale-2k-v1`.

## Requisitos de hardware

- VRAM/RAM para inferencia en FP32: aproximadamente 18 GB de RAM en CPU cargando un shard de hasta 4,8 GB en streaming para evitar doble buffer.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con al menos 16-24 GB (A100, H100, RTX 4090, RTX 3090) permitiria cargar los pesos FP32 con margen limitado; para L28 y L32 se recomienda carga multi-GPU con `EP > 1`.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en FP32; no confirmado en la model card.
- Opciones de despliegue: el autor documenta carga via `nexttransformer.scaling.megatron_moe` con adaptador Megatron-Core, `safetensors` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de la misma categoria, y no se dispone de datos suficientes para establecer una comparativa fiable con alternativas MoE de tamano similar.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion ni para conversacion general.
- Contexto muy limitado: 2.048 tokens, insuficiente para muchas tareas practicas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Sin fases de RLHF ni DPO: no se ha alineado para seguir instrucciones ni para rechazar contenido problematico.
- Riesgo de alucinacion y salidas incoherentes propio de un preentrenamiento puro.
- Solo se publican pesos FP32; no hay versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware limitado.
- La evaluacion CORE-22 usa truncamiento por la izquierda a 2.048 tokens, por lo que tres tareas (squad, boolq, bigbench_language_identification) se miden sobre prompts incompletos; los pesos FP32 permiten reevaluar con prompt completo, pero los numeros publicados no reflejan ese escenario.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con muy poca traccion (6 descargas, 0 likes) y actualizado en diciembre de 2026; la comunidad de validacion es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeix/nextt-scaling-moe-t3-l20-2k
- Repositorio del proyecto: https://github.com/Interactive-Active-AI/NextTransformer
- Documentacion de escalado Megatron: `nexttransformer/scaling/MEGATRON.md` (dentro del repositorio)
- Registro de resultados: `results/scaling/runs/moe-T3-L20.json` (dentro del repositorio)
