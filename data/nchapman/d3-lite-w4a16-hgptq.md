# nchapman/d3-lite-W4A16-HGPTQ

## Resumen

d3-lite-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3-lite, el modelo multimodal "Decision 3.0" de 0,8 mil millones de parametros desarrollado por el equipo de vLLM Semantic Router. Su proposito no es generar texto libre, sino realizar clasificacion y enrutamiento semantico en una sola pasada, de forma ultrarrápida y con un consumo de memoria minimo. nchapman publica esta variante comprimida bajo licencia Apache 2.0.

La cuantizacion emplea GPTQ con transformada de Hadamard (HGPTQ) en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) gestionado mediante compressed-tensors, e incluye una innovacion relevante: el cabezal de decision (`readout.safetensors`) se conserva en BF16 exacto, de modo que las probabilidades calibradas no se degradan. El resultado ocupa 0,78 GiB en disco frente a 1,59 GiB en BF16 (2,05 veces menos), lo que permite desplegarlo en GPUs de 2 GB o mas.

El modelo esta disenado especificamente para warp34, un servidor de inferencia que expone endpoints de "zero-decode" (`/v1/decisions` y `/v1/systemone`) orientados a enrutamiento. Frente al modelo base de 16 bits, mantiene un 91,67% de concordancia top-1 en decisiones y una similitud coseno de logits de 0,9982 en el readout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5 y cabezal de decision (readout) separado; tag `qwen3_5` |
| Parametros totales | 852.985.920 (aprox. 0,85 B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ con transformada de Hadamard (HGPTQ), formato compressed-tensors; cabezal readout en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-lite es un transformer multimodal de la familia Qwen3.5 (segun el tag `qwen3_5`) con un backbone de lenguaje, un codificador de vision y un cabezal de decision dedicado (`readout`) que produce probabilidades calibradas para clasificacion y enrutamiento. Su tarea es la clasificacion zero-shot y la seleccion de ruta en una sola pasada de inferencia, sin generacion autoregresiva de tokens (de ahi el termino "zero-decode").

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento GPTQ con transformada de Hadamard sobre el backbone y el codificador de vision, manteniendo el readout en BF16 exacto. La transformada de Hadamard suele emplearse para reducir outliers en las activaciones antes de cuantizar, lo que mejora la fidelidad de los pesos de 4 bits. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot: asigna etiquetas o categorias a una entrada sin ejemplos previos, segun el pipeline declarado (`zero-shot-classification`).
- Enrutamiento semantico: selecciona la ruta o modelo adecuado dentro de un sistema de enrutamiento (vLLM Semantic Router) mediante el endpoint `/v1/decisions`.
- Inferencia multimodal: incluye codificador de vision, por lo que puede procesar entradas de imagen ademas de texto.
- Inferencia "zero-decode": produce decisiones en una sola pasada, sin generar tokens de salida, lo que reduce latencia.
- Probabilidades calibradas: el readout en BF16 preserva logits y probabilidades de decision.
- Extraccion de caracteristicas: el tag `feature-extraction` sugiere uso como encoder para representaciones.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en pasarelas LLM: el modelo clasifica cada consulta entrante y decide a que modelo o backend derivarla, aprovechando el endpoint `/v1/decisions` y su bajo coste de memoria.
- Clasificacion de tickets de soporte: asigna categoria y prioridad a mensajes de usuario en tiempo real; su tamano de 0,78 GiB permite ejecutarlo junto a otros servicios en la misma GPU.
- Moderacion y filtrado previo: etiqueta contenido entrante antes de pasarlo a un modelo mayor, reduciendo coste computacional en el pipeline.
- Deduplicacion y clustering semantico: usa el modo `feature-extraction` para generar representaciones y agrupar documentos o consultas similares.
- Enrutamiento multimodal: al incluir codificador de vision, puede clasificar imagenes o pares imagen-texto para decidir el procesamiento posterior.
- Despliegue en edge o GPUs de gama baja: con 2 GB de VRAM es viable en entornos con recursos limitados donde un modelo de 16 bits no cabria.
- Evaluacion A/B de politicas de enrutamiento: su rapida inferencia sin decodificacion permite experimentar con reglas de decision a bajo coste.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad frente al modelo base en BF16:

| Metrica | Valor |
|---|---|
| Concordancia top-1 de decision vs. BF16 | 91,67% |
| Similitud coseno de logits del readout vs. BF16 | 0,9982 |
| Tamano en disco (W4A16) | 0,78 GiB |
| Tamano en disco (BF16) | 1,59 GiB |
| Reduccion de VRAM | 2,05x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,78 GiB en disco para los pesos cuantizados; con overhead de runtime, encaja en GPUs de 2 GB o mas.
- GPUs recomendadas: cualquier GPU con 2 GB o mas de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion.
- GPU de consumo: si, cabe en GPUs de gama baja y en muchas integradas con 2 GB o mas asignados.
- Opciones de despliegue: warp34 (recomendado, con endpoints `/v1/decisions` y `/v1/systemone`); al usar formato compressed-tensors y transformers, es compatible con stacks que soporten GPTQ W4A16.
- Latencia y throughput: no disponibles; la model card destaca inferencia "zero-decode" de una sola pasada, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| d3-lite-W4A16-HGPTQ | 0,85 B | no disponible | W4A16 GPTQ + Hadamard | Apache 2.0 | Version cuantizada, 91,67% concordancia con BF16 |
| vllm-sr/d3-lite (base) | 0,85 B | no disponible | BF16 | Apache 2.0 (segun modelo derivado) | Modelo original sin cuantizar, 1,59 GiB |
| Otros modelos de la coleccion GLiDE/d3 | no disponible | no disponible | W4A16-HGPTQ | Apache 2.0 | Variantes de distinto tamano del mismo autor |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad: un 8,33% de decisiones difieren del modelo base en BF16, lo que puede ser relevante en enrutamiento critico.
- El modelo esta optimizado para warp34; otros runtimes pueden requerir configuracion adicional para cargar compressed-tensors con W4A16.
- No es un modelo generativo: no produce texto libre, solo decisiones y probabilidades de clasificacion.
- No se documentan sesgos conocidos, cobertura idiomatica ni evaluaciones de robustez.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades calibradas pueden ser erroneas en entradas fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base vllm-sr/d3-lite antes de desplegar en produccion.
- Solo 87 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-lite-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Repositorio warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Coleccion Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
