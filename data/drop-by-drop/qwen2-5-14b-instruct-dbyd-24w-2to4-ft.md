# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT

## Resumen

Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT es una version cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por Drop-by-Drop. Su particularidad es que implementa una cuantizacion de precision variable (any-precision) mediante codebooks aditivos: un unico checkpoint puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones bajas son prefijos de las altas, lo que permite cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar los pesos.

El modelo resuelve el problema de desplegar un LLM de 14.000 millones de parametros en entornos con memoria limitada, ofreciendo un compromiso ajustable entre calidad y huella de memoria. El checkpoint ocupa 9,7 GB en el Hub y los pesos completos (en metadatos) suman 8.171.058.176 parametros.

La relevancia actual radica en que el metodo subyacente, Drop-by-Drop, ha sido aceptado en ICLR 2027 (arXiv:2606.12876), y la licencia Apache 2.0 heredada del modelo base facilita su uso comercial y su integracion en pipelines de inferencia existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), cuantizado con codebooks aditivos Drop-by-Drop |
| Parametros totales | 8.171.058.176 (pesos del checkpoint cuantizado); el modelo base Qwen2.5-14B-Instruct tiene ~14.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion publicada (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Any-precision: 2, 3 y 4 bits por peso en un mismo checkpoint; 4 codebooks aditivos, codigos de 8 bits, grupos de 8 pesos; rotacion Block-Hadamard (bloque 256, signos aleatorios) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, script `dbyd_hf` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre el se aplica el metodo Drop-by-Drop: cuatro codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos, combinados con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir el error de cuantizacion. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens).

Tras la calibracion capa por capa, se aplico un fine-tuning Matryoshka KL a 2 y 4 bits, lo que permite que el mismo checkpoint opere a distintas precisiones manteniendo coherencia entre ellas: las representaciones de menor bitwidth son prefijos de las de mayor bitwidth. El metodo esta descrito en el articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876). No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el proceso original de Qwen2.5.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base; no se publican evaluaciones especificas del checkpoint cuantizado en estas tareas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint (el modelo base Qwen2.5-Instruct lo soporta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Precision ajustable en tiempo de ejecucion: cambio entre 2, 3 y 4 bits mediante `model.set_bits()` sin recargar pesos.
- No se mencionan modo thinking, vision ni audio en la model card.

## Casos de uso

- Despliegue en GPU con VRAM limitada: cargar el checkpoint a 4 bits (4,01 bits/peso medidos) para maximizar calidad con ~7 GB de pesos, o bajar a 2 bits (2,00 bits/peso medidos) cuando la memoria sea critica, sin cambiar de artefacto.
- Servicio de inferencia con presupuesto de memoria variable: en un cluster heterogeneo, el mismo checkpoint puede servirse a distinta precision segun la GPU disponible, simplificando la gestion de artefactos.
- Experimentacion en investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible del metodo Drop-by-Drop para comparar perplexity a 2, 3 y 4 bits frente a otros esquemas.
- Aplicaciones conversacionales de texto: uso como asistente de chat en contextos de hasta 4096 tokens, donde la perdida de calidad a 4 bits es moderada (perplexity en WikiText-2 de 5,53 frente a 5,25 en FP16).
- Prototipado en estaciones de trabajo con una sola GPU consumer: la precision de 2 bits reduce la huella a ~3,5 GB de pesos, permitiendo probar un modelo de la familia 14B en hardware modesto.
- Evaluacion comparativa de calidad vs. coste: permite medir en produccion el impacto de bajar de 4 a 3 o 2 bits con el mismo pipeline y los mismos prompts, gracias al cambio dinamico de precision.

## Benchmarks y rendimiento

Perplexity del checkpoint (menor es mejor), contexto 4096, segun la model card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5,25 | 8,95 |
| 4 | 4,01 | 5,53 | 9,23 |
| 3 | 3,01 | 6,18 | 10,00 |
| 2 | 2,00 | 7,94 | 12,52 |

Los autores indican que estos numeros provienen de una unica ejecucion y remiten al articulo para metricas adicionales y comparaciones con metodos del estado del arte. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~7 GB a 4 bits, ~5,3 GB a 3 bits y ~3,5 GB a 2 bits (calculado a partir de los bits/peso medidos y los 8,17 mil millones de parametros del checkpoint); anadir overhead de activaciones, KV cache y runtime.
- GPU recomendadas: no se especifican en la model card. Por huella de memoria, cabria en GPUs consumer de 8-12 GB a 2-4 bits y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o mas a 2-3 bits, y de 12 GB o mas a 4 bits, segun el overhead del runtime.
- Opciones de despliegue: transformers con el script `dbyd_hf` incluido en el repo (unica via documentada); el tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos del Hub, pero no se documenta el procedimiento. No hay mencion a llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT | 8,17 mil millones en checkpoint (base ~14,7B) | 4096 en evaluacion | 2, 3 o 4 bits en un checkpoint | Apache 2.0 | Metodo Drop-by-Drop, ICLR 2027 |
| Qwen2.5-14B-Instruct (base) | ~14,7 mil millones | no disponible en la informacion | FP16/BF16 | Apache 2.0 | Referencia de calidad (perplexity WikiText-2 5,25) |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ, AWQ, GGUF) | ~14,7 mil millones | depende del runtime | fija por artefacto (4, 5, 8 bits) | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparaciones publicadas con metodos del estado del arte en la informacion proporcionada; la model card remite al articulo para ello.

## Limitaciones y advertencias

- La evaluacion publicada se limita a perplexity en WikiText-2 y C4 con una unica ejecucion; no hay datos de benchmarks de tareas (razonamiento, codigo, matematicas) del checkpoint cuantizado.
- A 2 bits la degradacion es notable: perplexity en WikiText-2 pasa de 5,25 (FP16) a 7,94, y en C4 de 8,95 a 12,52.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen2.5-14B-Instruct; no se documentan analisis especificos para el checkpoint cuantizado.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que se permite uso comercial; los pesos han sido modificados por cuantizacion.
- El unico flujo de carga documentado requiere el script `dbyd_hf` del propio repo (`sys.path.insert`), lo que anade una dependencia no estandar frente a transformers puro.
- El modelo tiene 1 descarga y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documenta compatibilidad con runtimes habituales de cuantizacion (llama.cpp, vLLM, TGI) mas alla de los tags del Hub.
- La longitud de contexto evaluada es 4096; no se confirma en la informacion disponible el contexto maximo soportado tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-24W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Articulo (ICLR 2027): https://arxiv.org/abs/2606.12876
