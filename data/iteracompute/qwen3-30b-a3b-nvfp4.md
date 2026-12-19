# IteraCompute/Qwen3-30B-A3B-NVFP4

## Resumen

IteraCompute/Qwen3-30B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo Qwen/Qwen3-30B-A3B, un transformer MoE disperso de 30,5B parametros totales con 3,3B activos por token. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta publicado bajo licencia Apache-2.0; IteraCompute se encarga de la cuantizacion a NVFP4 (W4A16) manteniendo atencion, routers y embeddings en BF16 nativo.

El problema que resuelve es el despliegue de un MoE de 30B en una unica GPU de 24 GB: reduce el checkpoint de 56,87 GiB en BF16 a 18,07 GiB (-68,2%), lo que permite servir el modelo en una RTX 4090, una RTX 5090 o una L4 con espacio para una cache KV amplia. La cuantizacion emplea NVFP4 E2M1 con `group_size=16` y escalas de bloque FP8-E4M3 sobre las 18.432 matrices de expertos, con una fidelidad media de 20,455 dB de SQNR.

Es relevante ahora porque los formatos de 4 bits con microscaling (NVFP4 y MXFP4) se han consolidado como la via practica para llevar modelos MoE grandes a hardware consumer y de borde, y esta build esta pensada especificamente para GPUs Blackwell (RTX 5090, RTX PRO 6000, B200) con soporte en vLLM via `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen3MoeForCausalLM), 48 capas x 128 expertos, top-8 routing |
| Parametros totales | 30,5B (segun la model card; el conteo de parametros del Hub no esta verificado) |
| Parametros activos | 3,3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con `group_size=16` y escalas FP8-E4M3 en matrices de expertos; BF16 nativo en atencion, routers, embeddings y normas |
| Idiomas soportados | Ingles, chino y multilingue (segun metadatos del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, layout `compressed-tensors`, libreria vLLM (5 shards, 55.731 tensores) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-30B-A3B original: un transformer MoE con 48 capas, 128 expertos por capa y enrutamiento top-8, con 30,5B parametros totales y 3,3B activos por token. IteraCompute no reentrena el modelo; aplica una cuantizacion post-entrenamiento sobre el checkpoint base fijado en el commit `ad44e777bcd18fa416d9da3bd8f70d33ebb85d39`.

La innovacion tecnica de esta build es el reparto selectivo de precision: las 18.432 matrices de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a NVFP4 (15,19 GiB), mientras que las 48 capas de `self_attn.{q,k,v,o}_proj`, los 96 QK-Norms, los 48 routers MoE (`mlp.gate`) y los `embed_tokens`/`lm_head` (152K, no atados) permanecen en BF16 nativo (2,87 GiB). El autor reporta una SQNR media de 20,455 dB y minima de 20,42 dB, con RMSE aproximado del 9,49%, y escalas globales co-fusionadas identicas entre `gate_proj` y `up_proj` de cada experto. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles, chino y otros idiomas.
- Modo de razonamiento del Qwen3 base (etiquetas think), heredado del modelo original.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo, con soporte de tool calling y function calling propio de Qwen3.
- Flujos de agente y razonamiento multi-paso.
- Capacidades multilingues (ingles, chino y multilingue segun metadatos).
- Al ser una cuantizacion, no anade capacidades nuevas: las hereda del modelo base Qwen3-30B-A3B.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: el checkpoint de 18,07 GiB cabe en una RTX 4090, RTX 5090 o L4, lo que permite servir un MoE de 30B en estaciones de trabajo o nodos de borde sin GPU de 80 GB.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, con latencia baja gracias a que solo se activan 3,3B parametros por token.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD con vLLM y function calling para tareas de revision, generacion de tests o refactorizacion asistida.
- Agentes autonomos en local: el razonamiento multi-paso y el soporte de herramientas permiten construir agentes que ejecutan tareas sobre APIs sin salir del entorno del usuario.
- Asistentes multilingues para mercados de habla inglesa y china: el modelo base cubre ambos idiomas y permite atender consultas en los dos sin modelos separados.
- Prototipado e investigacion con presupuesto de VRAM limitado: permite evaluar un MoE de 30B en hardware consumer antes de decidir si se escala a un despliegue con el modelo BF16 en A100/H100.
- Inferencia en Blackwell con aceleracion FP4: en RTX 5090 o RTX PRO 6000 se aprovechan las unidades FP4 nativas del chip para aumentar el throughput frente a builds de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR media (lineal) | 20,455 dB |
| SQNR minima | 20,42 dB |
| RMSE aproximado | 9,49% |
| Tamano del checkpoint | 18,07 GiB (-68,2% frente a 56,87 GiB en BF16) |
| Matrices cuantizadas | 18.432 (expertos enrutados) |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,07 GiB solo de pesos; con cache KV y overhead de vLLM, el autor indica que cabe en una GPU de 24 GB con cache KV amplia.
- GPU recomendadas: RTX 5090 (32 GB), RTX 4090 (24 GB), L4 (24 GB), RTX PRO 6000 y B200 para aprovechar las unidades FP4 de Blackwell.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090; en tarjetas de 16 GB no cabe el checkpoint completo sin cuantizacion adicional.
- Opciones de despliegue: vLLM con `compressed-tensors` es la via soportada oficialmente (libreria declarada en el repo). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Qwen3-30B-A3B-NVFP4 | 30,5B totales / 3,3B activos | no disponible | 18,07 GiB | Apache-2.0 | NVFP4 con atencion y routers en BF16; SQNR 20,455 dB; orientado a Blackwell |
| IteraCompute/Qwen3-30B-A3B-MXFP4 | 30,5B totales / 3,3B activos | no disponible | 17,22 GiB | Apache-2.0 | MXFP4 `group_size=32`; SQNR 18,945 dB; compatible con Marlin (Hopper/Ampere) y AMD ROCm |
| Qwen/Qwen3-30B-A3B (BF16) | 30,5B totales / 3,3B activos | no disponible | 56,87 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 80 GB o 2x40-48 GB |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision en los expertos (RMSE aproximado del 9,49%); aunque la atencion y los routers se mantienen en BF16, no es equivalente al modelo BF16 en tareas sensibles a la precision numerica.
- El formato NVFP4 esta orientado a GPUs Blackwell; en Ampere u Hopper el soporte es limitado o inexistente, por lo que conviene usar la build MXFP4 en ese hardware.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-30B-A3B; no se han publicado evaluaciones de seguridad especificas de esta cuantizacion.
- No se dispone de datos sobre la longitud de contexto soportada en esta build, lo que impide garantizar el comportamiento en contextos largos.
- La model card no documenta benchmarks de calidad tras la cuantizacion, por lo que la degradacion real en tareas concretas debe medirse antes de llevar el modelo a produccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-30B-A3B y las obligaciones de atribucion.
- El recuento de parametros del Hub no esta verificado; los datos de tamano y arquitectura proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Qwen3-30B-A3B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
