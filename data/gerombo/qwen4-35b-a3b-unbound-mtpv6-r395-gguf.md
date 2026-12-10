# Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF

## Resumen

Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF es una cuantizacion GGUF hibrida de tipo "turbo" del modelo nokeepai/Qwen4-35B-A3B-Unbound, que a su vez deriva del Qwen/Qwen4-35B-A3B (Apache-2.0). El autor la ha disenado especificamente para hardware AMD Ryzen AI Max+ 395 (Strix Halo, GPU Radeon 8060S, arquitectura gfx1151, RDNA 3.5) con 128 GiB de memoria unificada LPDDR5X-8000 a 256 GB/s, y para el motor Project Maya (backend HIP). No es una cuantizacion generica: cada tensor esta dimensionado para minimizar el trafico de memoria por token en el bus LPDDR5X.

El modelo base es un MoE multimodal (image-text-to-text) con 56.376.690.560 parametros totales segun los safetensors, aunque la nomenclatura "35B-A3B" indica aproximadamente 35B de parametros con unos 3B activos por token. Combina capas recurrentes GatedDeltaNet, atencion QSA, expertos compartidos y enrutados, Hyper-Connections y una tabla PLE (n-gram) de 20.5B parametros. La build incorpora un drafter MTP v6 con K=4 embebido en el bloque 40, con una tasa de aceptacion pos-1 del 80,0 % declarada por el autor, para decodificacion especulativa.

La relevancia actual radica en su enfoque: cuantizacion calibrada con imatrix (5,39 bpw en expertos enrutados), cerebro denso a 8 bits sin compresion a 4 bits, tabla PLE completa a Q8_0 y soporte de contexto largo (256K-512K) con KV cache en F16. Todo ello apunta a maximizar tokens por segundo en un solo stream sobre hardware de consumo con memoria unificada, un nicho en el que las soluciones habituales (vLLM, cuantizaciones UD estandar) rinden peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas recurrentes GatedDeltaNet, atencion QSA, expertos compartidos/enrutados, Hyper-Connections y tabla PLE; multimodal (vision via proyectores Qwen3-VL) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B (denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 256K nativo, hasta 512K con KV cache F16 (segun model card) |
| Tipos de cuantizacion | GGUF hibrida: Q8_0/BF16/F32 en denso, Q4_K/Q5_K/Q6_K en expertos enrutados (5,39 bpw), Q8_0 en tabla PLE y MTP |
| Idiomas soportados | ru, en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 51,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) hibrida: 30 capas recurrentes GatedDeltaNet y 10 capas de atencion QSA, con expertos compartidos y expertos enrutados, Hyper-Connections para mezcla de streams y una tabla PLE (n-gram) de 20.5B parametros mapeada en RAM host. El modelo base incorpora vision mediante proyectores Qwen3-VL (mmproj). El drafter MTP v6 (K=4) esta entrenado on-policy sobre aproximadamente 3.240 trayectorias y se embebe como bloque 40 en Q8_0, con vocabulario completo de 248.320 tokens y una aceptacion pos-1 declarada del 80,0 %.

No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset del modelo base. La cuantizacion se calibro con imatrix sobre un corpus balanceado de ruso, codigo (C++20, Python, Rust), material Unbound/Heretic y Wiki. La innovacion tecnica principal es el reparto de precision por tipo de tensor: denso a 8 bits, expertos enrutados a 5,39 bpw y PLE completa a Q8_0, optimizado para que los expertos top-8 lean solo unos 0,67 GB por token.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K-512K tokens).
- Razonamiento y generacion de codigo (C++20, Python, Rust entre los idiomas del corpus de calibracion).
- Capacidades multimodales image-text-to-text mediante proyectores de vision Qwen3-VL.
- Decodificacion especulativa integrada (MTP v6, K=4) para acelerar la inferencia.
- Soporte multilingue en ruso, ingles y chino.
- Variante "uncensored" (sin censura) segun las etiquetas del autor.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Strix Halo: desplegar el modelo en un Ryzen AI Max+ 395 con 128 GiB UMA usando Project Maya (backend HIP), aprovechando el reparto de precision para maximizar tokens por segundo en un solo stream.
- Asistencia de codigo en local: generar y revisar codigo en C++20, Python y Rust con contexto largo, adecuado por el corpus de calibracion y el contexto de 256K.
- Analisis de documentos extensos: procesar contratos, informes o bases de codigo completas gracias a la ventana de 256K-512K con KV cache F16.
- Descripcion de imagenes y tareas vision-lenguaje: usar los proyectores Qwen3-VL para captioning, VQA o extraccion de informacion de capturas y diagramas.
- Escenarios multilingues ruso-ingles-chino: atencion o traduccion entre estos idiomas, que son los declarados por el autor.
- Investigacion sobre decodificacion especulativa: estudiar el impacto del drafter MTP v6 embebido y su aceptacion pos-1 en el throughput real.
- Prototipado sin restricciones de contenido: la variante uncensored puede usarse en entornos de investigacion donde se requiere menor filtrado, con las cautelas legales oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una tasa de aceptacion pos-1 del 80,0 % para el drafter MTP v6 y estimaciones relativas de rendimiento (1,6x-2,1x mas tok/s que vLLM en un solo stream segun el autor), sin cifras absolutas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/UMA estimada: huella total del modelo de aproximadamente 47,2 GB (25,4 GB de pesos activos en GPU y 21,76 GB de tabla PLE en RAM host).
- Hardware objetivo: AMD Ryzen AI Max+ 395 / Strix Halo con 128 GiB de memoria unificada LPDDR5X-8000 a 256 GB/s; deja mas de 70 GiB libres para KV cache F16 (unos 8,2 GB a 256K y 16,5 GB a 512K).
- GPU recomendadas: Radeon 8060S (gfx1151) integrada; existe una build hermana para NVIDIA RTX 3090 (sm_86) en FITQ 4.0 bpw.
- No cabe en GPU de consumo con VRAM discreta convencional (24 GB o menos) por el tamano del repo y la tabla PLE.
- Opciones de despliegue: Project Maya (maya-qwen4moe --backend hip, recomendado), llama.cpp c1ba741d+ y Aristo94/EngramHalo.cpp (fork para RDNA 3.5).
- Latencia y throughput: no disponibles en cifras absolutas; el autor afirma 1,6x-2,1x mas tok/s que vLLM en batch=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF | 56,4B totales (~3B activos) | 256K-512K | apache-2.0 | GGUF para Strix Halo |
| nokeepai/Qwen4-35B-A3B-Unbound (base BF16) | 56,4B totales | no disponible | apache-2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales (~3B activos) | no disponible | apache-2.0 | safetensors |
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw (hermano NVIDIA) | 56,4B totales | 256K-512K | apache-2.0 | FITQ 4.0 bpw para RTX 3090 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en un hardware concreto (Strix Halo gfx1151); el rendimiento optimo depende de Project Maya y no se garantiza en otras plataformas.
- La variante "uncensored" puede generar contenido no filtrado; requiere supervision y evaluacion de riesgos en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Idiomas limitados a ruso, ingles y chino; el castellano no figura entre los soportados.
- La cuantizacion de expertos a 5,39 bpw y la tabla PLE a Q8_0 pueden introducir degradaciones frente al BF16 original, no cuantificadas en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Unbound y sus implicaciones deben verificarse por separado.
- Cifras de rendimiento (aceptacion MTP, tok/s relativos) proceden del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana NVIDIA RTX 3090: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw
- Build hermana 122B DGX Spark: https://huggingface.co/Gerombo/Qwen3.8-Flash-Next-NVFP4-rvn
- Motor Project Maya: https://github.com/mw00/project-maya
- Fork llama.cpp para RDNA 3.5: https://github.com/Aristo94/EngramHalo.cpp
