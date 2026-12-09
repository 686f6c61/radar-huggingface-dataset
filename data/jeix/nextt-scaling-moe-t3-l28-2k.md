# jeix/nextt-scaling-moe-t3-l28-2k

## Resumen

NextTransformer moe-T3-L28 es un checkpoint final de preentrenamiento perteneciente al estudio de escalado NextTransformer 2K, concretamente a la celda `moe-T3-L28` de la familia Vanilla MoE (T3). Lo desarrolla el autor jeix dentro del proyecto Interactive-Active-AI/NextTransformer y se entrena bajo el protocolo congelado `nextt-scale-2k-v1` con un presupuesto fijo de 1e20 FLOPs en el termino principal de entrenamiento. No es un modelo pensado para uso comercial directo, sino un punto de medida reproducible para estudiar leyes de escalado en arquitecturas Mixture-of-Experts.

La arquitectura es un transformer causal denso en la capa 0 y con 256 expertos enrutados (top-8) mas 1 experto compartido con activacion ReLU², con 28 capas, anchura 1.792, 14 cabezas y anchura de experto 448. Tiene 11.656.659.026 parametros totales y 787.906.560 parametros activos por token, con una ventana de contexto de solo 2.048 tokens y un vocabulario de 32.768 entradas.

Su relevancia es fundamentalmente metodologica: publica pesos FP32 sin perdida, curvas de validacion y puntuaciones CORE-22 por tarea, lo que permite reproducir y auditar el escalado de un MoE de ~11,7B parametros con ~0,79B activos entrenado con 15.840.837.632 tokens. La licencia MIT facilita la reutilizacion, pero el contexto tan corto y la ausencia de ajuste fino lo alejan de un uso en produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Vanilla MoE, familia T3): capa 0 densa + 256 expertos enrutados top-8 + 1 experto compartido, activacion ReLU² |
| Parametros totales | 11.656.659.026 |
| Parametros activos | 787.906.560 por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32 sin perdida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 10 shards, 14.026 tensores, 46.626.636.104 bytes) |

Otros datos tecnicos: 28 capas, anchura 1.792, 14 cabezas de atencion, anchura de experto 448, vocabulario de 32.768 tokens, 15.107 updates de 1.048.576 tokens cada uno, 15.840.837.632 tokens de entrada, semilla 42, dataset ClimbMix fijado y tokenizador de 32.768 entradas bajo `nextt-scale-2k-v1`.

## Arquitectura y entrenamiento

El modelo es un transformer causal con atencion multi-cabeza completa (MHA causal, sin value embeddings) y capas feed-forward de tipo Mixture-of-Experts. La capa 0 es densa; las 27 restantes contienen 256 expertos enrutados con top-8 y 1 experto compartido, todos con activacion ReLU². La anchura de experto es 448 frente a la anchura de modelo de 1.792, y la atencion usa 14 cabezas. El enrutamiento top-8 sobre 256 expertos implica que cada token activa aproximadamente el 3,1 % de los expertos por capa, lo que explica la relacion entre los ~11,7B parametros totales y los ~0,79B activos.

El entrenamiento sigue el protocolo congelado `nextt-scale-2k-v1`: presupuesto fijo de 1e20 FLOPs en el termino principal, semilla 42, dataset ClimbMix fijado y tokenizador de 32.768 entradas. Se realizaron 15.107 updates de 1.048.576 tokens, totalizando 15.840.837.632 tokens de entrada. No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un checkpoint puro de preentrenamiento. La innovacion destacable es la publicacion de pesos FP32 sin perdida con verificacion bit a bit y la evaluacion CORE-22 con truncamiento a la izquierda a 2.048 tokens, con aviso explicito de que 3 de las 22 tareas (squad, boolq, bigbench_language_identification) exceden ese limite.

## Capacidades

- Generacion de texto autoregresiva con atencion causal completa y contexto de 2.048 tokens.
- Modelado de lenguaje base: el checkpoint esta preentrenado, no ajustado por instrucciones, por lo que no sigue ordenes de forma fiable sin un ajuste posterior.
- Razonamiento de un solo paso y continuacion de texto; no se documentan capacidades de razonamiento multi-paso ni modo thinking.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni planificacion multi-paso.
- Capacidades multilingues: no disponibles (no se especifican idiomas en la model card).
- Sin vision, audio ni modalidades adicionales; es exclusivamente texto.
- Evaluacion CORE-22 disponible por tarea en el repositorio de resultados del proyecto.

## Casos de uso

- Estudio de leyes de escalado: servir como punto de medida reproducible de un MoE de ~11,7B parametros con ~0,79B activos bajo el protocolo `nextt-scale-2k-v1`, comparando curvas de validacion (BPB final 0,674075) frente a otras celdas del mismo estudio.
- Investigacion de enrutamiento MoE: analizar el comportamiento de 256 expertos con top-8 y experto compartido, midiendo carga por experto y especializacion sobre el dataset ClimbMix.
- Verificacion de reproducibilidad: cargar los 14.026 tensores FP32 y comprobar igualdad bit a bit con el script de streaming incluido en la model card, util para auditar pipelines de publicacion de pesos.
- Evaluacion de tareas cortas de comprension: usar el modelo en tareas CORE-22 que caben en 2.048 tokens (19 de 22) para obtener lineas base de un MoE pequeno en benchmarks estandar.
- Generacion de texto acotada en dominio: continuacion de documentos, resumenes de parrafos cortos o completado de plantillas donde la ventana de 2.048 tokens sea suficiente.
- Base para ajuste fino experimental: partir de los pesos FP32 sin perdida para experimentos de fine-tuning con licencia MIT, por ejemplo para adaptar el modelo a un dominio concreto con contexto corto.
- Docencia y divulgacion: ejemplo abierto y verificable de arquitectura MoE con pesos completos, util para explicar enrutamiento, parametros activos y coste de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Final validation BPB (20,97M tokens) | 0,674075 |
| Final train BPB (20,97M tokens) | 0,676015 |
| Final CORE-22 (truncamiento left, limite 2.048 tokens) | 0,303522 |
| Tokens de entrada | 15.840.837.632 |
| FLOPs de entrenamiento (termino principal) | 1,000014e20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La puntuacion CORE-22 de 0,303522 debe interpretarse con cautela: se obtuvo con truncamiento a la izquierda a 2.048 tokens y 3 de las 22 tareas exceden ese limite, por lo que el autor publica los pesos FP32 para permitir una evaluacion independiente con prompt completo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 46,6 GB solo para pesos, mas activaciones y cache KV; en la practica se necesitan del orden de 48 GB o mas.
- Carga en CPU: aproximadamente 48 GB de RAM para el modelo completo sin sharding; el streaming shard a shard (≤4,8 GB cada uno) evita el doble buffer.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con paralelismo de expertos (EP > 1), que el autor recomienda explicitamente para L28 y L32.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en FP32; no se documentan cuantizaciones GGUF/INT8/INT4 para reducir huella.
- Opciones de despliegue: el autor proporciona el adaptador Megatron-Core de NextTransformer (`nexttransformer.scaling.megatron_moe`, `moe_release.load_sharded_weights` con EP > 1). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextTransformer moe-T3-L28 (este) | 11,66B | 0,79B | 2.048 | MIT | Pesos FP32 en HF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con otros modelos de la misma categoria. La comparativa queda limitada a la ficha tecnica de este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin ajuste por instrucciones: no sigue ordenes de forma fiable y no debe usarse como asistente sin fine-tuning previo.
- Contexto muy corto (2.048 tokens), insuficiente para conversaciones multi-turno largas, documentos extensos o tareas de agentes.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto y no esta validado.
- Riesgo de alucinacion propio de un modelo base entrenado con ~15,8B tokens y sin alineacion.
- Sesgos desconocidos: no se publica analisis de sesgos ni composicion detallada del dataset ClimbMix mas alla de su identificacion.
- La puntuacion CORE-22 (0,303522) se obtuvo con truncamiento a la izquierda a 2.048 tokens y 3 de 22 tareas exceden ese limite; no es directamente comparable con evaluaciones de prompt completo.
- Solo se publican pesos FP32 sin perdida; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware de consumo.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion en produccion hace recomendable una evaluacion propia antes de desplegarlo.
- El modelo tiene solo 5 descargas y 0 likes en el momento de la ficha; no hay comunidad ni soporte documentado fuera del repositorio del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeix/nextt-scaling-moe-t3-l28-2k
- Repositorio del proyecto NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Resultados del run (ruta indicada en la model card): `results/scaling/runs/moe-T3-L28.json` en el repositorio anterior
- Documentacion del adaptador Megatron-Core (ruta indicada): `nexttransformer/scaling/MEGATRON.md` en el repositorio anterior
- Configuracion de entrenamiento (ruta indicada): `configs/scaling/t3_moe_l28.json` en el repositorio anterior
