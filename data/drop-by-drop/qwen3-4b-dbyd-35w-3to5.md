# Drop-by-Drop/Qwen3-4B-DbyD-35W-3to5

## Resumen

Qwen3-4B-DbyD-35W-3to5 es un checkpoint cuantizado del modelo Qwen3-4B de Alibaba Qwen, publicado por el equipo Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion aditiva "any-precision": un unico archivo de pesos permite ejecutar el modelo a 3, 4 o 5 bits por peso, y las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recargar ni recuantizar el modelo.

El checkpoint ocupa 3,1 GB en el Hub y contiene 2.664.619.520 parametros de pesos completos. La cuantizacion se calibro unicamente por capas sobre WikiText-2, sin fine-tuning end-to-end, usando rotacion Block-Hadamard (bloque 256 con signos aleatorios), 5 codebooks aditivos con codigos de 8 bits y grupos de 8 pesos. El modelo acompana al paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027.

Es relevante porque propone una alternativa practica a los formatos de cuantizacion fijos (GPTQ, AWQ, GGUF Q4_K_M, etc.): en lugar de mantener un checkpoint por precision, un solo artefacto cubre un rango de bitwidths, lo que simplifica el despliegue en entornos con restricciones variables de memoria. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 2.664.619.520 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la evaluacion de perplejidad se hizo con contexto de 4096 tokens |
| Tipos de cuantizacion | Any-precision aditiva con 3, 4 o 5 bits por peso; codebooks aditivos (5 codebooks, codigos de 8 bits, grupos de 8 pesos); rotacion Block-Hadamard (bloque 256, signos aleatorios) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers; requiere el modulo `dbyd_hf` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y aplica una cuantizacion post-entrenamiento de tipo aditivo con precision variable. En lugar de un esquema de cuantizacion escalar clasico, se usan 5 codebooks aditivos con codigos de 8 bits y agrupacion de 8 pesos; la suma de los codebooks seleccionados determina la precision efectiva (3, 4 o 5 bits). Las precisiones menores son prefijos de las mayores, lo que permite cambiar de bitwidth sin recargar pesos.

Antes de cuantizar se aplica una rotacion Block-Hadamard con bloques de 256 y signos aleatorios, tecnica habitual para reducir outliers y mejorar la cuantizacion. La calibracion se realizo exclusivamente por capas (layer-wise) sobre el conjunto de entrenamiento de WikiText-2, con 1024 secuencias de 4096 tokens. No hubo fine-tuning end-to-end ni ajuste de los pesos del modelo base mas alla de la propia cuantizacion. El metodo se describe en el paper "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks" (ICLR 2027, arXiv:2606.12876).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen3-4B (no se detallan capacidades especificas en la model card).
- Cambio dinamico de precision en inferencia mediante `model.set_bits(n)` sin recargar el checkpoint.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun tags del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue con presupuesto de memoria variable: en un mismo servicio se puede arrancar a 5 bits cuando hay VRAM disponible y bajar a 4 o 3 bits bajo presion de memoria sin cambiar de checkpoint ni reiniciar el proceso de carga.
- Inferencia en GPUs de consumo: el checkpoint a 3 bits (3,01 bits/peso medidos) ocupa aproximadamente 1 GB de pesos, lo que permite ejecutar Qwen3-4B en tarjetas de 8 GB con margen para el contexto.
- Servidores multi-tenant con SLA diferenciados: un mismo modelo cargado en memoria puede atender peticiones en modo 5 bits para tareas de calidad y en modo 3 bits para tareas de bajo coste, equilibrando latencia y calidad.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la precision (3 vs 4 vs 5 bits) sobre la misma arquitectura y los mismos pesos, sin sesgos de calibracion distintos entre checkpoints.
- Prototipado en entornos con restricciones de almacenamiento: un unico repo de 3,1 GB sustituye a tres checkpoints separados (3, 4 y 5 bits), simplificando la gestion de artefactos en registries internos.
- Investigacion en metodos de cuantizacion: el checkpoint sirve como referencia reproducible del metodo DbyD descrito en el paper, con perplejidades publicadas en WikiText-2 y C4 para validar implementaciones.

## Benchmarks y rendimiento

Perplejidad medida por el autor con contexto de 4096 (menor es mejor):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 12,43 | 15,46 |
| 5 bits | 5,02 | 12,80 | 15,94 |
| 4 bits | 4,01 | 14,96 | 17,66 |
| 3 bits | 3,01 | 20,59 | 22,49 |

Los datos provienen de una unica ejecucion; el autor remite al paper para varianza entre ejecuciones, metricas adicionales y comparaciones con metodos del estado del arte. No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para pesos: aproximadamente 3,1 GB a 5 bits, 2,5 GB a 4 bits y 1,9 GB a 3 bits (calculado a partir de 2.664.619.520 parametros y los bits/peso medidos: 5,02, 4,01 y 3,01). Hay que sumar la memoria del contexto y de activaciones, no cuantificada en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060/4060 de 8 GB o superiores en modo 3 o 4 bits; en modo 5 bits requiere margen adicional.
- Cabe en consumer GPU: si, previsiblemente en tarjetas de 8 GB o mas segun la precision elegida (estimacion basada en el tamano de pesos, no confirmada por el autor).
- Opciones de despliegue: transformers (>=4.51) con el modulo `dbyd_hf` del propio repo; tags del Hub indican compatibilidad con text-generation-inference y endpoints compatibles. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-DbyD-35W-3to5 | 2,66 B | No disponible (evaluado a 4096) | 3, 4 o 5 bits en un mismo checkpoint | Apache 2.0 | Cuantizacion any-precision aditiva |
| Qwen3-4B (base) | ~4 B nominales | No disponible en la informacion proporcionada | FP16/BF16 | Apache 2.0 | Modelo de referencia sin cuantizar |
| Cuantizaciones fijas de Qwen3-4B (GPTQ, AWQ, GGUF) | ~4 B nominales | Depende del formato | Un unico bitwidth por checkpoint | Apache 2.0 (heredada) | Requieren un artefacto distinto por precision |

La comparativa con metodos del estado del arte se remite al paper del autor; no se dispone de numeros comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad a 3 bits empeora de forma notable frente a FP16 (20,59 vs 12,43 en WikiText-2), por lo que el modo de 3 bits debe usarse solo cuando la restriccion de memoria lo justifique.
- Los resultados de perplejidad provienen de una unica ejecucion; el propio autor advierte de varianza entre ejecuciones.
- La calibracion se hizo exclusivamente sobre WikiText-2; el rendimiento en dominios muy alejados (codigo, idiomas distintos del ingles, contextos largos) no esta evaluado en la model card.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; se heredan las caracteristicas del modelo base Qwen3-4B, no documentadas aqui.
- El uso requiere cargar codigo Python del repositorio (`dbyd_hf.load_dbyd`), lo que implica ejecutar codigo de terceros; conviene revisarlo antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion y el autor lo indica explicitamente.
- No hay soporte documentado para runtimes habituales de produccion como vLLM, llama.cpp u Ollama; la integracion se limita a transformers y, segun tags, a TGI y endpoints compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen3-4B-DbyD-35W-3to5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper (arXiv): https://arxiv.org/abs/2606.12876
- Cita: Babaoglu, Liza; Chen, Shuangyi; Khisti, Ashish. "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", ICLR 2027.
