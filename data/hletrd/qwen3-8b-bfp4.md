# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una cuantizacion del modelo Qwen3-8B de Alibaba Qwen, adaptada especificamente para las NPU Tensix de Tenstorrent. El trabajo lo publica el usuario hletrd (vinculado a Xylolabs) y emplea block floating point (BFP) en lugar de los formatos de cuantizacion habituales orientados a GPU. El objetivo es ejecutar un modelo de 8.190 millones de parametros en hardware Tensix (tt-metal, ttnn, tt-forge) reduciendo el peso en memoria de los 16,38 GB en BF16 a 7,15 GB en la variante BFP4.

El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, con modo de razonamiento (etiquetas think) y soporte multilingue amplio. Esta version conserva la licencia Apache 2.0 del original y se distribuye en dos carpetas: `bfp4/` (MLP en bfloat4_b, atencion en bfloat8_b y el resto en BF16) y `bfp8/` (atencion y MLP en bfloat8_b). La relevancia actual reside en que demuestra que la cuantizacion de 4 bits por bloques puede aplicarse a un LLM de 8B con una divergencia KL moderada frente a BF16, habilitando inferencia en aceleradores no-GPU.

El repositorio incluye utilidades (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar los pesos en el formato nativo de Tensix, y los pesos tambien son cargables via `transformers` en BF16 para inspeccion o ejecucion en hardware convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) por bloques; resto en BF16 |
| Idiomas soportados | no disponibles en la ficha; el modelo base Qwen3-8B es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados), con metadatos `quant4.json` para Tensix |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso con atencion por cabezas y capas MLP estandar, entrenado por el equipo Qwen (informe tecnico arXiv:2505.09388). Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento con un esquema de block floating point orientado a la unidad de computo Tensix. En la carpeta `bfp4/`, las capas MLP se almacenan en bfloat4_b, la atencion en bfloat8_b y el resto de tensores en BF16; en `bfp8/`, atencion y MLP van en bfloat8_b.

El proceso de cuantizacion se apoya en las herramientas `tensix-bfp-gptq` (v0.1.0), que empaquetan las matrices en el layout TILE de ttnn y permiten verificar el round-trip contra los valores originales. La model card reporta la divergencia KL media frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,0342 para BFP4 y 0,00100 para BFP8. No se detalla la composicion del dataset de calibracion ni si se aplico destilacion o ajuste fino adicional.

## Capacidades

- Generacion de texto y razonamiento: hereda del Qwen3-8B base, incluyendo el modo de razonamiento con etiquetas think.
- Codigo y matematicas: capacidades propias del modelo original; no se reportan metricas especificas en esta publicacion.
- Tool calling y function calling: soportado por el modelo base (no verificado en esta cuantizacion).
- Razonamiento multi-paso y uso como agente: posible gracias al modo de razonamiento del base.
- Multilingue: el base Qwen3-8B cubre un conjunto amplio de idiomas; la evaluacion KL de esta publicacion incluye ingles y coreano.
- Capacidades especiales: empaquetado nativo para Tensix (ttnn) con formatos bfloat4_b y bfloat8_b; no se mencionan vision ni audio.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar Qwen3-8B en NPU Tensix usando tt-metal/ttnn, aprovechando la reduccion de 16,38 GB a 7,15 GB en BFP4 para encajar en memoria DRAM limitada.
- Prototipado en hardware no-GPU: validar pipelines de LLM en placas Tensix sin depender de CUDA, con los scripts `pack_tensix.py` y `verify_grid.py` para comprobar la integridad de los pesos.
- Investigacion en cuantizacion: comparar BFP4 frente a Q4_K_M de llama.cpp (KL 0,0342 frente a 0,04236) en el mismo modelo base para estudiar el impacto de formatos por bloques.
- Asistentes conversacionales multi-turno: usar la plantilla de chat del base con contexto heredado para dialogos con historial, siempre que el hardware objetivo sea Tensix.
- Generacion de codigo en pipelines internos: el modelo base soporta instrucciones de codigo; la version BFP4 permite ejecutarlo en entornos con presupuesto de memoria reducido.
- Evaluacion de robustez multilingue: el informe de KL incluye coreano e ingles, util para medir degradacion en idiomas no ingleses antes de produccion.
- Educacion e investigacion: estudiar el efecto de la cuantizacion BFP en un modelo de 8B con licencia Apache 2.0 y pesos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4/ (MLP bfloat4_b, atencion bfloat8_b) | 7,152 | 0,0342 |
| bfp8/ (atencion y MLP bfloat8_b) | 9,870 | 0,00100 |
| BF16 (Qwen/Qwen3-8B) | 16,38 | 0 |
| Q4_K_M (llama.cpp) | 5,028 | 0,04236 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria: la variante BFP4 ocupa 7,15 GB empaquetada; BFP8, 9,87 GB. El repo completo pesa 30,3 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge); no se documenta soporte nativo en GPU.
- GPU consumer: los pesos pueden cargarse en BF16 via `transformers` (`dtype="bfloat16"`, `device_map="auto"`), lo que requiere aproximadamente 16 GB de memoria, alcanzable en GPUs de 24 GB como la RTX 4090; no se garantiza que el formato BFP se ejecute de forma nativa fuera de Tensix.
- Despliegue: `transformers` para carga e inspeccion; ttnn para ejecucion en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (este) | 8,19B | no disponible | BFP4/BFP8 | Apache 2.0 | Tensix (ttnn) |
| Qwen3-8B (BF16) | 8,19B | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Qwen3-8B Q4_K_M (llama.cpp) | 8,19B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU (llama.cpp) |
| Qwen3-8B BFP8 (misma familia) | 8,19B | no disponible | BFP8 | Apache 2.0 | Tensix (ttnn) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de benchmarks frente a otros modelos de 8B.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,0342 frente a BF16; puede degradar tareas sensibles a precision como matematicas o generacion de codigo.
- El formato esta disenado para Tensix; fuera de ese hardware los pesos se cargan en BF16 y se pierde la ventaja de tamano.
- No hay evaluacion de sesgos ni de alucinacion especifica para esta cuantizacion; se heredan los riesgos del Qwen3-8B base.
- La cobertura de calibracion reportada es ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` por los cambios introducidos en la cuantizacion.
- El repositorio tiene pocas descargas (171) y cero likes; no hay evidencia de uso en produccion.
- La model card menciona el modo de razonamiento del base con etiquetas think; su comportamiento exacto tras la cuantizacion no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
