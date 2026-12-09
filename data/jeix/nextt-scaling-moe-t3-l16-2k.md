# jeix/nextt-scaling-moe-t3-l16-2k

## Resumen

NextTransformer moe-T3-L16 es un checkpoint final de preentrenamiento publicado por el autor jeix dentro del estudio de escalado NextTransformer 2K, un experimento controlado sobre leyes de escala en arquitecturas transformer con mezcla de expertos (MoE). El modelo pertenece a la celda `moe-T3-L16` de la familia Vanilla MoE y se ha entrenado bajo el protocolo congelado `nextt-scale-2k-v1` con un presupuesto fijo de 1e20 FLOPs de entrenamiento en el término principal, lo que lo convierte en un punto de referencia reproducible para estudiar el comportamiento de modelos MoE de escala pequena.

Arquitectonicamente es un transformer causal de 16 capas y anchura 1.024 con 8 cabezas de atencion, una capa densa inicial y 256 expertos enrutados con top-8 y un experto compartido (activacion ReLU²), lo que da 2.167.668.794 parametros totales pero solo 150.208.512 parametros activos por token. El contexto maximo es de 2.048 tokens y el vocabulario de 32.768 entradas. Se ha entrenado sobre 66.434.629.632 tokens del dataset ClimbMix con semilla 42.

Su relevancia es fundamentalmente metodologica: no es un modelo pensado para produccion, sino un endpoint reproducible con pesos FP32 sin perdida, curvas de validacion publicadas y verificacion bit a bit, util para investigar leyes de escala, enrutamiento MoE y evaluacion CORE-22. La licencia MIT facilita su reutilizacion en experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Vanilla MoE): capa densa 0 + 256 expertos enrutados top-8 + 1 experto compartido, activacion ReLU², MHA causal completa, sin VE |
| Parametros totales | 2.167.668.794 |
| Parametros activos | 150.208.512 |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 2 shards, 7.798 tensores, 8.670.675.176 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con mezcla de expertos de tipo Vanilla MoE: 16 capas, anchura 1.024, 8 cabezas de atencion y anchura de experto 256. La capa 0 es densa y las siguientes combinan 256 expertos enrutados con top-8 mas un experto compartido, todos con activacion ReLU². La atencion es multi-cabeza causal completa, sin value embeddings. El vocabulario es de 32.768 tokens y el contexto de 2.048.

El entrenamiento se realizo bajo el protocolo `nextt-scale-2k-v1` con semilla 42, dataset ClimbMix fijado y tokenizador de 32.768 entradas. Se procesaron 66.434.629.632 tokens de entrada en 63.357 actualizaciones de 1.048.576 tokens cada una, con un presupuesto de 1e20 FLOPs en el termino principal (9,999946e19 registrados). El checkpoint final alcanza un BPB de validacion de 0,695470 sobre 20,97M tokens y un CORE-22 de 0,259795 con truncacion por la izquierda a 2.048 tokens. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva basica con vocabulario de 32.768 tokens.
- Razonamiento y conocimiento evaluados mediante el benchmark CORE-22 (22 tareas).
- Modelado de lenguaje de contexto corto, limitado a 2.048 tokens.
- Enrutamiento MoE con top-8 sobre 256 expertos, con un experto compartido siempre activo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues no documentadas; el dataset ClimbMix no se detalla en la informacion disponible.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Investigacion sobre leyes de escala: el checkpoint sirve como punto reproducible en la curva de escalado del estudio NextTransformer 2K, permitiendo comparar configuraciones MoE bajo el mismo presupuesto de FLOPs.
- Estudio de enrutamiento MoE: al exponer 256 expertos con top-8 y un experto compartido, permite analizar patrones de activacion, balanceo de carga y especializacion de expertos.
- Reproduccion de evaluaciones CORE-22: los pesos FP32 sin perdida permiten reevaluar las 22 tareas con prompts completos, corrigiendo la truncacion a 2.048 tokens de las tres tareas que la exceden (squad, boolq, bigbench_language_identification).
- Verificacion de pipelines de carga: el ejemplo de carga por streaming y comprobacion bit a bit sirve como test de integracion para adaptadores Megatron-Core y utilidades de safetensors.
- Experimentos de destilacion o ajuste fino: al ser un modelo pequeno en parametros activos (150M), se puede afinar en una sola GPU para tareas de investigacion concretas.
- Benchmarking de infraestructura: con ~10 GB de RAM en CPU para FP32, es util para validar flujos de carga con sharding y grupos de proceso en entornos de un solo nodo.
- Docencia y divulgacion: su tamano y su documentacion detallada lo hacen adecuado para explicar arquitecturas MoE y metodologia de leyes de escala.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB de validacion (20,97M tokens) | 0,695470 |
| BPB de entrenamiento (20,97M tokens) | 0,697503 |
| CORE-22 (truncacion izquierda, limite 2.048) | 0,259795 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia FP32: aproximadamente 10 GB de RAM en CPU para el modelo completo sin sharding; cada shard ocupa hasta 4,8 GB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU con al menos 16 GB (RTX 4090, A100 40GB, H100) permitiria cargar el modelo en FP32 con margen.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas de VRAM en FP32; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: el autor proporciona carga via `nexttransformer.scaling.megatron_moe` con adaptador Megatron-Core; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Contexto muy corto (2.048 tokens), insuficiente para la mayoria de aplicaciones de produccion con documentos largos o conversaciones extensas.
- Tres tareas de CORE-22 (squad, boolq, bigbench_language_identification) exceden el limite de 2.048 tokens, por lo que las puntuaciones publicadas usan truncacion y pueden no reflejar el rendimiento real con prompts completos.
- Solo se publican pesos FP32; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware modesto.
- No se documentan sesgos, composicion del dataset ClimbMix ni cobertura idiomatica, lo que impide evaluar riesgos de sesgo o alucinacion de forma informada.
- Modelo de investigacion con 6 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para pipelines agenticos.
- Aunque la licencia es MIT y permite uso comercial, el modelo no esta disenado ni validado para produccion; su uso comercial requeriria evaluacion adicional.
- La carga requiere dependencias especificas (`nexttransformer`, adaptador Megatron-Core, `safetensors`, `huggingface_hub`) y no es compatible directamente con frameworks estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/jeix/nextt-scaling-moe-t3-l16-2k
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Documentacion del adaptador Megatron-Core: `nexttransformer/scaling/MEGATRON.md` (en el repositorio anterior)
- Registro de la ejecucion: `results/scaling/runs/moe-T3-L16.json` (en el repositorio anterior)
- Configuracion de entrenamiento: `configs/scaling/t3_moe_l16.json` (en el repositorio anterior)
