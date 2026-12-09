# jeix/nextt-scaling-moe-t3-l32-2k

## Resumen

NextTransformer moe-T3-L32 es un checkpoint final de preentrenamiento perteneciente al estudio de escalado NextTransformer 2K, concretamente a la celda `moe-T3-L32` de la familia Vanilla MoE (T3). Lo desarrolla el autor `jeix` dentro del proyecto Interactive-Active-AI/NextTransformer y se entrena bajo el protocolo congelado `nextt-scale-2k-v1` con un presupuesto fijo de `1e20` FLOPs de entrenamiento en el término principal. No es un modelo pensado para uso en produccion, sino un punto final reproducible de un experimento de leyes de escalado.

La arquitectura es un transformer causal con atencion multi-cabeza completa (sin value embeddings), capa 0 densa y 256 expertos enrutados con top-8 mas 1 experto compartido con activacion ReLU al cuadrado (ReLU²). Tiene 32 capas, ancho 2.048, 16 cabezas y ancho de experto 512, con un vocabulario de 32.768 tokens y una longitud de contexto de 2.048 tokens. El total de parametros asciende a 17.428.906.074, de los cuales 1.171.783.680 estan activos por bloque.

Su relevancia es fundamentalmente metodologica: publica pesos FP32 sin perdida (15 shards, 16.102 tensores, 69.715.624.296 bytes) para permitir evaluaciones independientes con prompt completo, dado que las evaluaciones CORE-22 del registro original usaron truncamiento por la izquierda a 2.048 tokens. El modelo se entreno con semilla 42 sobre el dataset ClimbMix fijado y el tokenizador de 32.768 entradas del protocolo `nextt-scale-2k-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE (Vanilla MoE, familia T3); MHA causal completa, sin value embeddings; capa 0 densa + 256 expertos enrutados top-8 + 1 experto compartido, activacion ReLU² |
| Parametros totales | 17.428.906.074 |
| Parametros activos | 1.171.783.680 |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 15 shards, ≤4,8 GB por shard, 16.102 tensores, 69.715.624.296 bytes); incluye `model.safetensors.index.json` y `config.json` |

Otros datos tecnicos: 32 capas, ancho 2.048, 16 cabezas, ancho de experto 512, vocabulario 32.768. Actualizaciones: 10.545 (1.048.576 tokens por actualizacion). Tokens de entrada: 11.057.233.920. FLOPs de entrenamiento (termino principal): `1.000013e20`.

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Mixture-of-Experts con atencion multi-cabeza causal completa y sin value embeddings. La capa 0 es densa y el resto de capas usan 256 expertos enrutados con top-8 mas un experto compartido, con activacion ReLU². La anchura del modelo es 2.048, con 16 cabezas y anchura de experto 512, sobre 32 capas. El vocabulario es de 32.768 tokens y el contexto de 2.048 tokens.

El entrenamiento sigue el protocolo congelado `nextt-scale-2k-v1` con un presupuesto fijo de `1e20` FLOPs en el termino principal, semilla 42, dataset ClimbMix fijado y tokenizador de 32.768 entradas. Se realizaron 10.545 actualizaciones de 1.048.576 tokens cada una, lo que suma 11.057.233.920 tokens de entrada. La validacion final sobre 20,97 millones de tokens arroja un BPB de 0,675104 (train BPB 0,677098) y un CORE-22 de 0,305880 con truncamiento por la izquierda a 2.048 tokens. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`) sobre vocabulario de 32.768 tokens.
- Modelado de lenguaje causal con contexto de 2.048 tokens.
- Razonamiento y conocimiento evaluado mediante el benchmark CORE-22 (22 tareas), con la advertencia de truncamiento por la izquierda a 2.048 tokens en el registro publicado.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en leyes de escalado: el checkpoint sirve como punto final reproducible de la celda `moe-T3-L32` para comparar curvas de validacion y CORE-22 con otras celdas del estudio NextTransformer 2K bajo el mismo presupuesto de FLOPs.
- Evaluacion independiente con prompt completo: al publicarse pesos FP32 sin perdida, permite reevaluar las 3 tareas CORE-22 que exceden 2.048 tokens (`squad`, `boolq`, `bigbench_language_identification`) sin el truncamiento por la izquierda del registro original.
- Verificacion de reproducibilidad bit a bit: el script de carga por streaming permite comprobar igualdad bit a bit (uint8) de los 16.102 tensores, util para auditar pipelines de entrenamiento y liberacion de pesos.
- Estudio de enrutamiento MoE: con 256 expertos enrutados top-8 y 1 compartido, permite analizar patrones de enrutamiento, utilizacion de expertos y el efecto de la capa densa inicial.
- Experimentos de inferencia en CPU FP32: el ejemplo de la model card carga el modelo completo en CPU con `NANOCHAT_DTYPE=float32` y unos 72 GB de RAM, adecuado para validacion funcional de logits sin GPU.
- Base para fine-tuning experimental: al estar bajo licencia MIT, puede usarse como punto de partida en investigacion academica sobre adaptacion de modelos MoE de escala media con contexto corto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPB de validacion final (20,97M tokens) | 0,675104 |
| BPB de train final (20,97M tokens) | 0,677098 |
| CORE-22 (truncamiento izquierdo, limite 2.048 tokens) | 0,305880 |
| FLOPs de entrenamiento (termino principal) | 1,000013e20 |
| Tokens de entrada | 11.057.233.920 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM/RAM para inferencia en FP32: aproximadamente 72 GB de RAM en CPU para cargar el modelo completo sin sharding (streaming de un shard de ≤4,8 GB a la vez evita doble buffer).
- Carga multi-GPU recomendada para L28 y L32: usar `EP > 1` con `nexttransformer.scaling.moe_release.load_sharded_weights` para repartir los pesos entre GPUs.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano (17,4B parametros en FP32) se requiere hardware de clase servidor con memoria agregada suficiente o carga por sharding de expertos.
- Cabe en GPU consumer: no disponible (no se documenta soporte de cuantizacion ni despliegue en GPUs de consumo).
- Opciones de despliegue: `NextTransformer` con adaptador opcional Megatron-Core (`nexttransformer.scaling.megatron_moe`), `safetensors` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint final de un estudio de leyes de escalado, no un modelo afinado para instrucciones ni para uso en produccion.
- Contexto muy corto: 2.048 tokens, insuficiente para muchas aplicaciones reales de atencion al cliente, RAG o generacion de codigo en repositorios grandes.
- Evaluacion CORE-22 truncada: 3 de las 22 tareas (`squad`, `boolq`, `bigbench_language_identification`) exceden 2.048 tokens y se evaluaron con truncamiento por la izquierda, por lo que las puntuaciones publicadas no reflejan el rendimiento con prompt completo.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue ni de comportamiento en castellano.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni mitigaciones; al ser un modelo base, el riesgo es alto.
- Sesgos: no se documentan analisis de sesgos ni composicion detallada del dataset ClimbMix mas alla de su identificacion.
- Licencia MIT: permite uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- Sin soporte de tool calling, agentes ni cuantizacion documentada, lo que limita su integracion en pipelines modernos.
- Carga exigente: FP32 completo requiere unos 72 GB de RAM en CPU o sharding multi-GPU; no hay versiones GGUF ni cuantizadas en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeix/nextt-scaling-moe-t3-l32-2k
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Registro de resultados del estudio (ruta indicada en la model card): `results/scaling/runs/moe-T3-L32.json` dentro del repositorio anterior
- Guia de adaptador Megatron-Core (ruta indicada en la model card): `nexttransformer/scaling/MEGATRON.md` dentro del repositorio anterior
